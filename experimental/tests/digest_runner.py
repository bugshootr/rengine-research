"""Runs the standard fake-web research once and prints its canonical digest as JSON.
Used by test_director.py in a subprocess with PYTHONHASHSEED=0 (the engine's results depend on
set iteration order, so a fixed hash seed is needed to compare runs across processes).
Usage: digest_runner.py [json-overrides-for-cfg] [--golden-write PATH]"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import test_e2e as T  # noqa: E402
from baseline_digest import digest  # noqa: E402
from fakes import TOPIC, build_corpus  # noqa: E402
from rengine.store import Store  # noqa: E402


def main(argv):
    over = json.loads(argv[1]) if len(argv) > 1 and argv[1].startswith("{") else {}
    cfg = T.make_cfg()
    for dotted, v in over.items():
        cur = cfg
        keys = dotted.split(".")
        for k in keys[:-1]:
            cur = cur.setdefault(k, {})
        cur[keys[-1]] = v
    store = Store(Path(tempfile.mkdtemp()) / "r.db")
    eng, _ = T.make_engine(store, cfg, build_corpus())
    rid = eng.start(TOPIC, T.OBJECTIVE, project="digest")
    out = digest(store, rid)
    out["director_calls"] = store.one("SELECT COUNT(*) n FROM director_calls WHERE run_id=?",
                                      (rid,))["n"]
    print(json.dumps(out, sort_keys=True, default=str))


if __name__ == "__main__":
    main(sys.argv)
