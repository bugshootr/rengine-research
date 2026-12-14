# office
Candidate thematic view. U lines = full scoped claims; X lines = cross-theme references. R=corrected row IDs; resolve original evidence via row-evidence.json. Do not equate reported claims with verified facts. Uninspected media remain unresolved.

## Cloud / rclone and self-hosted migration preference
U office/OF001 | R=P042:9 | rclone mount/sync OneDrive, OP plans secure on-prem when hardware/time/money available privacy primary; [reports/advice; Shared folders and cross-platform sync]

## Cloud alternative / kDrive preference
U office/OF002 | R=P041:16 | kDrive after2mo research, highly satisfied Swiss Infomaniak storage in Switzerland/privacy motivation https://www.infomaniak.com/de/ksuite/kdrive [distinct reports; OneDrive clients]

## Cloud sync / Cloud alternatives
U office/OF003 | R=P050:47 | NextCloud, Pcloud, MEGASync reported working and Dolphin integration firsthand; encryption support uncertain; OP says Nextcloud group encryption unsupported, considers Seafile, asks MEGA business client support; teams/user/group permissions required [2020 claims/questions]

## Cross-platform sync / Celeste and Syncthing alternatives
U office/OF004 | R=P042:9 | Celeste https://flathub.org/apps/com.hunterwittenborn.Celeste specific folders instead of XDG symlinks (recommender not user), firsthand Syncthing home server + Syncthing-Fork phone no web interface; OP plans Celeste/rclone/backup study before internet exposure, locale mapping capability uncertain [reports/advice; Shared folders and cross-platform sync]

## FileCloud / historical Linux client failures and package uncertainty
U office/OF005 | R=P050:46,P050:48 | P050:46 May2020 evaluation most clients Arch Linux; asks whether improved since 2019 shortcomings, no verified answer. Historical quoted Ubuntu18.10 client failed launch, remove /dev/null redirection in filecloudsyncstart.sh to diagnose missing libpng12.so.0; no .desktop menu entry; Snap/Flatpak/AppImage suggested for distro-independent libraries. https://shnosh.io/linux-filecloudsync-install/ ; https://www.linuxuprising.com/2018/05/fix-libpng12-0-missing-in-ubuntu-1804.html . P050:48 separate claim sync client works, OP cannot locate FileCloud client in AUR and asks exact package; unresolved identity, no current compatibility proof.

## Google Drive / alternative sync implementation and Dropbox outcome
U office/OF006 | R=E004:24 | thin-client criticism vs Dropbox-like sync project using GNOME token needs more tests; Dropbox reliable headless after full migration [reports/leads; Google Drive GNOME/Fedora Dec2026]

## Google Drive / reported rsync throughput
U office/OF007 | R=E004:24 | rsync alleged400GB at gig saturation~30min (reported figures inconsistent with nominal throughput, unverified); [reports/leads; Google Drive GNOME/Fedora Dec2026]

## Google Drive GNOME/Fedora Dec2026 / Selfhosted/cloud mix
U office/OF008 | R=E004:25 | Big-tech money/data avoidance, TrueNAS own box, OpenCloud plus Google Drive public sharing, NAS alone insufficient for occasional public Drive mount, OneDrive+Google Drive+local NAS handy [preferences/workflows]

## Insync / conflicting reliability and data-loss reports
U office/OF009 | R=P041:16 | Insync unreliable per OP, another perfect GUI corporate/Teams shares, no harder than OneDrive to set up, recommended for nontechnical users, separate bug removed all local files recovered from cloud Trash, switched manual rclone bisync; [distinct reports; OneDrive clients]

