# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (nu orb; acelasi autor ca motorul). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 standing desk health effects | 90% (n=46 din 58, IC95 78%-96%) | 34% (n=47 din 154, IC95 20%-46%) | 72% (n=31 din 290, IC95 53%-84%) | 24/49 (35%) | 100% (n=7 din 7, IC95 65%-100%) |
| #2 heat pump cold climate performance | 78% (n=44 din 85, IC95 64%-88%) | 5% (n=43 din 59, IC95 1%-15%) | 59% (n=30 din 370, IC95 42%-75%) | 29/49 (35%) | 88% (n=8 din 8, IC95 53%-98%) |

## #1 standing desk health effects

Obiectiv: Do standing desks reduce health risks or improve health outcomes compared with sitting desks?
Oprire: budget_queries | palnie: {"raw": 631, "unique": 382, "complete": 114, "selected": 58, "rejected": 154} | afirmatii (1=citat verificat): {"1": 196}

- **selection_precision**: 90% (n=46 din 58, IC95 78%-96%)
  - rang_1/3: 88% (n=16 din 20)
  - rang_2/3: 97% (n=16 din 20)
  - rang_3/3: 86% (n=14 din 18)
- **false_reject_rate**: 34% (n=47 din 154, IC95 20%-46%)
  - content:gunoi_continut: 100% (n=3 din 11)
  - dedup:aproape_identic: 0% (n=2 din 3)
  - dedup:duplicat_exact: 0% (n=2 din 3)
  - dedup:redundant_semantic: 92% (n=13 din 45)
  - llm:llm_no: 0% (n=12 din 41)
  - pre:gunoi_fragment: 0% (n=15 din 51)
- **coverage_evidence_precision**: 72% (n=31 din 290, IC95 53%-84%)
  - comparisons: 75% (n=4 din 37)
  - criticism: 100% (n=3 din 28)
  - evidence: 83% (n=12 din 117)
  - experiences: 0% (n=5 din 44)
  - recommendations: 86% (n=7 din 64)
- **conclusion_support**: 100% (n=7 din 7, IC95 65%-100%)
  - conclusion: 100% (n=7 din 7)
- surse distincte per concluzie: min 1, median 8, max 11

## #2 heat pump cold climate performance

Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?
Oprire: budget_queries | palnie: {"raw": 659, "unique": 352, "complete": 125, "selected": 85, "rejected": 59} | afirmatii (1=citat verificat): {"1": 278}

- **selection_precision**: 78% (n=44 din 85, IC95 64%-88%)
  - rang_1/3: 87% (n=15 din 29)
  - rang_2/3: 77% (n=15 din 29)
  - rang_3/3: 71% (n=14 din 27)
- **false_reject_rate**: 5% (n=43 din 59, IC95 1%-15%)
  - content:gunoi_continut: 0% (n=2 din 3)
  - dedup:aproape_identic: 0% (n=2 din 3)
  - dedup:duplicat_exact: 0% (n=2 din 3)
  - dedup:redundant_semantic: 50% (n=2 din 3)
  - llm:llm_no: 4% (n=27 din 36)
  - pre:gunoi_fragment: 0% (n=8 din 11)
- **coverage_evidence_precision**: 59% (n=30 din 370, IC95 42%-75%)
  - comparisons: 67% (n=3 din 41)
  - criticism: 100% (n=1 din 17)
  - evidence: 100% (n=5 din 62)
  - experiences: 29% (n=14 din 167)
  - overview: 0% (n=1 din 17)
  - professional: 100% (n=2 din 22)
  - recommendations: 100% (n=4 din 44)
- **conclusion_support**: 88% (n=8 din 8, IC95 53%-98%)
  - conclusion: 88% (n=8 din 8)
- surse distincte per concluzie: min 4, median 7, max 9
