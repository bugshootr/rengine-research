"""Linia de comanda pentru motorul de research (v2). Comenzile v1 (run, copy, queries-prompt)
raman neschimbate si sunt tratate de rengine.legacy."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from . import __version__
from .config import apply_overrides, load_profile
from .keepall import ORDERS, parse_budget
from .util import log

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "research.db"
DEFAULT_OUT = ROOT / "out" / "deep"


def _store(a):
    from .store import Store
    return Store(a.db)


def _cfg_for_run(store, run_id: int) -> dict:
    run = store.run(run_id)
    if not run:
        raise SystemExit(f"Cercetarea #{run_id} nu exista in {store.path}")
    return json.loads(run["config"])


def _embedder(name: str):
    from .embed import get_embedder
    return get_embedder(name)


def rescore(store, cfg, run_id, embedder) -> dict:
    from .coverage import compute
    from .embed import EmbeddingIndex
    from .score import Scorer
    from .screen import origin_groups
    from .select import select
    idx = EmbeddingIndex(store, embedder)
    groups = origin_groups(store, run_id)
    Scorer(cfg, store, run_id, groups).run()
    sel = select(cfg, store, run_id, idx, groups)
    it = store.run(run_id)["iteration"] or 1
    cov = compute(cfg, store, run_id, it, idx, groups)
    return {"selected": sel.get("selected"), "coverage": f"{cov['covered']}/{cov['cells']}"}


def do_export(store, cfg, run_id, out_base: Path, what: str, embedder_name: str,
              question: str = "", with_texts: bool = False) -> Path:
    from .export import export_chatgpt, export_claude, export_github, run_dir
    out = run_dir(out_base, store, run_id)
    if what in ("all", "github"):
        export_github(store, cfg, run_id, out / "github", embedder_name, with_texts)
    if what in ("all", "chatgpt"):
        ps = export_chatgpt(store, cfg, run_id, out / "chatgpt", question)
        log(f"  ChatGPT: {len(ps)} parti")
    if what in ("all", "claude"):
        ps = export_claude(store, cfg, run_id, out / "claude")
        log(f"  Claude: {len(ps)} loturi")
    log(f"Export in: {out}")
    return out


# ----------------------------------------------------------------------------------------------
def cmd_deep(a):
    from .engine import Engine
    cfg = load_profile(a.profile)
    over = {"targets.raw_results": a.raw_target, "budget.max_queries": a.max_queries,
            "budget.max_minutes": a.max_minutes, "budget.max_iterations": a.max_iterations,
            "targets.min_retained": a.min_retained,
            "select.review_budget": a.review_budget, "select.order": a.order, "plan.lang": a.lang,
            "sources.searxng_url": a.searx, "sources.searxng_delay": a.delay}
    if a.sources:
        over["sources.enabled"] = [s.strip() for s in a.sources.split(",") if s.strip()]
    if a.reddit_first:
        over["plan.reddit_first"] = True
    cfg = apply_overrides(cfg, over)
    if a.mix:
        from .plan import parse_mix
        cfg["mix"] = parse_mix(a.mix)
    store = _store(a)
    emb = _embedder(a.embeddings)
    eng = Engine(store, cfg, embedder=emb)
    if "searxng" in eng.sources:
        err = eng.sources["searxng"].check()
        if err:
            log(f"ATENTIE: {err}. Continui fara SearXNG.")
            eng.sources.pop("searxng")
    if not eng.sources and not a.import_files:
        raise SystemExit("Nicio sursa disponibila (porneste SearXNG sau foloseste --import).")
    run_id = eng.start(a.topic, a.objective or "", a.project, a.subtopic, a.plan,
                       a.import_files, reuse=not a.no_reuse)
    if not a.no_export:
        do_export(store, cfg, run_id, Path(a.out), "all", emb.name, a.objective or "")
    from .llm import VALIDATION_TEXT, validation_status
    v = validation_status(store, cfg, run_id)
    if not v["final"]:
        print(f"\n{VALIDATION_TEXT[v['state']]}\n  pas urmator: research.py llm-export {run_id} "
              f"--task review")
    store.close()


def cmd_resume(a):
    from .engine import Engine
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    emb = _embedder(a.embeddings)
    eng = Engine(store, cfg, embedder=emb)
    if "searxng" in eng.sources and eng.sources["searxng"].check():
        eng.sources.pop("searxng")
    eng.resume(a.run_id)
    if not a.no_export:
        do_export(store, cfg, a.run_id, Path(a.out), "all", emb.name)
    store.close()


def cmd_status(a):
    store = _store(a)
    if a.run_id:
        from .export import funnel
        from .engine import STOP_TEXT
        run = store.run(a.run_id)
        if not run:
            raise SystemExit("Nu exista.")
        print(f"#{run['id']} {run['topic']}\n  stare: {run['status']} / faza {run['phase']} / "
              f"iteratia {run['iteration']}\n  {STOP_TEXT.get(run['stop_reason'], run['stop_reason'] or '')}")
        print(json.dumps(funnel(store, a.run_id), ensure_ascii=False, indent=1))
        from .llm import VALIDATION_TEXT, validation_status
        v = validation_status(store, _cfg_for_run(store, a.run_id), a.run_id)
        print(f"  validare: {VALIDATION_TEXT[v['state']]}")
        from .keepall import state_counts
        print("  stari surse:", json.dumps(state_counts(store, a.run_id)))
        from .discovery import report_lines
        for line in report_lines(store, a.run_id):
            print("  " + line)
        from .ratelimit import Cooldowns
        pauses = Cooldowns(_cfg_for_run(store, a.run_id)).active()
        print("  pauze comune active: " + (", ".join(
            f"{k} inca {v / 60:.0f} min" for k, v in pauses.items()) or "-"))
    else:
        for r in store.q("SELECT r.id, p.name, r.topic, r.status, r.stop_reason, r.complete, "
                         "r.started FROM runs r JOIN projects p ON p.id=r.project_id "
                         "ORDER BY r.id DESC LIMIT 30"):
            print(f"#{r['id']:3} [{r['name']}] {r['status']:11} "
                  f"{'FINALIZATA' if r['complete'] else (r['stop_reason'] or ''):20} "
                  f"{r['started'][:16]}  {r['topic'][:60]}")
    store.close()


def cmd_import(a):
    from .importer import import_file
    store = _store(a)
    mapping = dict(m.split("=", 1) for m in a.map or [])
    st = import_file(store, a.file, label=a.label or "", fmt=a.format, mapping=mapping,
                     run_id=a.run)
    print(json.dumps({k: v for k, v in st.items() if k != "errors"}, ensure_ascii=False))
    if a.run:
        print(f"Atasat la cercetarea #{a.run}. Ruleaza `resume {a.run}` ca sa fie analizat.")
    store.close()


def cmd_audit(a):
    from . import audit
    store = _store(a)
    out = Path(a.out) / f"audit_run{a.run_id}.csv"
    if a.action == "sample":
        items = audit.sample(store, a.run_id, a.n)
        audit.write_sheet(items, out)
        print(f"{len(items)} respingeri esantionate -> {out}\nCompleteaza coloana verdict "
              f"(correct / false_reject / unsure), apoi: audit import {a.run_id} \"{out}\"")
    elif a.action == "import":
        st = audit.import_sheet(store, a.run_id, Path(a.file or out), readmit=not a.no_readmit)
        print(json.dumps(st, ensure_ascii=False))
        if st.get("readmise"):
            cfg = _cfg_for_run(store, a.run_id)
            print("Re-scor dupa readmitere:", rescore(store, cfg, a.run_id,
                                                     _embedder(a.embeddings)))
    else:
        for r in audit.report(store, a.run_id):
            print(r)
    store.close()


def cmd_llm_export(a):
    from . import llm
    from .export import run_dir
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    out = run_dir(Path(a.out), store, a.run_id) / "llm"
    if a.task == "screen":
        paths = llm.export_screen(store, cfg, a.run_id, out, a.top)
    elif a.task == "review":
        paths = llm.export_review(store, cfg, a.run_id, out, a.top)
    else:
        paths = llm.export_synthesis(store, cfg, a.run_id, out)
    print(f"{len(paths)} loturi in {out}\nLipeste fiecare lot in ChatGPT/Claude, salveaza "
          f"raspunsul (ex. {a.task}_01.answer.md) si ruleaza: llm-import {a.run_id} <fisiere>")
    store.close()


def drop_old_synthesis(store, run_id: int, old_max_id: int, old_event: int) -> None:
    """Sinteza noua inlocuieste concluziile vechi (altfel s-ar aduna la fiecare runda)."""
    store.x("DELETE FROM conclusion_support WHERE conclusion_id IN (SELECT id FROM conclusions "
            "WHERE run_id=? AND id<=?)", (run_id, old_max_id))
    store.x("DELETE FROM conclusions WHERE run_id=? AND id<=?", (run_id, old_max_id))
    store.x("DELETE FROM events WHERE run_id=? AND kind='llm_limitation' AND rowid<=?",
            (run_id, old_event))
    store.commit()


def cmd_discover(a):
    """Reia doar descoperirea (implicit video) si extragerea, fara LLM."""
    from .discovery import report_lines
    from .engine import Engine
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    eng = Engine(store, cfg, embedder=_embedder(a.embeddings))
    names = {s.strip() for s in a.providers.split(",") if s.strip()}
    it = store.run(a.run_id)["iteration"] or 1
    eng.run_queries(a.run_id, it, providers=names)
    eng.process(a.run_id, it)
    for line in report_lines(store, a.run_id):
        print(line)
    store.close()


def cmd_llm_run(a):
    """Evaluare LLM automata prin Codex CLI (ChatGPT) sau Claude Code CLI (Claude)."""
    from . import keepall, llm
    from .export import run_dir
    from .llm_cli import CLIError, CLIProvider, run_files
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    via = a.via or cfg.get("llm", {}).get("via") or ""
    try:
        prov = CLIProvider(via, cfg, a.model, a.timeout)
        print(f"LLM: {via} ({prov.exe})" + (f", model {prov.model}" if prov.model else ""))
        if a.check:
            print("test:", prov.check())
            store.close()
            return
        out = run_dir(Path(a.out), store, a.run_id) / "llm"
        keep = keepall.enabled(cfg)
        if keep:
            chosen = dict(keepall.settings(cfg))
            if a.review_budget is not None:
                chosen["review_budget"] = a.review_budget
            if a.order:
                chosen["order"] = a.order
            cfg["select"] = chosen
            store.x("UPDATE runs SET config=? WHERE id=?",
                    (json.dumps(cfg, ensure_ascii=False), a.run_id))
            store.commit()
            # fiecare runda are dosarul ei: un raspuns vechi nu poate fi reimportat ca nou
            n = 1
            while (out / f"round_{n:02d}").exists():
                n += 1
            out = out / f"round_{n:02d}"
        tasks = ["screen", "review", "synthesis"] if a.task == "all" else [a.task]
        from .embed import EmbeddingIndex
        emb = _embedder(a.embeddings)
        encode = EmbeddingIndex(store, emb).encode
        for task in tasks:
            before, t0 = dict(prov.usage), time.time()
            if keep and task == "review":
                from .rerank import rerank_run
                print("Reranker (doar ordonare):", rerank_run(
                    store, cfg, a.run_id, encode, llm.screen_candidates(store, a.run_id)))
                rescore(store, cfg, a.run_id, emb)
            if task == "screen":
                from .rerank import rerank_run
                print("Reranker (doar ordonare):", rerank_run(
                    store, cfg, a.run_id, encode, llm.screen_candidates(store, a.run_id)))
                paths = llm.export_screen(store, cfg, a.run_id, out, a.screen_top, encode)
                imp = lambda t: llm.import_screen(store, a.run_id, t)
            elif task == "review":
                done_before = len(keepall.reviewed_ids(store, a.run_id))
                paths = llm.export_review(store, cfg, a.run_id, out, a.top, encode)
                imp = lambda t: llm.import_review(store, a.run_id, t)
            else:
                paths = llm.export_synthesis(store, cfg, a.run_id, out)
                imp = lambda t: llm.import_synthesis(store, a.run_id, t)
            print(f"{task}: {len(paths)} loturi")
            old_max = store.one("SELECT COALESCE(MAX(id), 0) n FROM conclusions WHERE run_id=?",
                                (a.run_id,))["n"]
            old_lim = store.one("SELECT COALESCE(MAX(rowid), 0) n FROM events")["n"]
            results = run_files(prov, paths, imp)
            if keep and task == "synthesis":
                if paths and not any("failed" in r for r in results) and \
                        sum(r.get("conclusions", 0) for r in results):
                    drop_old_synthesis(store, a.run_id, old_max, old_lim)
            if keep:
                used = {k: round(prov.usage[k] - before.get(k, 0), 1) for k in prov.usage}
                used.update(task=task, batches=len(paths), wall_seconds=round(time.time() - t0),
                            failed_batches=sum("failed" in r for r in results))
                if task == "review":
                    used["sources_reviewed"] = len(keepall.reviewed_ids(store, a.run_id)) - done_before
                store.event(a.run_id, "llm_round", used)
                store.commit()
            if task in ("screen", "review"):
                print("Re-scor si re-selectie:", rescore(store, cfg, a.run_id, emb))
    except (CLIError, ValueError) as e:
        print("EROARE:", e)
        store.close()
        raise SystemExit(2)
    u = prov.usage
    print(f"Consum: {u['calls']} apeluri, {u['input_tokens']} tokeni intrare "
          f"({u['cached_input_tokens']} din cache), {u['output_tokens']} iesire, "
          f"{u['seconds']:.0f}s")
    store.x("INSERT OR REPLACE INTO meta VALUES(?, ?)",
            (f"llm_usage_{a.run_id}_{via}", json.dumps(u)))
    store.commit()
    from .llm import VALIDATION_TEXT, validation_status
    print(VALIDATION_TEXT[validation_status(store, cfg, a.run_id)["state"]])
    store.close()


def cmd_llm_import(a):
    from . import llm
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    for f in a.files:
        text = Path(f).read_text(encoding="utf-8-sig")
        task = a.task or llm.detect_task(text)
        st = {"screen": llm.import_screen, "review": llm.import_review,
              "synthesis": llm.import_synthesis}[task](store, a.run_id, text)
        errs = st.pop("errors")
        print(f"{f} ({task}): {json.dumps(st, ensure_ascii=False)}")
        for e in errs[:20]:
            print("   ! " + e)
    print("Re-scor cu evaluarea LLM:", rescore(store, cfg, a.run_id, _embedder(a.embeddings)))
    store.close()


def cmd_export(a):
    store = _store(a)
    cfg = _cfg_for_run(store, a.run_id)
    do_export(store, cfg, a.run_id, Path(a.out), a.to, _embedder(a.embeddings).name,
              a.question or "", a.with_texts)
    store.close()


def cmd_plan_prompt(a):
    from .plan import plan_prompt
    print(plan_prompt(a.topic, a.objective or a.topic, a.n))


def main(argv=None) -> None:
    p = argparse.ArgumentParser(
        prog="research.py",
        description=f"Motor de research aprofundat v{__version__}. Comenzile v1 (run, copy, "
                    "queries-prompt) functioneaza ca inainte.")
    p.add_argument("--db", default=str(DEFAULT_DB), help="baza de date (implicit research.db)")
    p.add_argument("--out", default=str(DEFAULT_OUT), help="folderul exporturilor")
    p.add_argument("--embeddings", default="auto", choices=["auto", "model2vec", "lexical"])
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("deep", help="cercetare aprofundata iterativa")
    d.add_argument("topic")
    d.add_argument("--objective", help="intrebarea/obiectivul (implicit = tema)")
    d.add_argument("--project", default="default")
    d.add_argument("--profile", default="default", help="nume din rengine/profiles sau cale .toml")
    d.add_argument("--raw-target", type=int, help="tinta de rezultate brute (implicit 500)")
    d.add_argument("--max-queries", type=int)
    d.add_argument("--max-minutes", type=float)
    d.add_argument("--max-iterations", type=int)
    d.add_argument("--min-retained", type=int)
    d.add_argument("--review-budget", type=parse_budget, help="numar sau 'all'")
    d.add_argument("--order", choices=list(ORDERS))
    d.add_argument("--subtopic", action="append", help="subdirectie data de tine (repetabil)")
    d.add_argument("--plan", help="plan JSON (de la plan-prompt + ChatGPT/Claude)")
    d.add_argument("--import", dest="import_files", action="append",
                   help="dataset JSON/JSONL/CSV de importat (repetabil)")
    d.add_argument("--sources", help="ex. searxng,academic,agentreach")
    d.add_argument("--lang", choices=["en", "ro"])
    d.add_argument("--searx", help="URL SearXNG (implicit http://localhost:8888)")
    d.add_argument("--delay", type=float, help="secunde intre query-uri SearXNG")
    d.add_argument("--reddit-first", action="store_true",
                   help="faza Reddit inainte de celelalte surse; ghideaza, dar nu inlocuieste, "
                        "cautarile independente")
    d.add_argument("--mix", help="proportia bugetului de cautari pe grupuri, ex. "
                                 "reddit=2,web=1,academic=1 (grupuri: reddit, web, academic, "
                                 "video, code; 0 = oprit)")
    d.add_argument("--no-reuse", action="store_true")
    d.add_argument("--no-export", action="store_true")
    d.set_defaults(func=cmd_deep)

    r = sub.add_parser("resume", help="reia o cercetare intrerupta sau oprita")
    r.add_argument("run_id", type=int)
    r.add_argument("--no-export", action="store_true")
    r.set_defaults(func=cmd_resume)

    dv = sub.add_parser("discover", help="reia cautarile in asteptare si extragerea (fara LLM)")
    dv.add_argument("run_id", type=int)
    dv.add_argument("--providers", default="agentreach:youtube,searxng:videos")
    dv.set_defaults(func=cmd_discover)

    s = sub.add_parser("status", help="lista cercetarilor sau detaliile uneia")
    s.add_argument("run_id", type=int, nargs="?")
    s.set_defaults(func=cmd_status)

    i = sub.add_parser("import", help="importa un dataset extern (JSON/JSONL/CSV)")
    i.add_argument("file")
    i.add_argument("--run", type=int, help="ataseaza la o cercetare")
    i.add_argument("--label")
    i.add_argument("--format", default="auto", choices=["auto", "json", "jsonl", "csv"])
    i.add_argument("--map", action="append", help="camp=coloana, ex. text=body (repetabil)")
    i.set_defaults(func=cmd_import)

    au = sub.add_parser("audit", help="auditul respingerilor automate")
    au.add_argument("action", choices=["sample", "import", "report"])
    au.add_argument("run_id", type=int)
    au.add_argument("file", nargs="?")
    au.add_argument("--n", type=int, default=30)
    au.add_argument("--no-readmit", action="store_true")
    au.set_defaults(func=cmd_audit)

    le = sub.add_parser("llm-export", help="loturi pentru evaluare in ChatGPT/Claude")
    le.add_argument("run_id", type=int)
    le.add_argument("--task", choices=["screen", "review", "synthesis"], default="review")
    le.add_argument("--top", type=int)
    le.set_defaults(func=cmd_llm_export)

    li = sub.add_parser("llm-import", help="importa raspunsurile JSON ale LLM-ului")
    li.add_argument("run_id", type=int)
    li.add_argument("files", nargs="+")
    li.add_argument("--task", choices=["screen", "review", "synthesis"])
    li.set_defaults(func=cmd_llm_import)

    lr = sub.add_parser("llm-run", help="evaluare LLM automata prin Codex sau Claude Code")
    lr.add_argument("run_id", type=int)
    lr.add_argument("--via", choices=["codex", "claude"],
                    help="codex = abonamentul ChatGPT, claude = abonamentul Claude")
    lr.add_argument("--task", choices=["screen", "review", "synthesis", "all"], default="all",
                    help="all = screening -> evaluare aprofundata -> sinteza")
    lr.add_argument("--top", type=int, help="cate surse selectate primesc evaluarea aprofundata")
    lr.add_argument("--review-budget", type=parse_budget,
                    help="cate surse in asteptare se evalueaza in aceasta rulare; numar sau 'all'")
    lr.add_argument("--order", choices=list(ORDERS), help="ordinea de evaluare")
    lr.add_argument("--screen-top", type=int, help="cate surse primesc screeningul")
    lr.add_argument("--model")
    lr.add_argument("--timeout", type=int, default=1200, help="secunde per lot")
    lr.add_argument("--check", action="store_true", help="doar testeaza CLI-ul")
    lr.set_defaults(func=cmd_llm_run)

    e = sub.add_parser("export", help="export ChatGPT / Claude / GitHub")
    e.add_argument("run_id", type=int)
    e.add_argument("--to", default="all", choices=["all", "github", "chatgpt", "claude"])
    e.add_argument("--question")
    e.add_argument("--with-texts", action="store_true", help="include textele complete")
    e.set_defaults(func=cmd_export)

    pp = sub.add_parser("plan-prompt", help="prompt pentru un plan de subdirectii de la un LLM")
    pp.add_argument("topic")
    pp.add_argument("--objective")
    pp.add_argument("-n", type=int, default=8)
    pp.set_defaults(func=cmd_plan_prompt)

    a = p.parse_args(argv)
    a.func(a)
