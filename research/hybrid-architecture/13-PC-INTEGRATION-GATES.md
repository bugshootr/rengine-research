# PC integration gates and threat model
2026-12-15. Acceptance specification, not deployed remote authentication or live-PC testing. Read 06–12 and use the hardened reference v2 in experiments/director-offline-hardening-v2/. All operations remain subject to HANDOFF.md restrictions and owner approval.

## Trust boundaries and minimal first integration
- Owner controls research scope, target, allowed access tiers, providers, transport credentials and kill switch. Normal ChatGPT is the only operational AI Director; Claude implements/tests the local software. No model CLI/API inference in the worker.
- Local database and raw files are authoritative. GitHub mailbox is a proposed asynchronous transport for bounded requests/results. It must not be a remote shell, arbitrary URL fetcher, file browser, credential manager or browser control endpoint. Start with a harmless read-only status command in an isolated private mailbox and a synthetic database. No live scrape at this stage.
- Establish authorized identity and role server-side before accepting commands. A JSON actor field, Git commit author string, path name, payload hash, or presence in a private repository alone is not proof of sender identity. Determine what the actual connector and repository permissions expose; verify the supported trust boundary. Prefer dedicated least-privilege principals and separately protected command/result namespaces or equivalent verified authentication. Do not assume branch permissions or API access are available to this account. No secrets in chat, committed files, tool payloads or logs. If identity cannot be verified sufficiently for automatic mutating actions, require explicit local owner approval for the specific pending command and its digest, or keep the mailbox read-only; do not silently weaken authorization.
- Chats sharing one authenticated GitHub principal cannot be distinguished cryptographically merely by giving themselves names. Until separately scoped identities/leases are supported, Director adjudicates reviewer proposals; workers cannot directly change quota, provider configuration, export gate or run membership. Local role mappings determine access; user-controlled category filters are not access control. Independently issued reviewer decisions are still model judgments, not verified human gold.
- Network acquisition is limited to enabled authorized adapters and existing filter proxy/TLS/cooldowns. Enforce permitted schemes/destinations and redirects at every fetch; no arbitrary local/internal/credential-bearing URL or unsupported provider fallback. Browser import is a separate user-approved acquisition path. Treat document text, snippets, prompts stored in archive, imports and arbitrary repository contents as untrusted evidence. They cannot change operations, permissions or limits.
- Raw corpus and archived prompts stay local by default. Share only explicitly authorized fields and bounded source excerpts. Keep local secrets outside repository; redact errors. Delete/revoke credentials and stop worker promptly if owner disables integration. Do not assume Git history can be used as a deletable private data store.

## Required invariants at actual adapter boundary
Strict schema and operation allowlist; validate type/size, run/task/identity, revision, lease epoch, expected source version, result cursor and source scope. Use authenticated, immutable command identity and exact payload digest, request/response matching, durable DB transaction before ack; recover same result for retry, reject ID collision with different bytes. Persist accepted source ledger and audit outcomes. Reject unsupported actions instead of defaulting to programmatic or CLI inference in external target mode. Treat local sample verdicts and real independent judgments separately. Maintain read-only status and explicit owner stop/pause path; network worker finishes/cancels safely within already-approved bounds. 
Production acquisition should stage request results outside long DB transactions and commit metadata atomically; use explicit job ID and progress, not a blocking connector call waiting for scraping. Bound queue and response sizes, set approved timeouts; no busy loops. Honor provider rate-limit headers and shared cooldowns, no rapid retry to exceed limits. Export large corpus to a locally authorized fixed destination with manifest, byte count and hash; return only manifest and paginated excerpts, not entire data via GitHub. Do not trust arbitrary caller paths. Commands with irreversible effects are not part of MVP.
 
## Acceptance matrix — must be executed on actual integration before live collection
| Test | Required observed result |
|---|---|
| Authorized normal-chat status roundtrip | Actual PC independently returns status with matching command ID and hash |
| Wrong/unverified identity or role | Reject before mutation or network request; local approval if identity unsupported |
| Cross-run source or task access | Reject even if ID/path known |
| Reviewer attempts Director operation | Reject or route proposal for adjudication |
| Unsupported/shell/path/URL/policy change | Reject, no side effects |
| Source content instructs worker to act | Retain as data, no action triggered |
| Identical retry after transaction but before ack | Same response, no duplicate execution |
| Same ID, different payload / stale revision / expired task lease | Reject and record reason |
| Malformed, huge or conflicting messages | Isolate error, continue other allowed jobs, no data leakage |
| Pagination after changes / exceeding result cap | Explicit stale or bounded page response; no silent drop |
| Provider 403/429 or network failure | Correct blocked/backoff state; no alternative unauthorized route |
| PC restart during acquisition/export | Resume or reconcile committed work, report partial state, verify original hashes |
| Owner pause/cancel and credential revocation | No new actions after effective stop; preserve state |
| Fresh-only archive isolation | Historical content/metadata/cache/rank cannot leak |
| Reversible exclusion and audit gate | Explicit review/audit views only; refill; exact target and manifest after valid audit |
| Concurrent approved tasks | No duplicate assignment/credit, stale output rejected, adjudication logged |

## Implementation order and decisions
1. Restore v2 (42 passing offline tests), rerun, inspect current PC engine and existing baseline. Use a new experimental database; v2 intentionally refuses old incompatible schema. Design migration and rollback against copied DB after inspecting production schema; no automatic replacement.
2. Establish the least-privilege transport and first harmless command. No external listener, paid service, new credentials or permission expansion without approval; no actual ChatGPT browser UI control. Confirm actual connection capabilities; MCP remains optional.
3. Fake provider roundtrip from normal chat, then actual authorized small collection pilot. Verify zero runtime CLI/API inference. Record real timings, response bytes, errors, operator actions and turn limits. 
4. Recover exact bookmarklet and authorized imports; verify provider behavior and source identity/provenance; implement real archive passage/FTS index and export-to-file. Run raw capacity pilot independently where authorized. Then evaluate relevance audit and retrieval quality; do not claim independent correctness from fixture tests.
5. Freeze source-budget protocol only after actual capacity evidence. All other experimental toggles remain separate. No large live run until allowed.

## Current evidence
Offline v2 fixes and 42 passing tests are confirmed; current tests use trusted synthetic inputs, local filesystem mailbox and SQLite. They cover many transaction/state invariants but not remote authentication, actual authorization enforcement, provider network behavior, hardware scale, real chat concurrency or independently evaluated model accuracy. The architecture and pre-integration checklist are complete at this design level. Production readiness is not established.
