import json
import os
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.bench import claude_only as C  # noqa: E402
from rengine.bench import full as F  # noqa: E402
from rengine.director.directors import Response  # noqa: E402
from rengine.director.sac.primitives import PrimitiveError, StaticPrimitives, EnginePrimitives  # noqa: E402
from tests.test_claude_only import FAKE  # noqa: E402


def scripted():
    replies = iter(["not json", "```python\nr = sdk.search('searxng', 'a b')\n"
                    "sdk.keep(r['results'][0]['url'], 'good')\nprint(len(r['results']))\n```",
                    "DONE: enough"])
    return lambda prompt: Response(next(replies), usage={"input_tokens": 100, "output_tokens": 10})


def documents(results):
    return [dict(id=r.url, title=r.title, url=r.url, body="long text", tier="full" if r.rank == 1 else "snippet")
            for r in results]


class FullArmTests(unittest.TestCase):
    def test_all_stages_run_in_order(self):
        prim = StaticPrimitives({"searxng": {"a b": [{"url": "https://example.org/a", "title": "Full one"},
                                                     {"url": "https://example.org/b", "title": "Lead"}]}})
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "fake.py").write_text(FAKE, encoding="utf-8")
            with mock.patch.object(F, "MIN_PROGRAMS", 0):
                report = F.produce("what is it", d / "work", exe=[sys.executable, str(d / "fake.py")], llm=scripted(),
                                   usage=lambda: {"input_tokens": 200, "output_tokens": 20}, primitives=prim,
                                   documents=documents, deadline=120)
            self.assertEqual(report, "# Report\n")
            info = json.loads((d / "work" / "collection.json").read_text("utf-8"))
            self.assertEqual((info["director_tokens"], info["programs"], info["loop_status"]), (220, 1, "done"))
            self.assertEqual(info["scoping"]["status"], "fallback_a")
            corpus = d / "work" / "corpus"
            self.assertIn("001.md (full) Full one", (corpus / "index.md").read_text("utf-8"))
            self.assertEqual((corpus / "notes.md").read_text("utf-8"), "# Report\n")
            self.assertTrue((d / "work" / "synthesis" / "usage.json").exists())

    def test_corpus_only_arm_gets_the_documents_and_nothing_else(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "fake.py").write_text(FAKE, encoding="utf-8")
            (d / "src" / "corpus").mkdir(parents=True)
            for name in ("index.md", "001.md", "notes.md"):
                (d / "src" / "corpus" / name).write_text(name, "utf-8")
            report = F.corpus_only("q", d / "src", d / "work", exe=[sys.executable, str(d / "fake.py")], deadline=60)
            self.assertEqual(report, "# Report\n")
            self.assertEqual(sorted(p.name for p in (d / "work" / "corpus").iterdir()), ["001.md", "index.md"])

    def test_follow_ups_stop_at_the_cap_and_are_logged_with_reasons(self):
        fake = r'''
import json, sys, time
sys.stdin.read()
def say(o): print(json.dumps(o), flush=True)
say({"type": "system", "session_id": "s1"})
if "--resume" in sys.argv:
    assert sys.argv[sys.argv.index("--tools") + 1] == "Read,Grep,Glob"
    say({"type": "result", "result": "# Capped", "usage": {"input_tokens": 1}})
    sys.exit()
for n in range(14):
    say({"type": "assistant", "message": {"id": str(n), "usage": {}, "content": [
        {"type": "text", "text": "FOLLOW-UP: need %d" % n}, {"type": "tool_use", "name": "WebSearch", "input": {}}]}})
time.sleep(30)
'''
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "fake.py").write_text(fake, encoding="utf-8")
            (d / "src" / "corpus").mkdir(parents=True)
            (d / "src" / "corpus" / "index.md").write_text("i", "utf-8")
            report = F.corpus_only("q", d / "src", d / "work", exe=[sys.executable, str(d / "fake.py")], deadline=60)
            self.assertEqual(report, "# Capped\n")
            used = json.loads((d / "work" / "usage.json").read_text("utf-8"))
            self.assertEqual((len(used["followups"]), used["followups"][9]["reason"], used["stopped"]),
                             (10, "need 9", "follow-up cap"))

    def test_late_exports_are_appended_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            F.write_corpus(d, {"a": dict(title="A", url="https://a.org/x", body="one", tier="full")})
            late = {"a": dict(title="A", url="https://a.org/x", body="one", tier="full"),
                    "b": dict(title="B", url="https://b.org/y", body="two", tier="full")}
            self.assertEqual((F.add_to_corpus(d, late), F.add_to_corpus(d, late)), (1, 0))
            self.assertIn("two", (d / "002.md").read_text("utf-8"))

    def test_director_cannot_stop_before_the_floor(self):
        from rengine.director.directors import Response
        from rengine.director.sac.loop import run_loop
        replies = iter(["DONE: early", "```python\nx\n```", "DONE: early", "```python\ny\n```", "DONE: ok"])

        class Session:
            def run(self, prog):
                return "seen"

        res = run_loop(lambda p: Response(next(replies), {}), Session(), "t", max_turns=8, min_programs=2)
        self.assertEqual((res.status, res.programs, res.summary), ("done", 2, "ok"))

    def _clocked(self, replies, deadline, step=60.0, **kw):
        from rengine.director.directors import Response
        from rengine.director.sac.loop import run_loop
        t = [0.0]
        prompts, it = [], iter(replies)

        def llm(prompt):
            prompts.append(prompt)
            t[0] += step
            r = next(it)
            if isinstance(r, Exception):
                raise r
            return Response(r, {})

        class Session:
            limits = type("L", (), {"max_wall_seconds": 120.0})()
            runs = 0

            def run(self, prog):
                Session.runs += 1
                return "seen"

        res = run_loop(llm, Session(), "t", deadline=deadline, clock=lambda: t[0], **kw)
        return res, prompts, Session

    def test_deadline_ignores_done_and_floor_until_time_is_up(self):
        prog = "```python\nx\n```"
        res, prompts, sess = self._clocked(["DONE: nothing", prog, "DONE: again", prog, "DONE: x"] * 3, 600.0)
        self.assertEqual(res.status, "deadline")
        self.assertGreaterEqual(res.turns, 9)               # far past max_turns / min_programs behavior
        self.assertIn("DONE refused", prompts[1])
        self.assertIn("time left", prompts[0])
        self.assertIn("Phase: breadth", prompts[0])
        self.assertIn("Phase: wrap-up", prompts[-1])
        self.assertNotEqual(prompts[2].split("DONE refused")[-1][:300], prompts[4].split("DONE refused")[-1][:300])

    def test_deadline_shortens_per_program_wall_near_the_end(self):
        res, _, sess = self._clocked(["```python\nx\n```"] * 20, 130.0)
        self.assertEqual(res.status, "deadline")

    def test_deadline_survives_idle_replies_and_stops_on_deadline_reached(self):
        from rengine.director.sac.loop import DeadlineReached
        res, _, _ = self._clocked(["hm", "hm", "```python\nx\n```", DeadlineReached("limit")], 10_000.0)
        self.assertEqual((res.status, res.programs), ("deadline", 1))

    def test_deadline_model_error_is_reported_not_swallowed(self):
        res, _, _ = self._clocked([RuntimeError("boom")], 10_000.0)
        self.assertEqual(res.status, "llm_error")

    def test_no_deadline_keeps_the_floor(self):
        self.test_director_cannot_stop_before_the_floor()

    def test_patient_never_waits_past_the_deadline(self):
        from rengine.director.sac.loop import DeadlineReached
        t, slept = [0.0], []

        def llm(prompt):
            raise RuntimeError("You've hit your session limit")

        def sleep(x):
            slept.append(x)
            t[0] += x
        call = F.patient(llm, wait=600, until=1000.0, clock=lambda: t[0], sleep=sleep)
        with self.assertRaises(DeadlineReached):
            call("p")
        self.assertEqual(slept, [600, 400])

    def test_director_cap_scales_with_time_and_learns_from_runs(self):
        from rengine.bench import tokenrate as TR
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            log = Path(tmp) / "u.json"
            cap1, why = TR.cap_for(log, 1500, 1_000_000)           # seed only: 8333 tok/min, margin 2
            self.assertEqual((why["tokens_per_minute"], why["margin"], why["bound_by"]), (8333, 2.0, "rate"))
            self.assertEqual(cap1, int(8333.33 * 25 * 2))
            self.assertEqual(TR.cap_for(log, 7200, 1_000_000)[1]["bound_by"], "ceiling")
            cap_short, _ = TR.cap_for(log, 600, 1_000_000)
            self.assertLess(cap_short, cap1)
            self.assertEqual(TR.cap_for(log, 60, 1_000_000)[1]["bound_by"], "floor")
            for _ in range(3):                                      # real runs at 20k tokens / minute
                TR.record(log, 200_000, 600, 10, "deadline", cap1)
            cap2, why2 = TR.cap_for(log, 1800, 1_000_000)
            self.assertGreater(why2["tokens_per_minute"], 8333)
            self.assertEqual((why2["real_runs"], why2["margin"]), (3, 1.5))
            self.assertLessEqual(cap2, 500_000)                     # never above half of the total budget
            self.assertEqual(TR.load(None)[0]["seed"], True)

    def test_produce_records_cap_and_usage(self):
        prim = StaticPrimitives({"searxng": {"a b": [{"url": "https://example.org/a", "title": "Full one"}]}})
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "fake.py").write_text(FAKE, encoding="utf-8")
            with mock.patch.object(F, "MIN_PROGRAMS", 0):
                F.produce("what is it", d / "work", exe=[sys.executable, str(d / "fake.py")], llm=scripted(),
                          usage=lambda: {"input_tokens": 200, "output_tokens": 20}, primitives=prim,
                          documents=documents, deadline=120, usage_log=d / "u.json")
            info = json.loads((d / "work" / "collection.json").read_text("utf-8"))
            self.assertEqual(info["director_cap"]["bound_by"], "floor")
            rows = json.loads((d / "u.json").read_text("utf-8"))
            self.assertEqual((len(rows), rows[0]["rounds"], rows[0]["status"]), (1, 1, "done"))

    def test_parse_until(self):
        import time as T
        now = T.mktime((2026, 12, 17, 10, 0, 0, 0, 0, -1))
        self.assertEqual(F.parse_until("+90m", now), now + 5400)
        self.assertEqual(F.parse_until("11:30", now), now + 5400)
        self.assertEqual(F.parse_until("09:00", now), now + 23 * 3600)      # next occurrence
        self.assertEqual(F.parse_until("2026-12-17T12:00", now), now + 7200)

    def test_search_until_runs_collection_to_the_deadline_then_reads_and_writes(self):
        prim = StaticPrimitives({"searxng": {"a b": [{"url": "https://example.org/a", "title": "Full one"}]}})
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "fake.py").write_text(FAKE, encoding="utf-8")
            import time as T
            import itertools
            replies = itertools.chain(
                ["not json", "```python\nr = sdk.search('searxng', 'a b')\nsdk.keep(r['results'][0]['url'], 'g')\n```"],
                itertools.repeat("DONE: early"))

            def llm(prompt):
                T.sleep(0.2)
                return Response(next(replies), usage={"input_tokens": 100, "output_tokens": 10})
            with mock.patch.object(F, "MIN_SLICE", 0.5):
                report = F.produce("what is it", d / "work", exe=[sys.executable, str(d / "fake.py")], llm=llm,
                                   usage=lambda: {"input_tokens": 200, "output_tokens": 20}, primitives=prim,
                                   documents=documents, search_until=T.monotonic() + 3, reserve_seconds=60)
            self.assertEqual(report, "# Report\n")
            info = json.loads((d / "work" / "collection.json").read_text("utf-8"))
            self.assertEqual(info["loop_status"], "deadline")
            self.assertGreaterEqual(info["collection_seconds"], 2)
            timing = json.loads((d / "work" / "post-timing.json").read_text("utf-8"))
            self.assertEqual(timing["reserve_seconds"], 60)
            self.assertEqual(timing["overrun_seconds"], 0)
            self.assertIn("synthesis_seconds", timing)

    def test_usage_limit_pauses_the_director_call(self):
        calls = []

        def llm(prompt):
            calls.append(prompt)
            if len(calls) == 1:
                raise RuntimeError("claude: You've hit your session limit")
            return "ok"

        self.assertEqual(F.patient(llm, wait=0)("p"), "ok")
        with self.assertRaises(ValueError):
            F.patient(lambda p: (_ for _ in ()).throw(ValueError("bad")), wait=0)("p")

    def test_google_page_cap(self):
        class Inner:
            def enqueue(self, site, query, pages):
                return {"queued": True}

        paged = F.PagedCollector(Inner())
        self.assertEqual([paged.enqueue("google", str(i), 9)["queued"] for i in range(22)].count(True), 20)
        self.assertEqual(paged.pages, 100)

    def test_the_writer_cannot_search_and_file_tools_are_never_preapproved(self):
        self.assertNotIn("Web", F.WRITE_TOOLS)
        cmd = C.command(["claude"], "sonnet", tools=F.CORPUS_TOOLS)
        self.assertEqual(cmd[cmd.index("--allowedTools") + 1], "WebSearch,WebFetch")

    def test_only_exports_saved_after_the_start_are_imported(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            for name in ("scholar-results-old.csv", "scholar-results-new.csv"):
                (d / name).write_text("title,url,pdf_url,info,first_seen,origins\r\n"
                                      f"T,https://example.org/{name},,x,,[]\r\n", "utf-8")
            os.utime(d / "scholar-results-old.csv", (1, 1))
            rows, threads, names = F.imports(d, 1000.0)
            self.assertEqual((len(rows), threads, names), (1, [], ["scholar-results-new.csv"]))

    def test_director_programs_cannot_fetch_blocked_domains(self):
        prim = EnginePrimitives({}, None, no_fetch=["reddit.com"], resolver=lambda h: ["93.184.216.34"])
        with self.assertRaises(PrimitiveError):
            prim.fetch("https://www.reddit.com/r/x", 100)


if __name__ == "__main__":
    unittest.main()
