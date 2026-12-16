import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.util import normalize_url, scrub, sha256_text  # noqa: E402


class BadPort(unittest.TestCase):
    def test_broken_port_in_page_link_is_ignored(self):
        self.assertIsNone(normalize_url("http://localhost:11434`."))
        self.assertIsNone(normalize_url("http://example.org:99999/x"))
        self.assertEqual(normalize_url("http://example.org:8080/x"), "https://example.org:8080/x")

    def test_lone_surrogates_from_pdf_text_are_replaced(self):
        text = scrub("a\ud835b")
        self.assertEqual(text, "a?b")
        self.assertEqual(len(sha256_text(text)), 64)


if __name__ == "__main__":
    unittest.main()
