import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.bench import producer as P  # noqa: E402
from rengine.bench import runner as R  # noqa: E402
from rengine.store import Store  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


class FakeProvider:
    def __init__(self):
        self.timeout, self.prompts, self.per_call = 600, [], 1000
        self.usage = {"input_tokens": 0, "output_tokens": 0}

    def complete(self, prompt):
        self.prompts.append(prompt)
        self.usage["input_tokens"] += self.per_call
        self.usage["output_tokens"] += 100
        if prompt.startswith("Plan "):
            return '{"topic": "solar storage", "subtopics": ["battery cost", "lifetime"]}'
        return "Batteries lose capacity [1]. Unknown marker [9]."


def fill(work, *a):
    store = Store(work / "run.db")
    store.x("INSERT INTO sources(id, norm_url, url, title) VALUES(1, 'n', 'https://example.org/a', 'A')")
    store.x("INSERT INTO claims(id, run_id, source_id, kind, text, quote, quote_verified) "
            "VALUES(1, 1, 1, 'evidence', 'capacity falls', 'falls over time', 1)")
    store.x("INSERT INTO claims(id, run_id, source_id, kind, text, quote, quote_verified) "
            "VALUES(2, 1, 1, 'opinion', 'made up', 'nowhere', 0)")
    store.x("INSERT INTO conclusions(id, run_id, text, confidence) VALUES(1, 1, 'batteries age', 'high')")
    store.x("INSERT INTO conclusion_support VALUES(1, 1, 'supports')")
    store.commit()
    store.close()


class ProducerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def test_report_uses_checked_claims_and_lists_only_cited_sources(self):
        seen, fake = {}, FakeProvider()

        def collect(work, topic, subtopics, prompt, profile, minutes):
            seen.update(topic=topic, subtopics=subtopics, minutes=minutes)
            fill(work)

        report = P.produce("Do home batteries last?", self.dir, budget=P.Budget(1_000_000, 3600),
                           provider=fake, collect=collect, review=lambda work, model: None)
        self.assertEqual(seen, {"topic": "solar storage", "subtopics": ["battery cost", "lifetime"],
                                "minutes": 26})
        self.assertIn("[1] https://example.org/a", report)
        self.assertNotIn("[9] ", report.split("## References")[1])
        self.assertIn("capacity falls", fake.prompts[-1])
        self.assertNotIn("made up", fake.prompts[-1])
        self.assertIn("<untrusted-source", fake.prompts[-1])
        self.assertEqual(json.loads((self.dir / "usage.json").read_text("utf-8"))["tokens"], 2200)

    def test_token_limit_stops_the_review_and_still_writes_the_report(self):
        fake = FakeProvider()

        def review(work, model):
            fake.per_call = 60_000
            for _ in range(100):
                fake.complete("x" * 70_000)

        P.produce("task", self.dir, budget=P.Budget(400_000, 3600), provider=fake,
                  collect=lambda work, *a: fill(work), review=review)
        usage = json.loads((self.dir / "usage.json").read_text("utf-8"))
        self.assertIn("tokens", usage["review_stopped"])
        self.assertLess(usage["tokens"], 400_000)
        self.assertTrue(fake.prompts[-1].startswith("Write the final research report"))

    def test_no_checked_claims_means_no_report(self):
        with self.assertRaises(RuntimeError):
            P.produce("task", self.dir, budget=P.Budget(1_000_000, 3600), provider=FakeProvider(),
                      collect=lambda *a: None, review=lambda *a: None)

    def test_harness_runs_the_dry_producer(self):
        cmd = (f'"{sys.executable}" -m rengine.bench.producer --prompt-file {{prompt_file}} '
               f"--out-file {{out_file}} --task-id {{task_id}} --deadline {{deadline_s}} --dry-run")
        out = R.CommandProducer("dry", cmd, cwd=str(ROOT)).produce(R.ProducerTask("draco", "t 1", "what is it"), 120)
        self.assertIn("DRY RUN t 1", out)
        self.assertIn("what is it", out)


if __name__ == "__main__":
    unittest.main()
