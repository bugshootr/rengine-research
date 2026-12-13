# Meta-research: initial audit and discovery
2026-12-13 | MR-20261213-01 | baseline RESEARCH-METHODOLOGY v1.2
Owner authorized a detour to improve methodology. General-purpose research, no competitive target, no fixed global deadline. This is a staged investigation; not a completed review or engine benchmark. No runtime, frozen experiment or access policy changes.

## Scope / coverage map
| ID | Focus | Initial status |
|---|---|---|
| MR-01 | Search design, concept selection, query optimization, peer review | Initial evidence located |
| MR-02 | Source/index selection, supplementary discovery, expert/grey sources | Initial evidence located |
| MR-03 | Adaptive search, exploration/exploitation, search tactics | Initial leads |
| MR-04 | Coverage, saturation, stopping, recall estimation | Initial leads |
| MR-05 | Quality appraisal, verification, bias | Pending dedicated search |
| MR-06 | Knowledge organization, synthesis, evidence representation | Pending |
| MR-07 | AI research and agentic orchestration | Pending |
| MR-08 | Continuous methodological learning and independent evaluation | Pending |

Include concrete transferable methods, empirical comparisons, standards, negative findings and useful taxonomies; distinguish medical evidence synthesis from open-web general research. Do not equate an article's claimed benefit with engine-specific evidence. Search academic and information-science literature, practitioner guidance, and technical research; examine OSINT and other professional research workflows subsequently. Existing PALETTE, TARCiS, PRISMA-S, Bates and Information Foraging sources are prior calibration candidates, not hidden gold. No frozen GB set or known-item recovery test executed in this exploratory pass; perform after selecting and inspecting representative resources. No evaluator gold accessed. Web search and primary HTML inspection used. Source-specific AI: considered Gemini and specialist academic AI search as supplementary channels; deferred until focused comparison because direct search exposed a productive specialist collection. No claim these are redundant.

## Discovery seeds and candidate GBs
| ID | Type | Direct source | Relevance / verification |
|---|---|---|---|
| MR-S01 | High-yield patch | https://sites.google.com/york.ac.uk/sureinfo/home | SuRe Info, HTA information retrieval evidence summaries; home inspected; chapters on query development, filters, source choice, peer review; dated 2026-04-21 on page. Medical scope. |
| MR-S02 | Guideline candidate | https://pubmed.ncbi.nlm.nih.gov/27005575/ | McGowan et al., PRESS 2015 statement (published 2016). Abstract inspected; six audit elements, structured review of query before full search; separate reviewer where feasible. |
| MR-S03 | Method candidate | https://pmc.ncbi.nlm.nih.gov/articles/PMC6148622/ | Bramer et al. 2018; full HTML inspected, optimization step 11: compare retrieved sets and controlled vocabulary vs free text; adapt to recorded sets for capped web search. |
| MR-S04 | Comparative study candidate | https://pubmed.ncbi.nlm.nih.gov/27256930/ | Hausner et al., prospective comparison on five reviews; indexed abstract reports higher sensitivity and similar precision; direct fetch blocked by CAPTCHA, no bypass; full text pending. |
| MR-S05 | Taxonomy candidate | https://www.pages.gseis.ucla.edu/faculty/bates/articles/Information%20Search%20Tactics.html | 29 tactics; indexed excerpt, direct page inaccessible. |
| MR-S06 | Stopping review candidate | https://pubmed.ncbi.nlm.nih.gov/20923586/ | Booth 2010; abstract indexed; eight approaches including disconfirming cases, capture-recapture, known-item retrieval, saturation. Not demonstrated thresholds. |
| MR-S07 | Broad guideline candidate | https://pmc.ncbi.nlm.nih.gov/articles/PMC11386270/ | Campbell systematic review information retrieval guide; indexed full text, sections on recall and saturation; not a formal full audit. |
| MR-S08 | Literature review candidate | https://link.springer.com/article/10.1186/s12874-018-0545-3 | Cooper et al., process of searching systematic reviews; indexed sections on question frameworks. |
| MR-S09 | Search system evaluation candidate | https://pmc.ncbi.nlm.nih.gov/articles/PMC7079055/ | Gusenbauer and Haddaway, 2020; evaluation of 28 academic search systems, indexed text; platform capabilities may have changed. |
| MR-S10 | Recent systematic review lead | https://pubmed.ncbi.nlm.nih.gov/42655978/ | Methods for conducting searches in healthcare reviews (2026); indexed abstract confirms methodology comparison; direct PubMed and publisher blocked; no outcome claims. |
| MR-S11 | Negative/complementary evidence | https://www.ncbi.nlm.nih.gov/books/NBK568629/ | Paynter et al., text-mining evaluation, overview indexed; SuRe Info summarizes limitations. Inspect underlying study next. |

