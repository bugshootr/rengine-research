"""Auditul respingerilor automate: esantion stratificat pe motive, revizuit de tine (CSV)
sau de un LLM; erorile de respingere pot readuce sursele in cercetare."""
from __future__ import annotations

import csv
import random
from collections import defaultdict
from pathlib import Path

from .util import now_iso


def sample(store, run_id: int, n: int = 30, seed: int | None = None, encode=None) -> list[dict]:
    """Esantion stratificat. Extrasul aratat evaluatorului = pasajele cele mai relevante
    pentru obiectiv (nu inceputul paginii), ca respingerea sa fie judecata pe continutul
    care conteaza."""
    rows = store.q("SELECT sc.source_id, sc.stage, sc.reason, sc.value, s.title, s.url, "
                   "(SELECT text FROM documents d WHERE d.source_id=s.id) AS text, "
                   "(SELECT snippet FROM raw_results r WHERE r.source_id=s.id ORDER BY "
                   " length(snippet) DESC LIMIT 1) AS snip "
                   "FROM screening sc JOIN sources s ON s.id=sc.source_id "
                   "WHERE sc.run_id=? AND sc.decision='reject'", (run_id,))
    by_reason = defaultdict(list)
    for r in rows:
        by_reason[r["reason"].split(":")[0]].append(r)
    if not rows:
        return []
    rnd = random.Random(seed if seed is not None else run_id)
    # stratificat: fiecare motiv primeste o cota proportionala, minim 2
    total = len(rows)
    shuffled = {r: rnd.sample(lst, len(lst)) for r, lst in by_reason.items()}
    # intai minimum 2 din fiecare motiv, apoi restul proportional cu frecventa motivului
    picked = [x for lst in shuffled.values() for x in lst[:2]]
    room = max(0, n - len(picked))
    for reason, lst in shuffled.items():
        extra = round(room * len(lst) / total)
        picked += lst[2:2 + extra]
    if encode is None:
        from .embed import EmbeddingIndex, get_embedder
        encode = EmbeddingIndex(store, get_embedder("auto")).encode
    from .llm import relevant_excerpt
    run = store.run(run_id)
    qv = encode([run["objective"]] + [x["label"] for x in store.subdirections(run_id)])
    out = []
    for r in picked:
        r = dict(r)
        if r["text"] and len(r["text"]) > 600:
            r["text"] = relevant_excerpt(r["text"], r["title"], qv, encode, 600)
        store.x("INSERT OR IGNORE INTO audit(run_id, source_id, stage, reason, sampled_at) "
                "VALUES(?,?,?,?,?)", (run_id, r["source_id"], r["stage"], r["reason"], now_iso()))
        out.append(r)
    store.commit()
    return out


def write_sheet(items: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["source_id", "stage", "reason", "value", "title", "url", "excerpt",
                    "verdict (correct / false_reject / unsure)", "note"])
        for r in items:
            w.writerow([r["source_id"], r["stage"], r["reason"],
                        "" if r["value"] is None else round(r["value"], 3), r["title"], r["url"],
                        (r["text"] or r["snip"] or "")[:700].replace("\n", " "), "", ""])


def import_sheet(store, run_id: int, path: Path, readmit: bool = True) -> dict:
    stats = defaultdict(int)
    with open(path, newline="", encoding="utf-8-sig") as f:
        rd = csv.reader(f)
        next(rd, None)
        for row in rd:
            if len(row) < 8 or not row[0].strip().isdigit():
                continue
            sid, stage, verdict = int(row[0]), row[1], row[7].strip().lower()
            note = row[8] if len(row) > 8 else ""
            if verdict not in ("correct", "false_reject", "unsure"):
                stats["fara_verdict"] += 1
                continue
            store.x("UPDATE audit SET verdict=?, note=?, reviewed_at=? WHERE run_id=? AND "
                    "source_id=? AND stage=?", (verdict, note, now_iso(), run_id, sid, stage))
            stats[verdict] += 1
            if verdict == "false_reject" and readmit:
                store.x("UPDATE screening SET override='keep' WHERE run_id=? AND source_id=? AND "
                        "stage=?", (run_id, sid, stage))
                stats["readmise"] += 1
    store.commit()
    return dict(stats)


def report(store, run_id: int) -> list[dict]:
    rows = store.q("SELECT reason, verdict, COUNT(*) n FROM audit WHERE run_id=? GROUP BY "
                   "reason, verdict", (run_id,))
    agg = defaultdict(lambda: {"sampled": 0, "correct": 0, "false_reject": 0, "unsure": 0,
                               "pending": 0})
    for r in rows:
        a = agg[r["reason"].split(":")[0]]
        a["sampled"] += r["n"]
        a[r["verdict"] or "pending"] += r["n"]
    out = []
    for reason, a in sorted(agg.items()):
        reviewed = a["correct"] + a["false_reject"]
        a["false_reject_rate"] = round(a["false_reject"] / reviewed, 3) if reviewed else None
        out.append({"reason": reason, **a})
    return out
