# Curated collections discovery audit — 2026-12-12

Research only. No engine execution, model downloads, dependency installation, paid calls, or implementation. No benchmark was reproduced. Baseline comparisons cover the five files listed below, not every open branch. Counts are literal case-insensitive GitHub owner/repo URL strings; punctuation, redirects, aliases, unrelated repositories and references may remain. A reference absent from these documents is not necessarily new to the entire project or a useful candidate. No claim that all entries have been verified.

## Sources
1. https://github.com/DavidZWZ/Awesome-Deep-Research — README blob b8bc947e1a99c76bf7079f375746363b67726fed; 116 distinct extracted strings
2. https://github.com/tusKANNy/awesome-agentic-search — README blob 7c2dc3e7738a9d6ed138f0e18b1a9692012841bf; 109 distinct extracted strings
3. https://github.com/scienceaix/deepresearch — README blob befab91f2b10a10821854d6bba117657bc95845e; 58 distinct extracted strings
4. https://github.com/WuizaKaseiyo/awesome-deep-research-agent — README blob 5986859852096311f132e8612033a23b4845d706; 39 distinct extracted strings
5. https://github.com/GNEHUY/Awesome-AgenticRAG_DeepResearch — README blob 27ea54c9eed2b72c181b694eacf77328f5f1e6b6; 129 distinct extracted strings
6. https://github.com/ThreeSR/Awesome-Multimodal-Deep-Research — README blob f19179dc45822964deb6c71d2fccd2a9da0c4903; 141 distinct extracted strings

## Prior comparison inputs
- main:research/github-discovery/candidates.jsonl (blob cf0e3095ff51c4cf5a2823bf6fa86c02f1d7d26c)
- main:HANDOFF.md (blob 82c8989a9ebb32cee790bca6aea988587499b449)
- research/deep-engine-comparison-2026-12-12:research/technical-engine-comparison-2026-12-12.md (blob fd07d1f966f9d2ee36773b974769430ad9cf9192)
- research/cloud-llm-alternatives-2026-12-12:research/cloud-llm-replacement-investigation-2026-12-12.md (blob 6ce60e94977cb82c576a9774e4ade34e130db497)
- research/high-throughput-discovery-2026-12-12:research/high-throughput-discovery-2026-12-12.md (blob 42524ea5bb9652ebdc3f39285c78a0f890782e9c)

Prior/reference exclusion set: 298 strings, including source collections and current repository. Unmatched: 451 strings.

## Priority shortlist (README-level, unless marked otherwise)

