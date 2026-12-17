"""Writer variants, claim audit and deterministic citation check. Scripted model, no network, no tokens."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine.bench import citecheck, writers as W  # noqa: E402

U1, U2 = "https://example.org/a", "https://example.org/b"
QUOTE = "the median latency fell from forty to twelve milliseconds after the change"


def make_corpus(root: Path) -> Path:
    c = root / "corpus"
    c.mkdir(parents=True)
    (c / "index.md").write_text(f"# Collected documents\n\n- 001.md (full) A | {U1}\n- 002.md (full) B | {U2}\n")
    (c / "001.md").write_text(f"A\n{U1}\n(full)\n\nIn the test, {QUOTE}. Other text.")
    (c / "002.md").write_text(f"B\n{U2}\n(full)\n\nSomething else entirely.")
    (c / "notes.md").write_text(f"Finding: {QUOTE} ({U1})")
    return c


class Script:
    """Fake `run`: picks a reply by the stage named in the intro, records every call, writes usage.json."""
    def __init__(self, replies: dict, tokens: int = 1000):
        self.replies, self.tokens, self.calls = replies, tokens, []

    def __call__(self, prompt, work, *, intro, tools, max_tokens, deadline):
        stage = ("outline" if intro.startswith("Plan the report") else
                 "section" if intro.startswith("You write one section") else
                 "closing" if intro.startswith("The sections of a research report") else
                 "audit" if intro.startswith("Audit selected sentences") else
                 "revise" if intro.startswith("The report draft below") else "single")
        self.calls.append({"stage": stage, "intro": intro, "tools": tools, "max_tokens": max_tokens})
        work.mkdir(parents=True, exist_ok=True)
        (work / "usage.json").write_text(json.dumps({"tokens": self.tokens}))
        r = self.replies[stage]
        return r(len(self.calls)) if callable(r) else r


RISKY = f"# R\n\nThe median latency fell from 40 to 12 ms in the test ({U1}). Background text only here for context.\n"
OUTLINE = json.dumps({"title": "T", "thesis": "X holds.", "sections": [
    {"title": "Background", "purpose": "context"}, {"title": "Findings", "purpose": "the results"}]})
CLOSING = "## Summary\nX holds.\n\n## What is not established\nLong-term effects."


class WriterTests(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.corpus = make_corpus(self.d)

    def write(self, run, **kw):
        return W.write_report("Task?", self.d / "w", self.corpus, run=run, max_tokens=500_000, deadline=3600, **kw)

    # defaults reproduce the current writer
    def test_default_is_one_call_with_the_unchanged_prompt(self):
        run = Script({"single": "# R\nbody"})
        out = self.write(run)
        self.assertEqual([c["stage"] for c in run.calls], ["single"])
        self.assertEqual(run.calls[0]["intro"], W.SINGLE)
        self.assertEqual(run.calls[0]["max_tokens"], 500_000)
        self.assertEqual(run.calls[0]["tools"], "Read,Grep,Glob")
        self.assertEqual(out, "# R\nbody\n")

    def test_full_py_synth_prompt_is_the_default_prompt(self):
        from rengine.bench import full
        self.assertEqual(full.SYNTH, W.SINGLE)

    def test_presentation_format_only_adds_policy(self):
        run = Script({"single": "# R"})
        self.write(run, fmt="presentation")
        intro = run.calls[0]["intro"]
        self.assertTrue(intro.startswith(W.SINGLE[:-len("Your final message must be the report only.\n\nTASK:\n")]))
        self.assertIn("Format policy", intro)
        self.assertTrue(intro.endswith("Your final message must be the report only.\n\nTASK:\n"))

    def test_unknown_option_rejected(self):
        with self.assertRaises(ValueError):
            self.write(Script({}), writer="nope")

    # sections writer
    def test_sections_writer_stages_and_assembly(self):
        run = Script({"outline": OUTLINE, "section": lambda n: f"Body {n} cites {U1} and {U2}.",
                      "closing": CLOSING})
        out = self.write(run, writer="sections", fmt="presentation")
        self.assertEqual([c["stage"] for c in run.calls], ["outline", "section", "section", "closing"])
        self.assertIn("## Background", out)
        self.assertIn("## Findings", out)
        self.assertIn("## Summary\nX holds.", out)
        self.assertIn("## What is not established\nLong-term effects.", out)
        self.assertEqual(out.count(f"- {U1}"), 1)             # one sources entry per URL, built by code
        self.assertTrue(out.rstrip().endswith(f"- {U2}"))
        self.assertIn("Use short paragraphs", run.calls[1]["intro"])
        log = json.loads((self.d / "w" / "writer-log.json").read_text())
        self.assertEqual(log["main"]["sections"], ["Background", "Findings"])
        self.assertEqual(log["tokens_total"], 4000)

    def test_sections_each_see_the_full_plan(self):
        run = Script({"outline": OUTLINE, "section": "x", "closing": CLOSING})
        self.write(run, writer="sections")
        for c in run.calls[1:3]:
            self.assertIn("1. Background: context", c["intro"])
            self.assertIn("2. Findings: the results", c["intro"])
            self.assertNotIn("Use short paragraphs", c["intro"])     # plain format

    def test_sections_falls_back_to_single_on_bad_outline(self):
        run = Script({"outline": "I cannot do JSON", "single": "# Fallback"})
        out = self.write(run, writer="sections")
        self.assertEqual([c["stage"] for c in run.calls], ["outline", "single"])
        self.assertEqual(out, "# Fallback\n")
        log = json.loads((self.d / "w" / "writer-log.json").read_text())
        self.assertEqual(log["main"]["fallback"], "unusable outline")

    def test_outline_parsing(self):
        self.assertEqual(len(W.parse_outline("```json\n" + OUTLINE + "\n```")["sections"]), 2)
        self.assertEqual(len(W.parse_outline("Here: " + OUTLINE + " done")["sections"]), 2)
        self.assertIsNone(W.parse_outline('{"sections": [{"title": "only one"}]}'))
        many = {"sections": [{"title": f"S{i}"} for i in range(12)]}
        self.assertEqual(len(W.parse_outline(json.dumps(many))["sections"]), W.MAX_SECTIONS)

    def test_split_closing(self):
        self.assertEqual(W.split_closing(CLOSING), ("X holds.", "Long-term effects."))
        self.assertEqual(W.split_closing("Just text"), ("Just text", ""))

    # claim audit
    def test_audit_revision_applied(self):
        draft = f"# R\n\nThe latency fell to 5 ms ({U1}). More text here. " + "word " * 40 + f"\n\nSee {U2}\n"
        revised = draft.replace("5 ms", "12 ms")
        findings = json.dumps([{"id": 1, "verdict": "contradicted", "quote": QUOTE, "fix": "12 ms"},
                               {"id": 2, "verdict": "supported"}])
        run = Script({"single": draft, "audit": findings, "revise": revised})
        out = self.write(run, audit="claims")
        self.assertEqual([c["stage"] for c in run.calls], ["single", "audit", "revise"])
        self.assertIn("12 ms", out)
        self.assertIn('"verdict": "contradicted"', run.calls[2]["intro"])
        self.assertNotIn('"supported"', run.calls[2]["intro"])
        log = json.loads((self.d / "w" / "writer-log.json").read_text())
        self.assertEqual(log["audit"]["released"], "revision")
        self.assertEqual(log["audit"]["verdicts"], {"contradicted": 1, "supported": 1})
        self.assertEqual(run.calls[1]["tools"], "")                 # audit and revision are tool-less, one turn
        self.assertEqual(run.calls[2]["tools"], "")

    def test_audit_guard_keeps_draft_when_revision_shrinks(self):
        draft = f"# R\n\n" + "claim text 5 " * 80 + f" ({U1}) ({U2})\n"
        run = Script({"single": draft, "audit": json.dumps([{"id": 1, "verdict": "unsupported"}]),
                      "revise": "# R\nshort"})
        out = self.write(run, audit="claims")
        self.assertEqual(out, draft)
        log = json.loads((self.d / "w" / "writer-log.json").read_text())
        self.assertEqual(log["audit"]["released"], "draft (revision rejected)")

    def test_audit_nothing_to_fix_skips_revision(self):
        run = Script({"single": RISKY, "audit": json.dumps([{"id": 1, "verdict": "supported"},
                                                  {"id": 2, "verdict": "not_checkable"}])})
        self.write(run, audit="claims")
        self.assertEqual([c["stage"] for c in run.calls], ["single", "audit"])

    def test_audit_unparseable_reply_releases_draft(self):
        run = Script({"single": RISKY, "audit": "no json here"})
        out = self.write(run, audit="claims")
        self.assertEqual(out, RISKY)

    def test_audit_gets_deterministic_leads(self):
        draft = f"# R\n\nSee https://invented.example/x for the 5 ms figure and \"{QUOTE} in some other place entirely\"\n"
        run = Script({"single": draft, "audit": "[]"})
        self.write(run, audit="claims")
        intro = run.calls[1]["intro"]
        self.assertIn("https://invented.example/x", intro)
        self.assertIn("Quoted passage not found", intro)
        self.assertNotIn("Read", run.calls[1]["tools"])

    def test_audit_budget_split(self):
        run = Script({"single": RISKY, "audit": "[]"})
        self.write(run, audit="claims")
        self.assertEqual(run.calls[0]["max_tokens"], int(500_000 * 0.75))
        self.assertLessEqual(run.calls[1]["max_tokens"], W.AUDIT_CAP)

    def test_sections_variants_are_lean(self):
        run = Script({"outline": OUTLINE, "section": "x", "closing": CLOSING})
        self.write(run, writer="sections")
        by = {c["stage"]: c for c in run.calls}
        self.assertEqual(by["closing"]["tools"], "")                 # closing agent has everything inline
        self.assertIn("at most 5 file reads", by["section"]["intro"])
        self.assertLessEqual(max(c["max_tokens"] for c in run.calls if c["stage"] == "section"), W.SECTION_CAP)
        many = {"sections": [{"title": f"S{i}"} for i in range(9)]}
        self.assertEqual(len(W.parse_outline(json.dumps(many))["sections"]), 5)

    def test_select_claims_picks_risky_sentences_with_excerpt(self):
        draft = (f"# R\n\nContext sentence without any figure at all in it. The median latency fell from forty "
                 f"to twelve milliseconds ({U1}). Another sentence with 42 widgets and 7 gadgets ({U2}).\n")
        det = citecheck.check(draft, self.corpus)
        items = W.select_claims(draft, self.corpus, det)
        self.assertEqual(len(items), 2)
        first = items[0]
        self.assertEqual(first["file"], "001.md")
        self.assertIn("median latency", first["excerpt"])
        self.assertEqual(items[1]["file"], "002.md")
        self.assertLessEqual(len(W.select_claims("x. " * 100 + draft, self.corpus, det, limit=1)), 1)

    def test_no_risky_sentences_means_no_audit_call(self):
        run = Script({"single": "# R\n\nPlain words only in this sentence about nothing in particular here."})
        self.write(run, audit="claims")
        self.assertEqual([c["stage"] for c in run.calls], ["single"])

    # citecheck
    def test_citecheck(self):
        report = (f"# R\n\nIntro paragraph " + "word " * 30 + f"\n\nA cited paragraph " + "word " * 30 + f" ({U1}).\n\n"
                  f"Fact: \"{QUOTE}\" and \"this passage was never in any document at all\" end. See {U2} and "
                  "https://bad.example/page.\n")
        r = citecheck.check(report, self.corpus)
        self.assertEqual(r["foreign_urls"], ["https://bad.example/page"])
        self.assertEqual(r["unmatched_quotes"], ["this passage was never in any document at all"])
        self.assertEqual(r["quotes"], 2)
        self.assertEqual(len(r["uncited_paragraphs"]), 1)
        self.assertTrue(r["uncited_paragraphs"][0].startswith("Intro paragraph"))

    def test_citecheck_normalizes_urls_and_case(self):
        r = citecheck.check("See HTTPS://WWW.example.org/a/ now.", self.corpus)
        self.assertEqual(r["foreign_urls"], [])

    # estimator
    def test_estimate_rows_and_order(self):
        rows = W.estimate(12_000)
        by = {r["variant"]: r for r in rows}
        self.assertEqual(by["single / plain (current)"]["vs_current"], 1.0)
        cur = by["single / plain (current)"]["tokens"]
        for k in ("sections / plain", "sections / presentation", "sections / presentation + claim audit"):
            self.assertLessEqual(by[k]["tokens"], cur)                # vy: no variant above the current writer
        self.assertLessEqual(by["claim audit alone (added)"]["tokens"], 100_000)
        self.assertGreater(by["single / plain + claim audit"]["tokens"], cur)
        self.assertGreater(by["single / presentation"]["tokens"], by["single / plain (current)"]["tokens"])
        self.assertIn("unmeasured", W.render(rows, W.Assumptions()))

    def test_frozen_copy_takes_only_writer_inputs(self):
        (self.corpus / "draft.md").write_text("x")
        (self.corpus / "other.md").write_text("x")
        out = W.frozen_copy(self.d, self.d / "new")
        self.assertEqual(sorted(p.name for p in out.glob("*.md")), ["001.md", "002.md", "index.md", "notes.md"])
        (self.corpus / "notes.md").unlink()
        with self.assertRaises(RuntimeError):
            W.frozen_copy(self.d, self.d / "new2")


if __name__ == "__main__":
    unittest.main()
