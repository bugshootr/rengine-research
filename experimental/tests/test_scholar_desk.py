"""Mid-run Scholar requests: desk rules, import and fulfilment, sandbox primitives, scripted director loop,
and the run-end behavior. Offline: no network, no LLM, no browser."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.bench import full as F  # noqa: E402
from rengine.bench.scholar_desk import ScholarDesk  # noqa: E402
from rengine.director.directors import Response  # noqa: E402
from rengine.director.sac import loop as L  # noqa: E402
from rengine.director.sac.primitives import StaticPrimitives  # noqa: E402
from rengine.director.sac.session import SacSession  # noqa: E402

HEAD = "title,url,pdf_url,info,first_seen,origins\r\n"


def export(folder: Path, name: str, rows, mtime=None):
    """rows: [(url, query)] in the bookmarklet format."""
    body = "".join(f'T {u},{u},,info,,"[{{""platform"":""google scholar"",""query"":""{q}""}}]"\r\n' for u, q in rows)
    p = folder / name
    p.write_text(HEAD + body, "utf-8")
    if mtime:
        os.utime(p, (mtime, mtime))
    return p


class Clock:
    def __init__(self, t=10_000.0):
        self.t = t

    def __call__(self):
        return self.t


class DeskTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.d = Path(self.tmp.name)
        (self.d / "dl").mkdir()
        self.clock, self.said = Clock(), []
        # collection ends 3 h after the start: requests close at end - 15 min
        self.desk = ScholarDesk(self.d / "work", self.d / "dl", since=9_000.0, collection_end=10_000.0 + 3 * 3600,
                                now=self.clock, emit=self.said.append, min_gap=600, stale=1800)

    def tearDown(self):
        self.tmp.cleanup()

    def log(self):
        return [json.loads(x) for x in (self.d / "work" / "scholar-requests" / "log.jsonl").read_text("utf-8").splitlines()]

    def test_request_is_written_printed_and_logged(self):
        r = self.desk.request(['"causal inference" intitle:process', "author:beach tracing"], "no Scholar coverage of methods")
        self.assertTrue(r["accepted"])
        self.assertEqual((r["id"], r["requests_left"]), (1, 2))
        self.assertEqual(len(self.said), 1)
        self.assertTrue(self.said[0].startswith("NEEDS YOU: Scholar request 1/3"))
        self.assertIn('"causal inference" intitle:process', self.said[0])
        folder = self.d / "work" / "scholar-requests"
        self.assertIn("author:beach tracing", (folder / "request-001.md").read_text("utf-8"))
        self.assertIn("author:beach tracing", (folder / "OPEN.md").read_text("utf-8"))
        self.assertEqual([e["event"] for e in self.log()], ["requested"])

    def test_caps_gap_and_open_request_rules(self):
        self.assertTrue(self.desk.request(["a"], "r")["accepted"])
        self.clock.t += 60
        r = self.desk.request(["b"], "r")
        self.assertFalse(r["accepted"])
        self.assertIn("one request per 10 minutes", r["reason"])
        self.clock.t += 600
        self.assertIn("still open", self.desk.request(["b"], "r")["reason"])
        self.clock.t += 1800                    # unanswered for 30 min: no longer blocks, counts toward the cap
        self.assertTrue(self.desk.request(["b"], "r")["accepted"])
        self.clock.t += 2000
        self.assertTrue(self.desk.request(["c"], "r")["accepted"])
        self.clock.t += 2000
        self.assertIn("request cap", self.desk.request(["d"], "r")["reason"])
        self.assertEqual(len(self.said), 3)     # the person is told about accepted requests only
        self.assertEqual(sum(e["event"] == "refused" for e in self.log()), 3)

    def test_closes_before_collection_ends_and_never_asks_late(self):
        self.clock.t = 10_000.0 + 3 * 3600 - 14 * 60
        r = self.desk.request(["late"], "r")
        self.assertFalse(r["accepted"])
        self.assertIn("closed at", r["reason"])
        self.assertEqual(self.said, [])

    def test_short_run_can_still_ask_once(self):
        desk = ScholarDesk(self.d / "w2", self.d / "dl", 9_000.0, 10_000.0 + 1200, now=self.clock, emit=self.said.append)
        self.assertTrue(desk.request(["q"], "r")["accepted"])      # lead shrinks to a quarter of the collection

    def test_bad_input_and_repeats(self):
        self.assertFalse(self.desk.request(["  ", "\x00"], "r")["accepted"])
        r = self.desk.request(["x\ny " + "z" * 500, "x y " + "z" * 500, "second"] + [f"q{i}" for i in range(9)], "r")
        self.assertTrue(r["accepted"])
        self.assertEqual(len(r["queries"]), 5)
        self.assertTrue(all(len(q) <= 200 and "\n" not in q for q in r["queries"]))
        self.clock.t += 5000
        self.assertIn("already requested", self.desk.request(["SECOND"], "r")["reason"])

    def test_export_is_imported_dedupd_and_credited(self):
        self.desk.known = lambda: {"https://example.org/a"}
        self.desk.request(["alpha", "beta"], "gap")
        export(self.d / "dl", "scholar-results-1.csv",
               [("https://example.org/a", "alpha"), ("https://example.org/b", "alpha"), ("https://example.org/c", "other")])
        self.assertEqual(self.desk.poll(), 3)
        req = self.desk.requests[0]
        self.assertEqual((req["state"], req["results"], req["new_results"]), ("partial", 2, 1))
        export(self.d / "dl", "scholar-results-2.csv", [("https://example.org/b", "beta"), ("https://example.org/d", "beta")])
        self.assertEqual(self.desk.poll(), 1)        # b was already imported from the first file
        self.assertEqual(self.desk.requests[0]["state"], "fulfilled")
        self.assertEqual(self.desk.poll(), 0)        # files are read once
        events = [(e["event"], e.get("new_to_run", e.get("state"))) for e in self.log()]
        self.assertEqual(events, [("requested", None), ("imported", 2), ("fulfilment", "partial"),
                                  ("imported", 1), ("fulfilment", "fulfilled")])

    def test_old_or_half_written_exports_are_ignored_or_retried(self):
        self.desk.request(["alpha"], "gap")
        export(self.d / "dl", "scholar-results-old.csv", [("https://example.org/o", "alpha")], mtime=5.0)
        (self.d / "dl" / "scholar-results-bad.csv").write_text("not,a,csv with url column\r\n", "utf-8")
        self.assertEqual(self.desk.poll(), 0)
        export(self.d / "dl", "scholar-results-bad.csv", [("https://example.org/n", "alpha")])
        self.assertEqual(self.desk.poll(), 1)

    def test_finalize_marks_unanswered_requests_expired_and_writes_summary(self):
        self.desk.request(["alpha"], "gap")
        out = self.desk.finalize()
        self.assertEqual(out["requests"][0]["state"], "expired")
        folder = self.d / "work" / "scholar-requests"
        self.assertEqual(json.loads((folder / "summary.json").read_text("utf-8"))["rows"], 0)
        self.assertIn("None.", (folder / "OPEN.md").read_text("utf-8"))

    def test_the_director_line_says_what_is_left(self):
        self.assertIn("3 left", self.desk.line())
        self.desk.request(["alpha"], "gap")
        self.assertIn("request 1 open (0/1 queries, 0 new results)", self.desk.line())
        self.clock.t = 10_000.0 + 3 * 3600
        self.assertIn("No more Scholar requests", self.desk.line())


class PrimitivesAndLoopTests(unittest.TestCase):
    def test_programs_can_request_and_read_status_and_refusals_are_replies(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "dl").mkdir()
            clock = Clock()
            desk = ScholarDesk(d / "work", d / "dl", 9_000.0, 10_000.0 + 7200, now=clock, emit=lambda s: None)
            prim = StaticPrimitives({})
            prim.scholar = desk
            s = SacSession(prim, workspace=d / "ws", log_path=d / "log.jsonl")
            out = s.run("r = sdk.scholar_request(['alpha', 'beta'], 'gap')\nprint(r['accepted'], r['id'])\n"
                        "r2 = sdk.scholar_request(['gamma'], 'again')\nprint(r2['accepted'], r2['reason'][:20])\n"
                        "print(sdk.scholar_status()['requests'][0]['state'])")
            self.assertIn("True 1", out)
            self.assertIn("False wait", out)
            self.assertIn("open", out)
            export(d / "dl", "scholar-results-x.csv", [("https://example.org/a", "alpha")])
            self.assertIn("1 1", s.run("st = sdk.scholar_status()\nprint(st['total_rows'], len(st['rows']))"))

    def test_disabled_without_a_desk(self):
        s = SacSession(StaticPrimitives({}))
        self.assertIn("no_scholar", s.run("sdk.scholar_request(['a'], 'r')"))

    def test_scripted_director_asks_mid_run_never_blocks_and_stops_at_the_deadline(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            d = Path(tmp)
            (d / "dl").mkdir()
            t = [0.0]
            wall = lambda: 10_000.0 + t[0]
            said = []
            desk = ScholarDesk(d / "work", d / "dl", 9_000.0, 10_000.0 + 3600, now=wall, emit=said.append, min_gap=300)
            prim = StaticPrimitives({})
            prim.scholar = desk
            s = SacSession(prim, workspace=d / "ws", log_path=d / "log.jsonl")
            replies = iter(["```python\nprint(1)\n```",
                            "```python\nprint(sdk.scholar_request(['gap topic intitle:x'], 'gap found')['accepted'])\n```"]
                           + ["```python\nprint(2)\n```"] * 50)
            prompts = []

            def llm(prompt):
                prompts.append(prompt)
                t[0] += 120
                if len(prompts) == 4:      # the person exports during the run
                    export(d / "dl", "scholar-results-a.csv", [("https://example.org/g", "gap topic intitle:x")] )
                return Response(next(replies), {})

            res = L.run_loop(llm, s, "t", deadline=3000.0, clock=lambda: t[0], status_fn=desk.line)
            self.assertEqual(res.status, "deadline")
            self.assertGreaterEqual(res.turns, 20)              # the run did not wait for the person
            self.assertIn("You can ask the person", prompts[0])
            self.assertIn("request 1 open", prompts[3])
            self.assertEqual(len(said), 1)
            self.assertTrue(any("(1/1 queries" in p for p in prompts[4:]))   # the export was seen mid-run
            self.assertIn("No more Scholar requests", prompts[-1].split("[turn")[0][-400:] + prompts[-1])

    def test_skill_and_task_text_mention_it_only_when_enabled(self):
        self.assertIn("scholar_request", L.skill_text())
        prim = StaticPrimitives({})
        self.assertIsNone(prim.scholar)


class ImportsDuringTheRunTests(unittest.TestCase):
    def test_imports_picks_up_files_saved_later_and_skips_unreadable_ones(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            self.assertEqual(F.imports(d, 1000.0)[2], [])
            export(d, "scholar-results-late.csv", [("https://example.org/l", "q")])
            (d / "scholar-results-half.csv").write_text("garbage\r\n", "utf-8")
            rows, _, names = F.imports(d, 1000.0)
            self.assertEqual((len(rows), names), (1, ["scholar-results-late.csv"]))


if __name__ == "__main__":
    unittest.main()
