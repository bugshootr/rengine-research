#!/bin/bash
# Benchmark dupa modificari: calibrare (Windows, Android) apoi teme noi (Windows, Android).
cd "$(dirname "$0")/.."
DB=bench/v3_cal_win.db  OUT=bench/out_v3/cal_win  EMB=auto    bash bench/run_all.sh
DB=bench/v3_cal_and.db  OUT=bench/out_v3/cal_and  EMB=lexical bash bench/run_all.sh
DB=bench/v3_hold_win.db OUT=bench/out_v3/hold_win EMB=auto    TOPICS=bench/topics_holdout.txt bash bench/run_all.sh
DB=bench/v3_hold_and.db OUT=bench/out_v3/hold_and EMB=lexical TOPICS=bench/topics_holdout.txt bash bench/run_all.sh
echo "=== GATA"
