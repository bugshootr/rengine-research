# System map and pre-integration audit
2026-12-15. Current architecture, not a claim of deployment. Normal ChatGPT is the operational Director; Claude implements/integrates local software. No Codex/Claude CLI/API inference in operational loop. User controls prompt, target and experimental configuration.

```mermaid
flowchart TD
 U[Owner: brief, target N, configuration] --> D[Normal ChatGPT Director]
 D <--> W[Normal chat workers: specialists, reviewers, auditors]
 D <--> T[Authorized bridge: GitHub mailbox MVP; optional MCP]
 W <--> T
 subgraph PC[Local PC]
 T <--> E[Typed command executor and validation]
 E <--> S[Persistent task manager and checkpoints]
 E --> C[Existing Research Engine and scheduler]
 C --> P[Authorized APIs, SearXNG, Reddrix, Firefox import, optional renderer]
 P --> C
 C --> X[Text retrieval, canonical dedup, provenance]
 X --> A[(Raw archive and source versions)]
 A --> I[FTS5 BM25 global; optional categories and vectors]
 I --> E
 A --> E
 E <--> L[(Per-run selection, quotas, relevance and audit)]
 L --> G{Target and audit satisfied?}
 G -->|No: refill or pause honestly| E
 G -->|Yes| O[Raw accepted export and manifest]
 end
 O --> R[Normal ChatGPT analysis and report]
 R --> B[Independent benchmark evaluation]
```

## Boundaries and operation
External bridge must be authenticated and scoped; current connector-only GitHub fixture verified, actual local worker roundtrip pending. Local engine preserves originals and all prompt/query associations. Prior archive and fresh corpus scopes are independently configurable. Global lexical search default, category filters optional, embedding ranking not yet validated. Only bounded evidence pages pass to Director, never entire global index by default. Local worker preserves state between chat turns; supported automatic conversation provisioning not established, start manually. Only authorized collection traffic; no UI automation to bypass platform limits. Final export exactly N distinct eligible accepted documents/threads with quota and audit gates; raw records/comments separate. Report downstream, no mandatory claim extraction. All seven planned design stages documented; standalone offline reference prototype 20 tests pass, actual production integration pending.

## Additional pre-integration regression audit (actual execution)
Reopened sandbox source /mnt/data/director-offline-prototype/prototype.py and tests, reran python -m unittest -q (20/20 passed, 0.257s). Executed three extra synthetic diagnostics against exact same standalone module. No source modifications in this round.
1. **Current-run excluded sources appear in default corpus search**: acquire s1 (Linux audio) and s2 (gardening), mark s1 accepted and s2 excluded, then search r1 lexical query gardening. Actual returned ['s2']. The existing test only checks exclusion from a future archive snapshot; current-run visible() includes all members. Default report retrieval should hide excluded records; explicit audit/review scope must retain access. Pending/uncertain access policy must be explicit, not treated as accepted.
2. **Fresh-only metadata leakage**: r1 acquires canonical s1/version tagged audio; r2 fresh_only acquires identical content/version tagged storage. Actual search r2 Linux filtered storage returned []; filtered audio returned ['s1']. docs.tags is global and excluded from content-version digest, INSERT OR IGNORE keeps prior tags. Fix by storing category/discovery assignments per collection/snapshot (or independently versioned provenance) and isolating fresh-only ranking/filtering from historical metadata. Raw content dedup can remain shared without contaminating scope. Add regression for repeat source across runs and snapshots.
3. **Reused-origin integrity gap**: r1 discovers/accepts s1 via web. r3 fresh_plus_archive with academic quota 1 reuses s1 with user-supplied origin academic, reviews accepted. Actual status origins {'academic':1}; observed provider web. Reuse must derive/validate origin from recorded source provenance, with deterministic credited-origin policy and source type separate from provider; never let caller relabel to meet quotas. Add regression for multi-origin and reuse.
These are fixture observations, not live security incidents. They reveal missing invariants before live integration. Do not interpret 20 passed tests as completeness. No fix applied yet.

## Priority for remaining preparation
A. Add regression tests and fix three findings in an isolated reference revision; do not overwrite original tested bundle. Inspect other known limitations: cursor consistency, byte caps, explicit access-tier policy, per-item independent audit verdict, task lease/revision conflicts, malformed/oversize transport errors and raw evidence offsets.
B. Define actual PC transport threat model and acceptance tests; remote auth and role authorization are mandatory before receiving live instructions. Do not deploy fixture mailbox as remote service. No real credentials or paid service until owner approves.
C. Recover bookmarklet exact source and actual authorized provider state on PC; verify actual local database schema/migrations/rollback. This remains blocked from sandbox.
D. Run held-out actual BM25/vector and independent normal-chat batch-review benchmarks when assets available, then capacity and source-budget tests. No additional unvalidated semantic optimization. Existing H03 exact-word diagnostic does not establish semantic retrieval performance.

## Resolution in isolated reference v2 (2026-12-15)
All three findings in this audit are fixed in the separate offline v2 reference (not existing PC engine). 42 tests pass, including 22 new regressions. Additional checks cover archive version selection and current-run override, explicit accepted/research/audit views, historical metadata and tie-order isolation, credited origin, access-tier eligibility, revision/run/query-bound pagination, byte caps, per-item audit gate, stale worker requeue/epochs, two SQLite connections, local mailbox malformed/oversize/error isolation and committed-command replay, legacy DB rejection without changes. Index cache survives non-corpus revisions. Exact tested code recoverable via experiments/director-offline-hardening-v2/README.md and restore_v2.py. Test results: experiments/director-offline-hardening-v2/TEST-RESULT.md (commit 57f7885f5e63a6ba76c8fb859b0eff4e159e664f). Remote authorization and real acquisition remain unverified; 13-PC-INTEGRATION-GATES.md defines acceptance tests. No production deployment. This resolution supersedes the earlier "no fixes" statement only for offline reference v2.
