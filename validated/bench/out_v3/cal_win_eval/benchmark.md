# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (prim evaluator). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 home battery storage degradation | 42% (n=30 din 164, IC95 26%-59%) | 26% (n=32 din 89, IC95 13%-42%) | 22% (n=20 din 180, IC95 11%-47%) | 21/49 (9%) | n/a (neetichetat) |
| #2 intermittent fasting muscle mass | 52% (n=30 din 165, IC95 35%-68%) | 29% (n=33 din 134, IC95 15%-44%) | 61% (n=23 din 348, IC95 41%-78%) | 18/49 (22%) | n/a (neetichetat) |
| #3 remote work productivity | 68% (n=30 din 170, IC95 50%-82%) | 10% (n=31 din 183, IC95 3%-25%) | 45% (n=21 din 206, IC95 24%-63%) | 17/49 (15%) | n/a (neetichetat) |

## #1 home battery storage degradation

Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
Oprire: budget_queries | palnie: {"raw": 765, "unique": 474, "complete": 135, "selected": 164, "rejected": 89} | afirmatii (1=citat verificat): {}

- **selection_precision**: 42% (n=30 din 164, IC95 26%-59%)
  - rang_1/3: 40% (n=10 din 55)
  - rang_2/3: 40% (n=10 din 55)
  - rang_3/3: 45% (n=10 din 54)
- **false_reject_rate**: 26% (n=32 din 89, IC95 13%-42%)
  - content:irelevant_continut: 33% (n=6 din 17)
  - dedup:duplicat_exact: 0% (n=2 din 2)
  - pre:irelevant_fragment: 25% (n=24 din 70)
- **coverage_evidence_precision**: 22% (n=20 din 180, IC95 11%-47%)
  - comparisons: 17% (n=6 din 57)
  - criticism: 0% (n=5 din 45)
  - evidence: 0% (n=2 din 18)
  - overview: 60% (n=5 din 43)
  - professional: 0% (n=1 din 13)
  - recommendations: 100% (n=1 din 4)
- **conclusion_support**: n/a (neetichetat)

## #2 intermittent fasting muscle mass

Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
Oprire: budget_queries | palnie: {"raw": 844, "unique": 489, "complete": 119, "selected": 165, "rejected": 134} | afirmatii (1=citat verificat): {}

- **selection_precision**: 52% (n=30 din 165, IC95 35%-68%)
  - rang_1/3: 65% (n=10 din 55)
  - rang_2/3: 45% (n=10 din 55)
  - rang_3/3: 45% (n=10 din 55)
- **false_reject_rate**: 29% (n=33 din 134, IC95 15%-44%)
  - content:irelevant_continut: 100% (n=4 din 17)
  - dedup:aproape_identic: 0% (n=2 din 3)
  - dedup:duplicat_exact: 0% (n=2 din 2)
  - dedup:redundant_semantic: 67% (n=3 din 12)
  - pre:irelevant_fragment: 14% (n=22 din 100)
- **coverage_evidence_precision**: 61% (n=23 din 348, IC95 41%-78%)
  - comparisons: 80% (n=5 din 79)
  - criticism: 50% (n=4 din 62)
  - evidence: 56% (n=9 din 156)
  - experiences: 0% (n=1 din 3)
  - overview: 50% (n=2 din 34)
  - professional: 100% (n=1 din 3)
  - recommendations: 100% (n=1 din 11)
- **conclusion_support**: n/a (neetichetat)

## #3 remote work productivity

Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
Oprire: budget_queries | palnie: {"raw": 859, "unique": 589, "complete": 138, "selected": 170, "rejected": 183} | afirmatii (1=citat verificat): {}

- **selection_precision**: 68% (n=30 din 170, IC95 50%-82%)
  - rang_1/3: 75% (n=10 din 57)
  - rang_2/3: 60% (n=10 din 57)
  - rang_3/3: 70% (n=10 din 56)
- **false_reject_rate**: 10% (n=31 din 183, IC95 3%-25%)
  - content:irelevant_continut: 50% (n=2 din 13)
  - dedup:duplicat_exact: 0% (n=1 din 1)
  - pre:irelevant_fragment: 7% (n=28 din 169)
- **coverage_evidence_precision**: 45% (n=21 din 206, IC95 24%-63%)
  - comparisons: 40% (n=5 din 50)
  - criticism: 75% (n=4 din 44)
  - evidence: 50% (n=8 din 78)
  - experiences: 0% (n=1 din 5)
  - overview: 0% (n=1 din 13)
  - professional: 0% (n=2 din 16)
- **conclusion_support**: n/a (neetichetat)
