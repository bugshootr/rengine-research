"""E8 discovery runs with the frozen settings in ../e8_discovery/RUN-SETTINGS.md.

Usage: e8_run.py <topic> [<topic> ...]   (theory, mixing, synthesis)

Takes the task prompts from prompts.json only and never opens the reference list.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ARMS = {"A": Path(os.environ.get("RENGINE_MAIN", r"C:\research-pipeline\research-pipeline")),
        "B": Path(os.environ.get("RENGINE_ENGINE", r"C:\research-pipeline\research-pipeline-keepall"))}
PYTHON = ARMS["A"] / ".venv" / "Scripts" / "python.exe"
OUT = Path(os.environ.get("RENGINE_WORK", r"C:\research-pipeline\exp-e2-e3\work")) / "e8"
ORDER = {"theory": "AB", "mixing": "BA", "synthesis": "AB"}
FLAGS = ["--max-queries", "400", "--max-iterations", "6", "--max-minutes", "0",
         "--raw-target", "500", "--no-reuse", "--no-export"]


def main(topics):
    prompts = json.loads(subprocess.check_output(
        ["git", "-C", str(REPO), "show",
         "origin/exp/e7-e8:experimental/experiments/e8_discovery/prompts.json"],
        encoding="utf-8"))["prompts"]
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    opener.open("http://127.0.0.1:8888/config", timeout=20).close()  # SearXNG must be up
    OUT.mkdir(parents=True, exist_ok=True)
    for topic in topics:
        for arm in ORDER[topic]:
            db = OUT / f"{arm}_{topic}.db"
            if db.exists():
                sys.exit(f"{db} exists; E8 needs a fresh database per run")
            start = time.time()
            with open(OUT / f"{arm}_{topic}.log", "w", encoding="utf-8") as log:
                code = subprocess.run(
                    [str(PYTHON), "research.py", "--db", str(db), "deep", prompts[topic],
                     "--project", f"e8-{arm}", *FLAGS],
                    cwd=ARMS[arm], stdout=log, stderr=subprocess.STDOUT,
                    env={**os.environ, "PYTHONIOENCODING": "utf-8"}).returncode
            line = json.dumps({"arm": arm, "topic": topic, "exit": code, "started": start,
                               "minutes": round((time.time() - start) / 60, 1)})
            with open(OUT / "run_log.jsonl", "a", encoding="utf-8") as f:
                f.write(line + "\n")
            print(line, flush=True)


if __name__ == "__main__":
    if not sys.argv[1:] or any(t not in ORDER for t in sys.argv[1:]):
        sys.exit(__doc__)
    main(sys.argv[1:])
