# E7 and E8 replay scripts

`e7_replay.py`: stopping-rule replay (current engine rule vs SnowBallSLR rules). `e8_gold.py`: WideSearch-style item metrics.
Results and interpretation: `../../docs/E7-E8-RESULTS.md`. Raw output in `results/`.
Needs numpy and scipy for E7 (AsymptoticCoverage). Reads `data/bench__*.db.gz` after gunzip; nothing is written outside `results/`.
