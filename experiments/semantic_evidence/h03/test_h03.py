import unittest

from aggregate import expand_paragraphs, score
from run import proposal, source_windows


class TestProvenance(unittest.TestCase):
    def test_exact_quote_with_native_offsets(self):
        text = "écho: source. source."
        self.assertEqual(proposal(text, "note", "source", 14, 20)["start"], 14)
        self.assertIsNone(proposal(text, "note", "source")["start"])
        self.assertIsNone(proposal(text, "note", "Source", 14, 20)["start"])

    def test_window_keeps_original_whitespace_and_complete_tail(self):
        windows = list(source_windows("one  two\nthree four", 3, 2))
        self.assertEqual(windows, [(0, "one  two\nthree"), (9, "three four")])

    def test_scoring_requires_exact_offsets_and_full_span(self):
        sources = {"listed": "sent.\n\nverified answer only here."}
        reference = {"units": [{"id": "a", "source_id": "listed", "start": 7, "end": 32,
                                "qualifier_start": 23, "qualifier_end": 32, "rare": True}],
                     "scope_contrasts": [], "direct_contradictions": []}
        claim = proposal(sources["listed"], "answer", "verified")
        arm = {"predictions": [{"id": "listed", "state": "succeeded", "claims": [claim]}]}
        self.assertEqual(score(reference, sources, [arm])["units"], 0)
        self.assertEqual(score(reference, sources, [arm, arm])["exact_proposals"], 1)
        self.assertEqual(score(reference, sources, [expand_paragraphs(arm, sources)])["units"], 1)


if __name__ == "__main__":
    unittest.main()
