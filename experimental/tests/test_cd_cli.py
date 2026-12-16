"""Director commands end to end with fake providers: no network, no model."""
from __future__ import annotations

import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

_STATE = tempfile.mkdtemp()
os.environ["RENGINE_STATE_DIR"] = _STATE          # testele nu ating pauzele reale

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from fakes import TOPIC, FakeSearx, FakeTransport, build_corpus  # noqa: E402
from rengine.claude_director import cli, live  # noqa: E402
from rengine.net import Http  # noqa: E402
from rengine.ratelimit import RATE_LIMITED, Cooldowns  # noqa: E402
from rengine.sources.base import SearchOutcome, Source  # noqa: E402
from rengine import config as C  # noqa: E402


class Limited(Source):
    name = "openalex"

    def __init__(self):
        self.calls = 0

    def search(self, query, page=1):
        self.calls += 1
        return SearchOutcome(error="http_429", kind=RATE_LIMITED, retry_after=120)


class CliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.corpus = build_corpus(40)
        self.transport = FakeTransport(self.corpus)
        self.limited = Limited()
        sources = {"searxng": FakeSearx(self.corpus), "openalex": self.limited}
        real = live.Collector

        def collector(run, profile="default", **kw):
            cfg_net = C.load_profile(profile)["network"]
            return real(run, profile, sources=sources, http=Http(cfg_net, self.transport,
                                                                  sleep=lambda s: None), **kw)

        self.env = patch.dict(os.environ, {"RENGINE_DIRECTOR_HOME": str(self.dir / "home"),
                                           "RENGINE_STATE_DIR": str(self.dir / "state")})
        self.env.start()
        self.patch = patch.object(cli, "Collector", collector)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.env.stop()
        self.tmp.cleanup()

    def run_cli(self, *args, ok=True):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(list(args))
        self.assertEqual(code, 0 if ok else 1, out.getvalue() + err.getvalue())
        return out.getvalue() + err.getvalue()

    def write(self, name, text):
        p = self.dir / name
        p.write_text(text, encoding="utf-8")
        return str(p)

    def new(self, run="r1", target=2, origins="web=2", *extra):
        self.run_cli("new", run, "--brief-file", self.write("brief.txt", TOPIC),
                     "--target", str(target), "--origins", origins, *extra)

    def pending_ids(self, run="r1"):
        out = self.run_cli("list", run, "--status", "pending")
        return [line.split()[0] for line in out.splitlines() if " pen full " in line]

    def test_search_review_audit_export(self):
        self.new()
        out = self.run_cli("search", "r1", "--providers", "searxng", "--query", TOPIC)
        self.assertIn("total noi:", out)
        ids = self.pending_ids()
        self.assertGreaterEqual(len(ids), 3)
        # aceeasi cautare nu adauga a doua oara aceleasi surse
        again = self.run_cli("search", "r1", "--providers", "searxng", "--query", TOPIC)
        self.assertIn("total noi: 0", again)
        self.assertIn("EROARE", self.run_cli("export", "r1", ok=False))
        shown = self.run_cli("show", "r1", ids[0], "--length", "200")
        quote = " ".join(shown.splitlines()[3].split()[:4])
        self.run_cli("review", "r1", "--file", self.write(
            "d.txt", f"{ids[0]}|a|relevant|{quote}\n{ids[1]}|a|relevant\n{ids[2]}|x|duplicat"))
        self.assertIn('"deficit": 0', self.run_cli("status", "r1"))
        self.run_cli("audit", "r1", "--audit-id", "a1", "--size", "10")
        self.run_cli("audit-verdict", "r1", "--audit-id", "a1", "--file", self.write(
            "v.txt", "\n".join(f"{i}|agree|ok" for i in ids[:3])))
        done = self.run_cli("export", "r1")
        self.assertIn('"complete": true', done)
        rows = (self.dir / "home/exports/r1/sources.jsonl").read_text("utf-8").splitlines()
        self.assertEqual(len(rows), 2)
        self.assertTrue(json.loads(rows[0])["provenance"])
        self.assertIn(TOPIC, self.run_cli("resume", "r1"))

    def test_unquoted_evidence_must_exist(self):
        self.new()
        self.run_cli("search", "r1", "--providers", "searxng", "--query", TOPIC)
        sid = self.pending_ids()[0]
        out = self.run_cli("review", "r1", "--file", self.write(
            "d.txt", f"{sid}|a|relevant|text care nu exista nicaieri"), ok=False)
        self.assertIn("citatul nu apare", out)

    def test_rate_limit_starts_shared_cooldown(self):
        self.new(origins="academic=2")
        first = self.run_cli("search", "r1", "--providers", "openalex", "--query", "a")
        self.assertIn("wait_seconds", first)
        second = self.run_cli("search", "r1", "--providers", "openalex", "--query", "b")
        self.assertIn("in pauza", second)
        self.assertEqual(self.limited.calls, 1)
        self.assertIn("openalex", Cooldowns(C.load_profile("default")).active())

    def test_origin_outside_targets_refused(self):
        self.new()
        out = self.run_cli("search", "r1", "--providers", "openalex", "--query", "a", ok=False)
        self.assertIn("nu sunt in tinta", out)

    def test_fresh_only_runs_do_not_share_cache_or_members(self):
        self.new()
        self.run_cli("search", "r1", "--providers", "searxng", "--query", TOPIC)
        before = len(self.transport.calls)
        self.new("r2")
        self.assertIn("afisate: 0", self.run_cli("list", "r2"))
        self.run_cli("search", "r2", "--providers", "searxng", "--query", TOPIC)
        self.assertGreater(len(self.transport.calls), before)

    def test_short_blocked_page_is_not_evidence(self):
        row = {"method": "trafilatura", "text": "Access Denied", "status": "partial",
               "reason": "text_scurt"}
        self.assertEqual(live.access(row, "academic", ""), ("", "snippet"))
        abstract = "cuvant " * 60
        self.assertEqual(live.access(row, "academic", abstract)[1], "abstract")
        full = {**row, "status": "complete", "reason": "", "text": "text integral"}
        self.assertEqual(live.access(full, "", "x"), ("text integral", "full"))

    def test_bookmarklet_and_reddrix_imports(self):
        self.new(origins="web=1,community=1", target=2)
        url = next(u for u in self.corpus if "site7" not in u)
        buf = io.StringIO()
        w = csv.writer(buf, quoting=csv.QUOTE_ALL)
        w.writerow(["title", "url", "pdf_url", "info", "first_seen", "origins"])
        w.writerow(["'=Titlu", url, "", "info", "2026-01-01", json.dumps(
            [{"platform": "Google", "query": "baterii", "page_start": "0"}])])
        out = self.run_cli("import", "r1", "--csv", self.write("g.csv", "﻿" + buf.getvalue()))
        self.assertIn("bookmarklet:google | baterii | gasite 1 noi 1", out)
        base = {"submissionIdPrefixed": "t3_1", "submissionId": "1", "author": "u",
                "discovery_query": "q", "subreddit": "s", "score": 1}
        post = {**base, "submissionType": "post", "title": "Fir", "bodyText": "corp",
                "submissionUrl": "https://www.reddit.com/r/s/comments/1/fir/"}
        comment = {**base, "submissionType": "comment", "submissionId": "c1",
                   "submissionIdPrefixed": "t1_c1", "parentPostId": "t3_1", "parentId": "t3_1",
                   "bodyText": "raspuns util"}
        jsonl = self.write("r.jsonl", "\n".join(map(json.dumps, [post, comment])))
        out = self.run_cli("import", "r1", "--reddit", jsonl)
        self.assertIn("total noi: 1", out)
        self.assertIn("[raspuns] util", self.run_cli("find", "r1", "raspuns"))


if __name__ == "__main__":
    unittest.main()
