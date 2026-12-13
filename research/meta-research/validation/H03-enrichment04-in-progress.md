# H03 enrichment 04 — completed Google access attempts, focused longitudinal review
2026-12-13 | In progress. No final freeze or independent evaluation.

## Scope
H03-brief.md unchanged. B0 (65 candidate units), enrichment01 (14), and enrichment03 unchanged. All Reddit evidence derived from the owner-provided JSONL export; no direct Reddit fetches or platform-control circumvention. Existing access policy unchanged.

## Google audit
Reopened local v3 CSV and attempted all 41 previously unopened non-Reddit URLs: 19 HTML responses, 22 inaccessible. Cumulative across all 95 non-Reddit URLs: 47 HTML responses, 39 failed/unusable responses, 9 restricted platform URLs not opened. No untouched eligible non-Reddit Google URLs remain. HTML responses are not equivalent to relevant or exhaustively reviewed sources. Several are server migration, institutional announcements, general advice or vendor marketing; they do not earn experiential evidence credit. Followed one useful child link (Paul Broadwith's KVM article), counted separately from the original CSV URL. 187 Reddit thread IDs in Google results: 12 represented in supplied export, 175 not retrieved; do not infer their content. Original Google audit rows and all unsuccessful statuses preserved.

## Focused corpus review
Inspected source text of 18 Reddit records marked in v4 (14 posts reviewed for relevant passages, 4 comments from targeted workflow searches); extracted evidence from 14 of these. Other comments surfaced by search remain unadjudicated. These marks indicate source-text inspection, not complete review of every passage. Reviewed posts include one-year positive/mixed/negative cases, a multi-distro failure, older hardware, home theatre, new hardware, gaming and work flows. Several were previously represented in the ledger; only new observations or materially useful corroborations were added. Accessibility lexical search of current-date comments returned little directly usable first-person evidence. Additional Web Search for that gap found a relevant first-person accessibility account in indexed text, but its full page was inaccessible; marked qualified, not verified-new. Four additional targeted web search strings; technical checks on Proton/NTFS, virtiofs and RTC. No direct Reddit page opens.

## Ledger
33 appended rows: 23 from supplied Reddit export, 6 from Google-discovered sources, 4 from supplementary technical/gap research. 19 provisional incremental groups, 11 corroborations, 3 qualified. Total ledger v4: 122 observations, 77 direct URLs; 77 new-candidate groups (N01–N77), 35 corroborations, 10 qualified. These are director classifications, not independent gold labels, verified final units, or a score. Earlier rows preserved byte-for-byte in meaning; no freeze. Some historical material is retained explicitly marked (e.g. 2021 experience reported 2022). Earlier v3 evidence marker may differ from actual ledger source_record; use exact source IDs.

## Selected additional observations
- A snapshot rollback followed by inability to log in (Fedora 35/Timeshift): https://www.reddit.com/r/linuxquestions/comments/vjvkab/ . Cause unknown. Counterbalance to the general recovery advice.
- Two older computers became more usable according to one owner after changing Cinnamon to MATE; same owner also encountered document-layout differences and used Word Online: https://www.reddit.com/r/linuxmint/comments/1vahw2o/ .
- Home theatre Fedora/KDE: AirPlay versus HDMI routing, automatic receiver wake, 7.1 test channels but stereo playback, and RDP black screen; unresolved or partially solved: https://www.reddit.com/r/Fedora/comments/1sr8bka/ .
- One-year Bazzite video editor used HandBrake to transcode material unsupported by Resolve Free; exact codecs not specified: https://www.reddit.com/r/Bazzite/comments/1vb87lj/ .
- After nearly one year, user reports faster laptop and better battery life but recurring peripheral problems and considers switching back: https://www.reddit.com/r/linuxsucks/comments/1fnv187/ . Intention, not completed return.
- Garuda beginner returned to Windows after freezes and difficulty supplying diagnostic data: https://forum.garudalinux.org/t/learning-resources-for-garuda-for-complete-beginner/27237 . Suggested LTS kernel not confirmed to resolve.
- Native Godot editor failed on Ubuntu Budgie after Windows migration; no cause or successful solution confirmed: https://forum.godotengine.org/t/godot-4-compatibility-mode-for-linux/53703 .
- Persistent Windows guests after 18 months on Linux, VMware to KVM/virt-manager transition and host/guest integration: https://blog.pauby.com/post/howto-best-windows-guests-linux-kvm-qemu/ . File-sharing mechanism supported by https://virtio-fs.gitlab.io/howto-windows.html .
- Proton issue #7143 reproduces NTFS prefix ownership errors and improvement on ext4: https://github.com/ValveSoftware/Proton/issues/7143 . Corroborates prior N39; does not establish that all NTFS libraries fail.
- ArchWiki RTC guidance indexed: https://wiki.archlinux.org/title/System_time ; full open blocked, cite as indexed technical context only.
- Accessibility gap: https://devinprater.substack.com/p/ai-wont-fix-linux-accessibility ; indexed first-person account, full article inaccessible. No prevalence or universal current-state claim.

## Artifacts
Local H03-evidence-candidates-v4.csv (122), H03-evidence-adjudication-v4.csv (122), H03-google-audit-v4.csv (282), H03-reddrix-screening-v4.csv (8398) actually written and checked. Raw corpus and author text not committed. 

## Remaining
Semantic review of the remaining Reddit corpus; assess quality of unresolved/qualified cases and source context, especially accessibility and work constraints; jointly adjudicate distinct information units including baseline, corroboration and contradiction; create final practical response and freeze enriched report before comparison with independent Web Search comparator. Comparator not supplied yet. No winner, percentage gain or exhaustive-review claim.
