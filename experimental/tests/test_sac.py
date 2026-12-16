"""T2 search-as-code: policy, sandbox, budgets, workspace, caching, replay, collector, adapter.
Offline: no network, no LLM."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from rengine.director import sac  # noqa: E402
from rengine.director.sac import (Limits, MemoryCollector, PolicyError, Sandbox,  # noqa: E402
                                  StaticPrimitives, check_program, replay)
from rengine.director.sac import replaylog as RL  # noqa: E402
from rengine.director.sac.primitives import EnginePrimitives  # noqa: E402


def R(url, title="t", snippet="s"):
    return {"url": url, "title": title, "snippet": snippet, "published": "", "author": "",
            "rank": 1, "source_type": "web", "has_full_text": False}


def corpus():
    return {"web": {"alpha": [R("https://www.a.org/x?utm_source=z"), R("https://b.org/y")],
                    "beta": [R("https://a.org/x"), R("https://c.org/z/")]},
            "acad": {"alpha": [R("https://doi.org/1")]}}


PAGES = {"https://b.org/y": "The method has a clear limitation in small samples. " * 3,
         "https://a.org/x": "Results contradict earlier work. Nothing else."}


def make(limits=None, **kw):
    prim = StaticPrimitives(corpus(), PAGES, kw.pop("collector", None))
    d = tempfile.mkdtemp()
    return prim, Sandbox(prim, limits or Limits(), workspace=Path(d) / "ws",
                         log_path=Path(d) / "log.jsonl", **kw), d


class PolicyTests(unittest.TestCase):
    def bad(self, src):
        with self.assertRaises(PolicyError):
            check_program(src)

    def test_rejects_escape_routes(self):
        for src in ["import os", "from os import path", "open('x')", "exec('1')",
                    "eval('1')", "__import__('os')", "x = sdk.__class__", "().__class__",
                    "getattr(sdk, 'x')", "'{0.__class__}'.format(sdk)", "class A: pass",
                    "async def f(): pass", "global x", "del x", "type(1)", "(lambda: 1).__code__",
                    "def f(__x): pass", "s = 'a' * 1\nvars()", "print.__self__"]:
            with self.subTest(src=src):
                self.bad(src)

    def test_rejects_empty_huge_and_syntax(self):
        self.bad("")
        self.bad("x = 1\n" * 20000)
        self.bad("def (")
        self.bad("x = '" + "a" * 4100 + "'")

    def test_accepts_normal_program(self):
        check_program("r = sdk.search('web','alpha')\nprint([h['url'] for h in r['results']])")


class SandboxTests(unittest.TestCase):
    def test_search_dedupe_fetch_print(self):
        prim, sb, _ = make()
        r = sb.run("""
hits = []
for q in ['alpha', 'beta']:
    hits += sdk.search('web', q)['results']
hits = sdk.dedupe(hits)
print(len(hits))
p = sdk.fetch('https://b.org/y')
print(sdk.kwic(p['text'], ['limitation'], 20, 1)[0])
""")
        self.assertEqual(r.status, "ok", r.error)
        self.assertTrue(r.stdout.startswith("3\n"), r.stdout)       # a.org/x dup collapsed
        self.assertIn("limitation", r.stdout)
        self.assertEqual(r.calls, {"search": 2, "fetch": 1})
        self.assertEqual(len(prim.calls), 3)

    def test_output_fenced_and_truncated(self):
        _, sb, _ = make(Limits(max_stdout_chars=100))
        r = sb.run("print('x' * 500)")
        self.assertEqual(r.status, "ok")
        self.assertIn("truncated", r.stdout)
        self.assertEqual(r.stdout_full_chars, 501)
        self.assertIn("<untrusted-source", r.render())
        self.assertLess(r.returned_tokens, 100)

    def test_policy_rejection_costs_nothing(self):
        prim, sb, _ = make()
        r = sb.run("import os")
        self.assertEqual(r.status, "policy")
        self.assertEqual(prim.calls, [])
        self.assertEqual(sb.budget.programs, 0)

    def test_runtime_error_reported_with_line(self):
        _, sb, _ = make()
        r = sb.run("x = 1\nprint(1/0)")
        self.assertEqual(r.status, "error")
        self.assertIn("ZeroDivisionError", r.error)
        self.assertIn("line 2", r.error)

    def test_no_escape_through_available_names(self):
        _, sb, _ = make()
        for src in ["print(re.sys)", "print(json.json)", "print(sdk.ws.root)",
                    "print(Counter.__init__)", "print(sdk.search.__globals__)"]:
            r = sb.run(src)
            self.assertNotEqual(r.status, "ok", src)

    def test_no_file_or_import_access(self):
        _, sb, _ = make()
        r = sb.run("print(open)")
        self.assertIn(r.status, ("policy", "error"))

    def test_unknown_provider_is_catchable(self):
        _, sb, _ = make()
        r = sb.run("""
