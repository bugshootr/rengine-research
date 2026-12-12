"""Embeddings locale. Preferat: model2vec (static, fara GPU, multilingv). Fallback pur Python:
vectori lexicali cu hashing (cuvinte + trigrame de caractere), ca sa mearga si pe Termux.

Toate functiile lucreaza cu liste de float normalizate (L2), ca sa nu ceara numpy."""
from __future__ import annotations

import hashlib
import math
import os
import re
from array import array
from pathlib import Path

from .util import fold

DEFAULT_MODEL = "minishlab/potion-multilingual-128M"
MODELS_DIR = Path(__file__).resolve().parent.parent / ".models" / "hf"


def _l2(v: list[float]) -> list[float]:
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def cosine(a, b) -> float:
    return float(sum(x * y for x, y in zip(a, b)))


def sim_matrix(a: list[list[float]], b: list[list[float]] | None = None):
    """Matricea de cosinusuri (vectorii sunt deja normalizati). numpy daca exista."""
    b = a if b is None else b
    if not a or not b:
        return [[] for _ in a]
    try:
        import numpy as np
        return (np.asarray(a, dtype="float32") @ np.asarray(b, dtype="float32").T).tolist()
    except ImportError:
        return [[cosine(x, y) for y in b] for x in a]


def to_blob(v) -> bytes:
    return array("f", v).tobytes()


def from_blob(b: bytes) -> list[float]:
    a = array("f")
    a.frombytes(b)
    return list(a)


class LexicalEmbedder:
    name = "lexical-hash-512"
    dim = 512

    def _feats(self, text: str):
        t = fold(text)
        words = [w for w in re.findall(r"\w+", t) if len(w) > 2]
        for w in words:
            yield "w:" + w, 1.0
            # radacina grosiera: primele 6 litere (ajuta la forme flexionate ro/en)
            if len(w) > 6:
                yield "s:" + w[:6], 0.6
        for w1, w2 in zip(words, words[1:]):
            yield "b:" + w1 + "_" + w2, 0.7

    def encode(self, texts: list[str]) -> list[list[float]]:
        out = []
        for text in texts:
            v = [0.0] * self.dim
            for f, wt in self._feats(text or ""):
                h = int.from_bytes(hashlib.blake2b(f.encode(), digest_size=8).digest(), "little")
                v[h % self.dim] += wt if (h >> 63) & 1 else -wt
            out.append(_l2([math.copysign(math.log1p(abs(x)), x) for x in v]))
        return out


class Model2VecEmbedder:
    def __init__(self, model_name: str = DEFAULT_MODEL):
        os.environ.setdefault("HF_HOME", str(MODELS_DIR))
        os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
        os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
        from model2vec import StaticModel
        self.model = StaticModel.from_pretrained(model_name)
        self.name = "model2vec:" + model_name
        self.dim = None

    def encode(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        arr = self.model.encode([t or "" for t in texts])
        out = []
        for row in arr:
            out.append(_l2([float(x) for x in row]))
        return out


_CACHE: dict[str, object] = {}


def get_embedder(prefer: str = "auto"):
    """auto: model2vec daca e instalat si modelul exista local (sau se poate descarca),
    altfel lexical. 'lexical' forteaza fallback-ul (teste, Termux)."""
    key = prefer
    if key in _CACHE:
        return _CACHE[key]
    emb = None
    if prefer in ("auto", "model2vec"):
        try:
            from .net import enable_truststore
            enable_truststore()
            emb = Model2VecEmbedder()
        except Exception as e:  # lipsa pachet / model / retea
            if prefer == "model2vec":
                raise
            emb = None
            _CACHE["_error"] = str(e)
    if emb is None:
        emb = LexicalEmbedder()
    _CACHE[key] = emb
    return emb


class EmbeddingIndex:
    """Cache de embeddings per sursa, salvat in DB (tabela embeddings)."""

    def __init__(self, store, embedder):
        self.store, self.emb = store, embedder
        self.mem: dict[tuple[int, str], list[float]] = {}

    def get(self, items: list[tuple[int, str, str]]) -> dict[int, list[float]]:
        """items: (source_id, kind, text) -> {source_id: vec}"""
        from .util import sha256_text
        res, todo = {}, []
        for sid, kind, text in items:
            k = (sid, kind)
            sha = sha256_text(text)[:16]
            if k in self.mem and self.mem[k][0] == sha:
                res[sid] = self.mem[k][1]
                continue
            row = self.store.one("SELECT sha, vec FROM embeddings WHERE source_id=? AND model=? "
                                 "AND kind=?", (sid, self.emb.name, kind))
            if row and row["sha"] == sha:
                v = from_blob(row["vec"])
                self.mem[k] = (sha, v)
                res[sid] = v
            else:
                todo.append((sid, kind, text, sha))
        for i in range(0, len(todo), 256):
            chunk = todo[i:i + 256]
            vecs = self.emb.encode([t for _, _, t, _ in chunk])
            for (sid, kind, _, sha), v in zip(chunk, vecs):
                self.store.x("INSERT OR REPLACE INTO embeddings VALUES(?,?,?,?,?)",
                             (sid, self.emb.name, kind, sha, to_blob(v)))
                self.mem[(sid, kind)] = (sha, v)
                res[sid] = v
        return res

    def encode(self, texts: list[str]) -> list[list[float]]:
        return self.emb.encode(texts)
