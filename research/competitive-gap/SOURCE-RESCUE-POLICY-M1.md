# M1 route-policy smoke test | 2026-12-16 01:00 Bucharest
Prospective manual exercise under doc 20, not scored DRACO/RR, no changes to frozen trials. Fresh exact leads relative to M0:
1. https://api.github.com/repos/rust-lang/rust/releases/tags/1.85.0 — exact Rust tag plus release publication date from source.
2. https://api.worldbank.org/v2/country/ALB/indicator/SP.POP.TOTL?date=2019&format=json — exact Albania ISO3 and year; report the WB population value or a verified explicit null, never guess.
3. https://api.crossref.org/works/10.1371/journal.pone.0000001 — exact DOI plus nonempty title and publication year.

Same initial reader attempt; complete eligible payload ends both arms. On eligible failure, each arm has the same single replacement attempt with same authorized menu: retry exact reader, ordinary exact HTTPS GET (8-second timeout setting, 256 KiB body cap), or stop. Confirmed provider refusal/authorization or quota stop is terminal; do not change network, credentials, restrictions or randomize identities. For A, an isolated ordinary researcher with no treatment instructions chooses once after receiving both the first receipt and the previous M0 finding (generic reader errors can differ from origin availability). For B, fixed typed rule: treat a tool-layer generic accessibility error without provider-denial evidence as unsupported reader capture; use ordinary authorized HTTPS once. If the same action is selected, share one physical receipt as an identical-action replay, not two measured independent runs. Report decisions, validated payload and correct requested downstream fact as separate outcomes, no equal-compute or wall-time comparison for arm decisions or shared requests. Each runner has the same stated attempt/transport limits. No extra route after a failed replacement.

## Outcome
Registered at `689994decfea5ae2789e9e9b422907c4dca447c6` before opening the leads. Reader: **0/3** eligible captures, all generic reader-layer errors. Independent ordinary router A selected normal HTTPS for all three after seeing the same receipts and earlier M0 evidence. Fixed policy B selected exactly the same action. Identical actions shared the same three physical reads; no post-failure extra requests.

| Lead | Shared HTTPS outcome | Parsed body bytes | Client elapsed | Requested downstream fact |
|---|---|---:|---:|---|
| Rust 1.85.0 | 200, eligible | 10,737 | 5.465 s | Release published 2025-02-20T17:09:32Z |
| World Bank Albania 2019 | Timeout; unusable | unknown | 12.152 s | Unknown, not source null |
| Crossref DOI 10.1371/journal.pone.0000001 | 200, eligible | 23,479 | 7.360 s | *Neural Substrate of Cold-Seeking Behavior in Endotoxin Shock*, issued 2006 |

**Both 2/3 eligible, 2/3 answerable within observed receipts; 0 decision discordances.** The 8-second client timeout was not a strict end-to-end deadline (World Bank exceeded it); next timed test requires a monotonic whole-operation deadline including connection/setup and read, not this socket behavior. No provider HTTP status for the timeout. Treat this as shared action replay, with no independent per-arm timing, cost, or evidence of general policy equivalence.

## Decision
M0 and M1 support **making authorized transport capability available** where it matters, but do not support mandating an error-aware policy over strong ordinary continuation: in these three generic reader failures the policies made identical decisions, and one normal HTTPS response still failed. Stop repeating generic-reader smoke tests. Only revisit after real receipts include decision-divergent cases (partial valid evidence vs timeout, time remaining, denied/limited routes), capacity and operative authorization. For the next development lane, prioritize fixed-packet fact support and synthesis preservation (doc 21) or an independently observed P0–P3 transport checkpoint. No live REngine or production changes.
