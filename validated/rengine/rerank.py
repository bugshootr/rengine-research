"""Reranker semantic local (cross-encoder, CPU, fara internet dupa prima descarcare).

Rol: DOAR ordonare. Scorul decide in ce ordine vede LLM-ul sursele la screening (cele mai
probabil utile primele) si se pastreaza in run_sources.rerank pentru rapoarte. Nu elimina
nimic: recall-ul lui ca filtru nu e validat (bench/out_v3/rerank.md).

Necesita pachetul fastembed (Windows/Linux). Pe Android/Termux lipseste -> se sare peste,
iar ordinea ramane dupa relevanta pe embeddings."""
from __future__ import annotations

import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "Xenova/ms-marco-MiniLM-L-12-v2"     # 0,12 GB, Apache-2.0, AUC 0,84 la calibrare


def cache_dir(cfg: dict) -> str:
    c = cfg.get("rerank", {}).get("cache_dir") or ""
    if c:
        return c
    shared = ROOT.parent / "rerank-models"          # unde l-a descarcat benchmark-ul
    return str(shared if shared.exists() else ROOT / "models" / "rerank")


def load(cfg: dict):
    """Encoderul sau None (fastembed lipsa / dezactivat / eroare la incarcare)."""
    rc = cfg.get("rerank", {})
    if str(rc.get("enabled", "auto")).lower() in ("false", "off", "no", "0"):
        return None
    try:
        try:
            import truststore                       # certificatele sistemului (filtrul local)
            truststore.inject_into_ssl()
        except ImportError:
            pass
        from fastembed.rerank.cross_encoder import TextCrossEncoder
    except ImportError:
        return None
    try:
        return TextCrossEncoder(rc.get("model") or DEFAULT_MODEL, cache_dir=cache_dir(cfg))
    except Exception:
        return None


def passages_for(text: str, title: str, query_vec, encode, k: int = 5, size: int = 150) -> list:
    """Inceputul + cele mai apropiate k pasaje de obiectiv (limita de tokeni a modelului:
    ~512, deci pasaje de ~150 de cuvinte)."""
    from .embed import cosine
    words = (text or "").split()
    lead = f"{title or ''}. {' '.join(words[:size])}".strip()
    chunks = [" ".join(words[i:i + size]) for i in range(size, min(len(words), 6000), size - 30)]
    if chunks:
        vecs = encode(chunks)
        chunks = [c for _, c in sorted(zip((cosine(v, query_vec) for v in vecs), chunks),
                                       key=lambda x: -x[0])[:k]]
    return [lead] + chunks


def rerank_run(store, cfg: dict, run_id: int, encode, candidates: list, log=print) -> dict:
    """Calculeaza scorul pentru candidatii fara scor; intoarce statistici."""
    todo = [r for r in candidates if r["rerank"] is None]
    if not todo:
        return {"scored": 0, "skipped": "deja calculat"}
    enc = load(cfg)
    if enc is None:
        return {"scored": 0, "skipped": "reranker indisponibil (fastembed lipsa sau oprit)"}
    objective = store.run(run_id)["objective"]
    qv = encode([objective])[0]
    t0, pairs = time.time(), 0
    for i, r in enumerate(todo, 1):
        ps = passages_for(r["text"], r["title"], qv, encode)
        s = max(enc.rerank(objective, ps, batch_size=16))
        pairs += len(ps)
        store.x("UPDATE run_sources SET rerank=? WHERE run_id=? AND source_id=?",
                (float(s), run_id, r["source_id"]))
        if i % 100 == 0:
            store.commit()
            log(f"  reranker {i}/{len(todo)}")
    store.commit()
    return {"scored": len(todo), "pairs": pairs, "seconds": round(time.time() - t0)}
