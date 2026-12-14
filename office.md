# OFFICE
Evidence: src= original R IDs; rows= corrected row IDs; H=historical claims; U=recent full units; X=redirect; aliases=exact duplicate historical IDs with identical evidence. Source metadata and precise evidence in companion indexes. Reports are attributed, not independently verified facts.

## Recent thematic units

### Cloud / rclone and self-hosted migration preference
U office/OF001 | rows=P042:9 | src=R7016,R7017,R7018,R7019,R7020,R7058 | rclone mount/sync OneDrive, OP plans secure on-prem when hardware/time/money available privacy primary; [reports/advice; Shared folders and cross-platform sync]

### Cloud alternative / kDrive preference
U office/OF002 | rows=P041:16 | src=R6854,R6867,R6869,R6870,R6871,R6872 | kDrive after2mo research, highly satisfied Swiss Infomaniak storage in Switzerland/privacy motivation https://www.infomaniak.com/de/ksuite/kdrive [distinct reports; OneDrive clients]

### Cloud sync / Cloud alternatives
U office/OF003 | rows=P050:47 | src=R6745,R6746,R6747 | NextCloud, Pcloud, MEGASync reported working and Dolphin integration firsthand; encryption support uncertain; OP says Nextcloud group encryption unsupported, considers Seafile, asks MEGA business client support; teams/user/group permissions required [2020 claims/questions]

### Cross-platform sync / Celeste and Syncthing alternatives
U office/OF004 | rows=P042:9 | src=R7016,R7017,R7018,R7019,R7020,R7058 | Celeste https://flathub.org/apps/com.hunterwittenborn.Celeste specific folders instead of XDG symlinks (recommender not user), firsthand Syncthing home server + Syncthing-Fork phone no web interface; OP plans Celeste/rclone/backup study before internet exposure, locale mapping capability uncertain [reports/advice; Shared folders and cross-platform sync]

### FileCloud / historical Linux client failures and package uncertainty
U office/OF005 | rows=P050:46,P050:48 | src=R6744,R6748,R6749 | P050:46 May2020 evaluation most clients Arch Linux; asks whether improved since 2019 shortcomings, no verified answer. Historical quoted Ubuntu18.10 client failed launch, remove /dev/null redirection in filecloudsyncstart.sh to diagnose missing libpng12.so.0; no .desktop menu entry; Snap/Flatpak/AppImage suggested for distro-independent libraries. https://shnosh.io/linux-filecloudsync-install/ ; https://www.linuxuprising.com/2018/05/fix-libpng12-0-missing-in-ubuntu-1804.html . P050:48 separate claim sync client works, OP cannot locate FileCloud client in AUR and asks exact package; unresolved identity, no current compatibility proof.

### Google Drive / alternative sync implementation and Dropbox outcome
U office/OF006 | rows=E004:24 | src=R6960,R6961,R6962,R6965,R6966,R6967,R6970 | thin-client criticism vs Dropbox-like sync project using GNOME token needs more tests; Dropbox reliable headless after full migration [reports/leads; Google Drive GNOME/Fedora Dec2026]

### Google Drive / reported rsync throughput
U office/OF007 | rows=E004:24 | src=R6960,R6961,R6962,R6965,R6966,R6967,R6970 | rsync alleged400GB at gig saturation~30min (reported figures inconsistent with nominal throughput, unverified); [reports/leads; Google Drive GNOME/Fedora Dec2026]

### Google Drive GNOME/Fedora Dec2026 / Selfhosted/cloud mix
U office/OF008 | rows=E004:25 | src=R6963,R6972,R6973,R6974,R6975 | Big-tech money/data avoidance, TrueNAS own box, OpenCloud plus Google Drive public sharing, NAS alone insufficient for occasional public Drive mount, OneDrive+Google Drive+local NAS handy [preferences/workflows]

### Insync / conflicting reliability and data-loss reports
U office/OF009 | rows=P041:16 | src=R6854,R6867,R6869,R6870,R6871,R6872 | Insync unreliable per OP, another perfect GUI corporate/Teams shares, no harder than OneDrive to set up, recommended for nontechnical users, separate bug removed all local files recovered from cloud Trash, switched manual rclone bisync; [distinct reports; OneDrive clients]

