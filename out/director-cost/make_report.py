import json
r = json.load(open("analysis.json")); S = r["summary"]; pp = {p["program"]: p for p in r["per_program"]}
o = []
o.append("| turn | modeled input tok | of which history | modeled output tok | cum modeled tok | code chars | queries | providers | URLs first seen | docs found so far (of %d) |" % r["corpus_files"])
o.append("|---|---|---|---|---|---|---|---|---|---|")
for t in r["per_turn_model"]:
    p = pp.get(t["turn"], {}); d = r["docs_found_by_turn"].get(str(t["turn"]), {})
    o.append(f"| {t['turn']} | {round(t['input'])} | {round(t['history'])} | {round(t['output'])} | {round(t['cum'])} | {p.get('code_chars','')} | {p.get('queries','')} | {', '.join(f'{k}:{v}' for k,v in (p.get('providers') or {}).items())} | {p.get('new_unique_urls_first_seen','')} | {d.get('docs_found','')} |")
tab1 = "\n".join(o)
c = S["components"]; o = ["| component | tokens | share of reported 507,084 |", "|---|---|---|"]
for k, v in c.items(): o.append(f"| {k} | {v['tokens']:,} | {v['share_of_reported']*100:.0f}% |")
tab2 = "\n".join(o)
o = ["| criterion | doc | first found at program | provider | modeled cum tokens | finders |", "|---|---|---|---|---|---|"]
for g in r["gold_docs"]: o.append(f"| {g['criterion'][:42]} | {g['doc']} | {g['first_program'] if g['first_program'] is not None else 'not found by logged calls'} | {g['first_provider'] or ''} | {g['cum_tokens_at_find'] if g['cum_tokens_at_find'] is not None else ''} | {g['n_finders']} |")
tab3 = "\n".join(o)
o = ["| plan | corpus docs discovered (of 186) | gold docs (of 21) |", "|---|---|---|"]
for k, v in r["counterfactuals"].items(): o.append(f"| {k}{' ('+str(v['queries_dropped'])+' queries dropped)' if 'queries_dropped' in v else ''} | {v['docs']} | {v['gold_docs']} |")
tab4 = "\n".join(o)
o = ["| provider | corpus docs found | found only by this provider | gold docs |", "|---|---|---|---|"]
for k, v in r["by_provider"].items(): o.append(f"| {k} | {v['docs_found']} | {v['unique_only_this_provider']} | {v['gold_docs']} |")
tab5 = "\n".join(o)
o = ["| variant (model only) | modeled tokens | vs model baseline |", "|---|---|---|"]
for k, v in S["what_if_modeled_only"].items(): o.append(f"| {k} | {v['modeled_tokens']:,} | {v['vs_baseline']*100:+.0f}% |")
tab6 = "\n".join(o)
y = r["yield_docs_found_by_token_share"]
open("REPORT.tables.md", "w").write("\n\n".join(["## TABLE1\n" + tab1, "## TABLE2\n" + tab2, "## TABLE3\n" + tab3, "## TABLE4\n" + tab4, "## TABLE5\n" + tab5, "## TABLE6\n" + tab6, f"yield {y}"]))
print(open("REPORT.tables.md").read())
