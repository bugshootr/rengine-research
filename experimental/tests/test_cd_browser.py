"""The Firefox bridge and the browse command, with a fake extension: no browser, no network."""
from __future__ import annotations

import json
import os
import re
import socket
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_cd_cli import CliTests  # noqa: E402  seteaza RENGINE_STATE_DIR si sursele false
from rengine.claude_director import browser, cli, live

EXPERIMENT = Path(__file__).resolve().parents[2] / "experiments" / "claude-director"


class FakeCooldowns:
    def __init__(self):
        self.hits = []

    def hit(self, key, retry_after=None, floor=0.0):
        self.hits.append((key, retry_after))


class Clock:
    now = 0.0

    def __call__(self):
        return self.now


def row(n):
    return {"url": f"https://example.org/{n}", "title": f"Result {n}", "info": "short"}


class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.clock, self.cool = Clock(), FakeCooldowns()
        jobs = [{"site": s, "query": q, "pages": 2} for q in ("q1", "q2") for s in ("scholar", "google")]
        self.bridge = browser.Bridge(jobs, Path(self.tmp.name) / "s.csv", self.cool, delay=20,
                                     clock=self.clock, log=lambda line: None)

    def tearDown(self):
        self.tmp.cleanup()

    def post(self, job, page, rows, **kw):
        return self.bridge.handle("/result", {"id": job["id"], "page": page, "rows": rows, **kw})

    def test_pause_between_searches_and_captcha_drops_site(self):
        status, job = self.bridge.handle("/job", {})
        self.assertEqual((status, job["site"], job["delay_s"]), (200, "scholar", 20))
        self.assertEqual(self.bridge.handle("/job", {})[0], 204)      # una odata
        self.post(job, 0, [row(1), row(2), {"url": "javascript:x", "title": "no"}])
        self.clock.now = 30
        self.post(job, 1, [], blocked=True, done=True)
        self.assertEqual(self.cool.hits, [("browser:scholar", browser.BLOCK_PAUSE)])
        self.assertEqual({j["site"] for j in self.bridge.queue}, {"google"})
        self.assertEqual(self.bridge.handle("/job", {})[0], 204)      # inca in pauza de 20 s
        self.clock.now = 51
        self.assertEqual(self.bridge.handle("/job", {})[1]["site"], "google")
        found = live.read_bookmarklet(self.bridge.csv_path)
        self.assertEqual([k for k in found], [("bookmarklet:google scholar", "q1")])
        self.assertEqual(len(found[("bookmarklet:google scholar", "q1")]), 2)
        pages = self.bridge.csv_path.with_suffix(".pages.jsonl").read_text("utf-8").splitlines()
        self.assertTrue(json.loads(pages[1])["blocked"])

    def test_cold_turkey_page_drops_site_without_cooldown(self):
        _, job = self.bridge.handle("/job", {})
        self.post(job, 0, [], filtered=True, note="Blocked by Cold Turkey", done=True)
        self.assertEqual((self.bridge.filtered, self.cool.hits), (["scholar"], []))
        self.assertEqual({j["site"] for j in self.bridge.queue}, {"google"})

    def test_one_filtered_query_does_not_stop_the_site_when_limit_is_higher(self):
        self.bridge.filtered_limit = 2
        self.bridge.queue = [{"site": "google", "query": q, "pages": 1, "id": q, "delay_s": 0} for q in "abcd"]
        for n, filtered in enumerate((True, False, True, True)):
            self.bridge.current, job = self.bridge.queue.pop(0), None
            self.post(self.bridge.current, 0, [], filtered=filtered, done=True)
            self.assertEqual(self.bridge.filtered, ["google"] if n == 3 else [])

    def test_long_card_text_is_not_an_abstract(self):
        _, job = self.bridge.handle("/job", {})
        self.post(job, 0, [dict(row(1), info="word " * 200)], done=True)
        result = next(iter(live.read_bookmarklet(self.bridge.csv_path).values()))[0]
        self.assertEqual(len(result.snippet.split()), 45)

    def test_timeouts(self):
        self.clock.now = 61
        self.assertFalse(self.bridge.tick())
        self.assertIn("nu s-a conectat", self.bridge.errors[0])
        _, job = self.bridge.handle("/job", {})
        self.clock.now = 300
        self.assertTrue(self.bridge.tick())
        self.assertIsNone(self.bridge.current)

    def test_only_the_extension_may_talk_to_the_server(self):
        server = self.bridge.server(0)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        url = f"http://127.0.0.1:{server.server_address[1]}/job"
        try:
            for headers in ({}, {"Origin": "https://evil.example"}):
                with self.assertRaises(urllib.error.HTTPError) as caught:
                    opener.open(urllib.request.Request(url, b"{}", headers), timeout=5)
                self.assertEqual(caught.exception.code, 403)
                caught.exception.close()
            ok = opener.open(urllib.request.Request(url, b"{}", {"Origin": "moz-extension://abc"}),
                             timeout=5)
            with ok:
                self.assertEqual(json.load(ok)["site"], "scholar")
        finally:
            server.shutdown()
            server.server_close()


