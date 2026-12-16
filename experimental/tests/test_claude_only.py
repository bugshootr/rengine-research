import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.bench import claude_only as C  # noqa: E402

# A stand-in for the CLI: emits the stream-json events, never touches the network.
FAKE = r'''
import json, sys, time
prompt = sys.stdin.read()
def say(o): print(json.dumps(o), flush=True)
say({"type": "system", "subtype": "init", "session_id": "s1"})
if "--resume" in sys.argv:
    say({"type": "result", "result": "# Wrapped up", "usage": {"input_tokens": 10, "output_tokens": 5}})
    sys.exit()
big = 900000 if "BIG" in prompt else 100
url = "https://huggingface.co/datasets/ScaleAI/researchrubrics" if "LEAK" in prompt else "https://example.org"
say({"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": big, "cache_read_input_tokens": 1000},
     "content": [{"type": "tool_use", "input": {"url": url}}]}})
if "BIG" in prompt:
    time.sleep(30)
say({"type": "result", "result": "# Report", "usage": {"input_tokens": 200, "output_tokens": 50}})
'''


class ClaudeOnlyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        (self.dir / "fake.py").write_text(FAKE, encoding="utf-8")
        self.exe = [sys.executable, str(self.dir / "fake.py")]

    def run_task(self, prompt):
        report = C.produce(prompt, self.dir / "work", exe=self.exe, deadline=60)
        return report, json.loads((self.dir / "work" / "usage.json").read_text("utf-8"))

    def test_finished_research_is_the_report(self):
        report, usage = self.run_task("what is it")
        self.assertEqual(report, "# Report\n")
        self.assertEqual((usage["tokens"], usage["tool_calls"], usage["stopped"]), (250, 1, ""))

    def test_token_limit_stops_research_and_resumes_to_write(self):
        report, usage = self.run_task("BIG")
        self.assertEqual(report, "# Wrapped up\n")
        self.assertEqual(usage["stopped"], "token limit")

    def test_access_to_benchmark_pages_is_recorded(self):
        _, usage = self.run_task("LEAK")
        self.assertEqual(len(usage["benchmark_pages_touched"]), 1)

    def test_only_web_tools_and_none_when_writing(self):
        first, resumed = C.command(["claude"], "sonnet"), C.command(["claude"], "sonnet", "s1")
        self.assertEqual(first[first.index("--tools") + 1], "WebSearch,WebFetch")
        self.assertIn("--strict-mcp-config", first)
        self.assertEqual(resumed[resumed.index("--tools") + 1], "")


if __name__ == "__main__":
    unittest.main()
