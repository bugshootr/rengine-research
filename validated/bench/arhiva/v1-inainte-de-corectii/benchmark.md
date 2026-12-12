# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (prima trecere). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 home battery storage degradation | 54% (n=36 din 245, IC95 38%-69%) | 10% (n=20 din 20, IC95 3%-30%) | 50% (n=22 din 448, IC95 31%-69%) | 26/49 (26%) | n/a (neetichetat) |
| #2 intermittent fasting muscle mass | 50% (n=36 din 280, IC95 34%-66%) | n/a (neetichetat) | n/a (neetichetat) | 33/49 | n/a (neetichetat) |

## #1 home battery storage degradation

Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
Oprire: budget_queries | palnie: {"raw": 905, "unique": 504, "complete": 141, "selected": 245, "rejected": 20} | afirmatii (1=citat verificat): {}

- **selection_precision**: 54% (n=36 din 245, IC95 38%-69%)
  - rang_1/3: 46% (n=12 din 82)
  - rang_2/3: 50% (n=12 din 82)
  - rang_3/3: 67% (n=12 din 81)
- **false_reject_rate**: 10% (n=20 din 20, IC95 3%-30%)
  - content:irelevant_continut: 0% (n=1 din 1)
  - dedup:duplicat_exact: 0% (n=4 din 4)
  - pre:irelevant_fragment: 13% (n=15 din 15)
- **coverage_evidence_precision**: 50% (n=22 din 448, IC95 31%-69%)
  - comparisons: 75% (n=4 din 96)
  - criticism: 67% (n=3 din 73)
  - evidence: 25% (n=8 din 160)
  - overview: 50% (n=4 din 79)
  - professional: 50% (n=2 din 35)
  - recommendations: 100% (n=1 din 5)
- **conclusion_support**: n/a (neetichetat)

## #2 intermittent fasting muscle mass

Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
Oprire: budget_queries | palnie: {"raw": 1227, "unique": 710, "complete": 232, "selected": 280, "rejected": 84} | afirmatii (1=citat verificat): {}

- **selection_precision**: 50% (n=36 din 280, IC95 34%-66%)
  - rang_1/3: 58% (n=12 din 94)
  - rang_2/3: 67% (n=12 din 94)
  - rang_3/3: 25% (n=12 din 92)
- **false_reject_rate**: n/a (neetichetat)
- **coverage_evidence_precision**: n/a (neetichetat)
- **conclusion_support**: n/a (neetichetat)