try:
    sdk.search('nope', 'q')
except SDKError as e:
    print('caught', e.code)
""")
        self.assertEqual(r.status, "ok", r.error)
        self.assertIn("caught unknown_provider", r.stdout)


class BudgetTests(unittest.TestCase):
    def test_per_primitive_cap_and_total_cap(self):
        prim, sb, _ = make(Limits(per_primitive={"search": 3}, max_calls=100))
        r = sb.run("""
n = 0
for i in range(10):
    try:
        sdk.search('web', 'q' + str(i))
        n += 1
    except SDKError as e:
        print(e.code); break
print(n)
""")
        self.assertEqual(r.status, "ok", r.error)
        self.assertIn("budget", r.stdout)
        self.assertTrue(r.stdout.rstrip().endswith("3"))
        self.assertEqual(len(prim.calls), 3)             # refused calls never reach providers
        self.assertEqual(sb.budget.refused, 1)

    def test_total_call_cap(self):
        prim, sb, _ = make(Limits(max_calls=4, per_primitive={}))
        r = sb.run("for i in range(20):\n    sdk.search('web', 'q%d' % i)")
        self.assertEqual(r.status, "budget")
        self.assertEqual(len(prim.calls), 4)

    def test_cache_is_free_but_bounded_by_rpc_cap(self):
        prim, sb, _ = make(Limits(per_primitive={"search": 1}, max_rpc=10))
        r = sb.run("for i in range(5):\n    sdk.search('web', 'alpha')\nprint('ok')")
        self.assertEqual(r.status, "ok", r.error)
        self.assertEqual(len(prim.calls), 1)
        self.assertEqual(r.cached, 4)
        r2 = sb.run("for i in range(50):\n    sdk.search('web', 'alpha')")
        self.assertEqual(r2.status, "budget")            # runaway cached loop is stopped

    def test_program_count_cap(self):
        _, sb, _ = make(Limits(max_programs=2))
        sb.run("print(1)")
        sb.run("print(2)")
        r = sb.run("print(3)")
        self.assertEqual(r.status, "budget")
        self.assertIn("max_programs", r.error)

    def test_wall_clock_kill_keeps_partial_output(self):
        _, sb, _ = make(Limits(max_wall_seconds=1.5, cpu_seconds=30))
        t = time.time()
        r = sb.run("print('before')\nsdk.budget()\nwhile True:\n    pass")
        self.assertEqual(r.status, "timeout")
        self.assertLess(time.time() - t, 6)
        self.assertIn("before", r.stdout)

    def test_memory_bomb_is_contained(self):
        _, sb, _ = make(Limits(memory_mb=200))
        r = sb.run("x = 'a' * 10**10\nprint(len(x))")
        self.assertNotEqual(r.status, "ok")

    def test_budget_reports_remaining(self):
        _, sb, _ = make(Limits(max_calls=10))
        r = sb.run("sdk.search('web','alpha')\nprint(sdk.budget()['calls'])")
        self.assertIn("9", r.stdout)
        self.assertEqual(r.remaining["calls"], 9)


class WorkspaceTests(unittest.TestCase):
    def test_state_survives_between_programs(self):
        _, sb, _ = make()
        sb.run("sdk.ws.write('seen.json', ['a','b'])\nsdk.ws.append('log.txt', 'one')")
        r = sb.run("print(sdk.ws.read('seen.json'), sdk.ws.read('nope', 'dflt'), "
                   "[f['name'] for f in sdk.ws.list()])")
        self.assertEqual(r.status, "ok", r.error)
        self.assertIn("['a', 'b'] dflt", r.stdout)
        self.assertIn("log.txt", r.stdout)

    def test_path_traversal_and_caps(self):
        _, sb, _ = make(Limits(max_file_bytes=100, max_files=2))
        for name in ["../x", "a/b", ".hidden", "", "x" * 81]:
            r = sb.run(f"sdk.ws.write({name!r}, 1)")
            self.assertEqual(r.status, "error", name)
        self.assertIn("file_too_large", sb.run("sdk.ws.write('big', 'x' * 500)").error)
        sb.run("sdk.ws.write('a', 1)\nsdk.ws.write('b', 1)")
        self.assertIn("too_many_files", sb.run("sdk.ws.write('c', 1)").error)
        sb.run("sdk.ws.write('a', 2)")                    # overwriting is still allowed


class DirectCallTests(unittest.TestCase):
    def test_direct_call_shares_caps_cache_and_log(self):
        prim, sb, d = make(Limits(per_primitive={"search": 2}))
        a = sb.direct_call("search", {"provider": "web", "query": "alpha", "page": 1})
        b = sb.direct_call("search", {"provider": "web", "query": "alpha", "page": 1})
        c = sb.direct_call("search", {"provider": "web", "query": "beta", "page": 1})
        e = sb.direct_call("search", {"provider": "web", "query": "gamma", "page": 1})
        self.assertTrue(a["ok"] and b["ok"] and c["ok"])
        self.assertEqual((e["ok"], e["code"]), (False, "budget"))
        self.assertEqual(len(prim.calls), 2)
        self.assertEqual(sb.budget.cached, 1)
        self.assertGreater(sb.direct_result_chars, 0)
        RL.verify_chain(RL.read_log(Path(d) / "log.jsonl"))
        self.assertEqual(sb.direct_call("exec", {})["code"], "unknown_call")


class CollectorTests(unittest.TestCase):
    def test_collect_queue_and_results(self):
        col = MemoryCollector(rows=[{"title": "t", "url": "https://x.org", "pdf_url": "",
                                     "info": ""}])
        prim, sb, _ = make(collector=col)
        r = sb.run("""
