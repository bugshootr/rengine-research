# H03 — hybrid report snapshot for comparison
2026-12-13 | Frozen working output, NOT exhaustive corpus review or independent adjudication. Exact brief: [H03-brief.md](H03-brief.md). B0 and enrichment01 unchanged. No external comparator received.

## Reconciled results
- B0: 65 candidate observations. Enrichment01: 14 additional candidates. All 79 original candidate IDs retained with original evidence status (see crosswalk). B0 freeze commit 90d8b1194ea7ca10e1f4468c3df12f5d814f3267.
- Google: 282 unique URLs (187 Reddit thread IDs, 95 other). Non-Reddit: 47 HTML, 39 failed/unusable, 9 restricted not opened. All eligible non-Reddit Google access attempts completed, not equivalent to relevance validation.
- Supplied Reddrix: 8,398 unique IDs, 443 posts, 7,955 comments, 481 represented threads; 38 missing parent posts. 7,882 records timestamped 2022–2026. All 11 queries represented, individual completion not independently verified. 12 thread IDs overlap with Google, union 656, Jaccard 1.83%. 175 Google thread IDs not retrieved in export. Full corpus tria​ged automatically, not semantically read in full.
- Supplemental ledger: 150 observations, 103 distinct direct URLs, 91 provisional incremental groups, 47 corroborations/counterexamples, 12 qualified. The 91 break down by recorded discovery path: Reddrix 60, Google 27, supplemental Web Search 4. All observations by route: 102 Reddrix (69 distinct source records), 38 Google, 10 additional Web Search. All 102 Reddit ledger rows match original record ID, URL and publication date. This is identity/provenance validation, not proof of truth or independent adjudication. 79 + 91 = 170 candidate-group accounting only, not a validated information count, superiority or gain percentage.
- Exact-text duplicate analysis and earlier review findings retained in [enrichment03](H03-enrichment03-in-progress.md), [enrichment04](H03-enrichment04-in-progress.md). Stage 5 source-passage review added 28 rows; 14 candidate groups, 12 corroborations, 2 qualified. A prospective, stratified 30-record fragment diagnostic (unmarked, posts >=60 words, and comments >=50 words with first-person/action markers; fixed seed 20261213) found residual useful evidence, notably firmware dependence and a favorable NVIDIA case. It does NOT establish saturation. Further semantic review may yield more information. No direct Reddit, X or Facebook opens; supplied exports analyzed offline. No policy or engine changes.

## Answer to the exact brief (Romanian)
Migrarea la Linux poate deveni stabilă după acomodare, dar rezultatul depinde de fluxul de lucru complet, configurația hardware, dependențele profesionale și costul întreținerii. Există cazuri favorabile și nefavorabile după luni sau ani; relatările auto-selectate nu permit estimarea frecvenței unei probleme.

