import unittest

from benchmark import HERE, manifest, read, reference_spans, score_predictions


class TestScorer(unittest.TestCase):
    def setUp(self):
        _, self.sources = manifest(HERE / "fixture.json")
        self.reference = read(HERE / "reference.json")
        self.spans = reference_spans(self.reference, self.sources)

    def test_exact_quote_needs_context_and_counts_occurrence_once(self):
        start, end = self.spans["pause_yes", "a"]
        claim = {"unit": "pause_yes", "quote": self.sources["a"][start:end],
                 "start": start, "end": end, "context_ok": True}
        rows = [{"id": "a", "state": "succeeded", "claims": [
            claim, claim, claim | {"context_ok": False}, claim | {"start": -1},
        ]}, {"id": "b", "state": "failed"}, {"id": "k", "state": "empty"}]
        score = score_predictions(self.reference, self.spans, self.sources, rows)
        self.assertEqual(score["units"], 1)
        self.assertEqual(score["occurrences"], 1)
        self.assertEqual(score["contradictions"], 0)
        self.assertEqual(score["known_supported_precision"], 0.5)
        self.assertEqual(score["context_errors"], 1)
        self.assertEqual(score["states"], {"succeeded": 1, "failed": 1, "empty": 1, "pending": 9})

    def test_duplicate_source_results_are_rejected(self):
        row = {"id": "k", "state": "empty"}
        with self.assertRaises(ValueError):
            score_predictions(self.reference, self.spans, self.sources, [row, row])


if __name__ == "__main__":
    unittest.main()
