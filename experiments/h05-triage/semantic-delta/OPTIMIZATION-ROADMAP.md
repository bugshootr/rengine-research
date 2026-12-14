# Optimization roadmap (2026-12-14)

Goal: maximize supported distinct useful information per measured elapsed minute, without materially reducing coverage.

1. Structural formatting: pilots 31–33 validated output serialization (-15.9–20.9% bytes) and reversible input codec (full corpus -8.48% mode 2, -8.95% mode 3). Model interpretation and real token/time effect unvalidated.
2. Noise filtering: no separate AI triage on critical path; pilot 30 conservative audit indicates weak economics. Filter in extraction, preserve accounting.
3. Cross-lot consolidation: pilots 24–27 and 34–35; defer semantic retrieval/merge until after extraction, immutable append-only evidence; avoid repeated full ledger context and unsafe auto-merging.
4. Freeze benchmark prompt and cohorts: instant-benchmark-v1.md, instant-benchmark-cohorts-v1.json.
5. Switch to user-reported Instant for four ABBA benchmark cohorts; record actual elapsed and quality proxies.
6. Switch to High for semantic audit; no independent reviewer assumed. Decide whether to retain or revise codec/output.
7. Instant: if validated, optimize batch size/density and measure scaling; prior parallel/adaptive results are not repeated absent a new hypothesis.
8. Final quality and end-to-end time comparison, production approval, then remaining corpus processing.

Limitations: no isolated inference timing or actual model token counter guaranteed; source cohorts matched approximately, previous exposure uncertain. No production changes.