**Adaptare și utilizare îndelungată.** [Arch/KDE după un an](https://www.reddit.com/r/linux_gaming/comments/1q7q1e5/) și [openSUSE după un an](https://forum.level1techs.com/t/a-year-of-not-really-many-changes-which-is-a-good-thing/234635) arată posibilitatea unei rutine stabilizate. [Un utilizator CachyOS](https://www.reddit.com/r/cachyos/comments/1yje5uy/) a preferat un model de administrare diferit de Bazzite și nu mai folosea aproape deloc Windows după un an. [Un începător Mint](https://www.reddit.com/r/linux4noobs/comments/1lsmqf9/) a revenit din cauza dificultăților cu EXE și tutorialele; [cazul Garuda](https://forum.garudalinux.org/t/learning-resources-for-garuda-for-complete-beginner/27237) evidențiază inclusiv dificultatea solicitării de suport. Experiența WSL nu garantează acomodarea cu desktopul ([autentificare, GPU hibrid și Wayland](https://www.reddit.com/r/linuxquestions/comments/1xkpvu2/)). Învățarea pe Windows a programelor multiplatformă înainte de schimbarea OS-ului poate reduce costul ([relatare](https://www.reddit.com/r/linux/comments/1yicy9f/)). Contează timpul de depanare, nu doar instalarea și prima impresie. Documentația trebuie să corespundă versiunii utilizate.

**Office, lucru și sincronizare.** Un [dezvoltator](https://forum.level1techs.com/t/switching-my-work-computer-to-linux/245620) raportează succes cu aplicații web Microsoft și Remmina. Un [utilizator Mint](https://www.reddit.com/r/linuxmint/comments/1pp6za5/) a revenit după o lună deoarece documentele non-engleze cu format strict nu rămâneau fidele. Testează șabloane, fonturi, paginare, macrocomenzi și export; [Excel web nu poate crea, edita sau executa VBA](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web). [Teams web](https://learn.microsoft.com/en-us/microsoftteams/teams-client-web) este disponibil pe browsere Linux suportate; [clientul desktop Linux nu mai este suportat](https://learn.microsoft.com/en-us/microsoftteams/teams-client-desktop-admin). [Un doctorand](https://www.reddit.com/r/selfhosted/comments/1u6it0k/) nu a putut autoriza clienții alternativi OneDrive; alt [utilizator](https://www.kevinthetechguy.ca/p/the-truth-about-switching-to-linux) a revenit din cauza sincronizării și programării Zoom. [Continuitatea Office/OneDrive între PC, telefon și facultate](https://www.reddit.com/r/windows/comments/xlaypm/) a determinat revenirea unui utilizator Linux de lungă durată. Verifică VPN, SSO, dispozitive administrate, conflicte și disponibilitate offline cu autorizarea organizației. WSL/SSH pot rezolva cerințele de dezvoltare fără migrare completă.

**Gaming.** Verifică fiecare titlu, anti-cheat, launcher, moduri, VR, controller, HDR, ray tracing și frametime. [Steamworks](https://partner.steamgames.com/doc/steamhardware/proton) descrie configurarea necesară anumitor anti-cheat de către dezvoltatori; [Bungie](https://help.bungie.net/hc/en-us/articles/360049024592-Destiny-2-Steam-Guide) documentează restricția Destiny 2. Nu ocoli protecțiile. [Arch](https://www.reddit.com/r/linux_gaming/comments/1q7q1e5/) a avut regresii ale launcherelor rezolvate prin runner diferit; [RTX 4080 și 4K pe CachyOS](https://www.reddit.com/r/linux_gaming/comments/1xjfraa/comment/19rwcutxwrk76/) este un contraexemplu favorabil la [revenirea pe Windows cu RTX 5080](https://www.reddit.com/r/linuxsucks101/comments/1x9u8if/), HDR și frametime. Mutarea Steam de pe NTFS pe ext4 a rezolvat un [caz Dying Light](https://www.reddit.com/r/linuxmint/comments/1xs1jrt/); [wiki-ul comunitar Proton](https://github.com/ValveSoftware/Proton/wiki/Using-a-NTFS-disk-with-Linux-and-Windows) avertizează că biblioteca partajată NTFS este mediu nesuportat. Nu extrapola la toate jocurile sau utilizarea normală a NTFS.

**Producție creativă și CAD.** [SolidWorks](https://www.reddit.com/r/linux4noobs/comments/1q25jrh/) poate implica biblioteci, add-in-uri și macrocomenzi acumulate ani. [BricsCAD](https://forum.bricsys.com/discussion/40167/moving-from-windows-11-to-linux-mint-22-2) are cazuri cu dialoguri reparate prin KDE și ajustări de scaling, dar și crash-uri. [Rhino în VM](https://discourse.mcneel.com/t/rhino-on-linux-gathering-users-who-want-or-seed-to-switch-to-linux/211039?page=3) a necesitat compromisuri grafice și de memorie. [Editor video Bazzite](https://www.reddit.com/r/Bazzite/comments/1vb87lj/) a convertit materiale incompatibile Resolve Free cu HandBrake. Testează proiecte, formate, codecuri, export, pluginuri, periferice și licențiere. Nu confunda existența unei alternative cu compatibilitatea fluxului.

**Audio.** [Image-Line](https://support.image-line.com/action/knowledgebase?ans=1018) explică lipsa suportului Linux nativ pentru FL Studio. [REAPER](https://www.reddit.com/r/Reaper/comments/1fxkcz9) a fost alternativă satisfăcătoare pentru un fost utilizator FL Studio; [producătorul orchestral](https://www.reddit.com/r/linuxsucks/comments/1hm9ts6/) a revenit din cauza Cubase/Studio One, Kontakt și articulărilor. [Bitwig/RME](https://www.reddit.com/r/linuxaudio/comments/1iknlnz/) a funcționat în cazul raportat la 64 samples, aproximativ 20 trackuri; [alt utilizator](https://www.reddit.com/r/linuxaudio/comments/1pat7op/) consumă ore pe MIDI și rutare. [Ubuntu Studio separat](https://www.reddit.com/r/linuxsucks/comments/1pmnz19/) a fost o soluție favorabilă. [Prism](https://www.reddit.com/r/linuxaudio/comments/18m3zku/comment/kebj80d/) exemplifică funcționarea interfeței fără controlul complet al setărilor proprietare. Testează latența reală, încărcarea, rutarea, pluginurile, licențele, proiectele și exportul. Păstrează un mediu suportat pentru proiectele FL Studio și pluginurile obligatorii până la validare.

**Hardware, periferice și afișare.** Verifică modelul exact, USB/PCI ID, versiunea kernel, driver, dock; [Canonical](https://ubuntu.com/certified) publică modele certificate pentru Ubuntu, nu o garanție universală. [libfprint](https://fprint.freedesktop.org/supported-devices.html) listează senzori; [USB ID greu de aflat înainte de cumpărare](https://www.reddit.com/r/archlinux/comments/1upbxx5/) este un impediment practic. [Un utilizator](https://www.reddit.com/r/linux4noobs/comments/1yj66rt/comment/19u0r36vtpo2q/) păstrează Windows doar pentru actualizarea firmware-ului unor dispozitive. Verifică Wi-Fi, Bluetooth, imprimante, scanere, utilitare de configurare, dock, monitoare și scalare. [NVIDIA PRIME](https://download.nvidia.com/XFree86/Linux-x86_64/550.135/README/primerenderoffload.html) documentează render offload per aplicație; nu dovedește remedierea cazului MX150.

**Baterie și suspend.** [HP OMEN 16](https://www.reddit.com/r/linux4noobs/comments/17i5xek/) a raportat 6,5–7 h Windows, ~2 h inițial Linux și ~10 h după ajustări. [ThinkPad T14 Gen 6](https://www.reddit.com/r/linuxhardware/comments/1vsrzo4/comment/pb1ys0r/) a raportat 8–10 h Windows și 3 h Linux în sarcina proprie. [ROG Zephyrus G16](https://www.reddit.com/r/linuxquestions/comments/1debgjg/) a raportat 5–7 W Windows idle și minimum 10 W Fedora chiar după optimizări. [Dell Precision](https://www.reddit.com/r/linuxquestions/comments/1mnomj0/) se descărca peste noapte, alte laptopuri ale aceluiași autor rezistau zile. Nu sunt teste controlate. Măsoară același workload, luminozitate, refresh, dGPU și starea bateriei. Evită utilitare conflictuale ([TLP](https://linrunner.de/tlp/faq/conflicts.html)). Testează suspend separat pe baterie, trezire și după o noapte; oprește complet laptopul înainte de transport dacă suspendul este nesigur.

**Stabilitate și actualizări.** [Fedora](https://discussion.fedoraproject.org/t/wifi-adapter-not-found-after-upgrade-from-40-to-41/139816) a avut un caz Wi-Fi remediat temporar prin kernelul anterior; [hardware vechi](https://www.reddit.com/r/DistroHopping/comments/1ueypy6/) a avut configurații cu artefacte/freeze și o alegere Debian mai potrivită. [Zorin/Mint](https://forum.zorin.com/t/from-windows-to-zorin-to-mint-and-back-to-zorin-some-feedback/37540) a arătat în relatare diferențe de trafic pentru actualizări. [Timeshift](https://linuxmint-installation-guide.readthedocs.io/en/latest/timeshift.html) protejează starea sistemului, nu înlocuiește backupul datelor; [un rollback Fedora](https://www.reddit.com/r/linuxquestions/comments/vjvkab/) a fost urmat de imposibilitatea loginului, cauza necunoscută. Testează recuperarea, păstrează backupuri și o cale de reinstalare. Nu renunța generic la actualizările de securitate.

**Dual boot, VM și accesibilitate.** Un [utilizator Mint](https://forums.linuxmint.com/viewtopic.php?t=451714) a păstrat Windows pe SSD, folosindu-l rar; [un utilizator CachyOS](https://www.reddit.com/r/linux4noobs/comments/1yiw8i3/) a găsit repetarea rebooturilor costisitoare după șase luni. [KVM/virt-manager](https://blog.pauby.com/post/howto-best-windows-guests-linux-kvm-qemu/) poate oferi Windows guest pentru sarcini ocazionale; [virtiofs](https://virtio-fs.gitlab.io/howto-windows.html) documentează partajarea fișierelor. VM nu garantează GPU, latență, anti-cheat sau USB. Backup independent, cheie BitLocker, mediul de revenire și fișiere OneDrive realmente descărcate sunt necesare înainte de modificări. Nu forța scrierea pe partițiile Windows hibernate ([ArchWiki](https://wiki.archlinux.org/title/Dual_boot)). [Orca/Ubuntu installer](https://discourse.ubuntu.com/t/the-new-installer-is-not-very-friendly-to-visually-impaired-users/49046) documentează un caz istoric; accesibilitatea rămâne insuficient susținută de corpus, testează tehnologiile asistive din instalare până la aplicațiile obligatorii.

**Decizie practică.** Pentru web/studiu și dezvoltare cu toolchain compatibil, Linux este o opțiune solidă după testarea hardware și a politicilor angajatorului. Pentru gaming competitiv/VR/HDR sau producție dependentă de aplicații proprietare, păstrează Windows ori un mediu mixt când există o funcție obligatorie nevalidată. Pentru laptop mobil, autonomia și suspendul sunt criterii decisive. Plan reversibil: inventar al sarcinilor inclusiv rare; învățare multiplatformă pe Windows; backup și chei; live USB; instalare pe disc separat dacă este posibil; sarcini reale repetate, inclusiv după actualizări și în deplasare; păstrarea unei soluții pentru cerințele neacoperite; decizie după o perioadă reprezentativă, fără termen universal. Dacă întreținerea și compromisurile depășesc beneficiile, migrarea parțială sau revenirea sunt rezultate legitime.

## Coverage, stopping status and independent evaluation
All explicit brief facets addressed in the synthesis; accessibility and organizational VPN/SSO are weakly supported, no prevalence or controlled benchmarking. Residual novelty found during the diagnostic means no exhaustive/saturation claim. Freeze this deliverable as an incomplete-coverage working output for transparent comparison; do not silently change it after seeing comparator. Do not equate 170 candidate groups with verified distinct units. Independent judge must reconcile semantic grouping, inspect direct evidence and evaluate answer fulfillment separately. User's temporary-chat prompt discloses criteria and is shorter than exact H03 brief; report this asymmetry rather than claim identical conditions. Comparison is blocked until external answer is supplied. No winner.
 
## Artifact manifest
The following local outputs were generated and verified, not transferred into GitHub by this connector (full appendices remain available as downloads in the owner chat):
- H03-raport-hibrid.md, complete Romanian synthesis and 150-row supplemental appendix; SHA-256 40a35369c2528e0a06da06bfa743529920b86e50987b420974903d737560e802.
- H03-evidence-adjudication-final.csv, all 150 rows, provenance and provisional relation; SHA-256 37781c783ebf2908fda6c43b33d2cb5e48e7c6a19e763968ea42457c0edb7d64.
- H03-reddrix-audit-final.csv, all 8,398 records and screening status; SHA-256 c26ca06275f2e1ac9252e53a3ce750a9daf90f8e557b356bf12c71e38939b55e.
- H03-google-audit-v4.csv, 282 rows. Raw corpus and author text not committed.
 
## Baseline retention crosswalk
All exact original candidate IDs retained at original evidentiary status; no promotion to independently verified status or silent removal. Full original text and sources remain in [H03-enrichment01-pre-manual.md](H03-enrichment01-pre-manual.md), SHA f8ce8fa5e8c42bbf5e919e4c92ab405055b238f0. This crosswalk is an inventory-retention check, not an item-level revalidation of the original claims.
 
| Original ID | Status |
|---|---|
| A01 | retained as candidate, original evidence status |
| A02 | retained as candidate, original evidence status |
| A03 | retained as candidate, original evidence status |
| A04 | retained as candidate, original evidence status |
| A05 | retained as candidate, original evidence status |
| A06 | retained as candidate, original evidence status |
| A07 | retained as candidate, original evidence status |
| A08 | retained as candidate, original evidence status |
| B01 | retained as candidate, original evidence status |
| B02 | retained as candidate, original evidence status |
| B03 | retained as candidate, original evidence status |
| B04 | retained as candidate, original evidence status |
| B05 | retained as candidate, original evidence status |
| B06 | retained as candidate, original evidence status |
| B07 | retained as candidate, original evidence status |
| B08 | retained as candidate, original evidence status |
| B09 | retained as candidate, original evidence status |
| B10 | retained as candidate, original evidence status |
| B11 | retained as candidate, original evidence status |
| B12 | retained as candidate, original evidence status |
| B13 | retained as candidate, original evidence status |
| C01 | retained as candidate, original evidence status |
| C02 | retained as candidate, original evidence status |
| C03 | retained as candidate, original evidence status |
| C04 | retained as candidate, original evidence status |
| C05 | retained as candidate, original evidence status |
| C06 | retained as candidate, original evidence status |
| C07 | retained as candidate, original evidence status |
| C08 | retained as candidate, original evidence status |
| C09 | retained as candidate, original evidence status |
| C10 | retained as candidate, original evidence status |
| D01 | retained as candidate, original evidence status |
| D02 | retained as candidate, original evidence status |
| D03 | retained as candidate, original evidence status |
| D04 | retained as candidate, original evidence status |
| D05 | retained as candidate, original evidence status |
| D06 | retained as candidate, original evidence status |
| D07 | retained as candidate, original evidence status |
| D08 | retained as candidate, original evidence status |
| D09 | retained as candidate, original evidence status |
| D10 | retained as candidate, original evidence status |
| E01 | retained as candidate, original evidence status |
| E02 | retained as candidate, original evidence status |
| E03 | retained as candidate, original evidence status |
| E04 | retained as candidate, original evidence status |
| E05 | retained as candidate, original evidence status |
| E06 | retained as candidate, original evidence status |
| E07 | retained as candidate, original evidence status |
| E08 | retained as candidate, original evidence status |
| F01 | retained as candidate, original evidence status |
| F02 | retained as candidate, original evidence status |
| F03 | retained as candidate, original evidence status |
| F04 | retained as candidate, original evidence status |
| F05 | retained as candidate, original evidence status |
| F06 | retained as candidate, original evidence status |
| F07 | retained as candidate, original evidence status |
| F08 | retained as candidate, original evidence status |
| F09 | retained as candidate, original evidence status |
| G01 | retained as candidate, original evidence status |
| G02 | retained as candidate, original evidence status |
| G03 | retained as candidate, original evidence status |
| G04 | retained as candidate, original evidence status |
| G05 | retained as candidate, original evidence status |
| G06 | retained as candidate, original evidence status |
| G07 | retained as candidate, original evidence status |
| H01 | retained as candidate, original evidence status |
| H02 | retained as candidate, original evidence status |
| H03 | retained as candidate, original evidence status |
| H04 | retained as candidate, original evidence status |
| H05 | retained as candidate, original evidence status |
| H06 | retained as candidate, original evidence status |
| H07 | retained as candidate, original evidence status |
| H08 | retained as candidate, original evidence status |
| H09 | retained as candidate, original evidence status |
| H10 | retained as candidate, original evidence status |
| H11 | retained as candidate, original evidence status |
| H12 | retained as candidate, original evidence status |
| H13 | retained as candidate, original evidence status |
| H14 | retained as candidate, original evidence status |
