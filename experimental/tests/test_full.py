import json
import os
import sys
import tempfile
import unittest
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
