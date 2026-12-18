"""Chei API: citire din mediu sau din .env (doar variabila ceruta) si redactare.

Regula: o cheie nu apare in URL (se trimite in antetul Authorization), in loguri, in erori, in
rapoarte, in cache, in baze de date sau in git. `redact()` e plasa de siguranta: curata orice
text care ar putea purta o cheie, inclusiv valorile citite prin `get()`."""
from __future__ import annotations

import os
import re
from pathlib import Path

WATCHED_ENV = ("OPENALEX_API_KEY", "SEMANTIC_SCHOLAR_API_KEY", "EXA_API_KEY", "TAVILY_API_KEY")
_REGISTERED: set[str] = set()
_PATTERNS = [
    (re.compile(r"(?i)\b(api[_-]?key|apikey|access[_-]?token|token|secret)=([^&\s\"']+)"),
     r"\1=[redacted]"),
    (re.compile(r"(?i)\b(Bearer)\s+[A-Za-z0-9._~+/=-]{8,}"), r"\1 [redacted]"),
]
ROOT = Path(__file__).resolve().parent.parent


def _env_files() -> list[Path]:
    custom = os.environ.get("RENGINE_ENV_FILE")
    cands = [Path(custom)] if custom else []
    cands += [Path.cwd() / ".env", ROOT / ".env", ROOT.parent / ".env"]
    return [p for p in cands if p.is_file()]


def _from_file(name: str) -> str:
    for path in _env_files():
        try:
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip().removeprefix("export ").strip() == name:
                    return v.strip().strip("'\"")
        except OSError:
            continue
    return ""


def get(name: str) -> str:
    """Valoarea variabilei `name`: mediul castiga, apoi fisierul .env. Doar variabila ceruta se
    citeste din fisier; nimic nu se copiaza in os.environ."""
    if not name:
        return ""
    value = os.environ.get(name, "") or _from_file(name)
    if len(value) >= 8:
        _REGISTERED.add(value)
    return value


def redact(text):
    """Inlocuieste cheile cunoscute si tiparele de tip api_key=/Bearer in `text`."""
    if not text or not isinstance(text, str):
        return text
    for secret in {*_REGISTERED, *(os.environ.get(n, "") for n in WATCHED_ENV)}:
        if len(secret) >= 8:
            text = text.replace(secret, "[redacted]")
    for pat, rep in _PATTERNS:
        text = pat.sub(rep, text)
    return text
