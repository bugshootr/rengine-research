# Benchmark pe cercetari reale

Evaluator al etichetelor: Claude (prim evaluator). Esantioane stratificate; estimarile sunt ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.

| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | celule acoperite (ajustat) | sprijin concluzii |
|---|---|---|---|---|---|
| #1 home battery storage degradation | 64% (n=36 din 208, IC95 48%-78%) | 46% (n=32 din 284, IC95 28%-61%) | 37% (n=21 din 208, IC95 21%-59%) | 19/49 (14%) | n/a (neetichetat) |
| #2 intermittent fasting muscle mass | 60% (n=30 din 199, IC95 42%-75%) | 17% (n=31 din 163, IC95 7%-33%) | 82% (n=7 din 343, IC95 36%-92%) | 20/49 (33%) | n/a (neetichetat) |
| #3 remote work productivity | 72% (n=30 din 206, IC95 54%-85%) | 19% (n=31 din 429, IC95 9%-36%) | 93% (n=5 din 290, IC95 38%-96%) | 17/49 (32%) | n/a (neetichetat) |

## #1 home battery storage degradation

Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
Oprire: budget_queries | palnie: {"raw": 931, "unique": 504, "complete": 139, "selected": 208, "rejected": 284} | afirmatii (1=citat verificat): {}

- **selection_precision**: 64% (n=36 din 208, IC95 48%-78%)
  - rang_1/3: 50% (n=12 din 70)
  - rang_2/3: 67% (n=12 din 70)
  - rang_3/3: 75% (n=12 din 68)
- **false_reject_rate**: 46% (n=32 din 284, IC95 28%-61%)
  - content:irelevant_continut: 67% (n=3 din 29)
  - dedup:duplicat_exact: 0% (n=2 din 3)
  - pre:irelevant_fragment: 44% (n=27 din 252)
- **coverage_evidence_precision**: 37% (n=21 din 208, IC95 21%-59%)
  - comparisons: 100% (n=3 din 34)
  - criticism: 33% (n=3 din 27)
  - evidence: 20% (n=10 din 101)
  - overview: 0% (n=3 din 32)
  - professional: 100% (n=1 din 11)
  - recommendations: 100% (n=1 din 3)
- **conclusion_support**: n/a (neetichetat)

## #2 intermittent fasting muscle mass

Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
Oprire: budget_queries | palnie: {"raw": 1149, "unique": 549, "complete": 116, "selected": 199, "rejected": 163} | afirmatii (1=citat verificat): {}

- **selection_precision**: 60% (n=30 din 199, IC95 42%-75%)
  - rang_1/3: 70% (n=10 din 67)
  - rang_2/3: 65% (n=10 din 67)
  - rang_3/3: 45% (n=10 din 65)
- **false_reject_rate**: 17% (n=31 din 163, IC95 7%-33%)
  - content:irelevant_continut: 33% (n=3 din 19)
  - dedup:aproape_identic: 0% (n=2 din 5)
  - dedup:duplicat_exact: 0% (n=1 din 1)
  - dedup:redundant_semantic: 50% (n=2 din 11)
  - pre:irelevant_fragment: 13% (n=23 din 127)
- **coverage_evidence_precision**: 82% (n=7 din 343, IC95 36%-92%)
  - comparisons: 100% (n=1 din 73)
  - criticism: 0% (n=1 din 52)
  - evidence: 100% (n=1 din 172)
  - experiences: 100% (n=1 din 3)
  - overview: 100% (n=1 din 29)
  - professional: 100% (n=1 din 3)
  - recommendations: 0% (n=1 din 11)
- **conclusion_support**: n/a (neetichetat)

## #3 remote work productivity

Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
Oprire: budget_queries | palnie: {"raw": 1190, "unique": 695, "complete": 146, "selected": 206, "rejected": 429} | afirmatii (1=citat verificat): {}

- **selection_precision**: 72% (n=30 din 206, IC95 54%-85%)
  - rang_1/3: 80% (n=10 din 69)
  - rang_2/3: 70% (n=10 din 69)
  - rang_3/3: 65% (n=10 din 68)
- **false_reject_rate**: 19% (n=31 din 429, IC95 9%-36%)
  - content:irelevant_continut: 50% (n=2 din 22)
  - dedup:aproape_identic: 0% (n=1 din 1)
  - pre:irelevant_fragment: 18% (n=28 din 406)
- **coverage_evidence_precision**: 93% (n=5 din 290, IC95 38%-96%)
  - comparisons: 100% (n=1 din 56)
  - criticism: 100% (n=1 din 41)
  - evidence: 100% (n=1 din 149)
  - overview: 100% (n=1 din 25)
  - professional: 0% (n=1 din 19)
- **conclusion_support**: n/a (neetichetat)
