"""Teste pentru limitele de ritm, reluarea descoperirii si raportul video. Fara retea."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()   # testele nu ating pauzele reale

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine import config as C  # noqa: E402
from rengine import discovery, ratelimit  # noqa: E402
from rengine.embed import LexicalEmbedder  # noqa: E402
from rengine.engine import Engine  # noqa: E402
from rengine.extract import Extractor  # noqa: E402
from rengine.sources.agentreach import AgentReach  # noqa: E402
from rengine.store import Store  # noqa: E402


class Clock:
    def __init__(self):
        self.t = 1000.0
        self.slept: list[float] = []

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.slept.append(s)
        self.t += s


def limited(seconds=None):
    hint = f"Wait {seconds} seconds before retrying this channel." if seconds else ""
    return {"ok": False, "error": {"code": "RATE_LIMITED", "message": "Platform reported a rate limit",
                                   "hint": hint}}


def found(i):
    return {"ok": True, "items": [{"url": f"https://www.youtube.com/watch?v=abc{i:08d}", "title": f"v{i}"}]}


class Runner:
    def __init__(self, answers):
        self.answers, self.calls = list(answers), []

    def __call__(self, cmd, timeout):
        self.calls.append(cmd)
        a = self.answers.pop(0) if self.answers else found(len(self.calls))
        return a, ""


def fresh_cfg(**source_cfg):
    cfg = C.load_profile("default")
    cfg["sources"].update(shared_state_dir=tempfile.mkdtemp(), agentreach_pause_seconds=0)
    cfg["sources"].update(source_cfg)
    return cfg


def setup(answers, n_queries=3, cfg=None, clock=None, **source_cfg):
    cfg = cfg or fresh_cfg(**source_cfg)
    st = Store(Path(tempfile.mkdtemp()) / "t.db")
    rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(cfg))
    for i in range(n_queries):
        st.add_query(rid, "agentreach:youtube", f"query {i}", intent="overview")
    st.commit()
    clock, runner = clock or Clock(), Runner(answers)
    eng = Engine(st, cfg, sources={"agentreach:youtube": AgentReach(cfg, "youtube", runner=runner)},
                 embedder=LexicalEmbedder(), log=lambda *a: None, clock=clock, sleep=clock.sleep)
    return cfg, st, rid, eng, clock, runner


def statuses(st):
    return [r["status"] for r in st.q("SELECT status FROM queries ORDER BY id")]


class TestClassify(unittest.TestCase):
    def test_temporary_permanent_and_captcha(self):
        self.assertEqual(ratelimit.classify("HTTP Error 429: Too Many Requests"), "rate_limited")
        self.assertEqual(ratelimit.classify("timeout"), "temporary")
        self.assertEqual(ratelimit.classify("agent-reach lipseste"), "permanent")
        self.assertEqual(ratelimit.classify("429 please solve the CAPTCHA"), "permanent")

    def test_retry_after_forms(self):
        self.assertEqual(ratelimit.retry_after_seconds("Wait 168 seconds before retrying"), 168)
        self.assertEqual(ratelimit.retry_after_seconds("30"), 30)
        self.assertIsNone(ratelimit.retry_after_seconds("nimic"))
        self.assertAlmostEqual(ratelimit.retry_after_seconds(
            "Thu, 01 Jan 1970 00:02:00 GMT", now=0.1), 119.9, places=1)


class TestBackoff(unittest.TestCase):
    def test_waits_as_asked_then_finishes_every_query(self):
        _, st, rid, eng, clock, runner = setup([found(1), limited(40)])
        eng.run_queries(rid, 1)
        self.assertEqual(statuses(st), ["done"] * 3)
        self.assertEqual(len(clock.slept), 1)
        self.assertGreaterEqual(clock.slept[0], 40)           # nu mai devreme decat s-a cerut
        self.assertEqual(st.one("SELECT COUNT(*) n FROM raw_results")["n"], 3)

    def test_long_retry_after_leaves_queries_pending_and_keeps_results(self):
        _, st, rid, eng, clock, runner = setup([found(1), limited(3400)])
        eng.run_queries(rid, 1)
        self.assertEqual(statuses(st), ["done", "pending", "pending"])
        self.assertEqual(clock.slept, [])
        self.assertEqual(len(runner.calls), 2)                # nu insistam in pauza
        self.assertEqual(eng.deferred_queries(rid), 2)
        self.assertNotIn("agentreach:youtube", eng.disabled)

    def test_resume_after_the_pause_completes_only_the_rest(self):
        cfg, st, rid, eng, clock, runner = setup([found(1), limited(3400)])
        eng.run_queries(rid, 1)
        clock.t += 3500
        r2 = Runner([])
        eng2 = Engine(st, cfg, sources={"agentreach:youtube": AgentReach(cfg, "youtube", runner=r2)},
                      embedder=LexicalEmbedder(), log=lambda *a: None, clock=clock, sleep=clock.sleep)
        eng2.run_queries(rid, 1)
        self.assertEqual(statuses(st), ["done"] * 3)
        self.assertEqual(len(r2.calls), 2)

    def test_exponential_without_retry_after_is_bounded(self):
        _, st, rid, eng, clock, runner = setup([limited()] * 10, n_queries=1, max_rate_hits=4)
        eng.run_queries(rid, 1)
        waits = [json.loads(r["detail"])["wait_seconds"] for r in
                 st.q("SELECT detail FROM events WHERE kind='rate_limited'")]
        self.assertEqual(waits, [60, 120, 240, 480])
        self.assertEqual(statuses(st), ["pending"])
        self.assertEqual(len(runner.calls), 4)

    def test_temporary_errors_retry_then_fail_and_refusal_is_not_retried(self):
        bad = {"ok": False, "error": "timeout"}
        _, st, rid, eng, _, runner = setup([bad, bad, bad], n_queries=1)
        eng.run_queries(rid, 1)
        self.assertEqual((statuses(st), len(runner.calls)), (["failed"], 3))
        _, st, rid, eng, _, runner = setup([{"ok": False, "error": "403 forbidden"}], n_queries=1)
        eng.run_queries(rid, 1)
        self.assertEqual((statuses(st), len(runner.calls)), (["blocked"], 1))


class TestCaptions(unittest.TestCase):
    def test_429_stops_requests_marks_pending_and_reports_stages(self):
        cfg = fresh_cfg(youtube_caption_delay=0)
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        rid = st.create_run(st.project("p"), "t", "o", json.dumps(cfg))
        srcs = []
        for i in range(4):
            url = f"https://www.youtube.com/watch?v=abc{i:08d}"
            sid, _ = st.upsert_source(url, url, "youtube.com", f"v{i}", "video")
            st.link_run_source(rid, sid, "search", 1)
            srcs.append({"id": sid, "url": url, "domain": "youtube.com", "source_type": "video"})
        ok = {"ok": True, "text": "word " * 300}
        runner = Runner([ok, limited(900)])
        ex = Extractor(cfg, st, None, {"agentreach:youtube": AgentReach(cfg, "youtube", runner=runner)})
        stats = ex.run(srcs[:3])
        self.assertEqual(len(runner.calls), 2)                # dupa 429 nu mai cerem
        self.assertEqual(stats["captions_wait_seconds"], 900)
        v = discovery.report(st, rid)["video"]
        self.assertEqual((v["discovered"], v["transcript"], v["rate_limited_pending"],
                          v["not_attempted"], v["captions_acquired"]), (4, 1, 2, 1, 1))
        deferred = srcs[1]["id"]
        self.assertIsNotNone(ex.fresh_document(deferred))     # in pauza: nu se reincearca
        os.remove(Path(cfg["sources"]["shared_state_dir"]) / "cooldowns.db")
        self.assertIsNone(Extractor(cfg, st, None, {}).fresh_document(deferred))


class TestSharedCooldown(unittest.TestCase):
    def test_second_run_in_another_database_does_not_call_the_provider(self):
        cfg, clock = fresh_cfg(), Clock()
        _, st_a, rid_a, eng_a, _, run_a = setup([limited(3400)], cfg=cfg, clock=clock)
        eng_a.run_queries(rid_a, 1)
        _, st_b, rid_b, eng_b, _, run_b = setup([], cfg=cfg, clock=clock)
        eng_b.run_queries(rid_b, 1)
        self.assertEqual(run_b.calls, [])                     # nimic cerut in pauza
        self.assertEqual(statuses(st_b), ["pending"] * 3)     # cererile se pastreaza
        clock.t += 3401
        _, _, _, eng_c, _, run_c = setup([], cfg=cfg, clock=clock)
        eng_c.run_queries(1, 1)
        self.assertEqual(len(run_c.calls), 3)

    def test_search_limit_also_pauses_captions(self):
        cfg = fresh_cfg(youtube_caption_delay=0)
        ratelimit.Cooldowns(cfg).hit("agentreach:youtube", 600)
        runner = Runner([])
        ex = Extractor(cfg, None, None, {"agentreach:youtube": AgentReach(cfg, "youtube", runner=runner)})
        self.assertEqual(ex._youtube("https://www.youtube.com/watch?v=abc00000000")["error"], "rate_limited")
        self.assertEqual(runner.calls, [])

    def test_context_floor_and_no_shortening(self):
        cfg, clock = fresh_cfg(), Clock()
        cd = ratelimit.Cooldowns(cfg, clock)
        self.assertEqual(cd.hit("agentreach:youtube", None, floor=3600), 3600)
        self.assertEqual(cd.hit("captions:youtube", 10), 3600)         # nu scurteaza
        cd.ok("captions:youtube")
        self.assertEqual(cd.remaining("captions:youtube"), 3600)       # succesul nu anuleaza pauza
        other = dict(cfg, sources=dict(cfg["sources"], access_context="alta-retea"))
        self.assertEqual(ratelimit.Cooldowns(other, clock).remaining("youtube"), 0)

    def test_videos_search_leaves_youtube_out_during_its_pause(self):
        from rengine.sources.searxng import SearxNGVideos
        seen = []

        class Http:
            def get_json(self, url, params=None, **kw):
                seen.append(params)
                return {"results": []}, None
        cfg = fresh_cfg()
        src = SearxNGVideos(cfg, Http())
        src.search("q")
        ratelimit.Cooldowns(cfg).hit("youtube", 600)
        src.search("q")
        self.assertEqual(seen[0]["categories"], "videos")
        self.assertNotIn("categories", seen[1])
        self.assertNotIn("youtube", seen[1]["engines"].split(","))


class TestVideoSource(unittest.TestCase):
    def test_video_intents_get_the_searxng_videos_source(self):
        from rengine.plan import Planner, query_group
        from rengine.sources import build_sources
        cfg = fresh_cfg()
        src = build_sources(cfg, None, None)
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        p = Planner(cfg, st, 1, "t", src, LexicalEmbedder())
        self.assertIn("searxng:videos", p.providers_for("overview"))
        self.assertNotIn("searxng:videos", p.providers_for("evidence"))
        self.assertEqual(src["searxng:videos"].categories, "videos")
        self.assertEqual(query_group("searxng:videos", "x"), "video")

    def test_excluded_video_engine_only_drops_what_it_alone_found(self):
        from rengine.sources.base import RawResult, SearchOutcome
        from rengine.sources.searxng import SearxNG, SearxNGVideos
        src = SearxNGVideos(fresh_cfg(), None)
        hits = [RawResult("u1", "a", engines=["bing videos"]),
                RawResult("u2", "b", engines=["bing videos", "youtube"]),
                RawResult("u3", "c", engines=["brave.videos"])]
        original = SearxNG.search
        SearxNG.search = lambda self, q, page=1: SearchOutcome(results=list(hits))
        try:
            self.assertEqual([r.url for r in src.search("q").results], ["u2", "u3"])
        finally:
            SearxNG.search = original


if __name__ == "__main__":
    unittest.main()
