"""LLM query expansion for evidence packs (MuGI / query2doc style), one batched call. Experimental.

For each pack query the model writes a few short pseudo-passages in the vocabulary a source passage that
answers it would use. Each query then becomes: the query repeated `repeat` times plus the passages (the
query-weighting MuGI uses for BM25). One call covers all queries, so the cost is one prompt plus about
n x words x queries of output. `estimate()` prints the budget without calling a model.

  llm(prompt) -> object with .text (director.directors.Response) or a plain string; injected, so tests and
  dry runs spend nothing. Nothing here runs a model unless a caller passes a real `llm`."""
from __future__ import annotations

import json
import re

from .packs import parse_json_obj  # noqa: F401  (re-exported for callers)

PROMPT = ("For each numbered search query below, write {n} short passages (about {words} words each) such as a "
          "paper, documentation page or expert answer would contain when it answers the query. Use the concrete "
          "technical terms, named methods, people and numbers that such a source would use, including terms the "
          "query does not state. Do not answer the task and do not add commentary. Output JSON only: "
          '{{"1": ["passage", ...], "2": [...]}}.\n\nQUERIES:\n{queries}')


def build_prompt(queries: dict, n: int = 3, words: int = 60) -> str:
    lines = "\n".join(f"{i}. {q}" for i, q in enumerate(queries.values(), 1))
    return PROMPT.format(n=n, words=words, queries=lines)


def estimate(queries: dict, n: int = 3, words: int = 60) -> dict:
    from .packs import est_tokens
    inp = est_tokens(build_prompt(queries, n, words))
    out = int(len(queries) * n * words * 1.35 * 1.1)
    return {"input": inp, "output": out, "total": inp + out, "queries": len(queries)}


def expand(llm, queries: dict, n: int = 3, words: int = 60, repeat: int = 3) -> tuple[dict, dict]:
    """Returns (expanded queries, record). On any parse failure the query is kept unexpanded."""
    res = llm(build_prompt(queries, n, words))
    text = getattr(res, "text", res)
    obj = parse_json_obj(text) or {}
    out, got = {}, 0
    for i, (name, q) in enumerate(queries.items(), 1):
        ps = obj.get(str(i)) or []
        ps = [str(p).strip() for p in ps if isinstance(p, str) and p.strip()][:n]
        got += bool(ps)
        out[name] = " ".join([q] * repeat + ps)
    return out, {"queries": len(queries), "expanded": got, "usage": getattr(res, "usage", None)}
