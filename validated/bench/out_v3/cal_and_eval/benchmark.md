# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (prim evaluator). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 home battery storage degradation | 40% (n=30 din 93, IC95 25%-58%) | 17% (n=33 din 93, IC95 7%-31%) | 13% (n=21 din 77, IC95 5%-35%) | 14/49 (4%) | n/a (neetichetat) |
| #2 intermittent fasting muscle mass | 52% (n=30 din 123, IC95 35%-68%) | 34% (n=32 din 108, IC95 18%-49%) | 38% (n=22 din 238, IC95 23%-61%) | 23/49 (18%) | n/a (neetichetat) |
| #3 remote work productivity | 68% (n=30 din 134, IC95 50%-82%) | 7% (n=32 din 209, IC95 2%-20%) | 34% (n=21 din 198, IC95 17%-55%) | 21/49 (14%) | n/a (neetichetat) |

## #1 home battery storage degradation

Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
Oprire: budget_queries | palnie: {"raw": 535, "unique": 305, "complete": 124, "selected": 93, "rejected": 93} | afirmatii (1=citat verificat): {}

- **selection_precision**: 40% (n=30 din 93, IC95 25%-58%)
  - rang_1/3: 35% (n=10 din 31)
  - rang_2/3: 30% (n=10 din 31)
  - rang_3/3: 55% (n=10 din 31)
- **false_reject_rate**: 17% (n=33 din 93, IC95 7%-31%)
  - content:irelevant_continut: 38% (n=8 din 25)
  - dedup:aproape_identic: 0% (n=1 din 1)
  - dedup:duplicat_exact: 0% (n=2 din 3)
  - dedup:redundant_semantic: 0% (n=2 din 3)
  - pre:irelevant_fragment: 10% (n=20 din 61)
- **coverage_evidence_precision**: 13% (n=21 din 77, IC95 5%-35%)
  - comparisons: 0% (n=8 din 31)
  - criticism: 20% (n=5 din 18)
  - experiences: 100% (n=1 din 3)
  - overview: 17% (n=6 din 22)
  - professional: 0% (n=1 din 3)
- **conclusion_support**: n/a (neetichetat)

## #2 intermittent fasting muscle mass

Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
Oprire: budget_queries | palnie: {"raw": 719, "unique": 387, "complete": 120, "selected": 123, "rejected": 108} | afirmatii (1=citat verificat): {}

- **selection_precision**: 52% (n=30 din 123, IC95 35%-68%)
  - rang_1/3: 60% (n=10 din 41)
  - rang_2/3: 20% (n=10 din 41)
  - rang_3/3: 75% (n=10 din 41)
- **false_reject_rate**: 34% (n=32 din 108, IC95 18%-49%)
  - content:irelevant_continut: 50% (n=6 din 23)
  - dedup:aproape_identic: 0% (n=2 din 3)
  - dedup:duplicat_exact: 0% (n=2 din 4)
  - dedup:redundant_semantic: 0% (n=2 din 7)
  - pre:irelevant_fragment: 35% (n=20 din 71)
- **coverage_evidence_precision**: 38% (n=22 din 238, IC95 23%-61%)
  - comparisons: 20% (n=5 din 60)
  - criticism: 50% (n=4 din 42)
  - evidence: 44% (n=9 din 113)
  - experiences: 100% (n=1 din 3)
  - overview: 0% (n=1 din 9)
  - professional: 100% (n=1 din 4)
  - recommendations: 0% (n=1 din 7)
- **conclusion_support**: n/a (neetichetat)

## #3 remote work productivity

Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
Oprire: budget_queries | palnie: {"raw": 867, "unique": 572, "complete": 158, "selected": 134, "rejected": 209} | afirmatii (1=citat verificat): {}

- **selection_precision**: 68% (n=30 din 134, IC95 50%-82%)
  - rang_1/3: 75% (n=10 din 45)
  - rang_2/3: 75% (n=10 din 45)
  - rang_3/3: 55% (n=10 din 44)
- **false_reject_rate**: 7% (n=32 din 209, IC95 2%-20%)
  - content:irelevant_continut: 0% (n=2 din 16)
  - dedup:duplicat_exact: 0% (n=2 din 2)
  - dedup:redundant_semantic: 0% (n=1 din 1)
  - pre:irelevant_fragment: 7% (n=27 din 190)
- **coverage_evidence_precision**: 34% (n=21 din 198, IC95 17%-55%)
  - comparisons: 40% (n=5 din 47)
  - criticism: 25% (n=4 din 36)
  - evidence: 38% (n=8 din 81)
  - overview: 50% (n=2 din 17)
  - professional: 0% (n=2 din 17)
- **conclusion_support**: n/a (neetichetat)
