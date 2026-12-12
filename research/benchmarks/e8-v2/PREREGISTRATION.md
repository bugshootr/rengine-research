# E8 gold set v2: pre-registration (2026-12-12)

Seven more Music Production discovery tasks extend the frozen v1 set (theory, mixing, synthesis; `../e8/`).
**The gold list is not in this repository.** It is stored evaluator-side in a private document that no
research thread is told about. This file commits to it by hash, so it cannot be changed after results are seen.

| Item | Value |
|---|---|
| Tasks (prompts only, safe to give to research agents) | `prompts-v2.json`, SHA-256 `0c252370ca2ddf6e339ed8751903079a53a95306736f7719c6804c3f4a5529af` |
| Gold list (evaluator only) | `gold-v2.csv`, 74 lines (header, 70 resources, 3 community probes), SHA-256 `7bc6b9300e976ff3a45b492c43cbfee3ab30adb61996542de4efac9406780ade` |
| Resources | 10 per task for beats, daw, arrangement, homestudio, vocals, eartraining, release |
| Community probes | 3 (beats 2, daw 1). No verified thread was found for the other five tasks and none was invented |
| Combined with v1 | 10 tasks, 106 resources, 9 community probes. Report v1 and v2 separately and together, never mixed with pooled-corpus F1 |

## Answer isolation rules

1. Research agents and run threads receive `prompts-v2.json` only. They never receive the CSV, the JSON built from it, the
   private document, its link, the scorer's outputs or this evaluator's notes.
2. The private document's link is not written anywhere in the repository, issues, PR text or messages to run threads.
3. Scoring happens after all runs end, on the evaluator side, with `../../../experimental/experiments/e8_discovery/score_discovery.py`
   on JSON made by `csv_to_gold_json.py` from the private CSV. The script prints the CSV hash; it must equal the one above.
4. `leakage_flags.csv` (queries containing a title, creator or ID) is produced for every run and reviewed by a person.
5. No query may be written to target a gold item. Planning uses the engine's own templates and the prompt.
6. A correction to the gold list is a new version with a reason and the original score, never an edit.

## How the set was built, and how it is biased

Compiled by the evaluator session on 2026-12-12 from public web-search listings of publisher, educator and
vendor pages. No rengine output, run database or retained-source list was opened for Music Production selection.
Every URL was returned by a search and listed under the title recorded; page content was not read in full.

- **Search bias.** The items are what a general web search surfaces for topic queries. A web-search-based discovery system has an easier time
  here than on resources found another way, so web recall on this set is likely overstated.
- **No video.** The search tool returned no YouTube pages, so no video items were included. Video and Reddit discovery are measured on v1
  (8 video items, 6 probes) and the 3 probes here.
- **Free and paid mixed.** Report free-only recall separately (access column).
- **Small denominators.** 10 per task: one hit moves recall by 10 points. Per-task intervals only; no pooled significance claim under 8 tasks.
- **Not exhaustive.** Unmatched results can be useful and are never false positives. Precision and F1 need independent labels on a pooled sample.
- **Owner ratification** of the list is requested before use, as for v1. The owner can read the private document and veto or replace items before the freeze is considered final; any change is a new version.
