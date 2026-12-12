#!/bin/bash
# Ruleaza cercetarile dintr-un fisier de teme una dupa alta, intr-o baza de date separata.
#   DB=... OUT=... TOPICS=bench/topics.txt EMB=auto|lexical MAXQ=40 MAXIT=2 bash bench/run_all.sh
cd "$(dirname "$0")/.."
PY=./.venv/Scripts/python.exe; [ -x "$PY" ] || PY=python
export PYTHONIOENCODING=utf-8 PYTHONWARNINGS=ignore
grep -v '^#' ${TOPICS:-bench/topics.txt} | while IFS='|' read -r topic objective; do
  topic="$(echo $topic)"; objective="$(echo $objective)"
  [ -z "$topic" ] && continue
  echo "=== $topic"
  "$PY" research.py --db ${DB:-bench/bench.db} --out ${OUT:-bench/out} --embeddings ${EMB:-auto} deep "$topic" \
      --objective "$objective" \
      --max-queries ${MAXQ:-40} --max-iterations ${MAXIT:-2} --raw-target 300 ${EXTRA} < /dev/null
done
