"""Shared paths and metrics for the local-data experiments (E1 replay, E2, E3).

Set RENGINE_ENGINE to the experimental engine folder (with its .models cache) and RENGINE_MAIN to
the validated folder that holds the stored runs. RENGINE_WORK receives database copies; they contain
fetched page text and must stay outside the repository.
"""
from __future__ import annotations

import os
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = Path(os.environ.get("RENGINE_ENGINE") or HERE.parent.parent)
MAIN = Path(os.environ.get("RENGINE_MAIN") or ENGINE.parent / "research-pipeline")
WORK = Path(os.environ.get("RENGINE_WORK") or ENGINE.parent / "exp-work")
EXP = MAIN / "experiments" / "2026-12-12-ranking"
RESULTS = HERE / "results"
sys.path.insert(0, str(ENGINE))
os.environ.setdefault("HF_HUB_OFFLINE", "1")

RUNS = (("standing", "v4_hold", 1), ("heatpump", "v4_hold", 2), ("creatine", "v4_smoke", 1))


def stored_db(stem: str, rid: int) -> Path:
    return EXP / "work" / f"{stem}_{rid}_1_80_1.db"


def copy_db(src: Path, dst: Path) -> Path:
    """SQLite backup copy; the source is opened read-only."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    for f in dst.parent.glob(dst.name + "*"):
        f.unlink()
    a = sqlite3.connect(f"file:{src.as_posix()}?mode=ro", uri=True)
    b = sqlite3.connect(dst)
    a.backup(b)
    a.close()
    b.close()
    return dst


def prepare(name: str, stem: str, rid: int, tag: str) -> Path:
    """Fresh copy of a stored run plus its stored LLM review rows (same as replay_keepall.py)."""
    dst = copy_db(stored_db(stem, rid), WORK / f"{tag}_{name}.db")
    c = sqlite3.connect(dst)
    c.execute("ATTACH ? AS o", (str(MAIN / "bench" / f"{stem}.db"),))
    c.execute("INSERT OR REPLACE INTO assessments SELECT * FROM o.assessments "
              "WHERE run_id=? AND method='llm'", (rid,))
    c.commit()
    c.close()
    return dst


def title_key(title: str, url: str = "") -> str:
    """Same key as replay_keepall.measure."""
    return re.sub(r"\W+", "", re.sub(r"\s*[-|:]\s*[^-|:]{0,25}$", "", title or "").lower())[:50] or url


def peak_rss_mb() -> float:
    if os.name != "nt":
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    import ctypes
    from ctypes import wintypes

    class PMC(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
            (n, ctypes.c_size_t) for n in ("peak_ws", "ws", "a", "b", "c", "d", "e", "f")]

    info = PMC()
    info.cb = ctypes.sizeof(info)
    k = ctypes.windll.kernel32
    k.GetCurrentProcess.restype = wintypes.HANDLE
    k.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(info), info.cb)
    return info.peak_ws / 1024 / 1024