| Repository | Role | Evidence / next action |
|---|---|---|
| [0xmariowu/Autosearch](https://github.com/0xmariowu/Autosearch) | Retrieval | README checked earlier; 40 claimed channels, parallel aggregation, source URLs, dedup. Audit each permitted connector, underlying index, free quota and marginal yield. No approval for direct Reddit scraping or browser sessions. |
| [pat-jj/DeepRetrieval](https://github.com/pat-jj/DeepRetrieval) | Query generation | README checked; 3B model, retrieval-reward query generation; author-reported publication recall 65.07% vs 24.68%, clinical trials 63.18% vs 32.11%. Verify benchmark protocols and compare same-query budgets, not universal recall. |
| [RUC-NLPIR/SmartSearch](https://github.com/RUC-NLPIR/SmartSearch) | Query generation | README checked; SmartSearch-3B checkpoint, process reward-guided query refinement. Published setup needs sandbox/retriever/model services. Compare to templates and DeepRetrieval; CPU throughput unknown. |
| [PeterGriffinJin/Search-R1](https://github.com/PeterGriffinJin/Search-R1) | Local director | README checked; 3B and 7B backbones, local and online retrieval. Evaluate existing checkpoints, no training or downloads approved. |
| [RUCAIBox/SimpleDeepSearcher](https://github.com/RUCAIBox/SimpleDeepSearcher) | Local director | README checked earlier; released Qwen-7B and 32B models; trajectory distillation. Compare bounded director tasks, not just QA. |
| [GAIR-NLP/DeepResearcher](https://github.com/GAIR-NLP/DeepResearcher) | Local director | README checked; 7B checkpoint trained for web research. Compare on matching discovery and coverage tasks. |
| [Alibaba-NLP/MaskSearch](https://github.com/Alibaba-NLP/MaskSearch) | Training / small models | README checked; retrieval-augmented mask prediction; collection lists 1B/1.5B backbones. Availability of deployable small checkpoints unverified. Training pipeline requires external keys. |
| [microsoft/InfoAgent](https://github.com/microsoft/InfoAgent) | Context / local director | README checked; RE-TRAC structured cross-trajectory state compression, prompting and SFT; author reports +15–20 percentage points BrowseComp vs ReAct, 4B SFT 30%, 30B 53%. Verify actual 4B weights and adapt compression with exact claim ledger. |
| [PolarSeeker/LongSeeker](https://github.com/PolarSeeker/LongSeeker) | Context | README checked; Skip, Compress, Rollback, Snippet, Delete; author reports working context ~15k tokens. 30B model impractical on current PC; adapt reversible context views, never delete raw evidence. |
| [Memento-Teams/InfoSeeker](https://github.com/Memento-Teams/InfoSeeker) | Parallel orchestration | README checked; Host/Manager/Worker, up to 40 search workers and 5 browser workers by configuration. Not measured throughput. Firecrawl/service limits apply; compare isolation and MapReduce with existing deterministic scheduler. |
| [BofuSun/AutoSearch](https://github.com/BofuSun/AutoSearch) | Stopping | README checked; minimal sufficient depth via intermediate answers, training/reward method. Different from 0xmariowu/Autosearch. QA sufficiency cannot replace comprehensive recall targets. |
| [Tiannuo-Yang/SearchAgent-X](https://github.com/Tiannuo-Yang/SearchAgent-X) | Inference efficiency | README checked; vLLM and HNSW, 7B/14B reasoning models; not a CPU-first solution. Test only transferable scheduling concepts until suitable hardware. |
| [ATH-MaaS/Marco-DeepResearch](https://github.com/ATH-MaaS/Marco-DeepResearch) | Wide search and local model | README checked; 8B checkpoint, DeepWideSearch benchmark and Table-as-Search/A-MapReduce. Author reports metrics on specific tasks, not rengine. Compare coverage ledger and per-entity aggregation. |
| [mahta-r/total-recall-qa](https://github.com/mahta-r/total-recall-qa) | Benchmark | README checked; requires all relevant docs in a defined corpus, qrels available. High priority for actual corpus recall; distinguish synthetic and real subsets, contamination. Code MIT except noted component; data CC BY-SA 4.0. |
| [cheryou/AutoResearchBench](https://github.com/cheryou/AutoResearchBench) | Benchmark | README checked; open-ended scientific literature discovery, deep and wide tasks. Authors report 9.39% accuracy and 9.31% IoU on respective tasks for strongest models. Inspect dataset and evaluation protocol; no downloads approved. |
| [apple/ml-over-searching](https://github.com/apple/ml-over-searching) | Stopping | Collection lead only; README fetch failed. Do not rank as verified. |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Community discovery | README/config/SKILL checked earlier; multiple channels, structured clusters and drill-down. Exclude direct Reddit scraping/session-based access and other prohibited routes; use permitted connectors only. |
| [zhiyuanhubj/UoT](https://github.com/zhiyuanhubj/UoT) | Planning | README checked earlier; uncertainty-aware question selection; adapt information gain to coverage gaps, compare deterministic control. |
| [DorothyDUUU/Info-Mosaic](https://github.com/DorothyDUUU/Info-Mosaic) | Benchmark | README checked earlier; multi-source integration benchmark, 14 agents across six domains; mixed tools/modalities may require adapted evaluation. |
| [Alibaba-NLP/DeepResearch](https://github.com/Alibaba-NLP/DeepResearch) | Research model | README checked earlier; 30.5B total/3.3B active MoE; no current-PC deployment assumption. |
| [songxiaoshuai/WebSwarm](https://github.com/songxiaoshuai/WebSwarm) | Wide search | README checked earlier; hierarchical deep/wide/atomic search agents; compare equal total budgets. |
| [antgroup/Research-Venus](https://github.com/antgroup/Research-Venus) | Research model | README checked earlier; author reports 3.2x tokens and 1.24x tool calls vs baseline, so quality improvements may worsen current quota bottleneck. |

## Proposed research order

1. AutoSearch and last30days: channel-by-channel policy, price, index-family and marginal yield audit; maintain authorized access only.
2. DeepRetrieval / SmartSearch / Search-R1: local small-model query improvement on fixed queries and provider budgets. Compare useful discoveries, concepts, CPU RAM/latency and total cloud tokens; use current experimental keep-all baseline, no hard source filtering.
3. RE-TRAC and LongSeeker: reversible context compression preserving source IDs, numbers, qualifiers, contradictions and exact quotes; compare actual cloud token totals, evidence recall and correction cost.
4. TRQA, AutoResearchBench, DeepWideSearch and Info-Mosaic: inspect task definitions, frozen qrels, scoring, contamination, licenses and evaluation cost. Use complementary metrics: corpus recall versus pooled web discovery recall; never claim all-internet recall.
5. InfoSeeker and WebSwarm: equal-budget comparison of provider-safe concurrency and hierarchy; no arbitrary worker count increases or quota bypass.

## Unscreened unmatched URL-string inventory

| GitHub reference | Collection IDs |
|---|---|
| https://github.com/0k9d0h1/verbalr3 | 2, 5 |
| https://github.com/0russwest0/agent-r1 | 4 |
| https://github.com/0xmariowu/autosearch | 1 |
| https://github.com/1212judy/arbgraph | 5 |
| https://github.com/8421bcd/agentic-r | 1, 5 |
| https://github.com/99hgz/webseer | 1 |
| https://github.com/accio-lab/adavdr | 6 |
| https://github.com/accio-lab/neos | 6 |
| https://github.com/adatutorank/adatutorank | 2 |
| https://github.com/adityasoni9998/openhands-versa | 6 |
| https://github.com/agent-on-the-fly/memento | 4 |
| https://github.com/agent-rl/recall | 2 |
| https://github.com/agent-rl/research | 1, 3, 4, 5 |
| https://github.com/agi-eval-official/dailyreport | 5 |
| https://github.com/agno-agi/agno | 3 |
| https://github.com/ai-agents-2030/awesome-deep-research-agent | 2 |
| https://github.com/aidc-ai/marco-deepresearch | 5 |
| https://github.com/aigeeksgroup/presentagent-2 | 6 |
| https://github.com/aigeeksgroup/presentagent-2. | 6 |
| https://github.com/aiot-mlsys-lab/mmdeepresearch-bench | 1 |
| https://github.com/alibaba-nlp/deepresearch | 1, 2, 3, 6 |
| https://github.com/alibaba-nlp/masksearch | 1, 2 |
| https://github.com/alibaba-nlp/vidorag | 6 |
| https://github.com/alibaba-nlp/vidorag. | 6 |
| https://github.com/alibaba-nlp/vrag | 6 |
| https://github.com/alibaba-nlp/vrag. | 6 |
| https://github.com/alibaba-nlp/webagent | 2, 4 |
| https://github.com/alibaba-nlp/webwalker | 4 |
| https://github.com/alibaba-nlp/zerosearch | 1, 2, 5 |
| https://github.com/alibaba-quark/ssp | 5 |
| https://github.com/allenai/decomp | 2 |
| https://github.com/allenai/dracula | 5 |
| https://github.com/allenai/personalized-scholarqa-eval | 5 |
| https://github.com/allspark-research/notevqa | 6 |
| https://github.com/ameame1/prisima | 5 |
| https://github.com/amourwaltz/crrl | 2 |
| https://github.com/antgroup/research-venus | 1, 4, 5 |
| https://github.com/anthropics/anthropic-cookbook | 1 |
| https://github.com/antins-labs/searchos | 5 |
| https://github.com/apple/ml-over-searching | 1, 2 |
| https://github.com/appletea233/onesearch-vl | 6 |
| https://github.com/applied-machine-learning-lab/acl2026_memsearch-o1 | 5 |
| https://github.com/applied-machine-learning-lab/acl2026_search-r | 5 |
| https://github.com/applied-machine-learning-lab/deepresearch-r1 | 2, 5 |
| https://github.com/applied-machine-learning-lab/sigir2026_deepresearch-r1 | 1 |
| https://github.com/applied-machine-learning-lab/tearag | 5 |
| https://github.com/applied-machine-learning-lab/www2026_das | 5 |
| https://github.com/aq-medai/antafu-deepresearch | 1 |
| https://github.com/aq-medai/mrlx | 1 |
| https://github.com/aq-medai/simplesearch-vl | 6 |
| https://github.com/astridesa/reagent | 5 |
| https://github.com/ath-maas/marco-deepresearch | 1 |
| https://github.com/autoresearch-factory/agon | 1, 6 |
| https://github.com/ayanami0730/arag | 2, 5 |
| https://github.com/beastyz/convsearch-r1 | 2 |
| https://github.com/bigai-nlco/tongsearch-qr | 2 |
| https://github.com/bofusun/autosearch | 2, 5 |
| https://github.com/bopan3/interdeepresearch | 5 |
| https://github.com/browserbase/open-operator | 3 |
| https://github.com/btahir/open-deep-research | 1, 3 |
| https://github.com/bubble65/dllm-searcher | 5 |
| https://github.com/bubble65/emu-agentic-posttrain | 6 |
| https://github.com/bupt-reasoning-lab/neocorrag | 5 |
| https://github.com/bytedance/pasa | 2 |
| https://github.com/bytedance/ui-tars-desktop | 3 |
| https://github.com/camel-ai/eigent_search | 1, 5 |
| https://github.com/camel-ai/owl | 3, 4 |
| https://github.com/carnegiebin/globalrag | 5 |
| https://github.com/carriex/sage | 5 |
| https://github.com/casia-iva-lab/m3vqa | 6 |
| https://github.com/casia-iva-lab/m3vqa. | 6 |
| https://github.com/casia-iva-lab/vc-vqa. | 6 |
| https://github.com/castorini/cmass | 2 |
| https://github.com/castorini/orbit | 5 |
| https://github.com/centerforaisafety/hle | 1 |
| https://github.com/charlesq9/histagent | 6 |
| https://github.com/chenyiqun/m-ask | 5 |
| https://github.com/cheryou/autoresearchbench | 1, 5 |
| https://github.com/cheryou/paperscope | 5, 6 |
| https://github.com/cheungki/lets | 5 |
| https://github.com/chuanmeng/text-ranking-in-deep-research | 2 |
| https://github.com/claclark/cottontail | 2 |
| https://github.com/claclark/thevole | 2 |
| https://github.com/cline/cline | 3 |
| https://github.com/cnsdqd-dyb/super-research-benchmark | 2 |
| https://github.com/cnzzx/vsa | 6 |
| https://github.com/codelion/openevolve | 3 |
| https://github.com/crewaiinc/crewai | 3 |
| https://github.com/cvdfoundation/google-landmark | 6 |
| https://github.com/cxcscmu/agentic_search_query_recycling | 1 |
| https://github.com/da1yuqin/evinoterag | 5 |
| https://github.com/davidzwz/awesome-rag-reasoning | 1, 2 |
| https://github.com/dci-agent/dci-agent-lite | 2 |
| https://github.com/deansaco/r1-reasoning-rag | 1 |
| https://github.com/deep-kaixun/geagent | 6 |
| https://github.com/deepexperience/hypereyes | 6 |
| https://github.com/deepexperience/museagent | 6 |
| https://github.com/deepglint/unidoc-rl | 5, 6 |
| https://github.com/deepseek-ai/deepseek-r1 | 3 |
| https://github.com/delip/urlhealth | 5 |
| https://github.com/dingwu1021/promsa | 6 |
| https://github.com/dingwu1021/promsa. | 6 |
| https://github.com/dingwu1021/silent-failures-multimodal-agentic-search | 6 |
| https://github.com/dl-m9/inforeasoner | 2, 5 |
| https://github.com/dongguanting/tool-star | 4 |
| https://github.com/dukesun99/corpus2skill | 2 |
| https://github.com/dzhng/deep-research | 1, 3 |
| https://github.com/ecnu-sii/mia | 5 |
| https://github.com/ekonwang/geovista | 6 |
| https://github.com/embodiedreasoning/erqa | 6 |
| https://github.com/encyclomen/hgmem | 5 |
| https://github.com/envision-research/genrouter | 6 |
| https://github.com/ereshkigal1/routedrag. | 6 |
| https://github.com/evigbyen/drbench | 2 |
| https://github.com/evolvinglmms-lab/multimodal-search-r1 | 1, 6 |
| https://github.com/extracurricular-ai/open-deep-research-with-web-ui | 1 |
| https://github.com/facebookresearch/dpr | 2 |
| https://github.com/facebookresearch/drzero | 1, 5, 6 |
| https://github.com/facebookresearch/egagent | 6 |
| https://github.com/facebookresearch/egagent. | 6 |
| https://github.com/facebookresearch/fid | 2 |
| https://github.com/facebookresearch/mlgym | 4 |
| https://github.com/facebookresearch/reasoning-memory | 5 |
| https://github.com/facebookresearch/reasonir | 2 |
| https://github.com/facebookresearch/sira | 2 |
| https://github.com/fangda-ye/deep-report | 5, 6 |
| https://github.com/forangel2014/towards-agentic-self-learning | 1 |
| https://github.com/forethought-technologies/autochain | 3 |
| https://github.com/foreveryh/langgraph-deep-research | 1 |
| https://github.com/fosowl/agenticseek | 4 |
| https://github.com/foundationagents/interactcomp | 2 |
| https://github.com/foundationagents/openmanus | 1, 3 |
| https://github.com/fpezzuti/asq | 2, 5 |
| https://github.com/frostlinx/searcheyes | 6 |
| https://github.com/fujitsuresearch/mirror | 6 |
| https://github.com/fumingyang2004/livevqa | 6 |
| https://github.com/future-house/paper-qa | 3 |
| https://github.com/gair-nlp/deepresearcher | 1, 2, 3, 4, 5 |
| https://github.com/gair-nlp/openresearcher | 4 |
| https://github.com/gasolsun36/bar-rag | 5 |
| https://github.com/gasolsun36/pyrag | 5 |
| https://github.com/geekan/metagpt | 3 |
| https://github.com/google-gemini/gemini-fullstack-langgraph-quickstart | 1, 3 |
| https://github.com/grapeot/deep_research_agent | 3 |
| https://github.com/guankai-li/hypereyes | 5 |
| https://github.com/gulucaptain/maliang-harness | 6 |
| https://github.com/halcyon-zhang/browsecomp-v3 | 1 |
| https://github.com/halcyon-zhang/deepvoyager-vl | 6 |
| https://github.com/hannight/merrin | 1, 5 |
| https://github.com/hans-m-yin/modalsearcher | 6 |
| https://github.com/hansizeng/syn-plan-research | 1, 5 |
| https://github.com/haozheh3/searchgen | 6 |
| https://github.com/hbhalpha/interlv-search-bench | 5 |
| https://github.com/hjyao00/mm-deepresearch | 1, 6 |
| https://github.com/hkuds/auto-deep-research | 1, 3 |
| https://github.com/hkuds/autoagent | 1, 4 |
| https://github.com/hkust-nlp/webexplorer | 1 |
| https://github.com/huawei-csl/wyvern | 6 |
| https://github.com/huggingface/transformers | 2 |
| https://github.com/hughiehu/sage | 2, 5 |
| https://github.com/human-agent-society/coral | 1 |
| https://github.com/hzy312/knowledge-r1 | 1, 5 |
| https://github.com/i-deepsearch/observation-masking | 5 |
| https://github.com/ielab/iter | 2 |
| https://github.com/ilearn-lab/mm26-mmcontextfold | 6 |
| https://github.com/inclusionai/asearcher | 2, 5 |
| https://github.com/inclusionai/aworld | 4 |
| https://github.com/inclusionai/dr-venus | 1, 5 |
| https://github.com/informagi/complex-set-compositional-ir | 2 |
| https://github.com/inlp-lab/dr-arena | 5 |
| https://github.com/internscience/agents-a1 | 1 |
| https://github.com/isee-laboratory/seg-research | 6 |
| https://github.com/jia-lab-research/searchgym | 5 |
| https://github.com/jiajingyyyyyy/autotool | 1 |
| https://github.com/jmhb0/papersearchqa | 2, 5 |
| https://github.com/joeying1019/ode | 6 |
| https://github.com/jsbaicenter/tasr | 2 |
| https://github.com/justram/pi-serini | 1, 2 |
| https://github.com/jzzzzh/qa-dragon | 6 |
| https://github.com/karpathy/autoresearch | 6 |
| https://github.com/kennycaty/sci-agent | 2 |
| https://github.com/kortix-ai/suna | 4 |
| https://github.com/kxfan2002/evirover | 6 |
| https://github.com/langchain-ai/langgraph | 3 |
| https://github.com/langgenius/dify | 3 |
| https://github.com/laonuo2004/mage-rag | 6 |
| https://github.com/laonuo2004/mage-rag.git. | 6 |
| https://github.com/legenduck/indexact | 2 |
| https://github.com/leqsnan/rarg | 2 |
| https://github.com/letta-ai/letta | 3 |
| https://github.com/lhrlab/mmgraph-agent | 6 |
| https://github.com/lhrlab/mmgraph-agent. | 6 |
| https://github.com/lilinwz/prorag | 5 |
| https://github.com/lirenhao1997/toolrm | 1 |
| https://github.com/liuqi6777/search_agent | 2 |
| https://github.com/liushiyu-0709/bapo-reliable-search | 5 |
| https://github.com/liuziyu77/visual-rft | 6 |
| https://github.com/livingfuturelab/qagent | 5 |
| https://github.com/liyuan24/nanodeepresearch | 1 |
| https://github.com/lyl1015/jarvishub | 6 |
| https://github.com/mahta-r/total-recall-qa | 1, 2 |
| https://github.com/mannaandpoem/openmanus | 4 |
| https://github.com/marinero4972/omnidr-bench | 6 |
| https://github.com/marinero4972/omnidr-bench. | 6 |
| https://github.com/mastra-ai/mastra | 3 |
| https://github.com/meigen-ai/genevolve | 6 |
| https://github.com/meiotoufa/dr-rubric | 1, 5 |
| https://github.com/memento-teams/infoseeker | 1, 5 |
| https://github.com/mervinpraison/praisonai | 1 |
| https://github.com/mhson-kyle/world-to-image | 6 |
| https://github.com/mi92/reverse-image-rag | 6 |
| https://github.com/mianzhang/search-r1 | 5 |
| https://github.com/microsoft/autogen | 3 |
| https://github.com/microsoft/deeprag | 4 |
| https://github.com/microsoft/deepvideodiscovery | 6 |
| https://github.com/microsoft/deepvideodiscovery. | 6 |
| https://github.com/microsoft/infoagent | 1, 5 |
| https://github.com/microsoft/jarvis | 3 |
| https://github.com/microsoft/lmops | 2, 4 |
| https://github.com/microsoft/semantic-kernel | 3 |
| https://github.com/mine-ustc/stride | 5 |
| https://github.com/minghaoguo20/mr-lhdr | 6 |
| https://github.com/minorjerry/webvoyager | 6 |
| https://github.com/mira-mmdeepresearch/mira | 6 |
| https://github.com/miromindai/miroeval | 1, 5, 6 |
| https://github.com/miromindai/miroflow | 1 |
| https://github.com/miromindai/mirorl | 4 |
| https://github.com/mit-mi/mem1 | 2 |
| https://github.com/mlai-yonsei/bara-agent | 6 |
| https://github.com/mlai-yonsei/bara-agent. | 6 |
| https://github.com/mlc-ai/web-llm | 3 |
| https://github.com/modeltc/lightllm | 3 |
| https://github.com/moonshotai/kimi-researcher | 4 |
| https://github.com/mrtoser/cusearch | 1, 5 |
| https://github.com/mshumer/opendeepresearcher | 3, 6 |
| https://github.com/mvanhorn/last30days-skill | 3 |
| https://github.com/myvae/smartsearch | 5 |
| https://github.com/n8n-io/n8n | 3 |
| https://github.com/nabirarashid/structural-retrieval | 2 |
| https://github.com/nanobrowser/nanobrowser | 3 |
| https://github.com/navileon/long-mdr | 6 |
| https://github.com/neuir/maps | 2 |
| https://github.com/newiz430/psi-rag | 5 |
| https://github.com/nickscamara/open-deep-research | 3 |
| https://github.com/nilesh2797/llm-guided-hierarchical-search | 2 |
| https://github.com/nju-link/dr3-eval | 1, 5 |
| https://github.com/nju-link/drift | 5 |
| https://github.com/nju-link/tvir | 5 |
| https://github.com/njunlp/coggen | 6 |
| https://github.com/njunlp/coggen. | 6 |
| https://github.com/novdream/pica | 5 |
| https://github.com/nvidia/nemo-retriever | 2 |
| https://github.com/ofirpress/self-ask | 2 |
| https://github.com/ojwwalters/retrieved-but-not-read | 2 |
| https://github.com/ollama/ollama | 3 |
| https://github.com/open-vision-language/infoseek | 6 |
| https://github.com/openai/codex | 3 |
| https://github.com/openai/openai-agents-python | 3 |
| https://github.com/openbmb/agentcpm | 1 |
| https://github.com/openbmb/xagent | 3 |
| https://github.com/openraiser/nanoresearch | 6 |
| https://github.com/opensensenova/sensenova-mars | 6 |
| https://github.com/oppo-personalai/agent_foundation_models | 1 |
| https://github.com/oppo-personalai/agent-kb | 4 |
| https://github.com/oppo-personalai/o-researcher | 1 |
| https://github.com/oppo-personalai/oagents | 4 |
| https://github.com/oriyor/assistantbench | 2 |
| https://github.com/ornamentt/geobrowse | 1, 6 |
| https://github.com/osilly/vision-deepresearch | 6 |
| https://github.com/osu-nlp-group/mind2web-2 | 1, 2 |
| https://github.com/osu-nlp-group/quest | 1 |
| https://github.com/owner/repo | 6 |
| https://github.com/paddler2022/xbcp | 1 |
| https://github.com/palin2018/browsecomp-zh | 1 |
| https://github.com/pangu-tech/pangu-ultra | 1 |
| https://github.com/pat-jj/deepretrieval | 2, 5 |
| https://github.com/pat-jj/harness-1 | 2, 5 |
| https://github.com/pat-jj/s3 | 1, 2, 5 |
| https://github.com/pc-inno/ica_mm_deepsearch | 6 |
| https://github.com/pc-inno/ica_mm_deepsearch. | 6 |
| https://github.com/petergriffinjin/search-r1 | 1, 2, 4, 5 |
| https://github.com/phycholosogy/vqqp_bench | 6 |
| https://github.com/picotrex/mind-brush | 6 |
| https://github.com/pku-jx-lab/pku_mmdr | 5, 6 |
| https://github.com/pku-yuangroup/wise | 6 |
| https://github.com/polarseeker/longseeker | 1, 5 |
| https://github.com/polarseeker/openseeker | 1, 6 |
| https://github.com/princeton-pli/aggagent | 5 |
| https://github.com/principia-ai/writehere | 1 |
| https://github.com/probe2/tiresrag-r1 | 5 |
| https://github.com/pydantic/pydantic-ai | 3 |
| https://github.com/pygongnlp/cosearchagent | 4 |
| https://github.com/pythagora-io/gpt-pilot | 3 |
| https://github.com/qingfei1/r-search | 5 |
| https://github.com/qualidea1217/hiprag | 1, 5 |
| https://github.com/quantaalpha/evofsm | 5 |
| https://github.com/qwenlm/qwen-agent | 3 |
| https://github.com/qzp2018/pl-search | 5 |
| https://github.com/radinhamidi/question-s-gambit | 2 |
| https://github.com/rag-gym/rag-gym | 1, 2 |
| https://github.com/ralph-zhou/offseeker | 1 |
| https://github.com/ralph-zhou/videoresearchagent | 6 |
| https://github.com/reacher-z/clawbench | 2 |
| https://github.com/redsearchagent/redsearcher | 5, 6 |
| https://github.com/researai/researstudio | 1 |
| https://github.com/restatedev/restate | 3 |
| https://github.com/reworkd/agentgpt | 3 |
| https://github.com/rickyang1114/multimodal-deepresearcher | 6 |
| https://github.com/ritaranx/acesearcher | 5 |
| https://github.com/roxanapetcu/subsearch | 2 |
| https://github.com/ruc-nlpir/gisa | 5 |
| https://github.com/ruc-nlpir/laser | 2 |
| https://github.com/ruc-nlpir/omnigaia | 6 |
| https://github.com/ruc-nlpir/search-o1 | 2 |
| https://github.com/ruc-nlpir/smartsearch | 1, 2 |
| https://github.com/ruc-nlpir/videodeepresearch | 6 |
| https://github.com/ruc-nlpir/webthinker | 1, 2, 4 |
| https://github.com/rucaibox/agentic-imagegen-wild | 6 |
| https://github.com/rucaibox/bound | 2 |
| https://github.com/rucaibox/fort-searcher | 5 |
| https://github.com/rucaibox/lmm-searcher | 1, 5, 6 |
| https://github.com/rucaibox/manusearch | 2 |
| https://github.com/rucaibox/r1-searcher | 1, 2, 4, 5 |
| https://github.com/rucaibox/r1-searcher-plus | 1, 2, 5 |
| https://github.com/rucaibox/recpilot | 5 |
| https://github.com/rucaibox/simpledeepsearcher | 1, 2, 4, 5 |
| https://github.com/rui-ye/openseeker | 5 |
| https://github.com/ruiranyan/o1embedder | 5 |
| https://github.com/ruiyang-061x/vsearcher | 6 |
| https://github.com/run-llama/llama_index | 3 |
| https://github.com/sabharwalrishabh/multi-turn-evaluation-of-dras | 5 |
| https://github.com/sakanaai/ai-scientist | 4 |
| https://github.com/salesforceairesearch/enterprise-deep-research | 1 |
| https://github.com/salesforceairesearch/mta-agent | 6 |
| https://github.com/samuelschmidgall/agentlaboratory | 3, 4 |
| https://github.com/sdsxdxl/decex-rag | 5 |
| https://github.com/search-swarm/searchswarm | 1 |
| https://github.com/shan23chen/medbrowsecomp | 1 |
| https://github.com/shawn0728/opensearch-vl | 6 |
| https://github.com/shawn0728/unify-agent | 6 |
| https://github.com/shayekhbinislam/openrag | 4 |
| https://github.com/shen8424/omnivl-guard-pro | 6 |
| https://github.com/shen8424/omnivl-guard-pro. | 6 |
| https://github.com/shootingwong/laser | 5 |
| https://github.com/shulin16/mmina | 6 |
| https://github.com/sighingsnow/limrank | 2 |
| https://github.com/significant-gravitas/autogpt | 3 |
| https://github.com/simplex-ai-inc/literesearcher | 5 |
| https://github.com/simplexai-labs/literesearcher | 1 |
| https://github.com/simular-ai/agent-s | 4 |
| https://github.com/sixiongxie1001-dot/deep-research-benchmark2.0 | 5 |
| https://github.com/skyworkai/deepresearchagent | 1 |
| https://github.com/skyworkai/skywork-r1v | 6 |
| https://github.com/snap-research/cosearch | 1, 2, 5 |
| https://github.com/snownation101/ptah | 6 |
| https://github.com/songxiaoshuai/webswarm | 1, 5 |
| https://github.com/starsuzi/adaptive-rag | 2 |
| https://github.com/stepfun-ai/stepdeepresearch | 6 |
| https://github.com/stephen-gzk/videosearcher | 1, 6 |
| https://github.com/stonybrooknlp/musique | 2 |
| https://github.com/sunnynexus/search-o1 | 1, 4, 5 |
| https://github.com/svfsearch/svfsearch-code | 6 |
| https://github.com/swe-bench/swe-bench | 4 |
| https://github.com/syc1336/visor | 6 |
| https://github.com/syc1336/visor. | 6 |
| https://github.com/syr-cn/autorefine | 2, 5 |
| https://github.com/szhang-cityu/r2-searcher | 1 |
| https://github.com/t-retriever/t-retriever | 2 |
| https://github.com/tencent-bac/yunqueagent | 1, 5 |
| https://github.com/tencent/cognitivekernel-pro | 4 |
| https://github.com/tencent/points-seeker | 6 |
| https://github.com/tencentcloudadp/youtu-graphrag | 2 |
| https://github.com/tengxiao1/mr-search | 1, 5 |
| https://github.com/teresaz05/librarian-agents | 2 |
| https://github.com/texttron/agentir | 2, 5 |
| https://github.com/texttron/rise | 2 |
| https://github.com/theblewish/automated-ai-web-researcher-ollama | 3 |
| https://github.com/theworldofagents/agentic-reasoning | 1, 2, 4 |
| https://github.com/thu-keg/longtracerl | 5 |
| https://github.com/thudm/carr | 5 |
| https://github.com/tiannuo-yang/searchagent-x | 1, 2 |
| https://github.com/tiger-ai-lab/openresearcher | 1, 6 |
| https://github.com/timmy-chan/mindwatcher | 6 |
| https://github.com/tsinghuac3i/ssrl | 5 |
| https://github.com/tulerfeng/gen-searcher | 1, 6 |
| https://github.com/tungduong0708/geosearch | 6 |
| https://github.com/turbo-llm/t-search-harness | 2 |
| https://github.com/tzq1999/cdr | 5 |
| https://github.com/u14app/deep-research | 1 |
| https://github.com/uclanlp/openvlharness | 6 |
| https://github.com/ucsb-nlp-chang/ares | 5 |
| https://github.com/ucsd-wang-lab-lm/tips | 5 |
| https://github.com/vectorspacelab/infomatica | 5 |
| https://github.com/vengdeng/llds-on-group-relative-policy-optimization-collapse-in-search-r1 | 5 |
| https://github.com/ventr1c/awesome-rl-based-agentic-search-papers | 2 |
| https://github.com/visual-agent/deepeyesv2 | 6 |
| https://github.com/volcengine/ai-app-lab | 3 |
| https://github.com/wangzian828/eviscene | 6 |
| https://github.com/wbw520/mh-mmkg | 6 |
| https://github.com/web-arena-x/webarena | 3 |
| https://github.com/weizhepei/webagent-r1 | 1 |
| https://github.com/wentaotan/searchmaster | 6 |
| https://github.com/wentaotan/searchmaster. | 6 |
| https://github.com/whymustihaveaname/perspectivegap | 1 |
| https://github.com/wisdomshell/grip | 5 |
| https://github.com/wlzhang2020/reasonrag | 1 |
| https://github.com/wujwyi/calibadv | 5 |
| https://github.com/xhyumiracle/awesome-agenticllm-rl-papers | 2 |
| https://github.com/xjiacs/self-correcting-rag | 5 |
| https://github.com/xlang-ai/bright | 2 |
| https://github.com/xmed-lab/med-rwr | 6 |
| https://github.com/xmed-lab/med-rwr. | 6 |
| https://github.com/xmudeeplit/saas | 1 |
| https://github.com/xz-x/tool-arch-study | 2 |
| https://github.com/yangbokang/pixel-searcher | 6 |
| https://github.com/yausankit/on-policy-state-training | 2 |
| https://github.com/yfsong00/ehrag | 5 |
| https://github.com/yhy-2000/videodeepresearch | 1 |
| https://github.com/yibozhao624/grace | 5 |
| https://github.com/yiding-w/desa | 5 |
| https://github.com/yigengjiang/physci-deepresearch | 1 |
| https://github.com/yizhou0409/agentic-rag | 1 |
| https://github.com/yoheinakajima/babyagi | 3 |
| https://github.com/yonglleee/reverse | 6 |
| https://github.com/yonglleee/reverse. | 6 |
| https://github.com/ysymyth/react | 2 |
| https://github.com/yubaozhao/branpo | 5 |
| https://github.com/yucanguo/routerag | 5 |
| https://github.com/yunjiaxi/awesome-search-agent-papers | 2 |
| https://github.com/yunjiaxi/infodeepseek | 2 |
| https://github.com/yuqi-zhou/lrat | 2 |
| https://github.com/yutao1024/evid-bench | 6 |
| https://github.com/yutao1024/omni-deepsearch | 6 |
| https://github.com/yutao1024/shotfinder | 6 |
| https://github.com/yxwan123/deepverifier | 1 |
| https://github.com/yxzwang/earlyknowledgealignment | 5 |
| https://github.com/zenghuang-fu/sesa-self-evolving-search-agents | 6 |
| https://github.com/zenghuang-fu/sesa-self-evolving-search-agents. | 6 |
| https://github.com/zfj1998/a2search | 1 |
| https://github.com/zfkarl/orchestra-o1 | 6 |
| https://github.com/zh1yushen/hopweaver | 2 |
| https://github.com/zhanli-li/deepread | 2 |
| https://github.com/zhengbozhang/visual-seeker | 6 |
| https://github.com/zhuyjan/wikiseeker | 6 |
| https://github.com/zhuyjan/wikiseeker. | 6 |
| https://github.com/zilliztech/deep-searcher | 1 |
| https://github.com/zillwang/stepsearch | 5 |
| https://github.com/zju-real/drbenchpro | 2 |
| https://github.com/zou-group/avatar | 4 |
| https://github.com/zsxmwjz/cw-grpo | 5 |
| https://github.com/zzzdjh/navirag | 5 |
