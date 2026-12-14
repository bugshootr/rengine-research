# H03 recall A/B pilot result — 2026-12-15

## Experimental mapping and scope
X = original/raw export exp/h03-raw-export-v1; Y = optimized export exp/h03-optimized-export-v1. Mapping confirmed from the two response documents supplied by the user. One temporary-chat run per condition; separate blind evaluator report provided by user. No initial migration report used. Full evaluator CSVs not supplied in this conversation. Timing, actual token usage, exact model/settings equality and independence are not independently verified.

## Results
| Metric | Raw X | Optimized Y |
|---|---:|---:|
| Complete | 122 | 98 |
| Partial | 14 | 32 |
| Zero | 6 | 12 |
| Credit / 142 | 129 | 114 |
| Micro recall | 90.85% | 80.28% |
| Exact recall | 85.92% | 69.01% |
| Macro recall | 92.34% | 78.96% |
| Supported claims (selective sample) | 30/30 | 25/30 |
| Supporting claim-citation pairs (selective sample) | 31/33 | 24/39 |
| Citation coverage (sample) | 30/30 | 28/30 |
| Distinct explicit R IDs in response | 276 | 272 |

Raw wins 12 questions, ties 3, loses none, as scored by evaluator. Recomputed arithmetic from supplied counts. Raw advantage in micro recall 15/142 = 10.563 pp. Q08 ambiguity: both selected R4939 rather than intended R5151; both earned 3/12. Sensitivity excluding Q08: raw 126/130 = 96.92%; optimized 111/130 = 85.38%; raw advantage 11.54 pp. No retrospective change to frozen primary scoring.

## Selected diagnostics checked against optimized files and raw passages
- G014 / R3351: energy/EN036 contains "unspecified improved with config"; omitted in Y. Information retained at least in summary; retrieval/response selection failure possible.
- G029 / R4739,R4740: anticheat/AC017 explicitly retains disagreement about proprietary kernel modules; omitted in Y. Retained but not recovered.
- G040 / R7742: hardware/HW071 pools OP and several commenters; distinction of usable vs physical life is retained but its speaker not explicitly labeled. Y attributes it to OP. Attribution weakened by consolidation.
- G053 / R5953: audio/AU125 retains class-compliant ~90% hardware claim; Y changes denominator to 90% of class-compliant devices. Misinterpretation in output; source wording compressed.
- G095 / R8226: stability/ST080 calls OP prospective Arch daily-driver; raw says currently on Arch. Extraction already distorts temporal status, and Y repeats it.
- G090 / R1055: hardware H-L06:148 retains error and boot durations but not the approximately five repeats; candidate loss in extraction (other units/provenance not exhaustively audited).
- G134 / R0001: hardware H-L01:004/005 retain touchpad/mouse fixes but not keyboard-only installation; candidate omission in extraction (not exhaustive across auxiliary provenance).

## Decision
Current semantic-only export not demonstrated superior for factual recall; this pilot favors raw text. Do not treat structural completeness or size reduction as semantic preservation. Retain raw corpus as canonical; future experiments may test a non-destructive raw+index retrieval layer. Separate loss of content, attribution drift, retrieval failure, output misinterpretation and ambiguous question design. No claim of statistical significance or exhaustive precision from one run and purposive sample. Raw source remains an anecdotal evidence corpus, not independent factual verification. User's goal remains comparison of complete conditions, not ablation of individual optimizations.
