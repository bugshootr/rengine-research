# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (prim evaluator). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 standing desk health effects | 75% (n=30 din 126, IC95 57%-87%) | 48% (n=33 din 364, IC95 27%-59%) | 58% (n=22 din 209, IC95 39%-77%) | 11/49 (13%) | n/a (neetichetat) |
| #2 heat pump cold climate performance | 67% (n=30 din 159, IC95 49%-81%) | 7% (n=32 din 57, IC95 2%-20%) | 30% (n=20 din 158, IC95 15%-52%) | 17/49 (11%) | n/a (neetichetat) |

## #1 standing desk health effects

Obiectiv: Do standing desks reduce health risks or improve health outcomes compared with sitting desks?
Oprire: budget_queries | palnie: {"raw": 895, "unique": 545, "complete": 121, "selected": 126, "rejected": 364} | afirmatii (1=citat verificat): {}

- **selection_precision**: 75% (n=30 din 126, IC95 57%-87%)
  - rang_1/3: 80% (n=10 din 42)
  - rang_2/3: 75% (n=10 din 42)
  - rang_3/3: 70% (n=10 din 42)
- **false_reject_rate**: 48% (n=33 din 364, IC95 27%-59%)
  - content:irelevant_continut: 50% (n=2 din 29)
  - dedup:aproape_identic: 0% (n=2 din 2)
  - dedup:duplicat_exact: 0% (n=2 din 4)
  - pre:irelevant_fragment: 48% (n=27 din 329)
- **coverage_evidence_precision**: 58% (n=22 din 209, IC95 39%-77%)
  - comparisons: 60% (n=5 din 52)
  - criticism: 33% (n=6 din 60)
  - evidence: 75% (n=8 din 84)
  - overview: 0% (n=1 din 5)
  - professional: 100% (n=1 din 3)
  - recommendations: 100% (n=1 din 5)
- **conclusion_support**: n/a (neetichetat)

## #2 heat pump cold climate performance

Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?
Oprire: budget_queries | palnie: {"raw": 853, "unique": 479, "complete": 124, "selected": 159, "rejected": 57} | afirmatii (1=citat verificat): {}

- **selection_precision**: 67% (n=30 din 159, IC95 49%-81%)
  - rang_1/3: 70% (n=10 din 53)
  - rang_2/3: 70% (n=10 din 53)
  - rang_3/3: 60% (n=10 din 53)
- **false_reject_rate**: 7% (n=32 din 57, IC95 2%-20%)
  - content:irelevant_continut: 0% (n=3 din 5)
  - dedup:aproape_identic: 0% (n=2 din 2)
  - dedup:duplicat_exact: 0% (n=2 din 3)
  - pre:irelevant_fragment: 8% (n=25 din 47)
- **coverage_evidence_precision**: 30% (n=20 din 158, IC95 15%-52%)
  - comparisons: 12% (n=8 din 65)
  - criticism: 33% (n=3 din 24)
  - evidence: 67% (n=3 din 22)
  - experiences: 0% (n=1 din 3)
  - overview: 0% (n=2 din 18)
  - professional: 67% (n=3 din 26)
- **conclusion_support**: n/a (neetichetat)
