# H03 matched 100-record pilot audit
Audited worker commit 0680770368ad868611c7c1074fdc12fc0b1c6b22. Read all four source discussions and both arms' claims and resolver summaries. Not a blinded atomic gold annotation; no exhaustive recall/precision percentage or external truth verification. Worker model/effort inherited and not independently instrumented.

| Discussion | Sequential groups / unique pointers / cited | Concurrent groups / unique pointers / cited | Shared pointers |
|---|---|---|---|
| R2292 | 5 / 32 / 11 | 7 / 28 / 10 | 27 |
| R3302 | 11 / 52 / 23 | 12 / 57 / 24 | 52 |
| R6086 | 12 / 61 / 24 | 17 / 60 / 23 | 58 |
| R6320 | 12 / 60 / 23 | 16 / 59 / 23 | 59 |
| Total | 40 / 205 / 81 | 52 / 204 / 80 | 196 |

All four discussions have 25 records per arm, zero reported final resolver errors or missing IDs. Neither arm changes cumulative progress. Pointer counts and grouping are not semantic recall.

## Semantic comparison
R2292: concurrent preserves exact screenshot shortcuts (11197) more explicitly and GitHub source of cavasik. Both retain early migration, prior returns, command learning, customization and frame-generation problems. Both omit the everything-is-a-file learning concept (11226); neither states the specific wallpaper source (11205–11208; low-priority personalization detail). Sequential cites questions/comments R2306/R2309 without corresponding substantive new findings; concurrent marks those none, but cites the low-value plain desktop comment R2315. Concurrent slightly preferred, not decisive.
R3302: concurrent retains original poster's expected 4–6 vs 6–8 hours, 14-inch M1 Pro RAM preference and local Intel 11th–13th gen availability. Both retain battery/configuration reports, contradictory Asahi assessments and WWAN condition. Concurrent groups the professional suggestions well but cites R3320's delivery/question without explicit finding; sequential's none is reasonable. Both mark Snapdragon compatibility uncertain. R3304 preference for metal case is low relevance. Concurrent preferred for specificity.
R6086: concurrent preserves improvement over time, explicit two-year audio-engineer experience, free soundfont suggestion, perceived cheaper Windows workflow and the claim professional audio is possible. Sequential retains r/linuxaudio (26546), which concurrent incorrectly discards as none despite usefulness to migration research. Both preserve key DAW/VST/audio-interface problems and contradictory experiences. Both use R6104's ambiguous wording about Reaper/Wine/video scoring; do not treat as verified technical guidance. Concurrent preserves source spelling Spundtrap while sequential normalizes to Soundtrap without external verification. Concurrent preferred with r/linuxaudio restored.
R6320: both retain substantive hardware compatibility, rates, loopback and firmware caveats, corrections about RME, class compliance, and contrasting user experiences. Concurrent is somewhat more detailed about Focusrite gen4 fundraiser and engineering pledge; sequential includes RME link pointer, concurrent omits it. Both refer to review/list resources, but do not independently verify them. Both preserve broad practical content; approximately equal.
Overall: no systematic semantic degradation in the final concurrent artifacts; some gains, omissions in both. Cannot attribute gains to three-worker architecture due to contaminated writers, and cannot infer semantic recall from shared pointers.

## Timing / validity
README reports approximate windows (sequential 18:42:33–18:45:31, concurrent 18:45:31–18:47:33 UTC); these are not exact arm timings through reconciliation. Failed partial launch left extra agents; duplicate writers on worker-1 and worker-3 outputs. Token use and exact model settings unexposed. No valid speedup, resource efficiency or causal quality comparison. Do not divide approximate windows to claim speedup.

## Next gate
Retain both outputs; select or consolidate verified findings for these 100 records only after fixing the listed omissions and independently validating exact IDs. Next test should use new modest matched subset or same source without accessing prior outputs, ensure exactly 3 workers and unique run/worker paths, explicit successful launch IDs, terminate/confirm absence of stray workers, fixed immutable assignment, never retry partial launch until cleaned up, capture wall time for extraction+review+validation+merge with a coordinator monotonic timer and actual model/effort if observable. If no reliable orchestration control, use sequential processing or isolated worker jobs rather than repeatedly running invalid comparisons. No worker branch changes, no main changes.
