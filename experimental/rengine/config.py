"""Profiluri de configurare (TOML, stdlib tomllib). Un profil poate mosteni altul."""
from __future__ import annotations

import copy
import json
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    tomllib = None

PROFILE_DIR = Path(__file__).parent / "profiles"
CRITERIA = ["relevance", "depth", "evidence", "expertise", "unique", "independence", "recency"]


def deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _read(path: Path) -> dict:
    if tomllib is None:
        raise SystemExit("Profilurile TOML cer Python 3.11+.")
    with open(path, "rb") as f:
        return tomllib.load(f)


def load_profile(name_or_path: str | None = None) -> dict:
    """'default', un nume din rengine/profiles sau o cale catre un .toml."""
    name_or_path = name_or_path or "default"
    p = Path(name_or_path)
    if not p.suffix:
        p = PROFILE_DIR / f"{name_or_path}.toml"
    if not p.exists():
        raise SystemExit(f"Profil inexistent: {p}")
    data = _read(p)
    parent = data.pop("extends", None)
    if parent is None and p.resolve() != (PROFILE_DIR / "default.toml").resolve():
        parent = "default"
    if parent:
        data = deep_merge(load_profile(parent), data)
    data.setdefault("_profile", str(p))
    validate(data)
    return data


def validate(cfg: dict) -> None:
    w = cfg.get("weights", {})
    for c in CRITERIA:
        if c not in w:
            raise SystemExit(f"Profil invalid: lipseste weights.{c}")
        if float(w[c]) < 0:
            raise SystemExit(f"Profil invalid: weights.{c} negativ")
    for t, ov in (w.get("by_type") or {}).items():
        for c in ov:
            if c not in CRITERIA:
                raise SystemExit(f"Profil invalid: weights.by_type.{t}.{c} nu e criteriu")
    for axis, crit in cfg.get("axes", {}).items():
        for c in crit:
            if c not in CRITERIA:
                raise SystemExit(f"Profil invalid: axes.{axis} contine {c}")
    validate_director(cfg)


def validate_director(cfg: dict) -> None:
    d = cfg.get("director")
    if d is None:
        return
    if d.get("mode", "programmatic") not in ("programmatic", "hybrid", "agentic"):
        raise SystemExit("Profil invalid: director.mode trebuie sa fie programmatic, hybrid sau agentic")
    if d.get("kind", "scripted") not in ("scripted", "expansion", "random", "replay", "llm"):
        raise SystemExit("Profil invalid: director.kind necunoscut")
    for k in ("every_queries", "agentic_batch", "max_queries_per_directive"):
        if int(d.get(k, 1)) < 1:
            raise SystemExit(f"Profil invalid: director.{k} trebuie sa fie >= 1")


def weights_for(cfg: dict, source_type: str) -> dict[str, float]:
    """Ponderile pentru un tip de sursa, normalizate la suma 100."""
    w = {c: float(cfg["weights"][c]) for c in CRITERIA}
    w.update({c: float(v) for c, v in
              (cfg["weights"].get("by_type", {}).get(source_type) or {}).items()})
    total = sum(w.values()) or 1.0
    return {c: 100.0 * v / total for c, v in w.items()}


def apply_overrides(cfg: dict, overrides: dict) -> dict:
    """Suprascrieri din linia de comanda, ex. {'targets.raw_results': 800}."""
    cfg = copy.deepcopy(cfg)
    for dotted, value in overrides.items():
        if value is None:
            continue
        cur = cfg
        keys = dotted.split(".")
        for k in keys[:-1]:
            cur = cur.setdefault(k, {})
        cur[keys[-1]] = value
    validate(cfg)
    return cfg


def dumps(cfg: dict) -> str:
    return json.dumps(cfg, ensure_ascii=False, sort_keys=True)