class ExtensionFiles(unittest.TestCase):
    def test_extension_matches_sources(self):
        ext = EXPERIMENT / "firefox-extension"
        self.assertEqual((ext / "collect.js").read_bytes(), (EXPERIMENT / "collector.js").read_bytes(),
                         "ruleaza build_collector.py")
        background = (ext / "background.js").read_text("utf-8")
        block = background.split("const SITES = {")[1].split("\n};")[0]
        self.assertEqual(set(re.findall(r"^  (\w+):", block, re.M)), set(browser.PLATFORMS))
        collector = (EXPERIMENT / "collector.js").read_text("utf-8")
        for site, platform in browser.PLATFORMS.items():
            self.assertIn(f"slug: '{site}', platform: '{platform}'", collector)
        hosts = json.loads((ext / "manifest.json").read_text("utf-8"))["permissions"]
        for url in re.findall(r"`(https://[^/`]+)/", block):
            self.assertIn(url + "/*", hosts)


class BrowseCommandTests(CliTests):
    def free_port(self):
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            return s.getsockname()[1]

    def extension(self, port, pages):
        """What background.js does: take a job, post its pages."""
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

        def post(path, body):
            req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", json.dumps(body).encode(),
                                         {"Origin": "moz-extension://test"})
            with opener.open(req, timeout=10) as r:
                return json.load(r) if r.status == 200 else None

        for _ in range(200):
            try:
                job = post("/job", {})
                if job:
                    for i, body in enumerate(pages):
                        post("/result", {"id": job["id"], "page": i, **body})
                    return
            except OSError:
                pass
            time.sleep(0.05)

    def test_browse_imports_and_reports_captcha(self):
        self.new("r1", 2, "academic=2")
        port = self.free_port()
        rows = [row(1), row(2)]
        thread = threading.Thread(target=self.extension, args=(port, [
            {"rows": rows}, {"rows": [], "blocked": True, "done": True}]), daemon=True)
        thread.start()
        out = self.run_cli("browse", "r1", "--site", "scholar", "--query", "a b", "--port", str(port),
                           "--no-fetch")
        thread.join(10)
        self.assertIn("total noi: 2", out)
        self.assertIn("NEEDS YOU: scholar a cerut verificare dupa 1 pagini", out)
        self.assertIn("in pauza", self.run_cli("browse", "r1", "--site", "scholar", "--query", "c",
                                               "--port", str(port)))

    def test_browse_refuses_origin_outside_target(self):
        self.new()
        self.assertIn("EROARE", self.run_cli("browse", "r1", "--site", "scholar", "--query", "a",
                                             ok=False))

    def test_exports_saved_after_the_run_started_import_themselves_once(self):
        folder = self.dir / "Downloads"
        folder.mkdir()
        head = "title,url,pdf_url,info,first_seen,origins\r\n"
        with patch.dict(os.environ, {"RENGINE_DOWNLOADS": str(folder)}):
            (folder / "scholar-results-old.csv").write_text(head + "O,https://example.org/o,,x,,[]\r\n", "utf-8")
            self.new("r1", 2, "academic=2")
            (folder / "scholar-results-new.csv").write_text(head + "T,https://example.org/p,,x,,[]\r\n", "utf-8")
            (folder / "bank-results-1.csv").write_text("url\r\nhttps://example.org/no\r\n", "utf-8")
            with patch("rengine.claude_director.cli.csv_batches", return_value=[]) as read:
                out = self.run_cli("resume", "r1")
                self.assertIn("importate din Downloads: scholar-results-new.csv", out)
                self.assertNotIn("scholar-results-old.csv", out.split("importate din Downloads:")[1].split("\n")[0])
                self.run_cli("resume", "r1")
                self.assertEqual(read.call_count, 1)


# testele mostenite din CliTests ruleaza deja in test_cd_cli
for name in [n for n in dir(CliTests) if n.startswith("test_")]:
    setattr(BrowseCommandTests, name, None)
del CliTests

if __name__ == "__main__":
    unittest.main()
