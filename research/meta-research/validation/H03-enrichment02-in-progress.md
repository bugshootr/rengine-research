# H03 enrichment 02 — corpus audit and preliminary extraction
2026-12-13 | In progress, not frozen or independently evaluated.

## Scope and input
H03-brief.md unchanged. B0 frozen (65 candidate information units), pre-manual enrichment (14 additional candidates) unchanged. Owner supplied Google CSV (282 unique exported URLs) and Reddrix JSONL (8,398 unique IDs). All 11 Reddrix queries represented; completion of each query cannot be inferred merely from representation. Owner reported authorization to use Reddrix; this note records analysis of supplied exports, not a change to HANDOFF.md restrictions or an authorization to bypass platform controls. No direct Reddit, Facebook or X opens during this analysis.

## Reconciled metrics
- 443 posts, 7,955 comments. 481 distinct parent threads: 443 post records plus 38 missing parent posts.
- Record timestamps: 7,882 in 2022–2026 (507 in 2022, 375 in 2023, 630 in 2024, 1,453 in 2025, 4,917 in 2026); 516 before 2022. Original script's H03DateStatus flags 7,339 in_range, 573 parent_missing, 486 before_2022. The latter includes 28 actually current comments on older threads; 515 parent_missing comments have current timestamps. Keep actual date eligibility separate from parent context status.
- 528,722 body-text whitespace-separated words across raw export. 456,156 words in original in_range subset.
- Google: 187 Reddit thread IDs, 95 other URLs; 8 Google Reddit threads match exported posts, 4 additional match comments-only threads; intersection 12, union 656, Jaccard 1.83%. 175 Google thread IDs absent from Reddrix export; discovery-only, not validated or retrieved. 469 Reddrix-only thread IDs. Do not equate source discovery with information value.
- All 8,398 Reddrix records triaged offline by date, thematic keyword matches, first-person/action/duration markers, word count, parent and Google overlap. 2,561 current-date records pass first-person/action/20-word marker screen; this is a prioritization marker, not relevance or a hard gate. 3,212 eligible records have no theme keyword; do not discard without review. Keyword counts can overlap and include false positives (e.g. Orca Slicer). 
- All 282 Google rows indexed with overlap and preliminary status; 26 distinct non-Reddit URLs opened, 16 HTML responses, 10 errors/loading/browser checks. 11 URLs yielded extracted candidate evidence; 60 non-Reddit URLs not opened and 9 marked restricted/not opened. No CAPTCHA bypass. HTML is not itself proof of relevance.
- Local candidate ledger: 60 observations from 36 direct source URLs (38 Reddit observations, 22 non-Reddit). Provisional semantic relations to B0/H01-H14 included. These are not 60 verified-new distinct units. No external comparator received; no performance winner.

## Examples of useful evidence
- One-year Arch/KDE/AMD gaming case: Battle.net/Ubisoft launcher updates resolved with runner changes; G502 DPI profiles workaround; USB hub boot delay unresolved cause; eventual kernel support for RGB/fan control. https://www.reddit.com/r/linux_gaming/comments/1q7q1e5/
- Six-month CachyOS case: repeated dual-boot switches for Windows-only work apps created recurring friction despite favorable driver and gaming experience. https://www.reddit.com/r/linux4noobs/comments/1yiw8i3/
- HP OMEN 16 6800H/RTX 3060: self-reported battery life 6.5–7 h Windows, ~2 h initial Linux, ~10 h after multiple power/graphics changes; not controlled. https://www.reddit.com/r/linux4noobs/comments/17i5xek/
- RME Babyface/Zen 4/Bitwig: Ubuntu 24.10 low-buffer audio problems versus CachyOS 64-sample buffer with ~20 virtual instrument tracks after scheduler/realtime configuration; no controlled comparison. https://www.reddit.com/r/linuxaudio/comments/1iknlnz/
- Music producer returned after four months: Studio One/Cubase, Kontakt, orchestral articulation and compatibility-layer maintenance. https://www.reddit.com/r/linuxsucks/comments/1hm9ts6/
- University rejected third-party OneDrive authorization, illustrating organization policy as a separate blocker. https://www.reddit.com/r/selfhosted/comments/1u6it0k/
- Selective OneDrive sync configuration corrected on Mint. https://www.reddit.com/r/linuxmint/comments/1t158vm/
- Zorin/Mint one-year user reported Night Light, printer and update-bandwidth differences. https://forum.zorin.com/t/from-windows-to-zorin-to-mint-and-back-to-zorin-some-feedback/37540
- BricsCAD users reported UI scaling workaround and Cinnamon dialog defects resolved with KDE, along with xref performance and crashes. https://forum.bricsys.com/discussion/40167/moving-from-windows-11-to-linux-mint-22-2
- Pianoteq users reported audio latency/crackle tradeoffs, licensing behavior on same hardware, and differing fullscreen stability. https://forum.modartt.com/viewtopic.php?id=12682
- Two-month Mint user returned because Dropbox/Google Drive sync and Zoom scheduling were inadequate. https://www.kevinthetechguy.ca/p/the-truth-about-switching-to-linux
- RPG Maker MZ through Proton performed acceptably in a brief trial while native MV lagged; not longitudinal. https://forums.rpgmakerweb.com/threads/state-of-rpg-maker-on-linux.183686/

## Local artifacts (not committed; preserve raw corpus privately)
H03-reddrix-screening.csv: all 8,398 records, original and timestamp eligibility, parent context, theme markers.
H03-google-audit.csv: all 282 exported URLs and status.
H03-evidence-candidates.csv: 60 sourced candidate observations, limitations, provisional baseline relation.
Raw corpus and authors' text not uploaded to GitHub by this stage.

## Next steps / blockers
Complete semantic review, including unmarked and missing-parent records; open remaining eligible non-Reddit candidates; confirm technical claims from official sources, separately from anecdotal reports; retrieve remaining Reddit candidates only via authorized workflow where permitted. Do not treat 60 as final marginal gain; deduplicate jointly against 79 existing candidates and preserve contradictory evidence. Accessibility is undercovered by the lexical screen. New claims, date ambiguity, non-Reddit access failures and out-of-scope search hits need adjudication. Freeze an enriched report only after the actual work is complete, then evaluate against independent comparator (normal Web Search, disclosed criteria) with information units and final answer satisfaction reported separately. No independent comparator received yet. No edits to validated/ or experimental/ engine code or frozen documents.