Snowballing from MR-S01: read https://sites.google.com/york.ac.uk/sureinfo/home/search-strategy-development (updated 20 March 2025, inspected HTML, includes contrasting results of Hausner/Paynter, comparison of free-text and subject headings, multi-stranded search, limits, IVIM post-screen validation); opened https://sites.google.com/york.ac.uk/sureinfo/home/value-of-using-different-search-approaches and https://sites.google.com/york.ac.uk/sureinfo/home/peer-reviewing-search-strategies (chapter bodies not yet audited). SuRe Info resource is evidence synthesis specific; preserve independent search beyond this patch.

## Candidate methodology changes and evaluation
1. PRESS-inspired pre-flight review: Critic checks question translation, Boolean/proximity and syntax, controlled vocabulary and text terms, limits and filters before expensive search batches. Proposed trial, not validated universal default. Compare error rate, useful discoveries, human/LLM effort with/without review.
2. Differential query analysis: compare observed unique A-minus-B and B-minus-A between query families; inspect relevant unique items, harvest missing terms and test revised query. Use controlled-vocabulary vs free-text comparison when supported. For top-K capped web searches distinguish observed difference from full database set difference. Compare novel useful leads per query and coverage vs ordinary query expansion.
3. Multi-stranded strategy: avoid requiring every facet as AND; split complex topics into query families, evaluate overconstraint through observed differences. Underlying evidence is domain-dependent. Test with multi-facet tasks.
4. Objective term mining: test corpus-derived term selection vs conceptual expansion and combined approach, not as sole strategy. Mixed evidence: Hausner positive vs conceptual; SuRe Info reports Paynter usual practice often performed better with small samples, text mining nonetheless surfaced unique items. Keep independent lane and hidden gold isolation.
5. IVIM-style retrospective check and capture-recapture: investigate post-screen recovery and assumptions before designing indicators; never interpret overlap of dependent search engines as true recall. No change to frozen E7/E8.
6. Evidence-based meta-research cycle: preserve baseline, formulate hypothesis, search and review competing evidence, trial small reversible methodology changes, assess against independent tasks, adopt/version or retire. User authorization covers working-methodology updates, not code execution or spending.

## Actual searches (web tool, initial pass, 2026-12-13)
- systematic search strategy methods PRESS 2015 peer review search strategies search filters relative recall validation search methods evidence synthesis
- search strategy development systematic reviews search methods text mining term harvesting objective approach Hausner search strategy
- information retrieval exploratory search search as learning search tactics Bates search strategies Marchionini evaluation
- systematic reviews search methods supplementary search citation searching comparative evaluation database selection searching grey literature
- exploratory search Marchionini from finding to understanding search tactics Bates search stratagems information seeking models
- search strategy optimization systematic review Bramer 2018 thesaurus free text difference PRESS objective approach Hausner
- SuRe Info search methods information retrieval health technology assessment research evidence search methodology
- information retrieval interactive search evaluation stopping criteria saturation systematic review search capture recapture relative recall
Followed primary sources PRESS, Bramer, SuRe Info; attempted Hausner, Bates, 2026 review direct pages; followed SuRe Info chapters. Results not fully exported or counted, token/cost/wall-clock measurements unavailable. Eleven leads logged; not a complete collection, not verified independent performance. No formal full-text PDF review.

## Next actions
MR-01/MR-02: expand specialist evidence synthesis sources using SuRe Info references and independent academic/IR queries. Examine objective/conceptual search and negative evidence, query-set optimization, multi-stranded search and PRESS. In hybrid mode user may collect Google Scholar/Google results (5–10 per distinct angle, flexible target). Try AI-assisted source discovery when it adds independent useful leads, with attribution. Progress to MR-03–08 after targeted coverage. Stop the initial exploratory pass to register findings, not because of global saturation.
