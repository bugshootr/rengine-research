import tempfile
import unittest
from pathlib import Path

from rengine.bench import full, oa


class OpenCopyTests(unittest.TestCase):
    def test_lookup_takes_only_the_matching_title_and_keys_stay_at_their_service(self):
        title, asked = "Process tracing and the logic of causal inference in cases", []

        def fetch(url):
            asked.append(url)
            if "openalex" in url:
                return {"results": [
                    {"title": "Another paper", "best_oa_location": {"is_oa": True, "pdf_url": "https://x/no.pdf"}},
                    {"title": title + ": a review", "doi": "https://doi.org/10.1/abc", "locations": [
                        {"is_oa": True, "pdf_url": "https://repo/yes.pdf"}],
                     "abstract_inverted_index": {"hello": [0], "world": [1]}}]}
            return {}

        hit = oa.lookup(title, "https://example.org/x", {"UNPAYWALL_EMAIL": "a@b.c", "OPENALEX_API_KEY": "k"}, fetch)
        self.assertEqual((hit["urls"], hit["abstract"], hit["doi"]),
                         ([("https://repo/yes.pdf", "openalex")], "hello world", "10.1/abc"))
        self.assertTrue(all(("a%40b.c" not in u or u.startswith(oa.UNPAYWALL)) and
                            ("api_key=k" not in u or u.startswith(oa.OPENALEX)) for u in asked))

    def test_corpus_entry_is_upgraded_in_place(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            full.write_corpus(d, {"a": dict(title="A", url="https://a.org/x", body="one", tier="full"),
                                  "b": dict(title="B", url="https://b.org/y", body="two", tier="snippet")})
            oa.replace_in_corpus(d, "https://b.org/y", "B", "full", "the whole text")
            self.assertEqual((oa.level(d, "https://b.org/y"), oa.level(d, "https://a.org/x")), ("full", "full"))
            index = (d / "index.md").read_text("utf-8")
            self.assertNotIn("snippet only", index)
            self.assertIn("the whole text", (d / "002.md").read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
