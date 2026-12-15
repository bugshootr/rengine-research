# H03 raw corpus diagnostic and review pilot
Date 2026-12-15. Actual offline data read through GitHub connector, no PC and no live web acquisition. Source branch exp/h03-raw-export-v1, immutable numbered raw pack. No semantic extraction, no model embedding weights downloaded, no evaluator-only gold read. This is diagnostic work, not an independent retrieval-quality benchmark.

## 1. Exact lexical recovery over all raw files
All 41 text files were fetched in three tool batches. Parse complete record blocks by regex ^\\[(R\\d{4}) [PC] [^\\n]+\\]\\n([\\s\\S]*?)^\\[END \\1\\] with global multiline flags. In each shard, tokenize case-lowered original record text into Unicode letter/number sequences. Build an inverted posting list restricted to 12 selected exact terms; compare to scanning each record's token sequence. This is not SQLite FTS5, not BM25 ranking, not conceptual retrieval, and no timing comparison of query latency or global merge was performed. Shard counts 2368, 2974, 3056; total 8398 records, no duplicate IDs inside any shard. Cross-shard identity not independently revalidated in this diagnostic (original pack already validated elsewhere). Every one of 36 shard/term comparisons returned exactly the same ordered IDs. Counts by shard:
| Term | Shard 1 (14 files) | Shard 2 (14 files) | Shard 3 (13 files) | Sum |
|---|---:|---:|---:|---:|
|linux|1071|1054|930|3055|
|battery|16|205|62|283|
|latency|17|33|9|59|
|proton|113|44|69|226|
|bitlocker|5|1|0|6|
|touchpad|2|3|3|8|
|pipewire|23|54|6|83|
|nvidia|99|59|66|224|
|suspend|5|5|55|65|
|firmware|9|28|16|53|
|backup|22|28|18|68|
|displaylink|0|22|0|22|
Shards: first batch-001.txt,batch-002.txt,topic-001..012; second topic-013..026; third topic-027..039. Build measured in Code Mode at 169/128/99 ms respectively; includes tokenization of original texts and selected posting lists only, not full production indexing or network transfer. Timing not directly comparable to local SQLite probe. Source text stays unchanged.

## 2. Source-level relevance review pilot (record units only)
Brief: practical Linux music-production technical setup, DAWs, plugins, workflow and audio performance; relevant recommendations, individual experiences and clearly identified hypotheses allowed, general migration/gaming alone excluded. No assumption of factual truth. First exploratory batch from four raw files contained only six keyword hits, so it was not used for the 25-record pilot. Second pool fixed to topic-012/014/015/022/025.txt, 1021 complete records, 68 records matching audio|daw|pipewire|jack|reaper|bitwig|latency|asio|vst|plugin|music as whole-word case-insensitive terms. Deterministic LCG seed 20261215, Fisher-Yates: 12 keyword hits plus 13 misses, then shuffle. This is a deliberately enriched, nonrepresentative sample. Review first 1200 chars of each; retrieve full selected text and parent/root context for eight uncertain records. No separate reviewer, no timing or tokens measured, no comparison of 25/50/100 model accuracy. 
| Record | Initial | Final | Reason for final verdict |
|---|---|---|---|
|R8020|exclude|exclude|general distro migration, no audio workflow|
|R6312|accept|accept|opinion about Windows audio applications versus native alternatives|
|R6481|uncertain|uncertain|prospective user requirements; Reaper/Neural DSP on Mac, no Linux result; keep as lead|
|R5929|accept|accept|distro and music-production setup recommendation, opinion plus link, not verified|
|R7569|uncertain|exclude|context is general docking station, not professional audio|
|R4159|exclude|exclude|gaming anticheat latency, not audio|
|R1980|uncertain|uncertain|reports crackling, general Bazzite thread; production workload not established|
|R0387|exclude|exclude|Chrome installation, unrelated|
|R5927|accept|accept|music/media distro lead AV Linux, link only within full comment; not verified acquisition|
|R6486|accept|accept|Ubuntu Studio, yabridge, Ardour recommendation|
|R4225|exclude|exclude|non-substantive response|
|R2966|uncertain|exclude|complete text explicitly gaming-only rig, no production|
|R5926|accept|accept|distro choice for music workflow and release cadence|
|R4753|uncertain|exclude|parent/root confirm gaming anticheat context|
|R5881|accept|accept|specific Reaper/Neural DSP and X11/Wayland workflow experience|
|R6223|accept|accept|Bitwig user experience|
|R1844|uncertain|exclude|complete text general Linux community/Wayland discussion, no production context|
|R6830|exclude|exclude|VPN/domain login, unrelated|
|R0517|exclude|exclude|old PC/USB installation, unrelated|
|R6918|exclude|exclude|office sync, unrelated|
|R0584|uncertain|exclude|generic multimedia iMac, no production use established|
|R6631|exclude|exclude|OneDrive sync, unrelated|
|R6484|accept|accept|iLok/Wine hearsay and alternative amp software; hypothesis not confirmed|
|R0527|uncertain|exclude|generic hardware comment and root, no production content|
|R1855|exclude|exclude|hinges/joke, unrelated|
Initial 8 accept/9 exclude/8 uncertain. Final 8 accept/15 exclude/2 uncertain. Six uncertainty resolutions, all excluded; retain original records. No individual comment counted as an independent thread/document. This is relevance classification only, not truth audit or population recall. Direct recommendations and anecdotal claims would require verification for report use. Sampling and initial review performed in same Director chat; no claim of independence or superior batch size. Main practical observation: context retrieval resolved 6 of 8 initially uncertain records; a keyword gate alone cannot decide relevance.

## 3. Remaining gates
- Run full real-corpus FTS5/BM25 diagnostic on PC using the packaged benchmark script; current diagnostic is exact-token posting lists only.
- Model2vec and sentence-transformers not installed in sandbox, no semantic vector or hybrid quality benchmark executed. Existing local model can be used on PC without new download if verified.
- Compare actual normal-chat 25/50/100 source relevance review under independent frozen gold/consistent scope, log elapsed time, dropped IDs, evidence fidelity, accuracy and token/tool usage. Current pilot proves only that record review and deeper context read can work, not optimum.
