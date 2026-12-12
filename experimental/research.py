#!/usr/bin/env python3
"""research-pipeline: punct de intrare.

Comenzi v1 (neschimbate):  run, copy, queries-prompt          -> rengine/legacy.py
Comenzi v2 (motorul nou):  deep, resume, status, import, audit,
                           llm-export, llm-import, export, plan-prompt -> rengine/cli.py

Exemple:
  python research.py deep "local LLM inference on consumer GPUs" --objective "Ce GPU merita in 2027?"
  python research.py resume 3
  python research.py run "tema" --min 500        (comportamentul vechi)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

LEGACY = {"run", "copy", "queries-prompt"}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in LEGACY:
        from rengine.legacy import main
    else:
        from rengine.cli import main
    main()
