# H03 enrichment 03 — targeted source verification and provisional novelty adjudication
2026-12-13 | In progress. No comparison-arm freeze or independent evaluation.

## Scope
Continues H03-enrichment02-in-progress.md. Original B0 (65 candidate units) and enrichment01 (14 more) unchanged. All analysis of Reddit uses the owner-supplied export; no direct Reddit fetches. No changes to engine code or access restrictions.

## Corpus integrity
On all 8,398 unique Reddit IDs, normalize body whitespace and case and hash bodies of at least 20 words. Found 12 exact-text duplicate groups containing 53 records (41 excess copies, all current-date eligible). Most large groups are moderation/bot messages. Retain all original records and mark duplicate group IDs, rather than deleting records. Short text not assessed by this duplicate test.
On 367 posts with >=40 words, char 4–5-gram TF-IDF cosine >=0.85 returned 6 pairs. Four near-identical same-author pairs (1yjjcfn/1yj8fjf, 1ct2h58/1ct21s7, 1owmoap/1ownhc8, 1xntbj8/1xntbrl) cannot count as independent experiences; one same-author related pair (177ml5k/14huwgd) and one high-overlap different-author pair (1ygeiw7/y0f3pm) need context adjudication. Threshold is a diagnostic only, not a relevance gate or proof of copying.

## Google audit
Of 95 non-Reddit URLs, 45 have been attempted across the stages (28 HTML responses, 17 errors or unusable responses), 9 restricted platform URLs not opened, 41 not yet opened. 18 distinct Google URLs are marked HTML_evidence_extracted. The 187 Reddit candidate IDs are unchanged (12 match supplied Reddrix thread IDs; 175 not retrieved in export). HTML access does not imply full review or relevance.
This stage opened 19 previously unopened URLs and revisited the already opened Mozilla support thread. Several retrieved pages were excluded from evidence extraction because of scope (Plex server), intentions rather than completed migration, historical dates or lack of incremental value. No direct X/Facebook or Reddit opens.

## Evidence ledger
29 additional candidate observations (19 from 12 Reddit records, 10 from Google), for a cumulative 89 observations, 55 distinct direct source URLs, 57 Reddit and 32 Google observations.
A provisional director semantic review of every ledger row against the existing H03 baseline/enrichment and other ledger entries yields:
- 58 potential incremental information groups (N01–N58).
- 24 corroborations or contextual counterexamples (retain evidence without new-unit credit).
- 7 qualified candidates (uncertain causation, historic status, limited scope or weak comparison; retain separately).
This is a non-independent adjudication of candidate summaries, not a full primary-source revalidation, an exhaustive review of the 8,398 records or a final count of useful verified units. Some N groups may be merged on independent review. Do not equate 79 + 58 with validated final findings. Final answer satisfaction and distinct verified units remain separate endpoints.

## Examples of newly considered practical dimensions
- Proton game library on NTFS versus ext4: individual Dying Light case resolved by moving library, https://www.reddit.com/r/linuxmint/comments/1xs1jrt/ .
- Computer replacement after a successful year on Ubuntu: new Intel/NVIDIA laptop and Arch/Garuda had unresolved gesture and sound issues, https://www.reddit.com/r/linux/comments/1fp938c/ .
- Pre-migration cross-platform software habits after 18 months, https://www.reddit.com/r/linux/comments/1yicy9f/ .
- Web-to-app authentication blocked Fusion 360 despite starting it, https://www.reddit.com/r/OS_Debate_Club/comments/1yhp24t/comment/19txhmicol0x1/ .
- CAD VM compromises: Rhino/Grasshopper usable after graphics settings adjustment, with occasional memory exhaustion, https://discourse.mcneel.com/t/rhino-on-linux-gathering-users-who-want-or-seed-to-switch-to-linux/211039?page=3 .
- Office template compatibility and calendar sync: https://forums.linuxmint.com/viewtopic.php?t=427188 .
- Cross-OS Thunderbird profile transfer, reported by experienced contributor, https://support.mozilla.org/en-US/questions/1557760 .
- WoW launcher selection: https://us.forums.blizzard.com/en/wow/t/linux-vswindows/2251618 .

## Local artifacts
H03-evidence-candidates-v3.csv (89), H03-evidence-adjudication-v3.csv (89 rows with provisional relation, claim group, justification), H03-google-audit-v3.csv (282), H03-reddrix-screening-v3.csv (8,398, exact text duplicate groups and v3 extraction marker). Raw corpus and author text not committed.

## Remaining
Complete semantic screening of remaining Reddit records, especially accessibility and unmarked records; assess remaining 41 Google non-Reddit URLs; corroborate technical claims against official documentation; resolve date/parent gaps; then deduplicate all candidate units jointly and freeze enriched report before independent comparison. No external comparator received. Do not claim completion or superiority. No modifications to frozen B0 or enrichment01.