### OneDrive / abraunegg business library disagreement
U office/OF010 | rows=P042:3 | src=R6716,R6717,R6718,R6719,R6721,R6722,R6723,R6724,R6725 | abraunegg/onedrive free daily work years, OP basic OneDrive good but business/SharePoint library problems and full sync unwanted, reply near-zero issues unless outdated Ubuntu package; [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

### OneDrive / abraunegg capabilities and distinct deployment reports
U office/OF011 | rows=P015:11,P028:14,P041:10 | src=R3162,R6505,R6687,R6727,R6784,R6796,R6810,R6811,R6812,R6813,R6817,R6819,R6855,R6942,R6977,R6980,R6981,R6983,R6987 | abraunegg/onedrive https://github.com/abraunegg/onedrive free/open-source bidirectional native client for personal/business/M365/SharePoint libraries/shared folders, Linux/Unix/FreeBSD/OpenBSD; multiple accounts, upload/download-only modes and filtering/selected directories; optional GUI https://github.com/bpozdena/OneDriveGUI. P041:10 repeated developer descriptions 2020–26 (not independent tests): dry-run, state cache, WebSocket near-realtime cloud/inotify local, multithread/bandwidth/resume/integrity/conflict handling/Trash/libnotify/deletion safeguards after config changes; OAuth2 native/device Entra/Intune SSO broker, single/multitenant US govt/Germany/China21Vianet, national clouds for data residency, cross-platform packages, desktop/headless Docker x86_64/ARMHF/AARCH64/Podman. P015:11 2023/25 lists add Docker i686 in2025, alternate sync_dir https://github.com/abraunegg/onedrive/blob/master/docs/USAGE.md#sync_dir ; one Windows+multiple Linux hosts sync success another confirms; 2025 reply alleges prior list copied without attribution https://wiki.ubuntuusers.de/OneDrive/ unverified, no technical correction. P028:14 2022 student multi-year successful use, reauthorize/update roughly yearly, another tested ~2021, Mint repo package suggested; separate poor behavior with many concurrent clients. Dated feature claims and scoped reports, not current tested matrix.

### OneDrive / browser and commercial options
U office/OF012 | rows=P041:13 | src=R6505,R6507,R6687,R6688,R6694,R6727,R6796,R6855,R6873,R6942 | browser; Insync/ExpanDrive listed paid (Jan2026 report ExpanDrive now free but business login failed); [dated claims/links; OneDrive clients]

### OneDrive / commercial Insync and ExpanDrive licensing and use
U office/OF013 | rows=P015:8,P028:17 | src=R6634,R6635,R6636,R6783,R6814,R6815,R6816,R6817,R6819 | Insync paid closed-source cross-platform selective local files/folders, historical one-time inexpensive purchase praised, newcomer success and cost worthwhile per others (P015:8). P028:17 https://www.insynchq.com/ paid per license, OneDrive/GDrive/Dropbox support; Windows user switched from GDrive after workflow-breaking Google change, Insync works as expected and files available Linux/Windows, another favorable report; ExpanDrive commercial alternative; sync+backup vs sync-only package difference asked/unresolved. Dated reports/licensing claims, no current price/reliability guarantee.

### OneDrive / ExpanDrive KDE mount performance, lifecycle and exit behavior
U office/OF014 | rows=P042:1,P042:2 | src=R6713,R6714,R6715,R6720,R6725,R6838 | P042:1 Jan2026 Slimbook OS KDE Wayland OP after years rclone/broken sync/web prefers proprietary FUSE mounts ~/ExpanDrive/OneDrive and ~/ExpanDrive/SharePoint normal folders visible to apps, no full sync/duplicates; O365 daily stable, Internet required, rare crashes; Quit ExpanDrive/full exit vs tray kill/window close leaves half-alive stuck mounts/errors until reboot; free tier up to10 users claimed, unsponsored. P042:2 alleged shutdown ~1y earlier now new ownership, still operating but painfully slow per other vs OP fine; https://www.reddit.com/r/expandrive/comments/1f6uglf/be_warned_expandrive_has_closed_down_do_not_buy/ unread; unidentified commercial client KDE/GNOME per-file sync status expensive after trial, switched back rclone, OP suspects ExpanDrive formerly paid-only now free<=10. Conflicting dated reports, unidentified client not assumed ExpanDrive.

### OneDrive / Fedora Kinoite service
U office/OF015 | rows=P041:16 | src=R6854,R6867,R6869,R6870,R6871,R6872 | OneDrive2.5.10 Fedora Kinoite immutable service live updates; [distinct reports; OneDrive clients]

### OneDrive / GNOME GVFS historical versions and corporate suggestion
U office/OF016 | rows=P041:13 | src=R6505,R6507,R6687,R6688,R6694,R6727,R6796,R6855,R6873,R6942 | GNOME46+ limited OneDrive GVFS >=1.58.0 Dec2025/Apr2026 vs >=1.60.0 Aug2026; personal GNOME integration, corporate Insync proposed; [dated claims/links; OneDrive clients]

### OneDrive / Insync and free mount experience
U office/OF017 | rows=P015:17 | src=R6783,R6789,R6790,R6791,R6792 | Paid Insync successful; commenter calls free mount rsync (possibly mistaken name), difficulty opening folders with thousands of files; [reports, not current web verification; OneNote and OneDrive migration]

### OneDrive / Known Folder Move and personal drives
U office/OF018 | rows=P014:8 | src=R7047,R7048,R7050,R7052 | GPO OneDrive Desktop/Documents/Pictures/Favorites redirect, local sync cloud/mobile access, autologin Files On-Demand; personal drives migration saves ~15TB one org; [reports/advice; OneDrive/SharePoint architecture Jul2020]

### OneDrive / konedrive project lead
U office/OF019 | rows=P041:13 | src=R6505,R6507,R6687,R6688,R6694,R6727,R6796,R6855,R6873,R6942 | konedrive https://github.com/kartas39/konedrive Dec12 lead [dated claims/links; OneDrive clients]

### OneDrive / onedriver dated feature list
U office/OF020 | rows=P015:12 | src=R6784,R6977,R6986,R6987 | OneDriver https://github.com/jstaf/onedriver free OSS native on-demand filesystem Personal/Business, no shared folders/SharePoint in2023/2025 list; [dated claims/opinions; OneDrive client selection and backups]

### OneDrive / onedriver Mint cache
U office/OF021 | rows=P015:9 | src=R6634,R6637,R6638,R6639,R6640,R6641,R6712 | OneDriver Mint Software Manager on-demand cached used files; [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

### OneDrive / onedriver on-demand filesystem
U office/OF022 | rows=P028:15,P041:11 | src=R6505,R6687,R6727,R6796,R6809,R6817,R6819,R6820,R6854,R6855,R6942 | onedriver https://github.com/jstaf/onedriver FOSS native on-demand filesystem, whole-drive access without full sync; personal/business, shared folders/SharePoint libraries unsupported in 2023–26 descriptions (near-universal SharePoint backend caveat); downloaded files may remain local, uncertain developer of other client, no realtime sync per OP (P041:11). P028:15 2022 initial Wine possibility speculative, commenter identifies apparent onedriver app from uninspected video https://youtu.be/4mA3_ZX3SIw ; independent recommender favors onedriver after discussion. No VM hydration or current feature test.

### OneDrive / other clients and access comparisons
U office/OF023 | rows=P015:12 | src=R6784,R6977,R6986,R6987 | paid Insync/ExpanDrive, browser; GNOME46 OneDrive access less capable per commenter; Google Drive native on most distros claimed, OneDriver partial success but switch provider advised, contrary abraunegg success [dated claims/opinions; OneDrive client selection and backups]

### OneDrive / rclone access versus sync
U office/OF024 | rows=P028:16,P041:12 | src=R6505,R6687,R6693,R6727,R6730,R6732,R6796,R6812,R6817,R6855,R6942 | rclone https://rclone.org/ free/open-source CLI one-way copy/sync manual/cron/systemd; bisync advanced caveats; FUSE mount on-demand VFS cache different reliability and semantics from sync; SharePoint limitations despite mounting both https://rclone.org/onedrive/ ; one user claims similar experience middleware across platforms (P041:12 2023–26). P028:16 (2022) guide https://itsfoss.com/use-onedrive-linux-rclone/ and browser fallback; list calls native client/onedriver/commercial/browser/rclone five reliable approaches, not established exhaustive. Feature descriptions/advice, no guaranteed bidirectional equivalence.

### OneDrive / rclone one-way and SharePoint caveats
U office/OF025 | rows=P015:12 | src=R6784,R6977,R6986,R6987 | rclone free OSS one-way sync, SharePoint limitations; [dated claims/opinions; OneDrive client selection and backups]

### OneDrive / rclone remote access exploration
U office/OF026 | rows=P015:9 | src=R6634,R6637,R6638,R6639,R6640,R6641,R6712 | rclone mounts online OneDrive in Nemo, cache/poll tuning, user explores per-folder remote/no cache vs always-local sync vs usage cache, share-link commands and proposed scripted context menu/GUI (complete equivalent workflow not established); free CLI steep mounting learning curve https://rclone.org/ ; beginner AI-assisted setup15min due outdated guides, understand commands cautioned [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

### OneDrive / rclone usability and plug-and-play preference
U office/OF027 | rows=P042:3 | src=R6716,R6717,R6718,R6719,R6721,R6722,R6723,R6724,R6725 | rclone mount works firsthand, OP prefers plug-and-play no cache/mount tuning; [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

### OneDrive / selective sync versus files-on-demand
U office/OF028 | rows=P015:5,P015:6,P041:15 | src=R6628,R6629,R6796,R6861,R6862,R6863,R6864,R6865,R6866,R7024,R7025 | abraunegg supports client-side filtering of selected folders, contrary to claimed mandatory full download (three rebuttals); auto/manual sync config dirs; files-on-demand in progress Apr2026, not demonstrated (P041:15 https://github.com/abraunegg/onedrive). P015:5 May2026 Mint22.3 Zena Cinnamon OP Office365 UI/workflow adjustment despite functional LibreOffice; auth successful, initial full SSD download despite filter/restart; incorrect selective syntax and unstable initial resync diagnosed, fixed sync_dir+sync_list+controlled --resync, only LinuxWorkdesk synced, systemd --monitor stable without affecting other local files. P015:6 developer source leads https://github.com/abraunegg/onedrive/discussions and https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#using-client-side-filtering-rules-to-determine-what-should-be-synced-with-microsoft-onedrive and https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#performing-a-selective-synchronisation-via-sync_list-file . Scoped solved report, not Windows-style hydration proof.

### OneDrive / shared-folder shortcut failure breaks VBA workflow and Dropbox pivot
U office/OF029 | rows=P014:14,P014:15 | src=R6910,R6912,R6914,R6915,R6916,R6917,R6918,R6921,R6922,R6926,R6927,R6928,R6929,R6931 | P014:14 Jul2024 wealth management student2mo internship halfway, 3 linked xlsm desktop Excel macros required; 2 corporate test accounts initially worked, since lateMay random accounts/PCs shared folders became browser links not Explorer/Excel, thousands allegedly affected/no fix month; independent confirmations disrupted workflows, prior Dropbox→OD migration reluctance; https://answers.microsoft.com/en-us/msoffice/forum/all/shared-folders-on-onedrive-are-appearing-as-a-link/581e271b-6c49-47e3-84fb-5fbd69cbceca ; applied-maths engineering student spent weeks on three files, browser cannot run macros, fears nontechnical boss blaming intern for cloud bug. P014:15 OP immediate Dropbox success editing warning, desktop sync shared recipients/Office coauthoring/autosave/Teams claimed, price objection; another workplace pivot same bug; OP would abandon project without replacement. Dated reports, not blanket Dropbox superiority.

### OneDrive / Ubuntu integration and corporate privacy constraints
U office/OF030 | rows=P042:3 | src=R6716,R6717,R6718,R6719,R6721,R6722,R6723,R6724,R6725 | Ubuntu built-in integration works per user vs OP GNOME-based unsuitable KDE business SharePoint; work clients require M365 despite privacy concerns/NSL link https://office-watch.com/2019/how-the-us-government-accesses-your-onedrive-and-outlook-info-with-nsl/ [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

### OneDrive / Ubuntu native mount
U office/OF031 | rows=P015:9 | src=R6634,R6637,R6638,R6639,R6640,R6641,R6712 | Ubuntu built-in OneDrive mount reportedly keeps data cloud-only; [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

### OneDrive / university tenant consent restrictions and distinct cases
U office/OF032 | rows=P015:20,P042:4 | src=R6520,R6525,R6526,R6529,R6575,R6627,R6705,R6706,R6707 | Organizational authorization can block Linux clients; no demonstrated authorized exception in these cases. P015:20 (2023 Fedora38): university account two apps, one maintainer identifies OneDriveGUI other unnamed, admin consent required, IT refuses; OP asks aggregator, developer explains Microsoft consent and recommends IT security rather than helpdesk review https://github.com/abraunegg/onedrive and https://github.com/abraunegg/onedrive/blob/master/docs/application-security.md , offers GitHub discussion; OP argues OSS/MS API security, awaits response (OSS alone no security proof). P042:4 (Jun–Jul2026 Ubuntu26.04 PhD): university10TB vs250GB laptop/defunded NAS project; native GVFS browse but unreliable editing/permissions; rclone and abraunegg denied, only web manual upload/download officially supported, OIT repeated refusal despite docs; homelab mini-PC considered, official MS client whitelist/no native Linux, on-demand vs full download question unresolved. Separate OPs, not circumvention guidance.

### OneDrive / Windows VM sync-bridge proposal and file sharing scope
U office/OF033 | rows=P028:12,P028:20,P028:21 | src=R6808,R6819,R6820 | P028:12 Feb2022 Ubuntu21.10 work OneDrive/Windows-only apps required; proposes Win11 evaluation VM official sync + SMB share Linux, hypothesizes cloud-only hydrate on Linux access and periodically mark online-only guest; Win10 dualboot retained, asks shared physical store across VM/dualboot vs online-only second client, unanswered; eval expires Mar4, considers Win10 license. P028:20 Windows guest sharing/discovery and Linux smb://VM-IP access; commenter bulk transfers files/games successfully but inefficient continuous workflow, not OneDrive architecture test. P028:21 VirtualBox guest Shared Folders→Auto Mount accessible Windows boot alternative https://www.virtualbox.org/; OP hypervisor unspecified. No confirmed hydration/dedup/continuous sync result.

### OneDrive and Calc / distinct migration outcome
U office/OF034 | rows=P015:17 | src=R6783,R6789,R6790,R6791,R6792 | separate commenter browser OneDrive + LibreOffice Calc transition successful, testing free Dropbox native Linux client, Fedora if family support else Mint Cinnamon; same commenter confirms Oct2025 remains Linux; original OneNote OP outcome unknown [reports, not current web verification; OneNote and OneDrive migration]

### OneDrive client selection and backups / Alpine scheduled sync
U office/OF035 | rows=P015:15 | src=R6984 | Alpine instance abraunegg client cron */30 * * * * /cron/onedrive > /dev/null 2>&1 ; script onedrive --confdir /onedrive/config --syncdir /onedrive/data --single-directory Backups --synchronize > /dev/null 2>&1 ; /onedrive/data sync every30min [2023 user setup]

### OneDrive client selection and backups / Rclone/restic
U office/OF036 | rows=P015:14 | src=R6982,R6985 | Rclone single-command sync/mount, encryption/compression claimed; restic with rclone backend deduplicated encrypted periodic backup via cron/systemd timer; CLI overhead, +1 recommendation [advice]

### OneDrive client selection and backups / Speed
U office/OF037 | rows=P015:13 | src=R6978,R6979,R7056 | Mar2024 download/upload speed question: compile v2.5.0-rc1 or wait4–6weeks for v2.5.0 per reply https://github.com/abraunegg/onedrive/discussions/2662 ; July2024 release update requested, no answer in pack [historical ETA not current status]

### OneDrive client selection and backups / ThinkServer TS440
U office/OF038 | rows=P015:10 | src=R6976 | 2023 OP8 drives file/Emby server, consumer Office365 five shared1TB accounts (~5TB), mostly cold media, ~100GB active, camera/phone/family photos; wants sync point other drive and incremental backups differentiated frequency [requirements]

### OneDrive clients / Distro currency
U office/OF039 | rows=P041:19 | src=R6508,R6687 | Ubuntu/derivatives conservative stability useful enterprise/appliances but outdated critical packages years, bugs/missing features/security fixes, PPA/build/container workarounds; Debian Testing/Unstable, LMDE,Fedora,Manjaro,Arch,Gentoo suggested; Fedora timely updates and strong integration testing claimed; current libraries/toolchains reduce developer friction; conservative packaging can undermine reliability/maintainability, Arch/Gentoo currency/control, LMDE Debian robustness; separate Aug2026 Ubuntu packaging criticism [developer opinion]

### OneDrive clients / Migration requirements
U office/OF040 | rows=P041:9 | src=R6501,R6503,R6504,R6795 | Win11 directory-like access/development on HP Pavilion14 plus Core Ultra5 125H16GB512GB iGPU128MB; MS community lead https://techcommunity.microsoft.com/discussions/microsoft-365/onedrive-on-linux/1318644; separate tuition/work account >300GB exceeds local disk, wants on-demand/mixed offline, NAS months away; full sync initially downloads everything [Aug2026/Oct2025 OPs]

### OneDrive clients / Multiple clients
U office/OF041 | rows=P041:17 | src=R6797,R6798,R6934 | OP considers both sync/on-demand clients; developer warns never run two different clients simultaneously; other options failed due insufficient admin access, OP considering client or WinApps/WinBoat VM layer, asks whether both safe for tests, unanswered; GNOME46+ to try [Oct2025 exchange]

### OneDrive clients / rclone mount updates
U office/OF042 | rows=P041:14 | src=R6857,R6858,R6859,R6860,R7023 | OP asks cloud↔local latency; local save uploads immediately per commenter, remote changes require polling ~30–60s if frequent (commenter unsure flag --poll-interval) or manual user-service restart when configured (reported rclone --user restart <service name>, syntax unverified); another praises rclone [advice]

### OneDrive clients / Transfer speed
U office/OF043 | rows=P041:18 | src=R6688,R6689 | ExpanDrive business config failed and WebDAV throttling alleged; developer own client Graph/OneDrive REST HTTPS not WebDAV, dynamic rate/concurrency/small-file throttling/backoff, client rate limits/network/CPU/IO/workload shape [Jan2026 explanation]

### OneDrive exclusion Sep2026 / Folder exclusion
U office/OF044 | rows=P014:19 | src=R6602,R6603,R6604 | PowerShell module folder sync block/Intune policy unresolved, admin vs personal scope queried; MS support ticket suggested [questions/advice]

### OneDrive exclusion Sep2026 / VMDK block
U office/OF045 | rows=P014:18 | src=R6598,R6599,R6600,R6601 | Set-SPOTenantSyncClientRestriction existing cloud files stay; first reply claims no downloads/active-sync local removal; separate reply cites upload-only block, downloads continue, subsequent acknowledgement of correction; local removal assertion unresolved, local changes not uploaded, disk cleanup needed; ~8h policy propagation, test one user/client version and next day, sync errors/tickets preannounce; https://learn.microsoft.com/en-us/sharepoint/block-file-types; delay may trigger redundant configuration or premature rollback [contradiction/correction, removal claim unverified]

### OneDrive Linux access / Dedicated Windows syncer
U office/OF046 | rows=P028:19 | src=R6819 | Resilio https://www.resilio.com/individuals/ , Syncthing https://github.com/syncthing/syncthing or Seafile https://github.com/haiwen/seafile sync to OneDrive Windows VM/cheap laptop; commenter prefers Resilio, Syncthing long use fine except phone selective sync allegedly unavailable [proposal and dated experience]

### OneDrive Linux access / MS feedback lead Jul2023
U office/OF047 | rows=P028:22 | src=R6821 | https://feedbackportal.microsoft.com/feedback/idea/35ecb207-a728-ee11-a81c-6045bd8534ad [bare link in OneDrive Linux thread, title/content unresolved]

### OneDrive Linux access / Synology NAS
U office/OF048 | rows=P028:18 | src=R6810 | private cloud, selective folder backup/sync with external cloud; Linux stations sync to NAS via OP-named OneCloud connection, only selected NAS subset syncs to MS OneDrive; preferred over native Linux client [firsthand architecture, exact Synology app unspecified]

### OneDrive Linux access / Windows VM laptop
U office/OF049 | rows=P028:13 | src=R6808,R6819 | usually silent/cool laptop becomes hot/noisy with VM, setup efficiency questioned; low-resource KVM guide https://github.com/Fmstrat/winapps/blob/main/docs/KVM.md suggested, long idle then heavy main-VM tasks may delay Windows responsiveness [firsthand symptoms/advice, no measured remedy]

### OneDrive Linux selective sync / Failures/web
U office/OF050 | rows=P015:7 | src=R6631,R6632,R6782 | OneDrive/OneDriver/rclone CLI copy failures falsely report destination existing, MFA Personal Vault trouble, web fallback; OP web app no offline option, manual download/reupload extra work; separate 2025 onedrive/rclone failures led to MEGAsync native Linux client [distinct reports]

### OneDrive/SharePoint architecture Jul2020 / Azure File Sync
U office/OF051 | rows=P014:3 | src=R7029,R7031,R7035,R7036,R7046 | replicate on-prem shares to storage account, mapped drives/DFS-N or direct Azure access, secondary Azure/site server replication replacing DFS-R/robocopy; tier frequently used files locally e.g.4TB SSD+80TB cloud, OP proposes Ryzen3 2TB NVMe local replicas; simpler existing shares, cloud identities not necessarily needed for normal local access; https://docs.microsoft.com/en-us/azure/storage/files/storage-sync-files-planning https://docs.microsoft.com/en-us/azure/storage/files/storage-sync-cloud-tiering [advice/illustrative capacity, no cost answer]

### OneDrive/SharePoint architecture Jul2020 / Drive mappings
U office/OF052 | rows=P014:7 | src=R7040,R7045,R7050 | user GPO reconnect/persistent rather than scripts, force VPN SSO/cert/2FA, maintain domain trust/control even cloud [advice]

### OneDrive/SharePoint architecture Jul2020 / Hybrid workflow
U office/OF053 | rows=P014:6 | src=R7050,R7051,R7052 | SharePoint not drop-in or on-prem mesh, some data local; SMB high-latency remote poor vs SP improvement, office may downgrade; sync only daily libraries due local space/browser others; one removed on-prem shares uploaded SP, generally works except simultaneous offline edits conflict/ticket; GPO sync libraries Explorer folder hit/miss [reports/advice]

### OneDrive/SharePoint architecture Jul2020 / Server2019 on-prem
U office/OF054 | rows=P014:1 | src=R7028,R7030,R7038,R7041,R7046 | ~300 users,30+ shares logon net use scripts group-based (Sales G:), VPN maps disappear between logons slow rerun; management resists nested consolidation, overlapping groups duplicate maps; O365 Business Standard Dell quote,500GB–1TB/user Azure cost/CPU/AD sync concerns, pricing unanswered; R7046 separately asks monthly per-user Azure-primary cost if onsite server removed or backup only; no current cloud products, seeks to reduce remote VPN/map burden; asks whether domain login shows storage under This PC, UX untested [OP and separate question]

### OneDrive/SharePoint architecture Jul2020 / SharePoint migration
U office/OF055 | rows=P014:4 | src=R7031,R7037,R7038,R7039 | several months legacy DMS transition mostly end-user training vs technical work, architecture critical; migration guide https://docs.microsoft.com/en-us/sharepointmigration/fileshare-to-odsp-migration-guide ,150+ licenses FastTrack engineer claim, plans https://www.microsoft.com/en-gb/microsoft-365/sharepoint/compare-sharepoint-plans?SilentAuth=1&f=255&MSPPError=-2147217396 ; coauthoring seamless/no noticeable lag except macros per reply, identity provider queried; changes access/work/collaboration, prior architecture research advised [report/advice dated]

### OneDrive/SharePoint architecture Jul2020 / WebDrive
U office/OF056 | rows=P014:9 | src=R7053 | stable mappings logoff/reboot claimed, drive letters Explorer/native apps, default no local sync, Backup Sync/offline options, https://www.webdrive.com https://www.webdrive.com/download; downloadable trial offered [vendor promotion]

### OneNote and OneDrive migration / Authentication
U office/OF057 | rows=P015:19 | src=R6787,R6788 | Jan2026 Mint22.1 onedrive2.5.9 browser redirect briefly shows URL needed for terminal copy/paste then wrong-page tab, photo incomplete, bookmark manager copy succeeded, may abandon utility if difficulty persists; easier URL method linked https://www.reddit.com/r/linuxquestions/comments/1qabord/comment/nz7hqjx/ not described [report/unreviewed lead]

### OneNote and OneDrive migration / Fedora packaging
U office/OF058 | rows=P015:18 | src=R6785,R6786,R6793 | Jun2025 Fedora42 binary package without source build requested; maintainer doesn't handle packaging, typical Fedora/EPEL package https://koji.fedoraproject.org/koji/packageinfo?packageID=26044 and auto ticket https://bugzilla.redhat.com/show_bug.cgi?id=2370427 , plans contact packager; Nov2025 Fedora sudo dnf install onedrive then run/browser auth daily use reported https://github.com/abraunegg/onedrive/blob/master/docs/install.md  [dated reports]

### OneNote and OneDrive migration / Win10→Fedora
U office/OF059 | rows=P015:16 | src=R6780,R6781 | OP10y OneNote screenshots/printed files/lists desktop+Android, years OneDrive photos, continued reference/edit/backup needed; family Fedora technical support; 3-client comparison lead https://linuxbsdos.com/2025/03/22/3-onedrive-clients-for-linux/  [Apr2025 requirements/link]

### Other sync scenarios / Privacy
U office/OF060 | rows=P041:25 | src=R6701,R6702,R6703,R6704 | background sync even untouched folder concern, migrating Windows files too large/slow to download, AUR abraunegg-git https://aur.archlinux.org/packages/onedrive-abraunegg-git/; IP/metadata/unencrypted contents accessible, nonfree client risk; Tor+WebDAV+Tomb/Cryptomator suggested, unreviewed https://linuxnewbieguide.org/onedrive-client-linux/ https://www.dyne.org/software/tomb/ https://cryptomator.org/ but OP advanced/already plaintext; rclone moved GB and anti-tracking claim unverified, idle monitoring question unresolved [2018 exchange]

### Other sync scenarios / SharePoint
U office/OF061 | rows=P041:23 | src=R6726,R6731,R6733 | organization majority Linux no issue yet, asks SP/OneDrive/Dropbox preference; rclone mounting suggested; SP HTTPS/WebDAV supported Linux per former user, org migrated stack after dedicated resource left/no willing maintainer [2023 report/advice]

### Other sync scenarios / Steam Deck
U office/OF062 | rows=P041:24 | src=R6941,R6942,R6943,R6944,R6945,R6946,R6947,R6949,R7027 | Windows symlink sync for non-SteamCloud saves/mod configs/custom covers/banners/RetroArch playlists/saves/states, wants SteamOS equivalent; client install problems lack .exe, AUR not straightforward pacman SteamOS Gitlab CI signature corruption alleged; Steam Deck install remains unresolved, no successful installation demonstrated; distro package preferred, compile last resort https://github.com/abraunegg/onedrive/blob/master/docs/INSTALL.md; Insync ~$40 one-time Google Drive/OneDrive/dosbox as written, untested Deck no Flatpak/OOTB install [2023–24 reports and advice]

### Shared folders and cross-platform sync / Fedora Silverblue Sep2026
U office/OF063 | rows=P042:10 | src=R6545,R6546,R6547,R6548,R6549,R6550,R6551,R6552,R6554 | New Linux user full Windows migration wants OneDrive-style online/local sync Android + Office365 editable any client; rclone OneDrive/GDrive easy, Filen reports flawless app mount ~/Documents, Syncthing/Dropbox/Proton suggestions; Ubuntu built-in personal OneDrive works not work account, Insync works work/personal, any office suite claimed; OnlyOffice/LibreOffice [requirements/reports]

### Shared folders and cross-platform sync / Linux-Windows triangle Mar2024
U office/OF064 | rows=P042:8 | src=R7015,R7020 | prior feasibility question https://www.reddit.com/r/linuxquestions/s/OhNNZIIvJ9 uninspected; OP boot-automounted partition, independent GitHub Linux OneDrive client sync/autostart, Linux home folder recognition and replace defaults with symlinks to synced Windows folders, KDE icons preserved (other DE untested), multilingual mapping ~/Documents→/cloud/path/to/Documentos, same principle any cloud sync app; documents/pictures/music/videos shared not dotfiles, Git considered; minimal workflow impact/time, no unresolved symlink problem [firsthand]

### SharePoint / personal OneDrive versus team data ownership
U office/OF065 | rows=P014:2,P041:26 | src=R7000,R7001,R7002,R7003,R7005,R7029,R7031,R7032,R7034,R7040,R7042,R7043,R7049 | Use OneDrive Business for individual/home/work files, team/organizational/personnel records in access-restricted SharePoint libraries to avoid individual account ownership/closure risks. P014:2 Jul2020: OneDrive personal not server sync or mapped drive, client-cloud SharePoint backend single user; team libraries browser or user-selected agent sync, not automatic group login; O365/AzureAD licenses, group membership private vs public, 1TB personal/user claimed; departing employee admin/access risk and deleted AD/AAD account retention uncertain, personal sharing transient/secure files only advised. P041:26 (2021 admin advice): KFM desktop/documents/pictures, custom properties absent OneDrive per user, file history supplemental backup and M365 integration. Historical advice, no universal retention/license guarantee.

### SharePoint / removed SaaS feature and project risk
U office/OF066 | rows=P014:17 | src=R6921,R6923,R6932,R6933 | SharePoint365 key feature removed after >1y planning discovered implementation despite release note review, project scrapped estimated2x cost/3x time/client lost; preserve pivot; [reports/advice; Shared folders browser links Jul2024]

### University OneDrive authorization / Rclone caveat
U office/OF067 | rows=P015:21 | src=R6707,R6708,R6767 | OP rclone seems works and downloading laptop; developer warns one-way copy rather than bidirectional sync, major SharePoint issues and potential overwrite/data loss; OP will investigate [reports/advice]

### University OneDrive authorization Jun-Jul2026 / Access policy/network
U office/OF068 | rows=P042:7 | src=R6579,R6582,R6584,R6585,R6586,R6587,R6588,R6589,R6590 | Use school-supported tools recommendation, PhD not undergrad; unsupported bridging may breach edu agreement FERPA/HEOA restrictions, ask IT allowed access; commenter saw Cyberduck and academic Google Drive users blocked, phishing-based default restriction conjecture; unauthorized credential reuse suggestion not a validated or compliant solution; Tailscale/basic WireGuard favored personal host over Cloudflare tunnel useful for devices unable to install Tailscale; OP plans VPN route [opinions/advice no legal determination or implementation]

### University OneDrive authorization Jun-Jul2026 / Consent route
U office/OF069 | rows=P042:5 | src=R6522,R6523,R6524,R6525,R6526,R6527,R6528,R6530,R6531,R6582,R6583,R6584,R6627 | Insync https://www.insynchq.com reportedly more reliable than MS client but still requires university privileges, headless rclone proposed, https://github.com/kartas39/konedrive lead no approval proof; abraunegg maintainer offers help, recent admin-only authorization URL, escalate Help Desk to Azure admin explain no organizational support expected and project-specific exception; OP repeated denial despite maintainer offer of direct assistance/claimed single-account setting/official licensing, no completed institutional assistance established; institutional consent docs https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#business--enterprise-authentication-and-admin-consent and #authorise-the-application-with-your-microsoft-onedrive-account; old JS workaround obsolete after code fix https://github.com/abraunegg/onedrive/discussions/3558#discussioncomment-17302817 [proposals, no exception secured]

### University OneDrive authorization Jun-Jul2026 / Homelab bridge
U office/OF070 | rows=P042:6 | src=R6575,R6576,R6577,R6578,R6579,R6580,R6581,R6582,R6583,R6584,R6645,R6646 | Proxmox mini-PC Windows Server VM official OneDrive client + selfhosted file share Ubuntu laptop, Cloudflare tunnel previously used for GitLab, wants avoid open ports; VM if hardware adequate, dualboot native performance or Windows Ubuntu container/debloat/drivers suggested, laptop too weak dualboot home machine maybe adequate; Windows SSH/rsync possibility, no completed test; custom computational models Windows unsupported/WSL buggy, old weak laptop Linux lighter; Logseq/Zotero continuous notes/articles sync manual web impractical current workaround [OP/proposals]

### VBA/Access / mapped drives versus cloud
U office/OF071 | rows=P014:17 | src=R6921,R6923,R6932,R6933 | former VBA/Access mapped drives slow remote sites vs cloud benefits; [reports/advice; Shared folders browser links Jul2024]

### Backup / redundancy, sync and filesystem recovery
U office/OF072 | rows=P042:9 | src=R7016,R7017,R7018,R7019,R7020,R7058 | redundancy worthwhile if storage affordable, separate sync/access, filesystem failure recovery via full backups + continuous cross-device sync, linked case https://www.reddit.com/r/btrfs/comments/1bm2c4t/recovering_from_a_messy_enospc_situation_after/ uninspected; [reports/advice; Shared folders and cross-platform sync]

### OneDrive / Mac stale path error and separate cases 2026
U office/OF073 | rows=P015:1,P015:2 | src=R6902,R6904,R6905,R6906,R6907,R6908 | P015:1 Feb2026 Mac genealogy archive Internet Archive long filename triggered path-too-long/forced quit, web setup relocation option; filename shortened by >100 chars now shorter than many working paths; web search absent, moving containing folder outside sync and deleting file fail, same obsolete original path on relaunch, recycle/trash empty, web vs app rename queried. P015:2 Mar2026 another cannot rename similar file; Nov2026 unchanged years-old file suddenly requires shortening1 char, deleting cloud+PC shifts error to another file; username length changes local path causing client-specific failures. Distinct unresolved reports, no confirmed remedy.

### OneDrive / path constraints, Windows app support and long-path workarounds
U office/OF074 | rows=P014:20,P014:21,P015:3,E003:18 | src=R6534,R6535,R6536,R6537,R6538,R6539,R6540,R6643,R6644,R6647,R6648,R6651,R6652,R6653,R6654,R6655,R6656,R6657,R6666,R6667,R6668,R6903 | Separate cloud URL vs local/filename/app path constraints; no universal verified limit. P014:20 Jul–Nov2026: 400char cloud URL vs Windows260 local path incl long org root/nesting, sync errors; LongPathsEnabled helps Unicode Win32 but OD engine allegedly not fully honors, shorten root/org name; official docs https://support.microsoft.com/en-us/onedrive/restrictions-and-limitations-in-onedrive-and-sharepoint#filenamepathlengths cited256 unspecified component/path scope, Excel218 target, OSX1024 tentative, OSX commenter not tried registry change. P014:21 7Zip delete/rename workaround; Explorer workarounds rely short filename generation, full compliance would break MAX_PATH shell extensions requiring recompile claim; education against >256 nesting vs longstanding frustration. P015:3 practitioner ~250char limit registry tweak requires per-app support; Explorer reportedly unsupported, 7Zip rename works when Explorer cannot; encountered cloud→local/Dropbox→OneDrive migrations. E003:18 Sept2026 work shared OneDrive name51 chars, mandatory naming/deep dirs; AEC receives external nested folders compounded ~2000char paths; legacy MAX_PATH260 incl null259 visible drive prefix, modern Windows long path up to32k configurable/app support required, Explorer still limited, terminal/PowerShell work per user; long filenames since NTFS3 claim distinct from total path, server/local settings differ; DOpus third-party explorer works, Linux equivalent missed; no permission even desktop shortcut removal without IT ticket. Image https://i.redd.it/rcdss7ru9wph1.jpeg unreviewed. Attributed claims/opinions, not established app limits.

### OneDrive path limit / Reset workflow
U office/OF075 | rows=P015:4 | src=R6904 | Shorten web path first; SharePoint shortcut rename or recreate deeper in tree; unlink desktop account, costly reindex favored after repeated lengthy troubleshooting per commenter, fix remaining local folders or remove outer folders/whole OneDrive after backing up unsynced changes, reconnect same folder; long filenames deeply nested in SharePoint contribute per commenter [advice not confirmed on OP]

### OneDrive paths Sept2026 / Other failure
U office/OF076 | rows=E003:20 | src=R6663 | work-mandated OneDrive stuck trying sign-in ~2w [separate report]

### OneDrive paths Sept2026 / Workarounds
U office/OF077 | rows=E003:19 | src=R6659,R6660,R6661,R6662,R6664,R6665 | web access works; shorten via symlink C:/Work to deep folder or mount folder as separate drive; map authorized accessible intermediate folder as shorter drive path (e.g. Z:/your_folder/filename.docx) for open/rename/move, not sync-limit fix; claimed Explorer260 vs SharePoint URL400; DOS short name old workaround current uncertain; file handle creation and directory-local naming permits copying100char file into250char folder but cannot reopen claimed [advice/unverified mechanisms]

### OneDrive stale sync Jul-Aug2026 / Actual outcome Aug5
U office/OF078 | rows=P049:32 | src=R6566 | known affected folders/files seeded Purview audit search, narrowed exact days/time/user, manually sampled list; contractor tender deep folder trees, 22000 folders resynced in huge tree of empty folders, only20 files affected incl12 user's OneDrive; business team checked, PnP PowerShell removal Codex-assisted reviewed and -whatif tested, copied mess separate library for manual recheck; resolved [OP followup]

### OneDrive stale sync Jul-Aug2026 / Commercial lead
U office/OF079 | rows=P049:33 | src=R6574 | FabSoft employee discloses AI File Pro classification based actual content+metadata rather than unreliable folder placement/date after stale syncs [interested vendor claim]

### OneDrive stale sync Jul-Aug2026 / Incident
U office/OF080 | rows=P049:29 | src=R6562,R6563,R6564 | old staff laptop resynced archived company site library; 294000 deeply nested items, new Created dates ~week ago vs older Modified, consistent Created By; Purview/PowerShell considered; existing files possibly overwritten creating newer version containing older content [OP and warning]

### OneDrive stale sync Jul-Aug2026 / Recovery tradeoffs
U office/OF081 | rows=P049:30 | src=R6563,R6567,R6568,R6572,R6573,R6574 | PowerShell could take days; Restore this library or Microsoft PITR within14d suggested, rejects week legitimate work loss, owner informed last resort; verify SharePoint versioning/prior versions before assuming loss; previous-day PITR suggested but pre-sync restore needed for this week-old incident; avoids messy overwritten version stacks [advice/OP decision, restore window claim]

### OneDrive stale sync Jul-Aug2026 / Targeted cleanup
U office/OF082 | rows=P049:31 | src=R6564,R6565,R6569,R6570,R6571,R6574 | filter username Created/Modified dates, Modified By may identify sync user, Created>Modified plus Created By, Get-PnPFile loop, paginate/batch avoid SharePoint throttling, logging/resume for days; audit logs by user/time, Purview/Unified Audit Log or recycle bin/version history fallback, cross-reference overwrite cases, test small subset; full matching scan taking hours; audit-log/recycle-bin/version-history fallback explicitly proposed outside claimed 14d PITR window [suggestions/report]

### OneDrive/SharePoint architecture Jul2020 / Sync failure
U office/OF083 | rows=P014:5 | src=R7033,R7044 | deep nested folders OneDrive/SharePoint sync major CPU/resource processing, constant conflicts/duplicates/overwrites/data loss, deleted items resurrected with computer name; MS support allegedly declines troubleshooting paths over ~80 chars with spaces/special chars even if they work, not an established engine limit, intermittent Fiddler logs infeasible all PCs24h, support says SP not file storage; repeated post same author, not independent evidence [negative report, limit unverified]

### Path limits Jul-Nov2026 / Remediation
U office/OF084 | rows=P014:22 | src=R6541,R6542,R6543,R6544 | pre-migration file share scan checks long paths/macros external references https://lieben.nu/liebensraum/2026/07/thorough-reporting-of-a-fileshare-before-migration-to-sharepoint-and-teams/ ; free existing M365/Excel218 remediation https://github.com/jflieben/assortedFunctionsV2/tree/main/Sharepoint%20Fixes ; actual org Long Name Business Group->LNBG and shallower hierarchy, MS365 UI changed since prior year, higher-level folder rename may be easy if high enough in path per reply, exact method unanswered [author/tool leads and report]

### Sync failures / Tuxedo OS4 Enpass Pro Nov2024
U office/OF085 | rows=P042:19 | src=R6874,R6875 | Flathub app OneDrive auth browser sign-in/grant/open app returns spinner never syncs [OP unresolved]

### Sync failures / Win11 Nov2026
U office/OF086 | rows=P042:18 | src=R6532,R6533 | File Explorer OneDrive uploads indefinite sync pending, pause/resume/reset failed, disconnect/reconnect synced backlog once only, new DOCX/XLSX autosave within hours vs PDFs/PNGs/new folders/content stuck; other devices both directions OK affected PC downloads OK; disable VPN/third-party AV suggested untested [OP unresolved]

### Access failure and alternative workflows
U office/OF087 | rows=P014:17 | src=R6921,R6923,R6932,R6933 | separate access denied2mo finals project3wk scrapped poor support, other user Google Sheets shared/Excel private; former IT worker would have welcomed cloud remote access but feature/service cuts motivate old workflow preference [reports/advice; Shared folders browser links Jul2024]

### LibreOffice Draw and lightweight CAD / LO Draw other workflows
U office/OF088 | rows=P045:26 | src=R5067,R5070,R5071,R5074 | PDF electrical schematic corrections, office OO→LO exclusively for years; academic publication technical diagrams; separate Linux-only >15y heavy LO Draw user for flyers/letterheads, LaTeX preferred over Writer for >couple pages; contributor improving electrical/flowchart/UML shape templates seeks examples [reports/initiative]

### Managed work PC Jun2023 / Isolation proposals
U office/OF089 | rows=P032:17 | src=R6885,R6895,R6896,R6898,R6899 | external OS/VM/network-isolation ideas unverified, authorization essential; commenter reports personal Win10/Zorin/Mint 1TB devices but no evidence of managed-PC privacy; network, screen/endpoint activity may remain observable; separate employee approved Linux host + locked-down AD Windows VM, claim host unseen unsupported; personal device recommended [claims/advice, employer policy constraints]

### Managed work PC Jun2023 / Monitoring scope
U office/OF090 | rows=P032:15 | src=R6876,R6877,R6878,R6879,R6880,R6881,R6882,R6883,R6884,R6893,R6894,R6895,R6896,R6899 | Win10 AD no admin VM personal gaming question; VM setup without admin privileges questioned/unexplained; conflicting claims broad monitoring/everything logged vs probably not direct visibility, actual monitoring depends tools/policy, host screen recording/remote view, keylogging, web traffic/firewall, application allowlist, idle and endpoint logs, VM virtual NIC traffic (Steam detectable), VM disk can be mounted/investigated; one commenter asserts direct guest visibility may be limited, another says not obvious initially but disk investigation possible; host controls remain, no privacy guarantee; corporate VPN whitelist may block VM [claims/advice not guarantee]

### Managed work PC Jun2023 / Security enforcement
U office/OF091 | rows=P032:16 | src=R6877,R6880,R6881,R6891,R6893,R6894 | SSH tunnel to home untrusted resource detected despite content hidden nearly job loss; ThreatLocker blocks/reports untrusted installs; portable registry tweak tool detected by CEO next day despite no install; enterprise IT can reset login/repossess without notice (actual accidental password reset); company property use only approved work, assume monitoring [reports/advice]

### Managed work PC Jun2023 / Work context
U office/OF092 | rows=P032:18 | src=R6886,R6887,R6888,R6889,R6890,R6891,R6892 | OP Heroes3 gaming while waiting access2w, work laptop more powerful than personal, actual job Monday expected; own device policy question, boss tasks/upskill suggested; separate WFH uses personal laptop + USB keyboard switch/two mice, shuts work PC off, avoids personal browsing despite permission [reports/advice]

### Office / personal document editing alternatives
U office/OF093 | rows=P042:17 | src=R6515,R6516,R6517,R6518 | Free online Microsoft apps claimed, LibreOffice/AbiWord/Google Docs export PDF for formatting, LaTeX/TeXnicCenter science learning curve; [advice/individual policy; Work accounts and personal data]

### reMarkable / confidential work notes and proposed offline export
U office/OF094 | rows=P042:14,P042:15 | src=R6555,R6556,R6557,R6558,R6559,R6560,R6561 | Sep2026 reMarkable Pro OP local tags/search, employer-only confidential/proprietary notes cannot leave employer network, wants Connect but not viable for work; employer OneDrive backup/BYOD approval sought; no direct tablet→OneDrive, import/export through reMarkable cloud account not subscription, enterprise account may require corporate approval firsthand, employer-hosted account availability unknown (P042:14). P042:15 proposed offline export Settings Storage USB web interface on, connect approved work laptop, local http://10.11.99.1 download individual notebook PDFs then employer OneDrive client sync; avoids reMarkable account/cloud, weekly manual habit not auto backup; IT may require USB approval, OP to discuss; local address clarified. Proposal not implemented/authorized in source.

### Remote KFM Aug2020 / VPN alternatives
U office/OF095 | rows=P014:12 | src=R6827,R6828,R6829,R6830,R6831,R6832,R6936,R6937,R6938,R6939,R6940 | gpupdate /force + gpresults /r (source spelling, untested) proposed but policy login/restart lacks SBL; CheckPoint secure domain login worked COVID, Cisco ASA SBL suggested; local login VPN switch user fails Cisco AnyConnect terminates session; other VPN similarly disconnects; RDP cache/update/reboot suggestion, TS RDP applies to server not laptop; Always On VPN assumes stable connections, >20k deployed, tests promising but capacity not yet proven [reports/advice]

### Shared folders browser links Jul2024 / Workarounds
U office/OF096 | rows=P014:16 | src=R6911,R6912,R6913,R6919,R6920,R6924,R6925,R6930,R6931,R7026 | local filename VBA gist https://gist.github.com/guwidoe/038398b6be1b16c458365716a921814d breaks on updates, rejected wrong issue; move outside OD/downloads, open directly Excel untested, download/edit/upload or rclone sync+backup linked macro concern; GoogleDrive feasibility macros/dual platform impractical, document reversal [proposals]

### Small office files/VPN Oct2022 / Overlay
U office/OF097 | rows=P013:22 | src=R6759,R6760,R6761,R6839 | Tailscale/ZeroTier/NetBird virtual adapter SD-WAN-like enable/disable, bridging internet/other networks, avoids manual client config; separate use SSH behind router while phone tethered no port forward worked, office scenario untested by commenter [report/advice]

### Small office files/VPN Oct2022 / Segregation
U office/OF098 | rows=P013:23 | src=R6764,R6765,R6766,R6837 | dedicated VPN gateway e.g. OpenVPN Raspberry Pi reduces attack surface/routing exposure vs same file server, Samba/daemon misconfig and vulnerabilities; avoid direct internet business-critical data server absent strong firewall expertise, OS independent; OP asks why extra hardware [security advice]

### VPN and note access / PEN-200 Sep2026
U office/OF099 | rows=P042:20 | src=R6591,R6592,R6593,R6594,R6595,R6596,R6597 | OP says Obsidian/Notion permitted, asks whether exam VPN disrupts OneDrive or Obsidian Sync specifically; VM/Kali VPN vs host OneDrive/Notion traffic uninterrupted per firsthand, run apps on host not VM; Notion offline download and offline copies Kali+host before exam suggested; OP had misunderstood host traffic impact [reports/advice no explicit Obsidian Sync test or independent exam rule verification]

### Work account privacy / personal devices and school employment
U office/OF100 | rows=P042:16,P048:19 | src=R6509,R6510,R6511,R6512,R6513,R6514,R6519,R6842 | Keep personal and employer accounts/data separate; jurisdiction/management/policy determine actual risks. P042:16 Oct2026 graduate university Word license expired, public-school employee account for grad-school application personal laptop; commenters recommend separation including email, allege legal seizure/investigation/mandated reporting risk jurisdiction-dependent, OneDrive sync/removing local copies and hard disentanglement generic allegation not incident; commenter personally shares/emails nonsensitive personal file to work temporarily then unshares, separation reduces stress. P048:19 Apr2023 public school USA, parent missing: work data on personal laptop may be subject to FOIA/legal seizure/lawsuit exposure, separation advised; managed-profile discussion https://discuss.privacyguides.net/t/which-is-better-a-microsoft-managed-work-profile-or-microsoft-apps-directly-in-my-owner-profile/11674/9?u=jonah ; legal access discussion https://discuss.privacyguides.net/t/what-kind-of-access-to-work-data-could-get-your-personal-device-legally-confiscated-in-the-event-of-a-lawsuit-against-your-employer/11853?u=jonah . Uninspected leads, no established legal determination.

### Work accounts and personal data / Acquisition anecdote
U office/OF101 | rows=P042:13 | src=R6739 | 35y employee 95yo cold storage firm4 sites acquired March1, leaves Nov30 voluntarily; >25 personal OneNote notebooks in1TB work cloud, Surface Pro7 replaced without warning, IT request needed to download/remove; OneNote2016 USB backup notes/pics/docs reduced loss concern but privacy remains, bought own1TB $20/y [firsthand Nov2022]

### Work accounts and personal data / Personal→work Nov2022
U office/OF102 | rows=P042:12 | src=R6734,R6735,R6736,R6737,R6740,R6741,R6742 | Dropbox>7y personal/work, new job free3TB OneDrive Teams/email integration,35GB personal files vs £1.99/mo personal account; chose separate; commenter asserts business OneDrive files less private than email (employer-dependent, unverified); employer can access/classify/encrypt files/cut access on departure, no additional encryption planned; IT professional notes business owns/controls data, separate backup retention even after deletion, sudden policy change even university [reports/advice/claims]

### Work accounts and personal data / Work→personal Mar2023
U office/OF103 | rows=P042:11 | src=R6697,R6698,R6699,R6700 | VPN + Windows Remote Desktop clunky, wants local work-file sync personal PC; employer policy/PIN potentially required, commenter says tray sign-in other files not visible; remote wipe question unresolved, reply recalls no notice not evidence of no wipe; risks depend on management/enrollment [OP/commenter claims]

### Work policy / web-only and desktop restriction
U office/OF104 | rows=P042:17 | src=R6515,R6516,R6517,R6518 | contrary view web-only use acceptable depending contract, union/school board blocked desktop downloads for school IDs, no device access claimed not guarantee; generally keep work account off personal devices [advice/individual policy; Work accounts and personal data]

### Work VPN isolation Dec2020 / BYOD corporate VPN
U office/OF105 | rows=P047:29 | src=R6799,R6800,R6801,R6802,R6803,R6805,R6806 | WFH OP novice Linux privacy/security concerns, work VPN separate partition proposal; corporate network malware risk from unmanaged personal endpoints, locked-down work devices reduce risk; commenter accepts firewall mitigation possible but would not personally rely on it; separate partitions not network isolation, ransomware cross-access uncertain; VM if sufficient specs and workload not graphics/resource intensive; work-only machine segregate from home LAN; dedicated employer PC preferred or buy separate if job worth it [advice and risk opinions]

### Work VPN isolation Dec2020 / Endpoint security
U office/OF106 | rows=P047:31 | src=R6807 | commenter recommends antivirus/rootkit scanner employer-provided, home ClamAV/corporate version integrated VPN; claims UEFI encrypted partition/protected mode prevents multiboot/corp VPN unavailable when protections disabled, Bart/YUMI/GRUB2 require disabled protected mode/32bit legacy; personal64bit disables protections; alleged USB geometry/BIOS malware invisible to AV, USB cleanup tools [unverified and potentially inaccurate claims, not instructions endorsed]

### Work VPN isolation Dec2020 / Ventoy security / VM
U office/OF107 | rows=P047:32 | src=R6807 | same commenter Ventoy1.0.30 portable but alleges virus may wipe work partition and script requires protection off; calls1.0.22 a clean copy without evidence, neither version's safety established and no recommendation to downgrade; container for experiments, avoid admin browsing, Badger adblock, historical Clam1.0.3 PUA opt-in advice (off default per commenter), Mint repo; links https://www.safetydetectives.com/blog/best-really-free-antivirus-for-linux/ and https://www.pendrivelinux.com/category/tools/ and https://www.pendrivelinux.com/ventoy-bootable-usb-tool/ [unverified allegations/recommendations, links not inspected]

### Work VPN isolation Dec2020 / VPN exposure
U office/OF108 | rows=P047:30 | src=R6804,R6805 | R6804 considers personal VPN normal absent logging/unrelated software, asserts visibility limited to exposed listening services and suggests firewall/service binding; R6805 says uncompromised VPN routes all traffic through corporate network (configuration-dependent), asserts no privacy/security issue if no exposed services and disconnected before private tasks; actual visibility not verified [conditional claims, not verified]

### Work/personal privacy and on-demand files / Steam Deck/NAS May2026
U office/OF109 | rows=P048:20 | src=R6669,R6671,R6672,R6673 | on-demand ROM transfer when played and auto-delete after inactivity to conserve SD space for large disc ROMs; Syncthing+Decky plugin suggested but all-or-nothing/selective behavior questioned; OwnCloud/Seafile NAS or gaming-oriented RomM/Retrom proposed, auto-delete likely requires scripts [OP and untested suggestions, links https://owncloud.com/ https://www.seafile.com/ https://romm.app/ https://github.com/JMBeresford/retrom]

### LibreOffice Draw and lightweight CAD / Inkscape
U office/OF110 | rows=P045:25 | src=R5061,R5062,R5076 | OP found 1:50 scale drawings unsupported as far as known and major CAD cumbersome; another submitted Inkscape floorplans approved for construction permits, familiarity outweighs imperfect fit [contrasting reports]

### LibreOffice Draw and lightweight CAD / LibreOffice Draw 2018 architectural2D
U office/OF111 | rows=P045:22 | src=R5055,R5059,R5064,R5069,R5073 | ~15 layouts/technical construction details/landscaping, accurate enough scales/layers, multiple large complex files performant, snapping supported, no intelligent model; awkward AutoCAD exchange likely DXF, set line widths0 before export, target version unknown; sample https://imgur.com/a/sGXCR repeated in three records, image unreviewed [OP report, not full CAD feature parity]

### LibreOffice Draw and lightweight CAD / LO Draw UX
U office/OF112 | rows=P045:27 | src=R5063,R5077 | Long click before dragging makes object move only on release, immediate drag tracks cursor; user finds awkward, seeks UI docs/tutorial/workaround; scripting/ortho/blocks/title blocks/AutoCAD version asked, not established [report/unresolved questions]

### Lightweight CAD / tool choice by drawing and modeling requirements
U office/OF113 | rows=P045:23,P045:24 | src=R5056,R5057,R5058,R5059,R5060 | 2018 discussion: LO Draw old drawing board replacement, LibreCAD traditional AutoCAD-like2D, FreeCAD for full CAD, BRL-CAD3D/FEM suggested https://brlcad.org; SketchUp Wine good quick3D sketches but not fully stable/detail modeling limited (P045:23 reports/advice). P045:24 Blender less suitable for later dimension changes per commenter, OpenSCAD programmer-friendly parametric parts, SolveSpace sketch-constrain-extrude-repeat workflow recommended. Adjacent CAD context, not Office feature parity.

### Office/Teams migration / Office compatibility
U office/OF114 | rows=P041:20 | src=R6674,R6675,R6676,R6677,R6680,R6681,R6683,R6686,R6694,R6695 | Ubuntu OP needs complex Word docs, family/work use MS, partly values official Microsoft support, collaboration/comments/link sharing/Excel VBA, Mexico employers/government Office expectation; browser/PWA proposed but web Office cut-down, OneDrive extra features, Teams uncertain; full Office VM or Windows; OnlyOffice most compatible per user, Russian ties/sanctions alleged [Dec2025–Jan2026 reports/advice]

### Office/Teams migration / Outlook
U office/OF115 | rows=P041:21 | src=R6678,R6679,R6743 | New Outlook web wrapper toggle, PSTs unavailable per user, web trend eases Linux switch; paid proper desktop remains, free personal/web not feature matched; toggle optional [exchange]

### Office/Teams migration / Teams
U office/OF116 | rows=P041:22 | src=R6682,R6690,R6691,R6692 | unofficial Flatpaks bundled dependencies 2–3 commands, Teams search; MS native Linux announcement https://techcommunity.microsoft.com/blog/microsoftteamsblog/microsoft-teams-is-now-available-on-linux/1056267 cited Dec2025 as native Teams available six years prior; another reports discontinued/files removed, saved copy second instance now mostly broken after2y features; third party https://github.com/IsmaelMartinez/teams-for-linux/blob/main/README.md [dated reports/leads]

### Small office / remote file-server requirements and reported deployment Oct2022
U office/OF117 | rows=P013:20,P013:21 | src=R6758,R6762,R6763 | P013:20 eight staff Windows clients, permission-restricted files, concurrent Internet remote access, initially same machine for VPN/file server, Dell PowerEdge T110 Xeon X3450 12GB 320GB HDD, Windows admin Linux novice needs stable simple GUI/step-by-step; candidates Debian/Ubuntu Server SMB with Tailscale/ZeroTier vs TrueNAS OpenVPN/Tailscale. P013:21 OP follow-up deployed TrueNAS Core + Tailscale jail advertising LAN subnet; https://www.truenas.com/docs/core/ https://www.truenas.com/community/threads/howto-install-tailscale-in-a-jail.98910/ https://tailscale.com/kb/1019/subnets/ . Configuration and reported outcome coupled; no independent security/load test.

### Teams / collaboration deployment
U office/OF118 | rows=P014:8 | src=R7047,R7048,R7050,R7052 | Teams group sharing calendar/video/chat COVID useful deploy lightweight client or browser; SP modules/wiki useful but archaic opinion [reports/advice; OneDrive/SharePoint architecture Jul2020]

### Google Drive / commercial and new FOSS client leads
U office/OF119 | rows=E004:24 | src=R6960,R6961,R6962,R6965,R6966,R6967,R6970 | ExpanDrive https://www.expandrive.com/linux ; Alto GTK Drive file sync developer https://github.com/hwittenborn/alto ; AI-built Drivux works per developer https://drivux.abdullahnil.com ; [reports/leads; Google Drive GNOME/Fedora Dec2026]

### Google Drive GNOME/Fedora Dec2026 / KDE/rclone
U office/OF120 | rows=E004:23 | src=R6951,R6952,R6953,R6954,R6959,R6964,R6968,R6969 | GOA only GNOME reason for one switched KDE web email/cloud, other returned GNOME for missing KDE Google Drive integration now considers KDE/rclone; rclone setup tedious Client ID, OAuth limit hit own Google console required per user; own client_id/token per https://rclone.org/drive/ suggested; KDE rclone .desktop ~/.config/autostart mount on boot; would-be GNOME switch disappointed [reports/advice]

### Google Drive GNOME/Fedora Dec2026 / Removal
U office/OF121 | rows=E004:22 | src=R6950,R6955,R6956,R6957,R6958,R6966 | OP title gone Fedora45 image https://i.redd.it/glxil37icv6i1.jpeg uninspected; commenters say already Fedora44 GNOME50, GVFS libgdata backend unmaintained years archived/disabled, GOA hides Files for Google, other dates Fedora44/GNOME49 claimed; https://discourse.gnome.org/t/google-drive-in-gnome-50/34417 lead; fluhus rewrote GVFS backend current Drive API COPR unofficial https://copr.fedorainfracloud.org/coprs/fluhus/gnome-googledrive, upstream MR offered possible return [dated conflicting comments/image unresolved]

### OneNote / browser fallback and migration
U office/OF122 | rows=P015:17 | src=R6783,R6789,R6790,R6791,R6792 | OneNote+OneDrive web formerly works clunky until migration to Linux-friendly option; [reports, not current web verification; OneNote and OneDrive migration]

### Remote KFM Aug2020 / Deployment
U office/OF123 | rows=P014:10 | src=R6824 | COVID remote refresh one onsite helpdesk images bench laptops, LanDesk remote old PC/RDP new cache account before ship; insufficient login/logoff cycles for GPO KFM, no VPN SBL/DC at login, cannot enable currently; query users working KFM and remote force local policy desired [OP]

### Remote KFM Aug2020 / Local policy/reporting
U office/OF124 | rows=P014:11 | src=R6825,R6826,R6935 | set image local vs domain policy so DC unnecessary; user-context logon PowerShell hostname/$Env:username + [Environment]::GetFolderPath Desktop/MyDocuments/MyPictures, PSObject CSV Export-Csv -NoTypeInformation -NoOverwrite $env:TEMP\userlibraries.csv; retrieve/email results; existing remote manual OneDrive sync, deployment checklist user enables backup; email collection may become noisy quickly [proposals/OP adoption]

### Remote KFM Aug2020 / Other deployment
U office/OF125 | rows=P014:13 | src=R6833,R6834,R6835,R6836 | SP Migration Tool manual user files to OD, GPO login 3 registry keys (unspecified), docs/pics/desktop Files On-Demand saves small SSD, image registry proposal; historical admin-assisted temporary credential caching before shipping and immediate user password change reported, not security-endorsed; alternative admin login before user sets password; AAD-only users change anytime; alternative SCCM remote screen Teams user logs in personally without impersonation, checks mappings/apps, builds Outlook overnight if shipping delayed [reports/advice]



## Historical extraction (verbatim claims; prior audit quality varies)
### R0031: I tried the switching to Linux for 30 days as well, here is what happened...
H H-L01:068 | src=R0037 | Teams în Linux are limitări: fără multiple ferestre și noise cancelling mai slab chiar cu NoiseTorch.

### R0082: Thinking about switching from Windows 10 to Linux – Looking for advice and real-world experiences
H H-L01:124 | src=R0082 | Inventar de aplicații critice pentru migrare: Brave, VLC/PotPlayer, PyCharm, TeamSpeak, V2Ray, AudioRelay, Office și PDANet+ USB tethering; pierderea funcțiilor este o preocupare, nu o incompatibilitate demonstrată.
H H-L01:135 | src=R0085 | also=creative | AlternativeTo pentru identificarea alternativelor; autorul consideră MS Office și Adobe indisponibile ca opțiuni native, afirmație generală de verificat.
H H-L01:149 | src=R0090 | Python în locul macro-urilor Excel complexe și LibreOffice sunt sugerate pentru productivitate; vor exista workaround-uri.
H H-L01:158 | src=R0092 | LibreOffice este propus ca substitut Office, iar disponibilitatea aplicațiilor din postare este afirmată generic, fără testarea individuală.
H H-L01:197 | src=R0107 | OnlyOffice este recomandat ca alternativă gratuită cu interfață familiară Microsoft Office; LibreOffice este o altă alternativă menționată.
H H-L01:198 | src=R0107 | Macrocomenzile din documentele Office pot limita substituirea Word/Excel, în funcție de complexitate.

### R0184: Switching to linux
H H-L02:010 | src=R0188 | Majoritatea activităților sale sunt în browser, astfel încât a reprodus ușor fluxul de lucru până la filele deschise, deși deține MS Office.
H H-L02:015 | src=R0188 | Migrarea a fost însoțită de trecerea de la Gmail la email privat și înregistrarea unui domeniu propriu.
H H-L02:038 | src=R0193 | LibreOffice, Thunderbird și Firefox sunt recomandate pentru office, email și navigare.

### R0229: thinking of ditching windows for linux.
H H-L02:173 | src=R0244 | also=stability | Același utilizator raportează performanță și stabilitate excelente pentru ambele distribuții.

### R0255: Never thought i'd say this but... [1431] i wanna switch back to Windows
H H-L02:252 | src=R0262 | Se sugerează versiunile web Microsoft 365 ca alternative.

### R0308: Why do so many people switch to Linux… and then quietly go back to Windows?
H H-L02:319 | src=R0324 | also=creative | Folosește LibreOffice, Thunderbird, GIMP și un instrument vectorial numit inkbird în relatare.

### R0359: Linux doesn't feel special anymore - and that's good
H H-L03:027 | src=R0376 | La revenirea recentă la CachyOS, utilizatorul spune că totul funcționează bine și nu mai primește notificări OneDrive.

### R0385: Quick 1 Month Review of Linux mint as a lifelong Windows User
H H-L03:040 | src=R0385 | Sfaturile din instalator i-au prezentat LibreOffice; ulterior a preferat OnlyOffice pentru interfața familiară.
H H-L03:048 | src=R0385 | OnlyOffice îi satisface nevoile mai bine decât Microsoft Office, potrivit evaluării personale.

### R0444: Six months after the switch
H H-L03:152 | src=R0444 | Pentru muncă folosește Google Office Suite și OnlyOffice pentru sarcini mai dificile și DOCX; preferă interfața OnlyOffice dar folosește și LibreOffice.
H H-L03:157 | src=R0444 | La formatarea unui document, autorul a observat diferențe de număr de cuvinte și pagini între Word, LibreOffice și OnlyOffice; a utilizat Word Online pentru a evita problemele.

### R0534: Switching to Mint in a week or two what am I forgetting?
H H-L03:236 | src=R0536 | Recomandă LibreOffice Flatpak pentru compatibilitate Office mai actuală sau Office 365 în browser pentru școală.

### R0689: What makes you consider, or made you, switch to Linux, and which Distro?
H H-L04:112 | src=R0689 | also=adoption | Autorul era deja obișnuit cu alternative la Microsoft Office din motive de cost, ceea ce a redus dificultatea migrării.
H H-L04:116 | src=R0690 | Toate jocurile autorului funcționează și suita office este înlocuită cu Google Docs, LibreOffice și OnlyOffice.
H H-L04:120 | src=R0691 | WPS identificat ca versiunea 2019 se blochează la autor; Google și LibreOffice îi acoperă nevoile de lucru.
H H-L04:130 | src=R0700 | Autorul reclamă un incident OneDrive în care documentele personale ar fi fost mutate și distruse.
H H-L04:182 | src=R1007 | Autorul menționează telemetria și integrarea Teams, OneDrive și Copilot, dificultatea configurării conturilor locale și îngrijorările privind conturile copiilor drept declanșatori ai migrării de la Windows 11.

### MISSING:t3_1kri3rn: [root title absent]
H H-L05:025 | src=R0741 | also=stability | Istoric: un crash Office/Windows a corupt toate versiunile de rezervă ale unui raport universitar, conform autorului, care le salvase fără a închide Office.

### R0750: Did anyone here switch from Windows to Linux and eventually come back to Windows?
H H-L05:061 | src=R0766 | also=adoption | Utilizatorul obligat să folosească Windows 11 la serviciu reclamă reclame în Office, trei ore de setup și revenirea repetată la browserul Microsoft după selectarea Chrome, inclusiv linkurile Teams.
H H-L05:063 | src=R0769 | Soția comentatorului a revenit la Windows deoarece șabloanele Office ale angajatorului se stricau în LibreOffice și alte suite open source.
H H-L05:168 | src=R0997 | Utilizatorului îi lipsesc Paint și uneori Word; KolourPaint și LibreOffice sunt înlocuitori acceptabili, dar percepuți inferiori.

### MISSING:t3_1i716fu: [root title absent]
H H-L05:093 | src=R0795 | also=creative,adoption | Mathcad a fost inițial barieră Windows-only; după ce nu l-a mai folosit, autorul a migrat la Linux, dar a abandonat după 5–6 luni din cauza colaborării Adobe/MS Office.
H H-L05:111 | src=R0809 | Istoric: apariția StarOffice 3.1 în 1996 a rezolvat nevoia de suită Office compatibilă Microsoft și a permis migrarea integrală.

### R0812: Windows vs Linux: Can a "normal" person actually switch yet?
H H-L05:131 | src=R0829 | Comentatorul propune Office web sau LibreOffice pentru Word/Excel și Discord, Steam, Spotify pentru uz general, în funcție de necesități.

### R0921: Switched to linux 2 years ago and never looked back
H H-L06:063 | src=R0926 | also=coexistence | Pentru notițe la curs cu ecuații în documente obișnuite, OnlyOffice nu egalează funcționalitatea Word pentru autor, care pornește Windows în dual boot.

### R1070: Academics running Linux as your daily driver, where are you?
H H-L07:002 | src=R1072 | Colaborarea la articole cu autori care folosesc exclusiv MS Office este o barieră anticipată, deoarece doctorandul nu le poate impune LaTeX.
H H-L07:011 | src=R1079 | Colaboratorii doctorandului reclamă deteriorarea formatării documentelor comune atunci când acesta le editează în Office web ori LibreOffice.
H H-L07:012 | src=R1080 | Un cercetător trebuie să folosească Word/Excel/PowerPoint și Outlook deoarece IT a restricționat protocoalele email la MAPI.
H H-L07:013 | src=R1080 | Office web este perceput ca necesitând efort suplimentar pentru UX inferior, iar LibreOffice este insuficient pentru colaborare; soluția autorului este PC Windows 11/macOS pentru office și Linux separat pentru dezvoltare.
H H-L07:014 | src=R1081 | Infrastructura administrativă universitară Microsoft și cerința conducătorului de documente exclusiv MS Office limitează migrarea.
H H-L07:015 | src=R1082 | Un profesor ML folosește Linux cu Beamer și Obsidian, facilitat de standardul LaTeX al domeniului; LibreOffice și Teams web/app acoperă nevoile instituționale.
H H-L07:018 | src=R1083 | Pe ThinkPad certificat Ubuntu, doctorandul nu are probleme hardware, dar colaborarea și ecosistemul Teams/Outlook/Office rămân bariere.

### R1136: Linux as Daily Driver?
H H-L07:043 | src=R1136 | Un utilizator obișnuit (VS Code, Excel, Python, TurboTax, VLC, Audacity, SSH) reclamă efort de configurare repetat în Mint/Ubuntu/Fedora după teste pe NVMe extern, VM Windows/Proxmox și laptop vechi.
H H-L07:049 | src=R1148 | Pentru fluxul descris de autor, comentatorul propune Excel web/VM și TurboTax web/VM sau Windows sezonier, celelalte aplicații fiind descrise ca disponibile nativ.
H H-L07:050 | src=R1149 | Autorul consideră LibreOffice/OnlyOffice suficiente pentru Excel; preocupările rămase sunt accesul la partiția Windows, licența VM și riscul pierderii fotografiilor/audio la repartitionarea NVMe 2 TB.
H H-L07:059 | src=R1153 | also=ergonomics | Comentatorul recomandă Mint pentru stabilitate și personalizare, plus OpenOffice ca opțiune pentru formatarea Excel veche, fără teste prezentate.
H H-L07:063 | src=R1157 | Motivele autorului pentru abandonarea Windows includ colectarea datelor, promovarea OneDrive, reclame și presiunea de abonare Office 365.

### R1221: Officially one year into Linux
H H-L07:090 | src=R1221 | După adaptare, autorul preferă LibreOffice în locul Microsoft Office.
H H-L07:103 | src=R1229 | also=gaming | Un comentator folosește Proton inclusiv pentru e-mail pe domenii proprii, ca alternativă de ecosistem la Microsoft 365 pentru nevoile sale.
H H-L07:104 | src=R1229 | also=gaming | Pentru nevoile personale ale comentatorului, ecosistemul Proton este comparabil cu Microsoft 365.
H H-L07:105 | src=R1233 | Un utilizator a preferat Writer pentru rapoarte în ultimii 7–8 ani de activitate, întrucât nu avea nevoie de funcțiile Excel avansate și distribuia documentele în PDF; experiența era pe Windows.

### R1265: How do you daily drive linux ?
H H-L08:002 | src=R1266 | Un comentator recomandă LibreOffice ca alternativă la Microsoft Office.
H H-L08:003 | src=R1268 | Un utilizator consideră interoperabilitatea documentelor Excel și Word cu LibreOffice în general bună, dar raportează diferențe de paginare la redeschiderea în Word.
H H-L08:005 | src=R1269 | Se recomandă testarea documentelor în LibreOffice instalat pe Windows înainte de migrare.
H H-L08:006 | src=R1270 | Se propune Microsoft Office în browser pentru necesitățile rămase.
H H-L08:007 | src=R1271 | Un comentator observă că nici Excel pe iOS nu are compatibilitate deplină cu cel Windows și consideră că funcțiile afectate sunt puțin utilizate de utilizatorii obișnuiți.
H H-L08:008 | src=R1272 | OfficeCraft și Elixir Office sunt recomandate pentru interfața asemănătoare Office.
H H-L08:009 | src=R1708 | Se recomandă migrarea la formatele native LibreOffice, păstrând DOCX pentru fișierele existente dacă interoperabilitatea nu este necesară.
H H-L08:011 | src=R1709 | Suportul DOCX în LibreOffice este descris ca incomplet.
H H-L08:012 | src=R1710 | OnlyOffice este sugerat pentru interfață și compatibilitate mai apropiate de Microsoft Office.
H H-L08:013 | src=R1710 | Se recomandă Office 365 într-un browser oficial suportat când compatibilitatea fișierului final este esențială.
H H-L08:016 | src=R1265,R1704 | Studentul are nevoie de Excel pentru un curs de contabilitate.
H H-L08:017 | src=R1705 | Se sugerează OnlyOffice pentru cerințele cursului de contabilitate, fără dovadă că le satisface.
H H-L08:018 | src=R1706 | Se sugerează Excel online pentru cursul de contabilitate.
H H-L08:020 | src=R1274 | Un masterand CS folosește exclusiv LibreOffice de 16 ani, dinaintea migrării la Linux.
H H-L08:024 | src=R1275 | also=creative | Un utilizator păstrează de două decenii calculatoare Windows și Linux în paralel, pentru Microsoft Office și SolidWorks/CNC incompatibile.
H H-L08:025 | src=R1275 | Autorul afirmă că Microsoft Office desktop nu rulează nativ sau prin Wine pe Linux.
H H-L08:026 | src=R1275 | Autorul avertizează că MS 365 online nu oferă toate funcțiile desktop, inclusiv unele macrocomenzi.
H H-L08:033 | src=R1275 | Se recomandă compararea funcțiilor LibreOffice și Office cu nevoile proprii, deoarece seturile diferă semnificativ.
H H-L08:035 | src=R1277 | Autorul a finalizat facultatea integral pe Linux folosind LaTeX pentru documente/prezentări și Matlab, ulterior Python, în loc de Excel.
H H-L08:036 | src=R1277 | Comentatorul consideră alternativele suficiente pentru funcții de bază Excel și PowerPoint, nu pentru compatibilitate completă Office.
H H-L08:041 | src=R1279 | OnlyOffice și WPS au fost suficiente pentru autor în facultate.
H H-L08:049 | src=R1281 | Autorul nu a întâlnit documente incompatibile cu LibreOffice în zece ani; propune Office 365 online drept rezervă.
H H-L08:064 | src=R1286 | Se sugerează Office 365 web, posibil disponibil gratuit prin instituția școlară.
H H-L08:065 | src=R1286 | Autorul avertizează că funcțiile de nișă pot provoca probleme de formatare și compatibilitate în Google Docs și LibreOffice.
H H-L08:067 | src=R1287 | Autorul afirmă că Sheets/Calc și Slides/Impress pot edita documentele Office, dar Google produce frecvent modificări de formatare.
H H-L08:073 | src=R1289 | SoftMaker Office este considerat mai compatibil decât LibreOffice, acesta din urmă fiind suficient pentru uz obișnuit.
H H-L08:080 | src=R1290 | LibreOffice și OpenOffice sunt considerate alternative viabile cu formate compatibile Office.
H H-L08:082 | src=R1713 | După pensionare, utilizatorul cu peste 30 de ani de Word/Excel preferă SoftMaker Office plătit; versiunea gratuită are mai puține funcții.
H H-L08:084 | src=R1714 | Același comentator enumeră alternativele LibreOffice, OnlyOffice/EuroOffice, SoftMaker, webapps și Artcraft.
H H-L08:086 | src=R1715 | Pentru Word și PowerPoint originale autorul consideră virtualizarea posibil necesară și opțiunile mai limitate în infrastructura corporativă.
H H-L08:088 | src=R1717 | Se sugerează folosirea ocazională a Windows pentru cerințe Excel/PowerPoint și testarea Linux în utilizarea zilnică.
H H-L08:090 | src=R1719 | Wordcraft și Gridcraft sunt propuse ca echivalente Word și Excel.
H H-L08:091 | src=R1720 | Autorul folosește LibreOffice și uneori Google Docs pentru acces la distanță, neavând timp sau lățime de bandă pentru configurarea unei soluții proprii.
H H-L08:093 | src=R1862 | Un utilizator de Linux zilnic de ani de zile nu are nevoie de aplicații Windows specifice și folosește rar LibreOffice pentru documente.
H H-L08:096 | src=R1865 | Se sugerează aplicații Microsoft online, posibil gratuite parțial prin OneDrive, sau aplicațiile Google Drive.
H H-W08:014 | src=R1275 | also=creative,adoption | Relatare directă mai veche: un utilizator a păstrat Windows și Ubuntu în paralel, pe calculatoare separate, deoarece Microsoft Office și SolidWorks/CNC erau incompatibile cu nevoile sale; a folosit Ubuntu pe laptop și a revenit la Windows pentru aplicațiile de serviciu care necesitau compatibilitate deplină.
H H-W08:015 | src=R1268,R1275,R1277 | LibreOffice nu este complet compatibil cu Office: pot apărea diferențe de paginare și reprezentare, iar macro-urile VBA nu sunt compatibile cu macro-urile LibreOffice; Office online poate fi suficient pentru uz de bază, dar versiunea instalată are funcții suplimentare, iar alegerea depinde de funcțiile efectiv necesare.
H H-W08:016 | src=R1270,R1272,R1705,R1706,R1708,R1710,R1712 | Sugestie neconfirmată: OnlyOffice, WPS Office, OfficeCraft/Elixir Office, Excel online, Google Docs/Sheets și suita Microsoft 365 în browser au fost propuse ca alternative; aceste recomandări nu constituie confirmare că păstrează toate funcțiile sau aspectul documentelor Microsoft.
H H-W08:017 | src=R1277 | Relatare directă mai veche: un student a făcut o diplomă universitară pe Linux folosind LaTeX pentru documente/prezentări și Matlab apoi Python în loc de Excel, indicând că cerința reală a cursului poate schimba alternativa potrivită.

### R1291: 365 days problem-free Linux usage
H H-L08:132 | src=R1312 | also=adoption | Un utilizator revenit la Linux după câțiva ani de Windows consideră inconveniențele Linux actuale mai puțin deranjante decât reclamele AI/Office 365 după actualizările Windows.

### R1313: Exactly 1 year ago today. [6270] I started using Linux exclusively. [6271] These are my thoughts. 
H H-L08:165 | src=R1319 | Succesul metodei în firme este condiționat de utilizarea email, Office și browser, iar aplicațiile exclusiv Windows fac migrarea greu de vândut.

### R1464: About one year with Bazzite as my daily driver and still loving Linux!
H H-L09:044 | src=R1464 | also=gaming,creative | Pe Bazzite autorul folosește fără probleme Chrome, Discord, Zoom și Spotify, plus LibreOffice, GIMP pentru editări simple și Audacity.
H H-L09:056 | src=R1471 | Comentatorul apreciază evitarea unor schimbări Windows nedorite, exemplificând o funcție OneDrive de scanare imagini pe care o consideră implicită și dificil de dezactivat, afirmație neconfirmată.

### R1634: I tried Linux one more time after having many negative experiences; Now I daily drive it instead of Windows 11
H H-L10:061 | src=R1636 | Un potențial migrant invocă experiența negativă cu Microsoft, inclusiv Teams.
H H-L10:079 | src=R1648 | LibreOffice îi acoperă documentele Word, iar sincronizarea conturilor Brave/Firefox facilitează continuitatea browserului.

### R1677: Switching to Linux as daily driver
H H-L10:113 | src=R1680 | Comentatorul sugerează OnlyOffice pentru interfață, funcțiile de bază Word/Excel/PowerPoint și orientare spre formate Microsoft.
H H-L10:140 | src=R1700 | also=coexistence | Comentatorul consideră WinBoat adecvat pentru MS Office.

### R3215: To Windows-to-Linux migrants - What was your breaking point?
H H-N01:010 | src=R3227 | aliases=H-W01:010 | also=adoption,stability | Un utilizator indică drept motive de nemulțumire deconectările intermitente ale mouse-ului Bluetooth pe Windows, descărcarea continuă a știrilor/meteo/trafic, promovarea OneDrive și actualizările prost temporizate.
H H-N01:011 | src=R3228 | aliases=H-W01:011 | La PC-ul Windows de lucru, utilizatorul reclamă aplicații nedorite și solicitări de configurare/feedback care perturbă workflow-ul: Outlook de 2–3 ori într-o zi, link Microsoft inserat în output PowerShell, feedback Azure în activități critice; percepe pierderea controlului.

### R3874: Linux distros and laptop battery life
H H-N03:046 | src=R6711 | aliases=H-W02:046 | Sursă mai veche (2019): avertisment că OneDrive pentru versionare nu este soluție completă de backup, recomandă migrare completă SharePoint/OneDrive sau deloc, configurații nesuportate pot crea probleme (opinie tehnică, părinte absent).

### R6772: How to have two way sync with onedrive on linux?
H H-N04:018 | src=R6772,R6773,R6774,R6775,R6776,R6778,R6779,R6900,R6901 | OneDrive two-way sync: migrant dependent de folder local sincronizat, rclone perceput ca mount remote cu download la deschidere și salvare remote incertă. abraunegg/onedrive propus cu state caching, inotify și webhooks; inițial eșec probabil build AUR/yay pe Arch la început, după familiarizare a reinstalat ușor și confirmă funcționarea. Versiunile vechi din Ubuntu raportate ca problematice de respondent. Contraexemplu: două calculatoare același cont, comanda onedrive --synchronize --sync-shared-folders --verbose duce pe al doilea la cerere --resync, fără soluție. SharePoint manual sync funcționează bine pentru alt utilizator. Onedriver preferat de alt migrant dar fără fișiere offline certe; corecție explicită: on-demand filesystem, nu sync local integral, suport personal și unele business, fără SharePoint/shared folders conform respondentului, comparat cu GNOME46.

### R6989: OneDrive Sync client and student accounts
H H-N05:001 | src=R6989,R6990,R6991,R6992,R6993,R6994,R6995,R6996,R6997,R6998,R7054,R7057 | aliases=H-W04:001 | also=stability | Context organizațional, nu migrare Linux directă: școală cu ~1200 Windows/600 Chromebook, două conexiuni 1Gbps load balanced, una saturată; login test ~100 PC a produs ~500 Mbps 15 min, Files on Demand deja activ. OneDrive suspectat, cauză nedemonstrată; firewall vendor confirmă reguli, Delivery Optimization group/local peer funcțională, Edge ADR SCCM programat dar edge://policy fără setări update. Sugestii: măsurare pe proces/firewall, verificare GPO/logon scripts/Edge updates/Delivery Optimization, bandwidth throttle prin policy, proxy/caching, 10Gbps sau file server/folder redirection și dezactivare client OneDrive dacă upgrade imposibil. Altă școală ~8000 Windows folosește în medie 3–4 Gbps, altă rețea Apple 40% trafic servicii update/VPP și plan de Mac mini caching. Un respondent susține Files on Demand descarcă placeholders, nu toate fișierele, și altul insistă pe salvarea lucrului elevilor în cloud; soluțiile nu au fost validate în școala autorului, upgrade conexiune în ofertare.

### R6768: Work Advice for One Drive
H H-N05:002 | src=R6768,R6769,R6770,R6771,R6841 | aliases=H-W04:002 | Sursă mai veche (2021), pregătirea desprinderii de OneDrive: laptop serviciu cu cloud plin și acces incert la fișiere vechi, recuperate prin File History/alt email; șeful preferă local. Recomandare: Always keep on device pentru toate fișierele, așteptare download, backup integral extern înainte de unlink, mutarea copiilor local; verificarea spațiului HDD față de biblioteca cloud. Autorul a debifat Files on Demand și crede că a delinkuit Office, dar se teme că pierde accesul la vechi fișiere; rezultatul nu e confirmat. Respondentul presupune că atașamente email pot rămâne în cloud și declară incert efectul unlink asupra fișierelor locale; backup permite restaurarea, nu se presupune păstrarea automată.

### R7006: Has anyone here gotten Microsoft OneNote (with cloud sync) working on WINE or another similar platform?
H H-N05:003 | src=R7006,R7007,R7008,R7009,R7010,R7013,R7014 | aliases=H-W04:003 | OneNote cu cloud sync este blocaj explicit pentru doi potențiali migranți; unul respinge alternativele și web/PWA, altul așteaptă indexarea automată a notițelor scrise de mână, absentă în web. Un respondent utilizează PWA, altul consideră aceasta singura variantă; OneNote 2010 a funcționat bine prin Wine în trecut la alt utilizator, dar nu a testat OneDrive sync. Sugestii de sincronizare fișiere OneNote cu Syncthing, Dropbox sau Google Drive sunt neconfirmate pentru cerința de notebook sync/indexare. Nu există succes raportat pentru OneNote modern cu cloud sync prin Wine.

### R1781: Experience: An account manager using Linux as daily driver.
H H-W08:001 | src=R1781 | Relatare directă mai veche (2021): pe un laptop de serviciu cu Fedora, Evolution a funcționat cu O365, LibreOffice a fost o alternativă utilizabilă, clientul Linux Teams a acoperit parțial nevoia de întâlniri, iar Insync pentru OneDrive a funcționat mai bine decât clientul OneDrive folosit anterior; după o perioadă au apărut neajunsuri repetate.
H H-W08:002 | src=R1781 | also=hardware | Relatare directă mai veche: Evolution a stricat semnături de e-mail cu pictograme, nu a integrat programarea sau accesul direct la întâlniri Teams, iar invitațiile deschideau browserul; în LibreOffice Writer au fost diferențe de formatare față de Word, Calc necesita șablon nou pentru fonturile implicite și avea opțiunea de formatare ca tabel greu de găsit, iar Impress a mutat unele pictograme în prezentări.
H H-W08:003 | src=R1781 | Relatare directă mai veche: clientul Teams pentru Linux nu permitea partajarea desktopului dacă fișierul nu era în OneDrive și nu permitea estomparea fundalului; autorul a considerat aceste inconveniente mici individual, dar le-a întâlnit de mai multe ori pe zi timp de 1,5 luni și a revenit la Windows 10 pe laptopul de serviciu.
H H-W08:004 | src=R1781 | Relatare directă mai veche: alternativele de e-mail testate au avut compromisuri—aplicația web O365 a fost respinsă ca experiență, Springmail nu avea calendar și nu permitea ușor programarea întâlnirilor sau semnături arbitrare, iar Thunderbird funcționa pentru e-mail dar calendarul Lightning părea învechit și nu gestiona culorile calendarului; OnlyOffice și WPS Office au fost încercate, însă autorul a preferat funcțiile LibreOffice și a întâmpinat posibile limitări de fonturi în aplicații Flatpak.
H H-W08:005 | src=R1782,R1784 | also=hardware | Relatare directă mai veche și condiționată de ecosistem: pentru utilizare predominant Microsoft, trecerea la Linux poate rămâne sub nivelul Windows fără disponibilitatea de a accepta quirks și workaround-uri; un respondent a recomandat folosirea serviciilor Microsoft în browser, dar a exceptat foile Excel complicate.
H H-W08:008 | src=R1787 | also=coexistence | Sugestii neconfirmate și cu costuri/riscuri declarate: OneDrive poate fi înlocuit cu onedriver sau Syncthing; Outlook online și aplicațiile web pot evita arhivele locale; Winapps/TeamViewer pot acoperi cazurile dificile sau accesul la resurse Windows, dar Winapps este prea solicitant pentru un laptop vechi și rămâne soluție de rezervă.

### R5023: Does anyone use AutoCAD/CivilCAD on Linux Mint? [21953] How's it going?
H H-S04:005 | src=R5031 | Un participant afirmă că scripturile în celulele LibreOffice Calc nu sunt echivalente cu cele din Excel; este o observație generală, fără exemplu de fișier sau test documentat aici.

### R5096: Linux for creatives - after Win10 (Adobe/CSP)
H H-S05:003 | src=R5100 | Un alt participant avertizează că informațiile sale pot fi învechite: confirmă existența Linux pentru LibreOffice, Firefox, Thunderbird, Discord și Steam și propune browserul pentru Teams/365. Spune că nu cunoaște o versiune Linux Bitdefender și indică magazinele distribuțiilor drept sursă de software; acestea sunt afirmații ale comentatorului, nu verificări actuale.

### R6605: OneDrive Personal sync suddenly blocked by work account?
H H-S07:001 | src=R6605,R6607,R6609,R6614,R6615,R6616,R6696 | În 2024, o firmă cu trei persoane folosea Exchange Online Plan 1 și autentificare Entra pe laptopuri, iar fiecare persoană sincroniza documente și desktop cu OneDrive personal. După ani de funcționare, aplicațiile Office nu mai salvau acolo și clientul indica faptul că backupul în OneDrive personal nu poate fi selectat pe un dispozitiv de serviciu. Firma nu avea licențe OneDrive Business sau Intune; autorul bănuia o schimbare de politică Entra, dar nu găsise confirmare sau soluția la acel moment.
H H-S07:002 | src=R6606 | Un utilizator cu OneDrive personal și de serviciu spune că unul dintre clienți încetează uneori să funcționeze și încearcă dezinstalarea și reinstalarea celei mai recente versiuni; avertizează că Windows 11 include deja OneDrive, ceea ce poate complica reinstalarea. El precizează că nu a văzut eroarea exactă descrisă de autor.
H H-S07:003 | src=R6608,R6609,R6610 | Un participant sugerează verificarea unei politici Intune care blochează OneDrive personal, dar autorul confirmă că nu există licențe Intune. Altul nu poate reproduce problema și sugerează verificarea cheii de utilizator OneDrive și a valorii DisablePersonalSync; acestea sunt piste de diagnostic, nu cauze confirmate.
H H-S07:004 | src=R6611 | În 2025, un comentator cu aceeași eroare relatează că a reinstalat OneDrive, a ales cont de serviciu/școală, a introdus adresa asociată contului OneDrive personal și apoi a adăugat adresa de serviciu. Prezintă aceasta ca soluția sa, fără confirmare de la autorul inițial sau detalii suficiente pentru a stabili aplicabilitatea generală.
H H-S07:005 | src=R6612 | Alt utilizator descrie mutarea locației fiecărui folder de sistem către un folder existent din OneDrive local și mutarea datelor la solicitare; spune că ulterior folderele apar activate în setările de backup. Atrage atenția că numele folderelor OneDrive pot fi localizate și trebuie identificată calea corectă. Este o soluție raportată individual, cu modificare de locație a datelor, nu o verificare a politicii inițiale.
H H-S07:006 | src=R6612 | Același comentator raportează că mesajul german de eroare traduce greșit negația, spunând că se pot selecta foldere când mesajul englez spune că nu se poate; nu se precizează versiunea clientului.
H H-S07:007 | src=R6613 | În septembrie 2025, un alt utilizator cu OneDrive personal și de serviciu pe același calculator spune că eroarea a dispărut după ce a eliminat sau desincronizat suficiente fișiere pentru a reveni sub limita de stocare personală. Această cauză individuală diferă de ipoteza politicii Entra și nu stabilește cauza cazului inițial.

### R6618: OneDrive red X sync errors in File Explorer
H H-S08:001 | src=R6618,R6624,R6625,R6710 | În 2026, un utilizator vede X-uri roșii de sincronizare OneDrive în File Explorer, deși pictograma din tray indică backup și sincronizare finalizate; ulterior observă că nu toate fișierele și folderele sunt sincronizate în versiunea online. O imagine atașată nu este disponibilă în acest text, astfel încât detaliile ei nu sunt interpretate.
H H-S08:002 | src=R6619,R6620,R6621 | Un participant recomandă resetarea OneDrive, iar altul spune că deconectarea și reconectarea completă i-a rezolvat probleme similare. Autorul relatează că reconectarea a funcționat în mare parte, dar folderul Documents a rămas blocat: rezultatul este parțial, nu o rezolvare completă.
H H-S08:003 | src=R6622 | Un utilizator sugerează ca ipoteză fișiere incompatibile cu încărcarea, cum ar fi arhive Outlook în Documents. Pentru propriul workflow spune că nu face backup folderului Documents local, ci folosește un folder Documents din OneDrive fixat în Explorer; nu demonstrează că aceasta era cauza cazului inițial.
H H-S08:004 | src=R6623 | Un comentator recomandă verificarea fișierelor și datelor în OneDrive online și păstrarea unei copii manuale a fișierelor locale lipsă înainte de resetare; apoi sugerează afișarea pictogramei tray și verificarea volumului sincronizat. Pragul său de 100.000 de fișiere este prezentat explicit drept regulă aproximativă personală, nu limită tehnică demonstrată. Nu este relatat rezultatul acestor pași în cazul autorului.

### R6750: [TX] personal files on OneDrive
H H-S09:001 | src=R6750,R6751 | În 2025, un angajat care intenționează să plece întreabă cum își poate recupera documentele personale, inclusiv declarații fiscale și W2, păstrate în OneDrive-ul companiei. Un comentator observă că accesul poate fi revocat imediat la concediere, ceea ce poate face recuperarea ulterioară imposibilă.
H H-S09:002 | src=R6751,R6752,R6753,R6754,R6755,R6756,R6757 | also=hardware | Participanții propun email, link de partajare OneDrive, stocare personală în cloud sau unitate USB pentru transfer, fără a relata un rezultat în cazul autorului. Unii avertizează că organizațiile pot dezactiva USB sau interzice asemenea transferuri; alt participant recomandă să fie verificate politicile de conformitate și, dacă este necesar, să se ceară acordul înainte de folosirea USB sau a emailului. Sugestiile nu stabilesc autorizarea transferului.
H H-S09:003 | src=R6751,R6752,R6754 | Mai mulți comentatori recomandă ca pe viitor fișierele personale să nu fie păstrate în conturi sau rețele de serviciu; aceasta este o recomandare, nu o experiență comparativă măsurată.

### R6844: Security of company data using VPN to give access to shares on a company file server VS working thru RDP (still using VPN but only for RDP security) on their office desktop or a terminal server.
H H-S10:001 | src=R6844,R6847,R6848,R6849,R6999 | also=stability | În 2022, un administrator compară accesul VPN direct la fișiere partajate cu RDP prin VPN către calculatorul de birou: accesul direct permite copierea locală a fișierelor autorizate, iar dezactivarea redirecționării resurselor locale prin Group Policy poate îngreuna copierea prin RDP. El recunoaște explicit că aceasta nu o împiedică complet, de exemplu prin email personal; monitorizarea emailului corporativ depinde de serviciul utilizat. RDP cere un calculator disponibil sau un server de terminale, posibil disproporționat pentru unul ori doi utilizatori.