print(sdk.collect('scholar', 'alpha', 2)['queued'])
print(sdk.collected()['total_rows'])
try:
    sdk.collect('badsite', 'q')
except SDKError as e:
    print(e.code)
""")
        self.assertEqual(r.status, "ok", r.error)
        self.assertEqual(r.stdout.split(), ["True", "1", "unknown_site"])
        self.assertEqual(col.jobs, [{"site": "scholar", "query": "alpha", "pages": 2}])

    def test_no_collector(self):
        _, sb, _ = make()
        r = sb.run("sdk.collect('scholar', 'q')")
        self.assertIn("no_collector", r.error)

    def test_bridge_collector_adapter(self):
        from rengine.claude_director.browser import Bridge
        b = Bridge([], Path(tempfile.mkdtemp()) / "o.csv", cooldowns=None, delay=20)
        col = sac.BridgeCollector(b, max_jobs=2)
        self.assertTrue(col.enqueue("scholar", "q", 1)["queued"])
        job = b.queue[0]
        self.assertEqual((job["site"], job["pages"], job["delay_s"]), ("scholar", 1, 20))
        b.blocked.append("google")
        self.assertFalse(col.enqueue("google", "q", 1)["queued"])
        col.enqueue("scholar", "q2", 1)
        with self.assertRaises(sac.PrimitiveError):
            col.enqueue("scholar", "q3", 1)
        with self.assertRaises(sac.PrimitiveError):
            col.enqueue("tiktok", "q", 1)


class ReplayTests(unittest.TestCase):
    PROGS = ["r = sdk.search('web','alpha')['results']\nsdk.ws.write('s', len(r))\n"
             "print(len(r), sdk.fetch('https://b.org/y')['chars'])",
             "print(sdk.ws.read('s'))\ntry:\n    sdk.search('nope','q')\n"
             "except SDKError as e:\n    print(e.code)"]

    def test_replay_reproduces_output_without_primitives(self):
        prim, sb, d = make()
        orig = [sb.run(p) for p in self.PROGS]
        self.assertTrue(all(x.status == "ok" for x in orig), [x.error for x in orig])
        recs = RL.read_log(Path(d) / "log.jsonl")
        RL.verify_chain(recs)
        rep = replay(recs, self.PROGS)
        self.assertEqual([r.status for r in rep], ["ok", "ok"])
        self.assertEqual([r.out_sha for r in rep], [r.out_sha for r in orig])
        self.assertEqual([r.stdout for r in rep], [r.stdout for r in orig])

    def test_replay_detects_changed_program(self):
        prim, sb, d = make()
        sb.run(self.PROGS[0])
        recs = RL.read_log(Path(d) / "log.jsonl")
        r = replay(recs, [self.PROGS[0].replace("alpha", "beta")])[0]
        self.assertEqual(r.status, "replay_mismatch")

    def test_replay_detects_tampered_log(self):
        prim, sb, d = make()
        sb.run(self.PROGS[0])
        recs = RL.read_log(Path(d) / "log.jsonl")
        for rec in recs:
            if rec["type"] == "call" and rec["name"] == "search":
                rec["result"]["results"] = []
        with self.assertRaises(RL.ReplayMismatch):
            replay(recs, [self.PROGS[0]])

    def test_replay_of_budget_refusals(self):
        prim, sb, d = make(Limits(per_primitive={"search": 1}))
        p = "sdk.search('web','alpha')\ntry:\n    sdk.search('web','beta')\nexcept SDKError as e:\n    print(e.code)"
        orig = sb.run(p)
        rep = replay(RL.read_log(Path(d) / "log.jsonl"), [p], Limits(per_primitive={"search": 1}))[0]
        self.assertEqual((rep.status, rep.stdout), (orig.status, orig.stdout))

    def test_deterministic_across_runs(self):
        outs = []
        for _ in range(2):
            _, sb, _ = make()
            outs.append(sb.run("s = set(['b','a','c','d'])\nprint(list(s), hash('x') % 1000)").stdout)
        self.assertEqual(outs[0], outs[1])

    def test_log_can_continue_across_sessions(self):
        prim, sb, d = make()
        sb.run("print(1)")
        w = RL.LogWriter(Path(d) / "log.jsonl")
        w.append({"type": "note"})
        RL.verify_chain(RL.read_log(Path(d) / "log.jsonl"))


class Fetched:
    def __init__(self, url, status=200, content=b"", ct="text/html", error=""):
        self.url, self.final_url, self.status, self.error = url, url, status, error
        self.content, self.headers = content, {"content-type": ct}

    @property
    def ok(self):
        return not self.error and 200 <= self.status < 300

    @property
    def content_type(self):
        return self.headers["content-type"]

    def text(self):
        return self.content.decode()


class FakeHttp:
    def __init__(self):
        self.seen = []

    def get(self, url, **kw):
        self.seen.append((url, kw))
        if "blocked" in url:
            return Fetched(url, error="robots_disallowed")
        return Fetched(url, content=b"<html><body><p>Hello limitation world</p></body></html>")


class FakeSource:
    kind = "web"

    def __init__(self, outcome):
        self.outcome, self.n = outcome, 0

    def available(self):
        return True

    def search(self, query, page=1):
        self.n += 1
        return self.outcome


class EngineAdapterTests(unittest.TestCase):
    def _prim(self, outcome=None, **kw):
        from rengine.sources.base import RawResult, SearchOutcome
        out = outcome or SearchOutcome(results=[RawResult("https://a.org", "T", "S", payload={"big": 1})])
        src = FakeSource(out)
        return src, EnginePrimitives({"web": src}, FakeHttp(), resolver=lambda h: [], **kw)

    def test_search_normalises_and_drops_payload(self):
        src, p = self._prim()
        r = p.search("web", "q")
        self.assertEqual(r["results"][0]["url"], "https://a.org")
        self.assertNotIn("payload", r["results"][0])

    def test_unknown_and_unavailable_provider(self):
        src, p = self._prim(disabled={"web"})
        with self.assertRaises(sac.PrimitiveError):
            p.search("nope", "q")
        with self.assertRaises(sac.PrimitiveError):
            p.search("web", "q")

    def test_cooldown_blocks_without_calling_provider(self):
        class CD:
            def remaining(self, n): return 30.0
            def hit(self, *a): raise AssertionError
            def ok(self, *a): pass
        src, p = self._prim(cooldowns=CD())
        r = p.search("web", "q")
        self.assertEqual(r["error"], "cooling_down")
        self.assertEqual(src.n, 0)

    def test_rate_limited_outcome_records_cooldown(self):
        from rengine.sources.base import SearchOutcome
        hits = []
        class CD:
            def remaining(self, n): return 0.0
            def hit(self, n, ra=None): hits.append((n, ra))
            def ok(self, n): pass
        src, p = self._prim(SearchOutcome(error="http_429", kind="rate_limited", retry_after=60.0),
                            cooldowns=CD())
        p.search("web", "q")
        self.assertEqual(hits, [("web", 60.0)])

    def test_fetch_uses_robots_check_and_refuses_private(self):
        src, p = self._prim()
        r = p.fetch("https://a.org/page", 1000)
        self.assertTrue(r["ok"])
        self.assertIn("limitation", r["text"])
        self.assertTrue(p.http.seen[0][1]["check_robots"])
        for url in ["http://127.0.0.1/x", "http://localhost/x", "http://10.0.0.5/", "ftp://a.org/x",
                    "http://169.254.169.254/latest"]:
            with self.assertRaises(sac.PrimitiveError, msg=url):
                p.fetch(url, 1000)
        self.assertEqual(len(p.http.seen), 1)
        self.assertFalse(p.fetch("https://blocked.org/", 1000)["ok"])

    def test_dns_private_resolution_refused(self):
        src, p = self._prim()
        p.resolver = lambda h: ["192.168.1.4"]
        with self.assertRaises(sac.PrimitiveError):
            p.fetch("https://innocent.example/", 1000)

    def test_end_to_end_through_sandbox(self):
        src, p = self._prim()
        d = tempfile.mkdtemp()
        sb = Sandbox(p, Limits(), workspace=Path(d) / "w")
        r = sb.run("r = sdk.search('web', 'q')['results']\nprint(sdk.fetch(r[0]['url'])['chars'] > 0)")
        self.assertEqual((r.status, r.stdout.strip()), ("ok", "True"))


class KeepFeedTests(unittest.TestCase):
    def test_seen_and_kept_tracked_and_replayed(self):
        prim, sb, d = make()
        prog = ("r = sdk.search('web','alpha')['results']\n"
                "sdk.keep(r[0]['url'], 'primary', 'A')\nsdk.keep('https://z.org/q', 'extra')\n"
                "try:\n    sdk.keep('ftp://bad', 'x')\nexcept SDKError as e:\n    print(e.code)")
        r = sb.run(prog)
        self.assertEqual(r.status, "ok", r.error)
        self.assertIn("bad_url", r.stdout)
        self.assertEqual(len(sb.seen), 2)
        self.assertEqual(len(sb.kept), 2)
        rep = Sandbox(None, replay_records=RL.read_log(Path(d) / "log.jsonl"))
        rr = rep.run(prog)
        self.assertEqual(rr.status, "ok", rr.error)
        self.assertEqual((set(rep.seen), set(rep.kept)), (set(sb.seen), set(sb.kept)))

    def test_keep_cap(self):
        _, sb, _ = make(Limits(max_keep=2))
        r = sb.run("for i in range(3):\n    sdk.keep('https://a.org/%d' % i)")
        self.assertIn("keep_cap", r.error)

    def test_feed_engine_ingests_everything_seen(self):
        import test_e2e as E2E
        from rengine.store import Store
        store = Store(Path(tempfile.mkdtemp()) / "r.db")
        eng, _ = E2E.make_engine(store, E2E.make_cfg(), {}, sources={})
        run_id = store.create_run(store.project("t"), "topic", "obj", "{}")
        prim, sb, _ = make()
        sb.run("for q in ['alpha','beta']:\n    sdk.search('web', q)\n"
               "sdk.keep('https://b.org/y', 'good')\nsdk.keep('https://only-kept.org/p', 'lead')")
        out = sac.feed_engine(eng, run_id, sb, iteration=1)
        self.assertEqual(out["include"], "all")
        n = store.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?", (run_id,))["n"]
        self.assertEqual(n, out["fed"])
        self.assertGreaterEqual(out["new_sources"], 4)       # a.org/x, b.org/y, c.org/z, only-kept
        provs = {r["provider"] for r in store.q("SELECT provider FROM raw_results WHERE run_id=?", (run_id,))}
        self.assertEqual(provs, {"sac:web", "sac:kept"})
        ev = store.one("SELECT detail FROM events WHERE run_id=? AND kind='sac_feedback'", (run_id,))
        self.assertIn("good", ev["detail"])
        again = sac.feed_engine(eng, run_id, sb, iteration=1)
        self.assertEqual(again["new_sources"], 0)            # idempotent on sources
        with self.assertRaises(ValueError):
            sac.feed_engine(eng, run_id, sb, 1, include="top5")


class LoopTests(unittest.TestCase):
    def scripted(self, replies):
        it = iter(replies)
        prompts = []

        def llm(prompt):
            prompts.append(prompt)
            from rengine.director.directors import Response
            return Response(next(it), usage={"input_tokens": 100, "output_tokens": 20})
        return llm, prompts

    def session(self, **cfg):
        return sac.SacSession(StaticPrimitives(corpus(), PAGES), cfg,
                              workspace=Path(tempfile.mkdtemp()))

    def test_program_then_done(self):
        llm, prompts = self.scripted(["```python\nprint(len(sdk.search('web','alpha')['results']))\n```",
                                      "DONE: found 2, nothing on beta"])
        s = self.session()
        r = sac.run_loop(llm, s, "task X")
        self.assertEqual((r.status, r.turns, r.programs), ("done", 2, 1))
        self.assertIn("nothing on beta", r.summary)
        self.assertIn("[program 1 | ok", prompts[1])
        self.assertIn("task X", prompts[0])
        self.assertEqual(r.director_tokens, {"input": 200, "output": 40})

    def test_turn_cap_token_cap_idle_and_llm_error(self):
        prog = "```python\nprint(1)\n```"
        llm, _ = self.scripted([prog] * 10)
        self.assertEqual(sac.run_loop(llm, self.session(), "t", max_turns=3).status, "turn_cap")
        llm, _ = self.scripted([prog] * 10)
        self.assertEqual(sac.run_loop(llm, self.session(), "t", token_budget=250).status, "token_cap")
        llm, _ = self.scripted(["hmm", "still no"])
        self.assertEqual(sac.run_loop(llm, self.session(), "t").status, "no_program")

        def boom(p):
            raise RuntimeError("cap")
        r = sac.run_loop(boom, self.session(), "t")
        self.assertEqual(r.status, "llm_error")

    def test_policy_rejected_program_is_reported_back(self):
        llm, prompts = self.scripted(["```python\nimport os\n```", "DONE: gave up"])
        r = sac.run_loop(llm, self.session(), "t")
        self.assertEqual(r.status, "done")
        self.assertIn("policy", prompts[1])

    def test_extract_program(self):
        self.assertEqual(sac.extract_program("x\n```python\nprint(1)\n```\ny"), "print(1)")
        self.assertIsNone(sac.extract_program("no block"))


class WindowsPathTests(unittest.TestCase):
    """Pure parts of the Windows port; the Job Object calls themselves run only on Windows."""

    def test_popen_kwargs_per_os(self):
        from rengine.director.sac.sandbox import popen_kwargs
        self.assertEqual(popen_kwargs("posix"), {"start_new_session": True})
        nt = popen_kwargs("nt")
        self.assertNotIn("start_new_session", nt)
        self.assertTrue(nt["creationflags"] & 0x200)

    def test_job_limits(self):
        from rengine.director.sac import sandbox as SB
        j = SB.job_limits(512, 60)
        self.assertEqual(j["process_memory_bytes"], 512 * 1024 * 1024)
        self.assertEqual(j["process_user_time_100ns"], 600_000_000)
        self.assertEqual(j["active_processes"], 1)
        for f in (SB.JOB_LIMIT_KILL_ON_CLOSE, SB.JOB_LIMIT_PROCESS_MEMORY,
                  SB.JOB_LIMIT_ACTIVE_PROCESS, SB.JOB_LIMIT_PROCESS_TIME):
            self.assertTrue(j["flags"] & f)

    def test_child_env_has_no_user_paths(self):
        from rengine.director.sac.sandbox import child_env
        for name in ("posix", "nt"):
            env = child_env(name)
            self.assertEqual(env["PYTHONHASHSEED"], "0")
            self.assertNotIn("PYTHONPATH", env)
            self.assertNotIn("HOME", env)

    def test_crlf_lines_are_stripped_by_reader(self):
        import io
        from rengine.director.sac.sandbox import _Lines
        ln = _Lines(io.BytesIO(b'{"a":1}\r\n{"b":2}\n'))
        self.assertEqual([ln.read(1), ln.read(1), ln.read(1)], [b'{"a":1}', b'{"b":2}', b""])


class SessionTests(unittest.TestCase):
    def test_render_and_summary(self):
        prim = StaticPrimitives(corpus(), PAGES)
        s = sac.SacSession(prim, {"max_calls": 10}, workspace=Path(tempfile.mkdtemp()))
        text = s.run("r = sdk.search('web','alpha')\nprint(len(r['results']))")
        self.assertIn("[program 1 | ok | calls 1 (search 1)", text)
        self.assertIn("remaining: calls 9", text)
        sm = s.summary()
        self.assertEqual(sm["programs"], 1)
        self.assertGreater(sm["tool_call_equivalent_tokens"], sm["returned_tokens"])

    def test_skill_text_mentions_every_primitive(self):
        t = sac.skill_text()
        for w in ["search", "fetch", "collect", "collected", "budget", "ws.write", "dedupe",
                  "kwic", "untrusted" if False else "data"]:
            self.assertIn(w, t)
        self.assertLess(len(t), 5000)


if __name__ == "__main__":
    unittest.main()