## OneDrive / abraunegg business library disagreement
U office/OF010 | R=P042:3 | abraunegg/onedrive free daily work years, OP basic OneDrive good but business/SharePoint library problems and full sync unwanted, reply near-zero issues unless outdated Ubuntu package; [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

## OneDrive / abraunegg capabilities and distinct deployment reports
U office/OF011 | R=P015:11,P028:14,P041:10 | abraunegg/onedrive https://github.com/abraunegg/onedrive free/open-source bidirectional native client for personal/business/M365/SharePoint libraries/shared folders, Linux/Unix/FreeBSD/OpenBSD; multiple accounts, upload/download-only modes and filtering/selected directories; optional GUI https://github.com/bpozdena/OneDriveGUI. P041:10 repeated developer descriptions 2020–26 (not independent tests): dry-run, state cache, WebSocket near-realtime cloud/inotify local, multithread/bandwidth/resume/integrity/conflict handling/Trash/libnotify/deletion safeguards after config changes; OAuth2 native/device Entra/Intune SSO broker, single/multitenant US govt/Germany/China21Vianet, national clouds for data residency, cross-platform packages, desktop/headless Docker x86_64/ARMHF/AARCH64/Podman. P015:11 2023/25 lists add Docker i686 in2025, alternate sync_dir https://github.com/abraunegg/onedrive/blob/master/docs/USAGE.md#sync_dir ; one Windows+multiple Linux hosts sync success another confirms; 2025 reply alleges prior list copied without attribution https://wiki.ubuntuusers.de/OneDrive/ unverified, no technical correction. P028:14 2022 student multi-year successful use, reauthorize/update roughly yearly, another tested ~2021, Mint repo package suggested; separate poor behavior with many concurrent clients. Dated feature claims and scoped reports, not current tested matrix.

## OneDrive / browser and commercial options
U office/OF012 | R=P041:13 | browser; Insync/ExpanDrive listed paid (Jan2026 report ExpanDrive now free but business login failed); [dated claims/links; OneDrive clients]

## OneDrive / commercial Insync and ExpanDrive licensing and use
U office/OF013 | R=P015:8,P028:17 | Insync paid closed-source cross-platform selective local files/folders, historical one-time inexpensive purchase praised, newcomer success and cost worthwhile per others (P015:8). P028:17 https://www.insynchq.com/ paid per license, OneDrive/GDrive/Dropbox support; Windows user switched from GDrive after workflow-breaking Google change, Insync works as expected and files available Linux/Windows, another favorable report; ExpanDrive commercial alternative; sync+backup vs sync-only package difference asked/unresolved. Dated reports/licensing claims, no current price/reliability guarantee.

## OneDrive / ExpanDrive KDE mount performance, lifecycle and exit behavior
U office/OF014 | R=P042:1,P042:2 | P042:1 Jan2026 Slimbook OS KDE Wayland OP after years rclone/broken sync/web prefers proprietary FUSE mounts ~/ExpanDrive/OneDrive and ~/ExpanDrive/SharePoint normal folders visible to apps, no full sync/duplicates; O365 daily stable, Internet required, rare crashes; Quit ExpanDrive/full exit vs tray kill/window close leaves half-alive stuck mounts/errors until reboot; free tier up to10 users claimed, unsponsored. P042:2 alleged shutdown ~1y earlier now new ownership, still operating but painfully slow per other vs OP fine; https://www.reddit.com/r/expandrive/comments/1f6uglf/be_warned_expandrive_has_closed_down_do_not_buy/ unread; unidentified commercial client KDE/GNOME per-file sync status expensive after trial, switched back rclone, OP suspects ExpanDrive formerly paid-only now free<=10. Conflicting dated reports, unidentified client not assumed ExpanDrive.

## OneDrive / Fedora Kinoite service
U office/OF015 | R=P041:16 | OneDrive2.5.10 Fedora Kinoite immutable service live updates; [distinct reports; OneDrive clients]

## OneDrive / GNOME GVFS historical versions and corporate suggestion
U office/OF016 | R=P041:13 | GNOME46+ limited OneDrive GVFS >=1.58.0 Dec2025/Apr2026 vs >=1.60.0 Aug2026; personal GNOME integration, corporate Insync proposed; [dated claims/links; OneDrive clients]

## OneDrive / Insync and free mount experience
U office/OF017 | R=P015:17 | Paid Insync successful; commenter calls free mount rsync (possibly mistaken name), difficulty opening folders with thousands of files; [reports, not current web verification; OneNote and OneDrive migration]

## OneDrive / Known Folder Move and personal drives
U office/OF018 | R=P014:8 | GPO OneDrive Desktop/Documents/Pictures/Favorites redirect, local sync cloud/mobile access, autologin Files On-Demand; personal drives migration saves ~15TB one org; [reports/advice; OneDrive/SharePoint architecture Jul2020]

## OneDrive / konedrive project lead
U office/OF019 | R=P041:13 | konedrive https://github.com/kartas39/konedrive Dec12 lead [dated claims/links; OneDrive clients]

## OneDrive / onedriver dated feature list
U office/OF020 | R=P015:12 | OneDriver https://github.com/jstaf/onedriver free OSS native on-demand filesystem Personal/Business, no shared folders/SharePoint in2023/2025 list; [dated claims/opinions; OneDrive client selection and backups]

## OneDrive / onedriver Mint cache
U office/OF021 | R=P015:9 | OneDriver Mint Software Manager on-demand cached used files; [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

## OneDrive / onedriver on-demand filesystem
U office/OF022 | R=P028:15,P041:11 | onedriver https://github.com/jstaf/onedriver FOSS native on-demand filesystem, whole-drive access without full sync; personal/business, shared folders/SharePoint libraries unsupported in 2023–26 descriptions (near-universal SharePoint backend caveat); downloaded files may remain local, uncertain developer of other client, no realtime sync per OP (P041:11). P028:15 2022 initial Wine possibility speculative, commenter identifies apparent onedriver app from uninspected video https://youtu.be/4mA3_ZX3SIw ; independent recommender favors onedriver after discussion. No VM hydration or current feature test.

## OneDrive / other clients and access comparisons
U office/OF023 | R=P015:12 | paid Insync/ExpanDrive, browser; GNOME46 OneDrive access less capable per commenter; Google Drive native on most distros claimed, OneDriver partial success but switch provider advised, contrary abraunegg success [dated claims/opinions; OneDrive client selection and backups]

## OneDrive / rclone access versus sync
U office/OF024 | R=P028:16,P041:12 | rclone https://rclone.org/ free/open-source CLI one-way copy/sync manual/cron/systemd; bisync advanced caveats; FUSE mount on-demand VFS cache different reliability and semantics from sync; SharePoint limitations despite mounting both https://rclone.org/onedrive/ ; one user claims similar experience middleware across platforms (P041:12 2023–26). P028:16 (2022) guide https://itsfoss.com/use-onedrive-linux-rclone/ and browser fallback; list calls native client/onedriver/commercial/browser/rclone five reliable approaches, not established exhaustive. Feature descriptions/advice, no guaranteed bidirectional equivalence.

## OneDrive / rclone one-way and SharePoint caveats
U office/OF025 | R=P015:12 | rclone free OSS one-way sync, SharePoint limitations; [dated claims/opinions; OneDrive client selection and backups]

## OneDrive / rclone remote access exploration
U office/OF026 | R=P015:9 | rclone mounts online OneDrive in Nemo, cache/poll tuning, user explores per-folder remote/no cache vs always-local sync vs usage cache, share-link commands and proposed scripted context menu/GUI (complete equivalent workflow not established); free CLI steep mounting learning curve https://rclone.org/ ; beginner AI-assisted setup15min due outdated guides, understand commands cautioned [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

## OneDrive / rclone usability and plug-and-play preference
U office/OF027 | R=P042:3 | rclone mount works firsthand, OP prefers plug-and-play no cache/mount tuning; [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

## OneDrive / selective sync versus files-on-demand
U office/OF028 | R=P015:5,P015:6,P041:15 | abraunegg supports client-side filtering of selected folders, contrary to claimed mandatory full download (three rebuttals); auto/manual sync config dirs; files-on-demand in progress Apr2026, not demonstrated (P041:15 https://github.com/abraunegg/onedrive). P015:5 May2026 Mint22.3 Zena Cinnamon OP Office365 UI/workflow adjustment despite functional LibreOffice; auth successful, initial full SSD download despite filter/restart; incorrect selective syntax and unstable initial resync diagnosed, fixed sync_dir+sync_list+controlled --resync, only LinuxWorkdesk synced, systemd --monitor stable without affecting other local files. P015:6 developer source leads https://github.com/abraunegg/onedrive/discussions and https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#using-client-side-filtering-rules-to-determine-what-should-be-synced-with-microsoft-onedrive and https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#performing-a-selective-synchronisation-via-sync_list-file . Scoped solved report, not Windows-style hydration proof.

## OneDrive / shared-folder shortcut failure breaks VBA workflow and Dropbox pivot
U office/OF029 | R=P014:14,P014:15 | P014:14 Jul2024 wealth management student2mo internship halfway, 3 linked xlsm desktop Excel macros required; 2 corporate test accounts initially worked, since lateMay random accounts/PCs shared folders became browser links not Explorer/Excel, thousands allegedly affected/no fix month; independent confirmations disrupted workflows, prior Dropbox→OD migration reluctance; https://answers.microsoft.com/en-us/msoffice/forum/all/shared-folders-on-onedrive-are-appearing-as-a-link/581e271b-6c49-47e3-84fb-5fbd69cbceca ; applied-maths engineering student spent weeks on three files, browser cannot run macros, fears nontechnical boss blaming intern for cloud bug. P014:15 OP immediate Dropbox success editing warning, desktop sync shared recipients/Office coauthoring/autosave/Teams claimed, price objection; another workplace pivot same bug; OP would abandon project without replacement. Dated reports, not blanket Dropbox superiority.

## OneDrive / Ubuntu integration and corporate privacy constraints
U office/OF030 | R=P042:3 | Ubuntu built-in integration works per user vs OP GNOME-based unsuitable KDE business SharePoint; work clients require M365 despite privacy concerns/NSL link https://office-watch.com/2019/how-the-us-government-accesses-your-onedrive-and-outlook-info-with-nsl/ [conflicting reports; OneDrive/SharePoint Linux clients Jan2026]

## OneDrive / Ubuntu native mount
U office/OF031 | R=P015:9 | Ubuntu built-in OneDrive mount reportedly keeps data cloud-only; [reports/advice, not identical to native Windows sync; OneDrive Linux selective sync]

## OneDrive / university tenant consent restrictions and distinct cases
U office/OF032 | R=P015:20,P042:4 | Organizational authorization can block Linux clients; no demonstrated authorized exception in these cases. P015:20 (2023 Fedora38): university account two apps, one maintainer identifies OneDriveGUI other unnamed, admin consent required, IT refuses; OP asks aggregator, developer explains Microsoft consent and recommends IT security rather than helpdesk review https://github.com/abraunegg/onedrive and https://github.com/abraunegg/onedrive/blob/master/docs/application-security.md , offers GitHub discussion; OP argues OSS/MS API security, awaits response (OSS alone no security proof). P042:4 (Jun–Jul2026 Ubuntu26.04 PhD): university10TB vs250GB laptop/defunded NAS project; native GVFS browse but unreliable editing/permissions; rclone and abraunegg denied, only web manual upload/download officially supported, OIT repeated refusal despite docs; homelab mini-PC considered, official MS client whitelist/no native Linux, on-demand vs full download question unresolved. Separate OPs, not circumvention guidance.

## OneDrive / Windows VM sync-bridge proposal and file sharing scope
U office/OF033 | R=P028:12,P028:20,P028:21 | P028:12 Feb2022 Ubuntu21.10 work OneDrive/Windows-only apps required; proposes Win11 evaluation VM official sync + SMB share Linux, hypothesizes cloud-only hydrate on Linux access and periodically mark online-only guest; Win10 dualboot retained, asks shared physical store across VM/dualboot vs online-only second client, unanswered; eval expires Mar4, considers Win10 license. P028:20 Windows guest sharing/discovery and Linux smb://VM-IP access; commenter bulk transfers files/games successfully but inefficient continuous workflow, not OneDrive architecture test. P028:21 VirtualBox guest Shared Folders→Auto Mount accessible Windows boot alternative https://www.virtualbox.org/; OP hypervisor unspecified. No confirmed hydration/dedup/continuous sync result.

## OneDrive and Calc / distinct migration outcome
U office/OF034 | R=P015:17 | separate commenter browser OneDrive + LibreOffice Calc transition successful, testing free Dropbox native Linux client, Fedora if family support else Mint Cinnamon; same commenter confirms Oct2025 remains Linux; original OneNote OP outcome unknown [reports, not current web verification; OneNote and OneDrive migration]

## OneDrive client selection and backups / Alpine scheduled sync
U office/OF035 | R=P015:15 | Alpine instance abraunegg client cron */30 * * * * /cron/onedrive > /dev/null 2>&1 ; script onedrive --confdir /onedrive/config --syncdir /onedrive/data --single-directory Backups --synchronize > /dev/null 2>&1 ; /onedrive/data sync every30min [2023 user setup]

## OneDrive client selection and backups / Rclone/restic
U office/OF036 | R=P015:14 | Rclone single-command sync/mount, encryption/compression claimed; restic with rclone backend deduplicated encrypted periodic backup via cron/systemd timer; CLI overhead, +1 recommendation [advice]

## OneDrive client selection and backups / Speed
U office/OF037 | R=P015:13 | Mar2024 download/upload speed question: compile v2.5.0-rc1 or wait4–6weeks for v2.5.0 per reply https://github.com/abraunegg/onedrive/discussions/2662 ; July2024 release update requested, no answer in pack [historical ETA not current status]

## OneDrive client selection and backups / ThinkServer TS440
U office/OF038 | R=P015:10 | 2023 OP8 drives file/Emby server, consumer Office365 five shared1TB accounts (~5TB), mostly cold media, ~100GB active, camera/phone/family photos; wants sync point other drive and incremental backups differentiated frequency [requirements]

## OneDrive clients / Distro currency
U office/OF039 | R=P041:19 | Ubuntu/derivatives conservative stability useful enterprise/appliances but outdated critical packages years, bugs/missing features/security fixes, PPA/build/container workarounds; Debian Testing/Unstable, LMDE,Fedora,Manjaro,Arch,Gentoo suggested; Fedora timely updates and strong integration testing claimed; current libraries/toolchains reduce developer friction; conservative packaging can undermine reliability/maintainability, Arch/Gentoo currency/control, LMDE Debian robustness; separate Aug2026 Ubuntu packaging criticism [developer opinion]

## OneDrive clients / Migration requirements
U office/OF040 | R=P041:9 | Win11 directory-like access/development on HP Pavilion14 plus Core Ultra5 125H16GB512GB iGPU128MB; MS community lead https://techcommunity.microsoft.com/discussions/microsoft-365/onedrive-on-linux/1318644; separate tuition/work account >300GB exceeds local disk, wants on-demand/mixed offline, NAS months away; full sync initially downloads everything [Aug2026/Oct2025 OPs]

## OneDrive clients / Multiple clients
U office/OF041 | R=P041:17 | OP considers both sync/on-demand clients; developer warns never run two different clients simultaneously; other options failed due insufficient admin access, OP considering client or WinApps/WinBoat VM layer, asks whether both safe for tests, unanswered; GNOME46+ to try [Oct2025 exchange]

## OneDrive clients / rclone mount updates
U office/OF042 | R=P041:14 | OP asks cloud↔local latency; local save uploads immediately per commenter, remote changes require polling ~30–60s if frequent (commenter unsure flag --poll-interval) or manual user-service restart when configured (reported rclone --user restart <service name>, syntax unverified); another praises rclone [advice]

## OneDrive clients / Transfer speed
U office/OF043 | R=P041:18 | ExpanDrive business config failed and WebDAV throttling alleged; developer own client Graph/OneDrive REST HTTPS not WebDAV, dynamic rate/concurrency/small-file throttling/backoff, client rate limits/network/CPU/IO/workload shape [Jan2026 explanation]

## OneDrive exclusion Sep2026 / Folder exclusion
U office/OF044 | R=P014:19 | PowerShell module folder sync block/Intune policy unresolved, admin vs personal scope queried; MS support ticket suggested [questions/advice]

## OneDrive exclusion Sep2026 / VMDK block
U office/OF045 | R=P014:18 | Set-SPOTenantSyncClientRestriction existing cloud files stay; first reply claims no downloads/active-sync local removal; separate reply cites upload-only block, downloads continue, subsequent acknowledgement of correction; local removal assertion unresolved, local changes not uploaded, disk cleanup needed; ~8h policy propagation, test one user/client version and next day, sync errors/tickets preannounce; https://learn.microsoft.com/en-us/sharepoint/block-file-types; delay may trigger redundant configuration or premature rollback [contradiction/correction, removal claim unverified]

## OneDrive Linux access / Dedicated Windows syncer
U office/OF046 | R=P028:19 | Resilio https://www.resilio.com/individuals/ , Syncthing https://github.com/syncthing/syncthing or Seafile https://github.com/haiwen/seafile sync to OneDrive Windows VM/cheap laptop; commenter prefers Resilio, Syncthing long use fine except phone selective sync allegedly unavailable [proposal and dated experience]

## OneDrive Linux access / MS feedback lead Jul2023
U office/OF047 | R=P028:22 | https://feedbackportal.microsoft.com/feedback/idea/35ecb207-a728-ee11-a81c-6045bd8534ad [bare link in OneDrive Linux thread, title/content unresolved]

## OneDrive Linux access / Synology NAS
U office/OF048 | R=P028:18 | private cloud, selective folder backup/sync with external cloud; Linux stations sync to NAS via OP-named OneCloud connection, only selected NAS subset syncs to MS OneDrive; preferred over native Linux client [firsthand architecture, exact Synology app unspecified]

## OneDrive Linux access / Windows VM laptop
U office/OF049 | R=P028:13 | usually silent/cool laptop becomes hot/noisy with VM, setup efficiency questioned; low-resource KVM guide https://github.com/Fmstrat/winapps/blob/main/docs/KVM.md suggested, long idle then heavy main-VM tasks may delay Windows responsiveness [firsthand symptoms/advice, no measured remedy]

## OneDrive Linux selective sync / Failures/web
U office/OF050 | R=P015:7 | OneDrive/OneDriver/rclone CLI copy failures falsely report destination existing, MFA Personal Vault trouble, web fallback; OP web app no offline option, manual download/reupload extra work; separate 2025 onedrive/rclone failures led to MEGAsync native Linux client [distinct reports]

## OneDrive/SharePoint architecture Jul2020 / Azure File Sync
U office/OF051 | R=P014:3 | replicate on-prem shares to storage account, mapped drives/DFS-N or direct Azure access, secondary Azure/site server replication replacing DFS-R/robocopy; tier frequently used files locally e.g.4TB SSD+80TB cloud, OP proposes Ryzen3 2TB NVMe local replicas; simpler existing shares, cloud identities not necessarily needed for normal local access; https://docs.microsoft.com/en-us/azure/storage/files/storage-sync-files-planning https://docs.microsoft.com/en-us/azure/storage/files/storage-sync-cloud-tiering [advice/illustrative capacity, no cost answer]

## OneDrive/SharePoint architecture Jul2020 / Drive mappings
U office/OF052 | R=P014:7 | user GPO reconnect/persistent rather than scripts, force VPN SSO/cert/2FA, maintain domain trust/control even cloud [advice]

## OneDrive/SharePoint architecture Jul2020 / Hybrid workflow
U office/OF053 | R=P014:6 | SharePoint not drop-in or on-prem mesh, some data local; SMB high-latency remote poor vs SP improvement, office may downgrade; sync only daily libraries due local space/browser others; one removed on-prem shares uploaded SP, generally works except simultaneous offline edits conflict/ticket; GPO sync libraries Explorer folder hit/miss [reports/advice]

## OneDrive/SharePoint architecture Jul2020 / Server2019 on-prem
U office/OF054 | R=P014:1 | ~300 users,30+ shares logon net use scripts group-based (Sales G:), VPN maps disappear between logons slow rerun; management resists nested consolidation, overlapping groups duplicate maps; O365 Business Standard Dell quote,500GB–1TB/user Azure cost/CPU/AD sync concerns, pricing unanswered; R7046 separately asks monthly per-user Azure-primary cost if onsite server removed or backup only; no current cloud products, seeks to reduce remote VPN/map burden; asks whether domain login shows storage under This PC, UX untested [OP and separate question]

## OneDrive/SharePoint architecture Jul2020 / SharePoint migration
U office/OF055 | R=P014:4 | several months legacy DMS transition mostly end-user training vs technical work, architecture critical; migration guide https://docs.microsoft.com/en-us/sharepointmigration/fileshare-to-odsp-migration-guide ,150+ licenses FastTrack engineer claim, plans https://www.microsoft.com/en-gb/microsoft-365/sharepoint/compare-sharepoint-plans?SilentAuth=1&f=255&MSPPError=-2147217396 ; coauthoring seamless/no noticeable lag except macros per reply, identity provider queried; changes access/work/collaboration, prior architecture research advised [report/advice dated]

## OneDrive/SharePoint architecture Jul2020 / WebDrive
U office/OF056 | R=P014:9 | stable mappings logoff/reboot claimed, drive letters Explorer/native apps, default no local sync, Backup Sync/offline options, https://www.webdrive.com https://www.webdrive.com/download; downloadable trial offered [vendor promotion]

## OneNote and OneDrive migration / Authentication
U office/OF057 | R=P015:19 | Jan2026 Mint22.1 onedrive2.5.9 browser redirect briefly shows URL needed for terminal copy/paste then wrong-page tab, photo incomplete, bookmark manager copy succeeded, may abandon utility if difficulty persists; easier URL method linked https://www.reddit.com/r/linuxquestions/comments/1qabord/comment/nz7hqjx/ not described [report/unreviewed lead]

## OneNote and OneDrive migration / Fedora packaging
U office/OF058 | R=P015:18 | Jun2025 Fedora42 binary package without source build requested; maintainer doesn't handle packaging, typical Fedora/EPEL package https://koji.fedoraproject.org/koji/packageinfo?packageID=26044 and auto ticket https://bugzilla.redhat.com/show_bug.cgi?id=2370427 , plans contact packager; Nov2025 Fedora sudo dnf install onedrive then run/browser auth daily use reported https://github.com/abraunegg/onedrive/blob/master/docs/install.md  [dated reports]

## OneNote and OneDrive migration / Win10→Fedora
U office/OF059 | R=P015:16 | OP10y OneNote screenshots/printed files/lists desktop+Android, years OneDrive photos, continued reference/edit/backup needed; family Fedora technical support; 3-client comparison lead https://linuxbsdos.com/2025/03/22/3-onedrive-clients-for-linux/  [Apr2025 requirements/link]

## Other sync scenarios / Privacy
U office/OF060 | R=P041:25 | background sync even untouched folder concern, migrating Windows files too large/slow to download, AUR abraunegg-git https://aur.archlinux.org/packages/onedrive-abraunegg-git/; IP/metadata/unencrypted contents accessible, nonfree client risk; Tor+WebDAV+Tomb/Cryptomator suggested, unreviewed https://linuxnewbieguide.org/onedrive-client-linux/ https://www.dyne.org/software/tomb/ https://cryptomator.org/ but OP advanced/already plaintext; rclone moved GB and anti-tracking claim unverified, idle monitoring question unresolved [2018 exchange]

## Other sync scenarios / SharePoint
U office/OF061 | R=P041:23 | organization majority Linux no issue yet, asks SP/OneDrive/Dropbox preference; rclone mounting suggested; SP HTTPS/WebDAV supported Linux per former user, org migrated stack after dedicated resource left/no willing maintainer [2023 report/advice]

## Other sync scenarios / Steam Deck
U office/OF062 | R=P041:24 | Windows symlink sync for non-SteamCloud saves/mod configs/custom covers/banners/RetroArch playlists/saves/states, wants SteamOS equivalent; client install problems lack .exe, AUR not straightforward pacman SteamOS Gitlab CI signature corruption alleged; Steam Deck install remains unresolved, no successful installation demonstrated; distro package preferred, compile last resort https://github.com/abraunegg/onedrive/blob/master/docs/INSTALL.md; Insync ~$40 one-time Google Drive/OneDrive/dosbox as written, untested Deck no Flatpak/OOTB install [2023–24 reports and advice]

## Shared folders and cross-platform sync / Fedora Silverblue Sep2026
U office/OF063 | R=P042:10 | New Linux user full Windows migration wants OneDrive-style online/local sync Android + Office365 editable any client; rclone OneDrive/GDrive easy, Filen reports flawless app mount ~/Documents, Syncthing/Dropbox/Proton suggestions; Ubuntu built-in personal OneDrive works not work account, Insync works work/personal, any office suite claimed; OnlyOffice/LibreOffice [requirements/reports]

## Shared folders and cross-platform sync / Linux-Windows triangle Mar2024
U office/OF064 | R=P042:8 | prior feasibility question https://www.reddit.com/r/linuxquestions/s/OhNNZIIvJ9 uninspected; OP boot-automounted partition, independent GitHub Linux OneDrive client sync/autostart, Linux home folder recognition and replace defaults with symlinks to synced Windows folders, KDE icons preserved (other DE untested), multilingual mapping ~/Documents→/cloud/path/to/Documentos, same principle any cloud sync app; documents/pictures/music/videos shared not dotfiles, Git considered; minimal workflow impact/time, no unresolved symlink problem [firsthand]

## SharePoint / personal OneDrive versus team data ownership
U office/OF065 | R=P014:2,P041:26 | Use OneDrive Business for individual/home/work files, team/organizational/personnel records in access-restricted SharePoint libraries to avoid individual account ownership/closure risks. P014:2 Jul2020: OneDrive personal not server sync or mapped drive, client-cloud SharePoint backend single user; team libraries browser or user-selected agent sync, not automatic group login; O365/AzureAD licenses, group membership private vs public, 1TB personal/user claimed; departing employee admin/access risk and deleted AD/AAD account retention uncertain, personal sharing transient/secure files only advised. P041:26 (2021 admin advice): KFM desktop/documents/pictures, custom properties absent OneDrive per user, file history supplemental backup and M365 integration. Historical advice, no universal retention/license guarantee.

## SharePoint / removed SaaS feature and project risk
U office/OF066 | R=P014:17 | SharePoint365 key feature removed after >1y planning discovered implementation despite release note review, project scrapped estimated2x cost/3x time/client lost; preserve pivot; [reports/advice; Shared folders browser links Jul2024]

## University OneDrive authorization / Rclone caveat
U office/OF067 | R=P015:21 | OP rclone seems works and downloading laptop; developer warns one-way copy rather than bidirectional sync, major SharePoint issues and potential overwrite/data loss; OP will investigate [reports/advice]

## University OneDrive authorization Jun-Jul2026 / Access policy/network
U office/OF068 | R=P042:7 | Use school-supported tools recommendation, PhD not undergrad; unsupported bridging may breach edu agreement FERPA/HEOA restrictions, ask IT allowed access; commenter saw Cyberduck and academic Google Drive users blocked, phishing-based default restriction conjecture; unauthorized credential reuse suggestion not a validated or compliant solution; Tailscale/basic WireGuard favored personal host over Cloudflare tunnel useful for devices unable to install Tailscale; OP plans VPN route [opinions/advice no legal determination or implementation]

## University OneDrive authorization Jun-Jul2026 / Consent route
U office/OF069 | R=P042:5 | Insync https://www.insynchq.com reportedly more reliable than MS client but still requires university privileges, headless rclone proposed, https://github.com/kartas39/konedrive lead no approval proof; abraunegg maintainer offers help, recent admin-only authorization URL, escalate Help Desk to Azure admin explain no organizational support expected and project-specific exception; OP repeated denial despite maintainer offer of direct assistance/claimed single-account setting/official licensing, no completed institutional assistance established; institutional consent docs https://github.com/abraunegg/onedrive/blob/master/docs/usage.md#business--enterprise-authentication-and-admin-consent and #authorise-the-application-with-your-microsoft-onedrive-account; old JS workaround obsolete after code fix https://github.com/abraunegg/onedrive/discussions/3558#discussioncomment-17302817 [proposals, no exception secured]

## University OneDrive authorization Jun-Jul2026 / Homelab bridge
U office/OF070 | R=P042:6 | Proxmox mini-PC Windows Server VM official OneDrive client + selfhosted file share Ubuntu laptop, Cloudflare tunnel previously used for GitLab, wants avoid open ports; VM if hardware adequate, dualboot native performance or Windows Ubuntu container/debloat/drivers suggested, laptop too weak dualboot home machine maybe adequate; Windows SSH/rsync possibility, no completed test; custom computational models Windows unsupported/WSL buggy, old weak laptop Linux lighter; Logseq/Zotero continuous notes/articles sync manual web impractical current workaround [OP/proposals]

## VBA/Access / mapped drives versus cloud
U office/OF071 | R=P014:17 | former VBA/Access mapped drives slow remote sites vs cloud benefits; [reports/advice; Shared folders browser links Jul2024]

## Backup / redundancy, sync and filesystem recovery
U office/OF072 | R=P042:9 | redundancy worthwhile if storage affordable, separate sync/access, filesystem failure recovery via full backups + continuous cross-device sync, linked case https://www.reddit.com/r/btrfs/comments/1bm2c4t/recovering_from_a_messy_enospc_situation_after/ uninspected; [reports/advice; Shared folders and cross-platform sync]

## OneDrive / Mac stale path error and separate cases 2026
U office/OF073 | R=P015:1,P015:2 | P015:1 Feb2026 Mac genealogy archive Internet Archive long filename triggered path-too-long/forced quit, web setup relocation option; filename shortened by >100 chars now shorter than many working paths; web search absent, moving containing folder outside sync and deleting file fail, same obsolete original path on relaunch, recycle/trash empty, web vs app rename queried. P015:2 Mar2026 another cannot rename similar file; Nov2026 unchanged years-old file suddenly requires shortening1 char, deleting cloud+PC shifts error to another file; username length changes local path causing client-specific failures. Distinct unresolved reports, no confirmed remedy.

## OneDrive / path constraints, Windows app support and long-path workarounds
U office/OF074 | R=P014:20,P014:21,P015:3,E003:18 | Separate cloud URL vs local/filename/app path constraints; no universal verified limit. P014:20 Jul–Nov2026: 400char cloud URL vs Windows260 local path incl long org root/nesting, sync errors; LongPathsEnabled helps Unicode Win32 but OD engine allegedly not fully honors, shorten root/org name; official docs https://support.microsoft.com/en-us/onedrive/restrictions-and-limitations-in-onedrive-and-sharepoint#filenamepathlengths cited256 unspecified component/path scope, Excel218 target, OSX1024 tentative, OSX commenter not tried registry change. P014:21 7Zip delete/rename workaround; Explorer workarounds rely short filename generation, full compliance would break MAX_PATH shell extensions requiring recompile claim; education against >256 nesting vs longstanding frustration. P015:3 practitioner ~250char limit registry tweak requires per-app support; Explorer reportedly unsupported, 7Zip rename works when Explorer cannot; encountered cloud→local/Dropbox→OneDrive migrations. E003:18 Sept2026 work shared OneDrive name51 chars, mandatory naming/deep dirs; AEC receives external nested folders compounded ~2000char paths; legacy MAX_PATH260 incl null259 visible drive prefix, modern Windows long path up to32k configurable/app support required, Explorer still limited, terminal/PowerShell work per user; long filenames since NTFS3 claim distinct from total path, server/local settings differ; DOpus third-party explorer works, Linux equivalent missed; no permission even desktop shortcut removal without IT ticket. Image https://i.redd.it/rcdss7ru9wph1.jpeg unreviewed. Attributed claims/opinions, not established app limits.

## OneDrive path limit / Reset workflow
U office/OF075 | R=P015:4 | Shorten web path first; SharePoint shortcut rename or recreate deeper in tree; unlink desktop account, costly reindex favored after repeated lengthy troubleshooting per commenter, fix remaining local folders or remove outer folders/whole OneDrive after backing up unsynced changes, reconnect same folder; long filenames deeply nested in SharePoint contribute per commenter [advice not confirmed on OP]

## OneDrive paths Sept2026 / Other failure
U office/OF076 | R=E003:20 | work-mandated OneDrive stuck trying sign-in ~2w [separate report]

## OneDrive paths Sept2026 / Workarounds
U office/OF077 | R=E003:19 | web access works; shorten via symlink C:/Work to deep folder or mount folder as separate drive; map authorized accessible intermediate folder as shorter drive path (e.g. Z:/your_folder/filename.docx) for open/rename/move, not sync-limit fix; claimed Explorer260 vs SharePoint URL400; DOS short name old workaround current uncertain; file handle creation and directory-local naming permits copying100char file into250char folder but cannot reopen claimed [advice/unverified mechanisms]

## OneDrive stale sync Jul-Aug2026 / Actual outcome Aug5
U office/OF078 | R=P049:32 | known affected folders/files seeded Purview audit search, narrowed exact days/time/user, manually sampled list; contractor tender deep folder trees, 22000 folders resynced in huge tree of empty folders, only20 files affected incl12 user's OneDrive; business team checked, PnP PowerShell removal Codex-assisted reviewed and -whatif tested, copied mess separate library for manual recheck; resolved [OP followup]

## OneDrive stale sync Jul-Aug2026 / Commercial lead
U office/OF079 | R=P049:33 | FabSoft employee discloses AI File Pro classification based actual content+metadata rather than unreliable folder placement/date after stale syncs [interested vendor claim]

## OneDrive stale sync Jul-Aug2026 / Incident
U office/OF080 | R=P049:29 | old staff laptop resynced archived company site library; 294000 deeply nested items, new Created dates ~week ago vs older Modified, consistent Created By; Purview/PowerShell considered; existing files possibly overwritten creating newer version containing older content [OP and warning]

## OneDrive stale sync Jul-Aug2026 / Recovery tradeoffs
U office/OF081 | R=P049:30 | PowerShell could take days; Restore this library or Microsoft PITR within14d suggested, rejects week legitimate work loss, owner informed last resort; verify SharePoint versioning/prior versions before assuming loss; previous-day PITR suggested but pre-sync restore needed for this week-old incident; avoids messy overwritten version stacks [advice/OP decision, restore window claim]

## OneDrive stale sync Jul-Aug2026 / Targeted cleanup
U office/OF082 | R=P049:31 | filter username Created/Modified dates, Modified By may identify sync user, Created>Modified plus Created By, Get-PnPFile loop, paginate/batch avoid SharePoint throttling, logging/resume for days; audit logs by user/time, Purview/Unified Audit Log or recycle bin/version history fallback, cross-reference overwrite cases, test small subset; full matching scan taking hours; audit-log/recycle-bin/version-history fallback explicitly proposed outside claimed 14d PITR window [suggestions/report]

## OneDrive/SharePoint architecture Jul2020 / Sync failure
U office/OF083 | R=P014:5 | deep nested folders OneDrive/SharePoint sync major CPU/resource processing, constant conflicts/duplicates/overwrites/data loss, deleted items resurrected with computer name; MS support allegedly declines troubleshooting paths over ~80 chars with spaces/special chars even if they work, not an established engine limit, intermittent Fiddler logs infeasible all PCs24h, support says SP not file storage; repeated post same author, not independent evidence [negative report, limit unverified]

## Path limits Jul-Nov2026 / Remediation
U office/OF084 | R=P014:22 | pre-migration file share scan checks long paths/macros external references https://lieben.nu/liebensraum/2026/07/thorough-reporting-of-a-fileshare-before-migration-to-sharepoint-and-teams/ ; free existing M365/Excel218 remediation https://github.com/jflieben/assortedFunctionsV2/tree/main/Sharepoint%20Fixes ; actual org Long Name Business Group->LNBG and shallower hierarchy, MS365 UI changed since prior year, higher-level folder rename may be easy if high enough in path per reply, exact method unanswered [author/tool leads and report]

## Sync failures / Tuxedo OS4 Enpass Pro Nov2024
U office/OF085 | R=P042:19 | Flathub app OneDrive auth browser sign-in/grant/open app returns spinner never syncs [OP unresolved]

## Sync failures / Win11 Nov2026
U office/OF086 | R=P042:18 | File Explorer OneDrive uploads indefinite sync pending, pause/resume/reset failed, disconnect/reconnect synced backlog once only, new DOCX/XLSX autosave within hours vs PDFs/PNGs/new folders/content stuck; other devices both directions OK affected PC downloads OK; disable VPN/third-party AV suggested untested [OP unresolved]

## Access failure and alternative workflows
U office/OF087 | R=P014:17 | separate access denied2mo finals project3wk scrapped poor support, other user Google Sheets shared/Excel private; former IT worker would have welcomed cloud remote access but feature/service cuts motivate old workflow preference [reports/advice; Shared folders browser links Jul2024]

## LibreOffice Draw and lightweight CAD / LO Draw other workflows
U office/OF088 | R=P045:26 | PDF electrical schematic corrections, office OO→LO exclusively for years; academic publication technical diagrams; separate Linux-only >15y heavy LO Draw user for flyers/letterheads, LaTeX preferred over Writer for >couple pages; contributor improving electrical/flowchart/UML shape templates seeks examples [reports/initiative]

## Managed work PC Jun2023 / Isolation proposals
U office/OF089 | R=P032:17 | external OS/VM/network-isolation ideas unverified, authorization essential; commenter reports personal Win10/Zorin/Mint 1TB devices but no evidence of managed-PC privacy; network, screen/endpoint activity may remain observable; separate employee approved Linux host + locked-down AD Windows VM, claim host unseen unsupported; personal device recommended [claims/advice, employer policy constraints]

## Managed work PC Jun2023 / Monitoring scope
U office/OF090 | R=P032:15 | Win10 AD no admin VM personal gaming question; VM setup without admin privileges questioned/unexplained; conflicting claims broad monitoring/everything logged vs probably not direct visibility, actual monitoring depends tools/policy, host screen recording/remote view, keylogging, web traffic/firewall, application allowlist, idle and endpoint logs, VM virtual NIC traffic (Steam detectable), VM disk can be mounted/investigated; one commenter asserts direct guest visibility may be limited, another says not obvious initially but disk investigation possible; host controls remain, no privacy guarantee; corporate VPN whitelist may block VM [claims/advice not guarantee]

## Managed work PC Jun2023 / Security enforcement
U office/OF091 | R=P032:16 | SSH tunnel to home untrusted resource detected despite content hidden nearly job loss; ThreatLocker blocks/reports untrusted installs; portable registry tweak tool detected by CEO next day despite no install; enterprise IT can reset login/repossess without notice (actual accidental password reset); company property use only approved work, assume monitoring [reports/advice]

## Managed work PC Jun2023 / Work context
U office/OF092 | R=P032:18 | OP Heroes3 gaming while waiting access2w, work laptop more powerful than personal, actual job Monday expected; own device policy question, boss tasks/upskill suggested; separate WFH uses personal laptop + USB keyboard switch/two mice, shuts work PC off, avoids personal browsing despite permission [reports/advice]

## Office / personal document editing alternatives
U office/OF093 | R=P042:17 | Free online Microsoft apps claimed, LibreOffice/AbiWord/Google Docs export PDF for formatting, LaTeX/TeXnicCenter science learning curve; [advice/individual policy; Work accounts and personal data]

## reMarkable / confidential work notes and proposed offline export
U office/OF094 | R=P042:14,P042:15 | Sep2026 reMarkable Pro OP local tags/search, employer-only confidential/proprietary notes cannot leave employer network, wants Connect but not viable for work; employer OneDrive backup/BYOD approval sought; no direct tablet→OneDrive, import/export through reMarkable cloud account not subscription, enterprise account may require corporate approval firsthand, employer-hosted account availability unknown (P042:14). P042:15 proposed offline export Settings Storage USB web interface on, connect approved work laptop, local http://10.11.99.1 download individual notebook PDFs then employer OneDrive client sync; avoids reMarkable account/cloud, weekly manual habit not auto backup; IT may require USB approval, OP to discuss; local address clarified. Proposal not implemented/authorized in source.

## Remote KFM Aug2020 / VPN alternatives
U office/OF095 | R=P014:12 | gpupdate /force + gpresults /r (source spelling, untested) proposed but policy login/restart lacks SBL; CheckPoint secure domain login worked COVID, Cisco ASA SBL suggested; local login VPN switch user fails Cisco AnyConnect terminates session; other VPN similarly disconnects; RDP cache/update/reboot suggestion, TS RDP applies to server not laptop; Always On VPN assumes stable connections, >20k deployed, tests promising but capacity not yet proven [reports/advice]

## Shared folders browser links Jul2024 / Workarounds
U office/OF096 | R=P014:16 | local filename VBA gist https://gist.github.com/guwidoe/038398b6be1b16c458365716a921814d breaks on updates, rejected wrong issue; move outside OD/downloads, open directly Excel untested, download/edit/upload or rclone sync+backup linked macro concern; GoogleDrive feasibility macros/dual platform impractical, document reversal [proposals]

## Small office files/VPN Oct2022 / Overlay
U office/OF097 | R=P013:22 | Tailscale/ZeroTier/NetBird virtual adapter SD-WAN-like enable/disable, bridging internet/other networks, avoids manual client config; separate use SSH behind router while phone tethered no port forward worked, office scenario untested by commenter [report/advice]

## Small office files/VPN Oct2022 / Segregation
U office/OF098 | R=P013:23 | dedicated VPN gateway e.g. OpenVPN Raspberry Pi reduces attack surface/routing exposure vs same file server, Samba/daemon misconfig and vulnerabilities; avoid direct internet business-critical data server absent strong firewall expertise, OS independent; OP asks why extra hardware [security advice]

## VPN and note access / PEN-200 Sep2026
U office/OF099 | R=P042:20 | OP says Obsidian/Notion permitted, asks whether exam VPN disrupts OneDrive or Obsidian Sync specifically; VM/Kali VPN vs host OneDrive/Notion traffic uninterrupted per firsthand, run apps on host not VM; Notion offline download and offline copies Kali+host before exam suggested; OP had misunderstood host traffic impact [reports/advice no explicit Obsidian Sync test or independent exam rule verification]

## Work account privacy / personal devices and school employment
U office/OF100 | R=P042:16,P048:19 | Keep personal and employer accounts/data separate; jurisdiction/management/policy determine actual risks. P042:16 Oct2026 graduate university Word license expired, public-school employee account for grad-school application personal laptop; commenters recommend separation including email, allege legal seizure/investigation/mandated reporting risk jurisdiction-dependent, OneDrive sync/removing local copies and hard disentanglement generic allegation not incident; commenter personally shares/emails nonsensitive personal file to work temporarily then unshares, separation reduces stress. P048:19 Apr2023 public school USA, parent missing: work data on personal laptop may be subject to FOIA/legal seizure/lawsuit exposure, separation advised; managed-profile discussion https://discuss.privacyguides.net/t/which-is-better-a-microsoft-managed-work-profile-or-microsoft-apps-directly-in-my-owner-profile/11674/9?u=jonah ; legal access discussion https://discuss.privacyguides.net/t/what-kind-of-access-to-work-data-could-get-your-personal-device-legally-confiscated-in-the-event-of-a-lawsuit-against-your-employer/11853?u=jonah . Uninspected leads, no established legal determination.

## Work accounts and personal data / Acquisition anecdote
U office/OF101 | R=P042:13 | 35y employee 95yo cold storage firm4 sites acquired March1, leaves Nov30 voluntarily; >25 personal OneNote notebooks in1TB work cloud, Surface Pro7 replaced without warning, IT request needed to download/remove; OneNote2016 USB backup notes/pics/docs reduced loss concern but privacy remains, bought own1TB $20/y [firsthand Nov2022]

## Work accounts and personal data / Personal→work Nov2022
U office/OF102 | R=P042:12 | Dropbox>7y personal/work, new job free3TB OneDrive Teams/email integration,35GB personal files vs £1.99/mo personal account; chose separate; commenter asserts business OneDrive files less private than email (employer-dependent, unverified); employer can access/classify/encrypt files/cut access on departure, no additional encryption planned; IT professional notes business owns/controls data, separate backup retention even after deletion, sudden policy change even university [reports/advice/claims]

## Work accounts and personal data / Work→personal Mar2023
U office/OF103 | R=P042:11 | VPN + Windows Remote Desktop clunky, wants local work-file sync personal PC; employer policy/PIN potentially required, commenter says tray sign-in other files not visible; remote wipe question unresolved, reply recalls no notice not evidence of no wipe; risks depend on management/enrollment [OP/commenter claims]

## Work policy / web-only and desktop restriction
U office/OF104 | R=P042:17 | contrary view web-only use acceptable depending contract, union/school board blocked desktop downloads for school IDs, no device access claimed not guarantee; generally keep work account off personal devices [advice/individual policy; Work accounts and personal data]

## Work VPN isolation Dec2020 / BYOD corporate VPN
U office/OF105 | R=P047:29 | WFH OP novice Linux privacy/security concerns, work VPN separate partition proposal; corporate network malware risk from unmanaged personal endpoints, locked-down work devices reduce risk; commenter accepts firewall mitigation possible but would not personally rely on it; separate partitions not network isolation, ransomware cross-access uncertain; VM if sufficient specs and workload not graphics/resource intensive; work-only machine segregate from home LAN; dedicated employer PC preferred or buy separate if job worth it [advice and risk opinions]

## Work VPN isolation Dec2020 / Endpoint security
U office/OF106 | R=P047:31 | commenter recommends antivirus/rootkit scanner employer-provided, home ClamAV/corporate version integrated VPN; claims UEFI encrypted partition/protected mode prevents multiboot/corp VPN unavailable when protections disabled, Bart/YUMI/GRUB2 require disabled protected mode/32bit legacy; personal64bit disables protections; alleged USB geometry/BIOS malware invisible to AV, USB cleanup tools [unverified and potentially inaccurate claims, not instructions endorsed]

## Work VPN isolation Dec2020 / Ventoy security / VM
U office/OF107 | R=P047:32 | same commenter Ventoy1.0.30 portable but alleges virus may wipe work partition and script requires protection off; calls1.0.22 a clean copy without evidence, neither version's safety established and no recommendation to downgrade; container for experiments, avoid admin browsing, Badger adblock, historical Clam1.0.3 PUA opt-in advice (off default per commenter), Mint repo; links https://www.safetydetectives.com/blog/best-really-free-antivirus-for-linux/ and https://www.pendrivelinux.com/category/tools/ and https://www.pendrivelinux.com/ventoy-bootable-usb-tool/ [unverified allegations/recommendations, links not inspected]

## Work VPN isolation Dec2020 / VPN exposure
U office/OF108 | R=P047:30 | R6804 considers personal VPN normal absent logging/unrelated software, asserts visibility limited to exposed listening services and suggests firewall/service binding; R6805 says uncompromised VPN routes all traffic through corporate network (configuration-dependent), asserts no privacy/security issue if no exposed services and disconnected before private tasks; actual visibility not verified [conditional claims, not verified]

## Work/personal privacy and on-demand files / Steam Deck/NAS May2026
U office/OF109 | R=P048:20 | on-demand ROM transfer when played and auto-delete after inactivity to conserve SD space for large disc ROMs; Syncthing+Decky plugin suggested but all-or-nothing/selective behavior questioned; OwnCloud/Seafile NAS or gaming-oriented RomM/Retrom proposed, auto-delete likely requires scripts [OP and untested suggestions, links https://owncloud.com/ https://www.seafile.com/ https://romm.app/ https://github.com/JMBeresford/retrom]

## LibreOffice Draw and lightweight CAD / Inkscape
U office/OF110 | R=P045:25 | OP found 1:50 scale drawings unsupported as far as known and major CAD cumbersome; another submitted Inkscape floorplans approved for construction permits, familiarity outweighs imperfect fit [contrasting reports]

## LibreOffice Draw and lightweight CAD / LibreOffice Draw 2018 architectural2D
U office/OF111 | R=P045:22 | ~15 layouts/technical construction details/landscaping, accurate enough scales/layers, multiple large complex files performant, snapping supported, no intelligent model; awkward AutoCAD exchange likely DXF, set line widths0 before export, target version unknown; sample https://imgur.com/a/sGXCR repeated in three records, image unreviewed [OP report, not full CAD feature parity]

## LibreOffice Draw and lightweight CAD / LO Draw UX
U office/OF112 | R=P045:27 | Long click before dragging makes object move only on release, immediate drag tracks cursor; user finds awkward, seeks UI docs/tutorial/workaround; scripting/ortho/blocks/title blocks/AutoCAD version asked, not established [report/unresolved questions]

## Lightweight CAD / tool choice by drawing and modeling requirements
U office/OF113 | R=P045:23,P045:24 | 2018 discussion: LO Draw old drawing board replacement, LibreCAD traditional AutoCAD-like2D, FreeCAD for full CAD, BRL-CAD3D/FEM suggested https://brlcad.org; SketchUp Wine good quick3D sketches but not fully stable/detail modeling limited (P045:23 reports/advice). P045:24 Blender less suitable for later dimension changes per commenter, OpenSCAD programmer-friendly parametric parts, SolveSpace sketch-constrain-extrude-repeat workflow recommended. Adjacent CAD context, not Office feature parity.

## Office/Teams migration / Office compatibility
U office/OF114 | R=P041:20 | Ubuntu OP needs complex Word docs, family/work use MS, partly values official Microsoft support, collaboration/comments/link sharing/Excel VBA, Mexico employers/government Office expectation; browser/PWA proposed but web Office cut-down, OneDrive extra features, Teams uncertain; full Office VM or Windows; OnlyOffice most compatible per user, Russian ties/sanctions alleged [Dec2025–Jan2026 reports/advice]

## Office/Teams migration / Outlook
U office/OF115 | R=P041:21 | New Outlook web wrapper toggle, PSTs unavailable per user, web trend eases Linux switch; paid proper desktop remains, free personal/web not feature matched; toggle optional [exchange]

## Office/Teams migration / Teams
U office/OF116 | R=P041:22 | unofficial Flatpaks bundled dependencies 2–3 commands, Teams search; MS native Linux announcement https://techcommunity.microsoft.com/blog/microsoftteamsblog/microsoft-teams-is-now-available-on-linux/1056267 cited Dec2025 as native Teams available six years prior; another reports discontinued/files removed, saved copy second instance now mostly broken after2y features; third party https://github.com/IsmaelMartinez/teams-for-linux/blob/main/README.md [dated reports/leads]

## Small office / remote file-server requirements and reported deployment Oct2022
U office/OF117 | R=P013:20,P013:21 | P013:20 eight staff Windows clients, permission-restricted files, concurrent Internet remote access, initially same machine for VPN/file server, Dell PowerEdge T110 Xeon X3450 12GB 320GB HDD, Windows admin Linux novice needs stable simple GUI/step-by-step; candidates Debian/Ubuntu Server SMB with Tailscale/ZeroTier vs TrueNAS OpenVPN/Tailscale. P013:21 OP follow-up deployed TrueNAS Core + Tailscale jail advertising LAN subnet; https://www.truenas.com/docs/core/ https://www.truenas.com/community/threads/howto-install-tailscale-in-a-jail.98910/ https://tailscale.com/kb/1019/subnets/ . Configuration and reported outcome coupled; no independent security/load test.

## Teams / collaboration deployment
U office/OF118 | R=P014:8 | Teams group sharing calendar/video/chat COVID useful deploy lightweight client or browser; SP modules/wiki useful but archaic opinion [reports/advice; OneDrive/SharePoint architecture Jul2020]

## Google Drive / commercial and new FOSS client leads
U office/OF119 | R=E004:24 | ExpanDrive https://www.expandrive.com/linux ; Alto GTK Drive file sync developer https://github.com/hwittenborn/alto ; AI-built Drivux works per developer https://drivux.abdullahnil.com ; [reports/leads; Google Drive GNOME/Fedora Dec2026]

## Google Drive GNOME/Fedora Dec2026 / KDE/rclone
U office/OF120 | R=E004:23 | GOA only GNOME reason for one switched KDE web email/cloud, other returned GNOME for missing KDE Google Drive integration now considers KDE/rclone; rclone setup tedious Client ID, OAuth limit hit own Google console required per user; own client_id/token per https://rclone.org/drive/ suggested; KDE rclone .desktop ~/.config/autostart mount on boot; would-be GNOME switch disappointed [reports/advice]

## Google Drive GNOME/Fedora Dec2026 / Removal
U office/OF121 | R=E004:22 | OP title gone Fedora45 image https://i.redd.it/glxil37icv6i1.jpeg uninspected; commenters say already Fedora44 GNOME50, GVFS libgdata backend unmaintained years archived/disabled, GOA hides Files for Google, other dates Fedora44/GNOME49 claimed; https://discourse.gnome.org/t/google-drive-in-gnome-50/34417 lead; fluhus rewrote GVFS backend current Drive API COPR unofficial https://copr.fedorainfracloud.org/coprs/fluhus/gnome-googledrive, upstream MR offered possible return [dated conflicting comments/image unresolved]

## OneNote / browser fallback and migration
U office/OF122 | R=P015:17 | OneNote+OneDrive web formerly works clunky until migration to Linux-friendly option; [reports, not current web verification; OneNote and OneDrive migration]

## Remote KFM Aug2020 / Deployment
U office/OF123 | R=P014:10 | COVID remote refresh one onsite helpdesk images bench laptops, LanDesk remote old PC/RDP new cache account before ship; insufficient login/logoff cycles for GPO KFM, no VPN SBL/DC at login, cannot enable currently; query users working KFM and remote force local policy desired [OP]

## Remote KFM Aug2020 / Local policy/reporting
U office/OF124 | R=P014:11 | set image local vs domain policy so DC unnecessary; user-context logon PowerShell hostname/$Env:username + [Environment]::GetFolderPath Desktop/MyDocuments/MyPictures, PSObject CSV Export-Csv -NoTypeInformation -NoOverwrite $env:TEMP\userlibraries.csv; retrieve/email results; existing remote manual OneDrive sync, deployment checklist user enables backup; email collection may become noisy quickly [proposals/OP adoption]

## Remote KFM Aug2020 / Other deployment
U office/OF125 | R=P014:13 | SP Migration Tool manual user files to OD, GPO login 3 registry keys (unspecified), docs/pics/desktop Files On-Demand saves small SSD, image registry proposal; historical admin-assisted temporary credential caching before shipping and immediate user password change reported, not security-endorsed; alternative admin login before user sets password; AAD-only users change anytime; alternative SCCM remote screen Teams user logs in personally without impersonation, checks mappings/apps, builds Outlook overnight if shipping delayed [reports/advice]

