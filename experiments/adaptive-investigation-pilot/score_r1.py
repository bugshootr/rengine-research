"""Offline R1 arithmetic and receipt checks. No retrieval or inference."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from statistics import median

OPS = ('search', 'preview', 'read', 'metadata')
STATES = ('complete', 'partial', 'failed')
SCORES = {'full': 2, 'partial': 1, 'absent': 0, 'unsupported': 0, 'contradicted': 0}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def integer(value):
    return type(value) is int and value >= 0


def unique(values, name):
    require(isinstance(values, list) and all(isinstance(v, str) and v for v in values), name)
    require(len(values) == len(set(values)), 'duplicate ' + name)
    return set(values)


def receipt_summary(run, caps, expected):
    if run is None:
        return {'valid': False, 'issues': ['missing run']}
    issues = []
    for key in ('task_id', 'corpus_version', 'index_version', 'model', 'effort', 'writer'):
        if run.get(key) != expected[key]:
            issues.append('mismatch: ' + key)
    counts = Counter()
    known_bytes = 0
    unknown = 0
    receipts = run.get('receipts')
    require(isinstance(receipts, list), 'receipts must be a list')
    for i, row in enumerate(receipts, 1):
        require(row.get('sequence') == i, 'nonconsecutive receipt sequence')
        op = row.get('operation')
        require(op in OPS, 'unknown operation')
        require(row.get('status') in STATES, 'unknown receipt status')
        require(type(row.get('retry')) is bool, 'retry must be boolean')
        counts[op] += 1
        counts['retry'] += int(row['retry'])
        size = row.get('returned_bytes')
        if size is None:
            unknown += 1
        else:
            require(integer(size), 'invalid returned bytes')
            known_bytes += size
        require(row.get('cumulative_calls') == i, 'incorrect cumulative calls')
        require(row.get('cumulative_bytes') == (None if unknown else known_bytes), 'incorrect cumulative bytes')
    counts['total'] = len(receipts)
    for key in (*OPS, 'retry', 'total'):
        if counts[key] > caps[key]:
            issues.append('cap exceeded: ' + key)
    if known_bytes > caps['returned_bytes']:
        issues.append('cap exceeded: returned_bytes')
    if unknown:
        issues.append('unknown returned bytes')
    output = run.get('output_size')
    if not integer(output):
        issues.append('unknown/invalid output size')
    elif output > caps['output_size']:
        issues.append('cap exceeded: output_size')
    if run.get('finished') is not True:
        issues.append('unfinished run')
    if not run.get('stop_reason'):
        issues.append('missing stop reason')
    return {'valid': not issues, 'issues': issues, 'calls': dict(counts), 'known_bytes': known_bytes,
            'unknown_byte_receipts': unknown, 'output_size': output}


def scores(verdict, ids, excluded):
    require(isinstance(verdict, dict) and set(verdict) == ids, 'verdict criterion IDs differ from frozen set')
    require(all(v in SCORES for v in verdict.values()), 'unknown verdict code')
    active = ids - excluded
    require(bool(active), 'no scored criteria')
    c = Counter(verdict[i] for i in active)
    return Fraction(sum(SCORES[k] * n for k, n in c.items()), 2 * len(active)), c


def evaluate(packet):
    require(packet.get('schema') == 1, 'unsupported schema')
    tasks = packet.get('tasks')
    require(isinstance(tasks, list) and bool(tasks), 'no tasks')
    require(packet.get('labels_revealed_after_freeze') is True, 'blind freeze not attested')
    unique([t['task_id'] for t in tasks], 'task IDs')
    results = []
    deltas = []
    for t in tasks:
        expected = {k: t[k] for k in ('task_id', 'corpus_version', 'index_version', 'model', 'effort', 'writer')}
        require(all(isinstance(v, str) and v for v in expected.values()), 'invalid frozen identifiers')
        caps = t['caps']
        require(set(caps) == set((*OPS, 'retry', 'total', 'returned_bytes', 'output_size')), 'missing or unknown caps')
        require(all(integer(x) for x in caps.values()), 'invalid/unfrozen caps')
        require(t.get('output_unit') in ('words', 'bytes'), 'missing output unit')
        ids = unique(t['criterion_ids'], 'criterion IDs')
        excluded = t.get('excluded', {})
        require(isinstance(excluded, dict) and set(excluded) <= ids and all(isinstance(r, str) and r.strip() for r in excluded.values()), 'invalid symmetric exclusions')
        require(bool(ids - set(excluded)), 'no scored criteria')
        require(set(t['arms']) == {'ordinary', 'adaptive'}, 'expected both arm keys (null if missing)')
        summaries = {k: receipt_summary(v, caps, expected) for k, v in t['arms'].items()}
        result = {'task_id': t['task_id'], 'arms': summaries, 'excluded': excluded, 'scored_criteria': len(ids - set(excluded))}
        verdicts = t.get('verdicts')
        if verdicts is not None:
            require(set(verdicts) == {'ordinary', 'adaptive'}, 'verdict arms mismatch')
            a, ac = scores(verdicts['ordinary'], ids, set(excluded))
            b, bc = scores(verdicts['adaptive'], ids, set(excluded))
            delta = 100 * (b-a)
            result.update(coverage_pct={'ordinary': float(100*a), 'adaptive': float(100*b)},
                          verdict_counts={'ordinary': dict(ac), 'adaptive': dict(bc)}, delta_pp=float(delta))
            if all(s['valid'] for s in summaries.values()):
                deltas.append(delta)
                result['included_in_compliant_pairs'] = True
        result.setdefault('included_in_compliant_pairs', False)
        results.append(result)
    aggregate = None
    if deltas:
        aggregate = {'mean_delta_pp': float(sum(deltas)/len(deltas)), 'median_delta_pp': float(median(deltas)),
                     'min_delta_pp': float(min(deltas)), 'max_delta_pp': float(max(deltas)),
                     'wins': sum(x>0 for x in deltas), 'ties': sum(x==0 for x in deltas), 'losses': sum(x<0 for x in deltas)}
    return {'planned_pairs': len(tasks), 'compliant_scored_pairs': len(deltas), 'other_pairs': len(tasks)-len(deltas),
            'tasks': results, 'aggregate': aggregate,
            'scope': 'Arithmetic and supplied-receipt consistency only; no source verification, authenticity, completeness, semantic recall, or adoption decision.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet', type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(json.loads(args.packet.read_text(encoding='utf-8'))), indent=2))
