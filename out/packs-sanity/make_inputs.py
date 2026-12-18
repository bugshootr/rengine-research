"""Builds queries.json and gold.json for the packs sanity check. Queries come from the task text only.
Gold phrases are matched by regex in the saved corpus (patterns from _work/r0_diag.py, one per lost criterion)."""
import json, re, glob, os, sys
W = sys.argv[1]
task = open(sys.argv[2], encoding='utf-8').read().strip()
docs = {os.path.basename(p): open(p, encoding='utf-8').read() for p in glob.glob(W + '/corpus/[0-9]*.md')}
Q = {
 "task": task,
 "mechanisms": "how process tracing (Bennett, Checkel) and Bayesian causal inference (Pearl, Mahoney) operationalize causal mechanisms",
 "equifinality": "equifinality in comparative case studies process tracing versus Bayesian causal inference",
 "confounders": "confounder identification in observational data, process tracing versus Pearl causal inference",
 "skocpol": "Theda Skocpol analysis of revolutionary causation process tracing and causal inference",
 "qca_ragin": "qualitative comparative analysis QCA tradition following Charles Ragin causation",
 "democratic_breakdown": "mixed-methods studies of democratic breakdown within-case and cross-case evidence",
 "critiques_since_2010": "critiques from quantitative causal inference selection bias post-treatment conditioning reshaped process tracing protocols since 2010",
 "consensus_integration": "current methodological consensus integrating within-case evidence with cross-case statistical analysis",
}
json.dump(Q, open('queries.json', 'w', encoding='utf-8'), indent=1)
P = [
 ('bayesian-identification-criteria', r'front[- ]door (criterion|adjustment)|do[- ]calculus'),
 ('bayesian-pt-attribution+bayesian-formalization-fairfield-charman', r'likelihood ratios?'),
 ('bayesian-pt-attribution+bayesian-formalization-fairfield-charman:fairfield', r'Fairfield and Charman'),
 ('post-treatment-conditioning-definition', r'post[- ]treatment bias'),
 ('collider-bad-controls', r'collider (bias|variable)s?'),
 ('qca-causal-asymmetry', r'asymmetr\w*[^.]{0,80}(causa|QCA|outcome)|(causa\w*|QCA)[^.]{0,80}asymmetr\w*'),
 ('democratic-breakdown-integration', r'democratic (breakdown|backsliding)'),
 ('post-treatment-concrete-examples', r'post[- ]treatment[^.]{0,300}(delegat|legac|fixed effects|example)'),
]
gold = []
for cid, pat in P:
    rx = re.compile(pat, re.I)
    cand = []
    for f, t in docs.items():
        ms = list(rx.finditer(t))
        if cid.startswith('democratic') and not re.search(r'process[- ]tracing', t, re.I): continue
        if ms: cand.append((len(ms), f, ms[0]))
    cand.sort(key=lambda x: -x[0])
    print(cid, 'docs with match:', len(cand), [c[1] for c in cand[:3]])
    for i, (n, f, m) in enumerate(cand[:3]):
        gold.append({"id": f"{cid}#{i+1}", "criterion": cid, "doc": f, "text": m.group(0)[:140], "matches_in_doc": n})
json.dump(gold, open('gold.json', 'w', encoding='utf-8'), indent=1)
