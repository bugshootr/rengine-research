"""Recalculate Q3 retention arithmetic from the verified original files."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import re
from verify_archive import load_archive


def pct(n, d):
    return round(float(Fraction(n, d) * 100), 4)


def calculate(files):
    ids = {}
    for name in ('X2', 'X3'):
        text = files[f'q2/{name}.txt'].decode('utf-8-sig')
        parts = re.split(r'^## \*\*Jurnal de investigație\*\*\s*$', text, flags=re.M)
        if len(parts) != 2:
            raise ValueError(f'Cannot isolate investigation body: {name}')
        ids[name] = set(re.findall(r'\bR\d{4}\b', parts[0]))
    report = files['q3/judge-retention.txt'].decode('utf-8-sig')
    rows = re.findall(r'^(\d{2})\t([^\r\n\t]+)\t([PCDON])\t([PCDON])\r?$', report, re.M)
    if [int(r[0]) for r in rows] != list(range(1, 35)):
        raise ValueError('Expected exactly 34 ordered fixed-unit verdicts')
    if any('N' in r[2:] for r in rows):
        raise ValueError('Unknown verdicts need an explicit denominator policy')
    counts = {name: Counter(r[i] for r in rows) for name, i in [('A', 2), ('B', 3)]}
    categories = 'PCDO'
    verdicts = {}
    for name, c in counts.items():
        strict = c['P'] + c['C']
        verdicts[name] = dict(counts={k: c[k] for k in categories}, strict_count=strict,
                              strict_pct=pct(strict, 34), weighted_pct=pct(2*strict+c['D'], 68),
                              omitted_pct=pct(c['O'], 34))
    transitions = Counter((r[2], r[3]) for r in rows)
    strict_pairs = Counter((r[2] in 'PC', r[3] in 'PC') for r in rows)
    union = ids['X2'] | ids['X3']
    result = dict(
        source='archive-v1 verified original bytes',
        scope='Recalculation of evaluator verdicts and inventory IDs only; no independent source-entailment or final-report verification.',
        sample_size=34, verdicts=verdicts,
        strict_difference_pp=pct(verdicts['A']['strict_count']-verdicts['B']['strict_count'], 34),
        transitions={a: {b: transitions[a,b] for b in categories} for a in categories},
        strict_pairs=dict(both=strict_pairs[True,True], only_A=strict_pairs[True,False],
                          only_B=strict_pairs[False,True], neither=strict_pairs[False,False]),
        units=[dict(unit=r[0], A=r[2], B=r[3]) for r in rows],
        explicit_inventory_ids=dict(X2=len(ids['X2']), X3=len(ids['X3']),
                                    union=len(union), intersection=len(ids['X2'] & ids['X3'])),
        final_report_ids_evaluator_reported=dict(A=dict(retained=120,new=9,total=129),
                                               B=dict(retained=102,new=35,total=137)),
        final_report_identity='A=fresh writer, B=historical baseline inferred; owner confirmation pending')
    assert result['explicit_inventory_ids'] == dict(X2=62, X3=59, union=121, intersection=0)
    assert result['verdicts']['A']['counts'] == dict(P=30,C=0,D=4,O=0)
    assert result['verdicts']['B']['counts'] == dict(P=23,C=1,D=4,O=6)
    assert result['strict_pairs'] == dict(both=23,only_A=7,only_B=1,neither=3)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive_directory', type=Path)
    args = parser.parse_args()
    _, files = load_archive(args.archive_directory)
    print(json.dumps(calculate(files), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
