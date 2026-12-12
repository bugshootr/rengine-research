"""E8 discovery runs with the frozen settings in RUN-SETTINGS.md.

Usage: e8_run.py <topic> [<topic> ...]   (theory, mixing, synthesis)

Reads the task prompts from prompts.json next to this file, and nothing else about the task.
Needs e8_launch.py next to it.
"""
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = {"A": Path(r"C:\research-pipeline\research-pipeline"),           # validated
        "B": Path(r"C:\research-pipeline\research-pipeline-keepall")}   # experimental
PYTHON = ARMS["A"] / ".venv" / "Scripts" / "python.exe"
OUT = Path(r"C:\research-pipeline\e8-runs")
ORDER = {"theory": "AB", "mixing": "BA", "synthesis": "AB"}
FLAGS = ["--max-queries", "400", "--max-iterations", "6", "--max-minutes", "0",
         "--raw-target", "500", "--no-reuse", "--no-export"]


def main(topics):
    prompts = json.loads((HERE / "prompts.json").read_text(encoding="utf-8"))["prompts"]
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    opener.open("http://127.0.0.1:8888/config", timeout=20).close()  # SearXNG must be up
    state = OUT / "state"            # keeps E8's caches apart from earlier experiments
    state.mkdir(parents=True, exist_ok=True)
    shared = Path.home() / ".rengine" / "cooldowns.db"   # provider pauses still apply
    if shared.exists() and not (state / "cooldowns.db").exists():
        shutil.copy(shared, state / "cooldowns.db")
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "RENGINE_STATE_DIR": str(state)}
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONHOME", None)
    for engine in ARMS.values():     # fail before the first run, not hours into it
        subprocess.run([str(PYTHON), str(HERE / "e8_launch.py"), "--check", str(engine)],
                       env=env, check=True)
    for topic in topics:
        for arm in ORDER[topic]:
            db = OUT / f"{arm}_{topic}.db"
            if db.exists():
                sys.exit(f"{db} exists; E8 needs a fresh database per run")
            start = time.time()
            with open(OUT / f"{arm}_{topic}.log", "w", encoding="utf-8") as log:
                code = subprocess.run(
                    [str(PYTHON), str(HERE / "e8_launch.py"), str(ARMS[arm]),
                     "--db", str(db), "deep", prompts[topic], "--project", f"e8-{arm}", *FLAGS],
                    cwd=ARMS[arm], stdout=log, stderr=subprocess.STDOUT, env=env).returncode
            line = json.dumps({"arm": arm, "topic": topic, "exit": code, "started": start,
                               "minutes": round((time.time() - start) / 60, 1)})
            with open(OUT / "run_log.jsonl", "a", encoding="utf-8") as f:
                f.write(line + "\n")
            print(line, flush=True)


if __name__ == "__main__":
    if not sys.argv[1:] or any(t not in ORDER for t in sys.argv[1:]):
        sys.exit(__doc__)
    main(sys.argv[1:])
