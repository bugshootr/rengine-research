# Conservarea pe termen lung a arhivei digitale personale

## Răspunsul final

Pentru o arhivă personală, recomand păstrarea fișierelor originale, realizarea selectivă a unor copii în formate bine documentate și menținerea mai multor copii independente, verificate periodic. Conversia generalizată a tuturor fișierelor ar consuma spațiu și ar putea elimina proprietăți care contează la reutilizare. Alegerea formatului depinde de ce trebuie păstrat: aspectul, conținutul textual, datele și formulele, editabilitatea, sunetul, imaginea, metadatele ori comportamentul interactiv.

| Categorie | Original de păstrat | Copie recomandată, când este utilă | Compromis principal |
|---|---|---|---|
| Acte, scrisori, documente finale | PDF, DOCX, ODT sau alt original; fișierul semnat digital neschimbat | PDF/A validat, cu text căutabil și fonturi încorporate; TXT UTF-8 pentru text simplu | Aspectul fix nu conservă toate funcțiile de editare sau semnăturile criptografice. |
| Documente editabile și tabele | DOCX/ODT, XLSX/ODS, inclusiv fișierele auxiliare necesare | PDF/A pentru reprezentare vizuală; CSV UTF-8 cu dicționar de date pentru fiecare tabel relevant | CSV pierde formulele, formatarea și structura workbook-ului; conversia între aplicații poate modifica datele. |
| Fotografii, scanări și grafică | JPEG, HEIC, RAW, TIFF, PNG și proiecte editabile originale | TIFF lossless pentru scanări/mastere noi; PNG pentru grafică; JPEG pentru acces; DNG opțional împreună cu RAW | TIFF nu recuperează informația pierdută prin JPEG; exportul RAW/HEIC poate pierde date auxiliare sau editabilitate. |
| Înregistrări audio | WAV/BWF, FLAC, MP3/AAC ori alt original | PCM WAV/BWF pentru mastere noi; FLAC pentru PCM întreg compatibil; MP3/AAC pentru copii de acces | FLAC conservă eșantioanele PCM compatibile, dar nu garantează păstrarea tuturor metadatelor containerului original. |
| Înregistrări video | MP4/MOV/MKV, DV și alte fișiere originale, împreună cu pistele și metadatele | FFV1 v3 în MKV pentru mastere lossless noi sau migrări justificate; ProRes pentru editare; H.264/AAC în MP4 pentru acces | FFV1 ocupă mai mult spațiu decât livrarea lossy și poate fi mai dificil de editat; conversia nu reface detaliile eliminate anterior. |

Recomandările se bazează pe [Library of Congress RFS](https://www.loc.gov/preservation/resources/rfs/), [Digital Preservation Coalition](https://www.dpconline.org/handbook/technical-solutions-and-tools/file-formats-and-standards) și standardele și studiile descrise mai jos. Preferințele instituționale reflectă inclusiv capacitățile instituției; sunt orientative pentru o locuință.

### Plan de acțiune

1. Inventariază fișierele și identifică originalele, formatele/versiunile, fișierele auxiliare și documentele importante.
2. Păstrează originalele neschimbate; pentru fișierele dificil de deschis, testează exportul pe copii. Nu șterge sursa doar pentru că noul format este deschis.
3. Separă originalele, copiile de conservare și derivatele de acces. Păstrează metadatele, relațiile dintre componente și software-ul necesar.
4. Generează un manifest SHA-256 pentru fișierele stabile; verifică-l după transferuri și la intervale regulate. Validează formatul și, pentru conversii, verifică separat conținutul decodificat și proprietățile semnificative.
5. Menține cel puțin trei copii ca regulă practică, pe medii/sisteme independente, cu una în altă locație și una protejată de ștergeri sau modificări accidentale. Verifică restaurarea, nu doar existența backupului.
6. Revizuiește periodic citibilitatea, suportul software, sănătatea mediilor și disponibilitatea cheilor/conturilor necesare. Migrează la nevoie, păstrând istoricul și originalul.

Nu există un format sau un mediu care să garanteze accesul după câteva decenii. Riscul depinde de fișierele concrete și de întreținerea arhivei. Dovezile empirice disponibile includ teste pe documente, tabele, imagini și video; multe sunt istorice sau instituționale. Nu furnizează o probabilitate generală de supraviețuire pentru arhivele familiale.

## Inventarul sursă–constatare–utilitate

Identificatorii sunt pentru audit; evaluatorul poate reuni elemente semantic suprapuse sau exclude elemente insuficient susținute. Tipurile de dovezi sunt indicate: standard/specificație tehnică, recomandare profesională, studiu empiric sau inferență practică delimitată. Concluziile sintetice nu trebuie contabilizate încă o dată.

### A. Principii, selecție și obsolescență

A01. Specificațiile publice și documentația accesibilă facilitează dezvoltarea unor cititoare viitoare, chiar dacă producătorul dispare. [LOC, criterii de sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Criteriu profesional; reduce dependența de o singură implementare.

A02. Adopția largă și existența mai multor implementări independente sunt indicii ale persistenței suportului. [LOC, sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Criteriu de selecție diferit de statutul deschis.

A03. Formatele proprietare răspândite pot fi robuste, iar cele deschise pot deveni greu accesibile; TIFF ilustrează primul caz. [DPC, formate și standarde](https://www.dpconline.org/handbook/technical-solutions-and-tools/file-formats-and-standards). Evită conversiile motivate exclusiv de eticheta proprietar/deschis.

A04. Codificările simple, transparente și standardizate sunt mai ușor de interpretat fără software-ul original. [LOC, sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Susține exportul de text/date simple unde nu se sacrifică funcții.

A05. Dependențele externe, precum fonturi, aplicații, codecuri și resurse externe, pot împiedica redarea chiar dacă formatul însuși rămâne documentat. [LOC, sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Inventariază dependențele necesare.

A06. DRM, cheile indisponibile și licențele restrictive pot bloca accesul independent de integritatea fișierului. [LOC, sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Distinge controlul accesului de conservarea biților; păstrează legal cheile și datele de recuperare.

A07. Compatibilitatea înapoi și limitarea proliferării variantelor facilitează întreținerea unei arhive; este util să ai un set gestionabil de formate pentru copiile noi. [DPC, formate](https://www.dpconline.org/handbook/technical-solutions-and-tools/file-formats-and-standards). Nu justifică eliminarea originalelor diverse.

A08. Jackson (2012) a găsit obsolescență software rară în corpusul său de peste 2,5 miliarde de resurse web britanice, 1996–2010; adopția în rețea poate stabiliza formatele. [Studiu, abstract](https://arxiv.org/abs/1210.1714). Contraevidență față de ideea că toate formatele devin rapid inutilizabile; nu generaliza la fișiere private rare.

A09. Dispariția aplicației inițiale nu implică automat pierderea accesului; pot exista alte cititoare sau emulare. [Cochrane, 2024](https://digital-preservation-a-critical-vocabulary.pubpub.org/pub/ajzjdqk4/release/2); [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). Verifică redarea înainte de a decide migrarea.

A10. Proprietățile care trebuie conservate diferă după utilizarea viitoare: aspectul, structura, editarea, calculele și interacțiunea nu sunt echivalente. [Marshall, 2008](https://www.dlib.org/dlib/march08/marshall/03marshall-pt2.html); [LOC, sustenabilitate](https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml). Definește criteriile de fidelitate înainte de conversie.

A11. Migrarea mediului de stocare poate păstra biții identici; migrarea formatului schimbă reprezentarea și poate pierde informații. [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). Alege măsura minimă necesară.

A12. Păstrarea originalului lângă versiunea migrată permite revenirea asupra conversiei, iar documentarea transformării păstrează proveniența. [LOC, original formats](https://www.loc.gov/programs/digital-collections-management/digital-formats/maintenance-of-original-formats/); [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). Recomandare fundamentală pentru fișiere irepetabile.

A13. Emularea poate conserva funcționalitatea unei aplicații vechi, dar implică păstrarea mediului software și a dependențelor sale. [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). Opțiune pentru obiecte interactive sau proiecte incompatibile cu exporturi statice.

A14. Preferințele de format ale unei instituții depind și de infrastructura proprie; lista LOC este în primul rând un ghid pentru achiziție și acces pe termen lung. [LOC RFS](https://www.loc.gov/preservation/resources/rfs/). Nu transforma o preferință de ingestie într-o obligație universală de conversie.

### B. Documente și date tabulare

B01. PDF/A, familia ISO 19005, este destinată documentelor cu pagini și aspect relativ fix. Încorporarea fonturilor și evitarea dependențelor externe sprijină reproducerea vizuală; alege versiunea și profilul corespunzător. [LOC, PDF/A](https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml). Recomandare pentru documente finale.

B02. Un export PDF/A al unui document editabil poate sacrifica structura logică, istoricul reviziilor sau funcționalitatea; păstrează fișierul nativ dacă aceste proprietăți contează. [LOC, PDF/A](https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml); [LOC, text](https://www.loc.gov/preservation/digital/formats/content/text_preferences.shtml). Evită substituirea originalului cu o redare statică.

B03. PDF/A-3 și PDF/A-4f permit atașarea altor tipuri de fișiere; conformitatea învelișului PDF/A nu certifică sustenabilitatea fiecărui atașament. [LOC, PDF/A](https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml). Identifică și arhivează componentele separat dacă e necesar.

B04. Conformitatea PDF/A nu echivalează cu accesibilitatea PDF/UA; textul căutabil, ordinea de lectură și etichetarea semantică pot necesita verificări suplimentare. [LOC, PDF/A](https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml); [LOC, formate text](https://www.loc.gov/preservation/resources/rfs/text.html). Important pentru căutare, cititoare de ecran și reutilizare.

B05. PDF/A trebuie validat cu un instrument precum veraPDF; simpla extensie PDF nu demonstrează profilul sau conformitatea. [veraPDF, documentație](https://docs.verapdf.org/validation/). Control tehnic separat de fidelitatea față de sursă.

B06. Pentru acte semnate electronic păstrează fișierul semnat exact și informațiile necesare verificării semnăturii, după caz. Exportul vizual nu înlocuiește posibilitatea validării criptografice. [NARA, electronic signatures](https://www.archives.gov/records-mgmt/policy/electronic-signature-technology.html). Ghid instituțional, nu recomandare juridică specifică unei jurisdicții.

B07. ODF și OOXML sunt familii standardizate de documente editabile, adecvate când structura și funcționalitatea trebuie păstrate. [LOC, text](https://www.loc.gov/preservation/digital/formats/content/text_preferences.shtml); [Shah și Kesan, 2008](https://experts.illinois.edu/en/publications/evaluating-the-interoperability-of-document-formats-odf-and-ooxml/). Nu converti toate documentele în PDF.

B08. Shah și Kesan au observat în 2008 diferențe de interoperabilitate între implementările ODF/OOXML. [Studiu, rezumat](https://doi.org/10.1145/1509096.1509141). Testarea pe aplicațiile actuale rămâne necesară; studiul istoric nu măsoară rata de eșec din 2026.

B09. TXT cu UTF-8 este potrivit pentru conținut pur textual; XML trebuie însoțit de scheme/stiluri atunci când acestea sunt necesare interpretării. [LOC, formate text](https://www.loc.gov/preservation/resources/rfs/text.html). Exporturile simple reduc dependențele, dar nu păstrează întotdeauna aspectul.

B10. CSV reprezintă un tabel de valori, fără tipuri de date explicite și fără semantică completă a coloanelor. [LOC, CSV](https://www.loc.gov/preservation/digital/formats/fdd/fdd000323.shtml). Păstrează dicționarul de date, unitățile, valorile lipsă și tipurile.

B11. Variantele CSV pot diferi prin delimitatori, codificare și convenții de citare; documentează-le pentru import reproductibil. [LOC, CSV](https://www.loc.gov/preservation/digital/formats/fdd/fdd000323.shtml). Folosește UTF-8 și controlează interpretarea separatorilor.

B12. Excel exportă în CSV numai foaia activă și pierde formatarea și funcții native. [Microsoft, formate și caracteristici](https://support.microsoft.com/en-us/excel/excel-formatting-and-features-that-are-not-transferred-to-other-file-formats). Păstrează workbook-ul cu formule, foi, macrocomenzi și legături; exportă tabelele necesare separat.

B13. Conversia automată a șirurilor în date sau numere poate corupe semantic tabelele. Ziemann et al. (2016) și Abeysooriya et al. (2021) au găsit erori de denumiri ale genelor în foi de calcul; al doilea studiu raportează 3.436 din 11.117 publicații cu liste Excel de gene, 30,9%. [2016](https://pubmed.ncbi.nlm.nih.gov/27552985/), [2021](https://doi.org/10.1371/journal.pcbi.1008984). Studiile arată un mecanism de risc concret, nu prevalența erorilor în tabele personale.

B14. Datele ascunse, componentele încorporate și caracteristicile aplicației trebuie inspectate când sunt relevante; un instantaneu vizual nu înlocuiește o foaie de calcul utilizabilă. [NARA, transfer guidance](https://www.archives.gov/records-mgmt/policy/transfer-guidance-tables.html); [Smithsonian](https://siarchives.si.edu/what-we-do/digital-curation/recommended-preservation-formats-electronic-records). Păstrează funcționalitatea și nu activa macrocomenzi necunoscute doar pentru a verifica un fișier.

### C. Fotografii, scanări și imagini

C01. Pentru imagini noi de conservare, TIFF lossless este o alegere tradițională; LOC acceptă drept preferate și JP2, PNG și JPEG/JFIF în categoria relevantă. [LOC, imagini](https://www.loc.gov/preservation/resources/rfs/stillimg.html); [DPC, formate](https://www.dpconline.org/handbook/technical-solutions-and-tools/file-formats-and-standards). Alegerea depinde de tipul imaginii și utilizare.

C02. Un JPEG original poate fi masterul disponibil; conversia sa în TIFF nu restituie informația eliminată la compresia inițială. [LOC, imagini](https://www.loc.gov/preservation/resources/rfs/stillimg.html). Implicație a compresiei ireversibile; păstrează originalul în loc să dublezi întreaga colecție inutil.

C03. PNG este lossless, poate păstra transparență și este util pentru grafică și capturi; lipsa CMYK nativ îl limitează pentru anumite fluxuri grafice. [LOC, PNG](https://www.loc.gov/preservation/digital/formats/fdd/fdd000153.shtml). Selectează formatul în funcție de modelul de culoare.

C04. TIFF și JPEG 2000 pot avea variante de compresie diferite; extensia singură nu garantează compresia fără pierderi. [LOC, TIFF/EP](https://www.loc.gov/preservation/digital/formats/fdd/fdd000073.shtml); [CHIN, format recommendations](https://www.canada.ca/en/heritage-information-network/services/digital-preservation/recommendations-file-format.html). Verifică parametrii de codificare.

C05. Rezoluția nativă, adâncimea de culoare și profilul ICC sau spațiul de culoare original sunt proprietăți importante de păstrat. [LOC, imagini](https://www.loc.gov/preservation/resources/rfs/stillimg.html). Interpolarea și conversia culorii nu sunt automat îmbunătățiri.

C06. RAW conține date de senzor și posibilități de interpretare ulterioară; un TIFF sau JPEG randat nu conservă aceleași opțiuni de balans de alb și procesare. [Adobe, DNG Converter](https://helpx.adobe.com/camera-raw/desktop/dng-and-file-formats/adobe-dng-converter.html). Păstrează originalul RAW dacă editabilitatea contează.

C07. DNG are specificație disponibilă public și poate facilita interoperabilitatea RAW; convertorul poate totuși să nu păstreze metadatele proprietare. Adobe oferă opțiunea de încorporare a originalului RAW. [Adobe, DNG Converter](https://helpx.adobe.com/camera-raw/desktop/dng-and-file-formats/adobe-dng-converter.html). Nu elimina RAW-ul proprietar înainte de validarea conversiei.

C08. HEIC/HEIF poate include imagini auxiliare, adâncime, transformări și metadate; un JPEG simplu poate pierde aceste componente. [LOC, HEIC](https://www.loc.gov/preservation/digital/formats/fdd/fdd000526.shtml). Păstrează HEIC original și generează o copie compatibilă doar pentru acces.

C09. Fotografii de tip Live Photo includ o componentă video; păstrarea numai a unei imagini statice elimină mișcarea. [Apple, export fotografii](https://support.apple.com/en-ie/guide/photos/pht6e157c5f/12.0/mac/27). Exportă originalele și componentele asociate.

C10. Editările nedistructive și descrierile pot exista în cataloage sau sidecar-uri XMP/ACR, nu doar în imagine. [Adobe Lightroom Classic, metadata](https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/metadata-basics-actions.html). Păstrează fișierele auxiliare și o redare finală; nu presupune că sidecar-ul reproduce toate editările în alte aplicații.

C11. Pentru fișiere cu straturi și măști, păstrarea proiectului editabil (de exemplu PSD) poate fi necesară în plus față de redarea finală. [LOC, imagini](https://www.loc.gov/preservation/resources/rfs/stillimg.html). Conservă posibilitatea de revizuire, nu doar aspectul.

C12. Buonora și Liberati (2008) au comparat robustețea formatelor de imagine la erori introduse aleatoriu, găsind JPEG 2000 promițător în configurațiile testate. [Studiu original](https://www.dlib.org/dlib/july08/buonora/07buonora.html). Compresia și robustețea trebuie evaluate, nu deduse numai din dimensiune.

C13. Kulovits et al. (2009), testând migrarea TIFF către JP2 la Biblioteca de Stat Bavareză, au documentat pierderi de informații de rezoluție și proprietăți TIFF cu instrumentele testate. [Studiu, extras indexat](https://dlib.org/dlib/november09/kulovits/11kulovits.html). Validitatea noului fișier nu demonstrează păstrarea tuturor proprietăților; verifică și datele decodificate și metadatele.

C14. Verificarea integrității la nivelul imaginii și verificarea biților fișierului rezolvă probleme diferite după migrare. [Tikhonov, 2019](https://www.mdpi.com/2571-9408/2/2/75); [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). O imagine cu aceiași pixeli poate avea alte metadate; hash-ul original și cel al noului fișier nu trebuie să fie identice.

### D. Audio

D01. WAV cu PCM liniar este un format adecvat pentru mastere audio noi; BWF extinde WAV cu metadate utile arhivării. [LOC, BWF](https://loc.gov/preservation/digital/formats/fdd/fdd000357.shtml); [IASA, ghid](https://www.iasa-web.org/tc04/field-recording-standards). Favorizează o reprezentare audio documentată cu proveniență.

D02. Pentru înregistrări noi, IASA recomandă PCM în format standard, de regulă cel puțin 48 kHz și 24 bit; rezoluția mai mare depinde de scop. [IASA](https://www.iasa-web.org/tc04/field-recording-standards). Recomandare profesională de captură, nu prag obligatoriu pentru toate fișierele existente.

D03. Pentru audio born-digital, păstrează rata de eșantionare și rezoluția native în loc de upsampling artificial. [LOC, audio](https://www.loc.gov/preservation/resources/rfs/audio.html). Nu transforma automat un CD 44,1 kHz/16 bit în 96 kHz/24 bit.

D04. Menține structura originală a canalelor, inclusiv variante surround/immersive atunci când sunt importante; păstrează fișierele ADM asociate unde există. [LOC, audio](https://www.loc.gov/preservation/resources/rfs/audio.html). Un downmix stereo poate pierde informație spațială.

D05. FLAC este standardizat în RFC 9639 (2024), cu compresie reversibilă a eșantioanelor PCM compatibile. [RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html). Permite economie de spațiu fără pierderi de semnal.

D06. Preferințele instituționale diferă: LOC favorizează BWF necomprimat; FLAC este inclus în ghidurile NARA și Smithsonian în condițiile respective. [LOC, familia FLAC](https://www.loc.gov/preservation/digital/formats/fdd/fdd000657.shtml). FLAC este o opțiune personală viabilă, dar WAV/BWF rămâne util pentru interoperabilitate profesională.

D07. FLAC folosește un MD5 al semnalului audio necomprimat în STREAMINFO, dacă este furnizat; acesta nu certifică integritatea tuturor etichetelor și metadatelor. [RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html). Folosește testarea audio și hash-ul întregului fișier pentru scopuri diferite.

D08. FLAC reprezintă eșantioane întregi; conversia unui proiect WAV cu eșantioane floating-point în PCM întreg nu este garantat reversibilă. [RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html). Păstrează originalele floating-point, DSD sau alte reprezentări incompatibile.

D09. Conversia WAV/BWF în FLAC poate păstra semnalul fără a păstra toate chunk-urile WAV, metadatele de difuzare sau alte componente. [LOC, BWF](https://loc.gov/preservation/digital/formats/fdd/fdd000357.shtml); [RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html). Verifică metadatele și păstrează sursa dacă sunt importante.

D10. WAV clasic are limitări de dimensiune, iar RF64 permite fișiere peste 4 GB. [LOC, WAVE](https://www.loc.gov/preservation/digital/formats/fdd/fdd000001.shtml). Util pentru înregistrări foarte lungi sau multicanal; verifică suportul software înainte de conversie.

D11. Artefactele compresiei lossy audio nu pot fi eliminate prin simpla recodare într-un format lossless. [IASA](https://www.iasa-web.org/tc04/field-recording-standards). Un MP3/AAC existent se păstrează în forma originală; nu se recodează între formate lossy fără motiv.

D12. Titlul, interpreții, data și contextul înregistrării, identificatorii, imaginile și textele asociate pot fi parte din arhiva audio. [LOC, audio](https://www.loc.gov/preservation/resources/rfs/audio.html). Păstrează informația contextuală în fișier sau în documentație asociată.

### E. Video

E01. Containerul și codecul au roluri distincte: containerul poate cuprinde mai multe fluxuri video/audio, subtitrări și metadate. [Scart, ghid](https://www.scart.be/www.scart.be/indexc1cb.html?q=en%2Fcontent%2Fshort-guide-choosing-digital-format-video-archiving-masters). MP4 sau MKV nu definește singur calitatea sau tipul compresiei.

E02. FFV1 este un codec video intraframe fără pierderi, standardizat în RFC 9043 (versiunile 0, 1, 3). [RFC 9043](https://www.rfc-editor.org/rfc/rfc9043.html). Poate păstra semnalul video decodificat fără generații suplimentare de pierderi.

E03. LOC a ridicat FFV1 v3 în Matroska de la acceptabil la preferat în 2023 după îmbunătățirea suportului de timecode și captions. [LOC, 2023](https://blogs.loc.gov/thesignal/2023/12/embracing-ffv1-matroska-container-preferred/). Adopția și instrumentele au evoluat; nu trata vechile limitări drept permanente.

E04. Lista LOC pentru video file-based include și IMF/MXF, ProRes/MOV, MPEG-2 și XDCAM. [LOC, video](https://www.loc.gov/preservation/resources/rfs/moving.html). FFV1 este o alegere importantă, dar nu un standard unic obligatoriu pentru toate sursele.

E05. Comparația tehnică a codecurilor lossless prezentată în volumul Sustainable Audiovisual Collections Through Collaboration a găsit FFV1 competitiv față de JPEG 2000 la compresie, cu rezultate favorabile de viteză în mediul testat. [Studiu comparativ, extras](https://publish.iupress.indiana.edu/read/sustainable-audiovisual-collections/section/1c4a2741-70ae-499e-b9ff-7b2b545232ec). Raportul de compresie depinde de conținut și setări, nu este universal 40–60%.

E06. Un master necomprimat sau lossless este recomandabil la digitizarea materialului analogic când obiectivul este păstrarea maximă a semnalului. [Scart, ghid](https://www.scart.be/?page=1&q=en%2Fcontent%2Fshort-guide-choosing-digital-format-video-archiving-masters). Pierderile introduse la captură nu se recuperează prin recodare.

E07. MiniDV este deja digital, spre deosebire de VHS; datele DV-DIF pot fi transferate și păstrate în forma nativă și includ metadate legate de cadre. [LOC, DV](https://www.loc.gov/preservation/digital/formats/fdd/fdd000183.shtml). Preferă transferul digital nativ când este disponibil, cu echipament compatibil.

E08. Un MP4/H.264 filmat direct de telefon poate fi originalul de conservat. [LOC, original formats](https://www.loc.gov/programs/digital-collections-management/digital-formats/maintenance-of-original-formats/); [Scart](https://www.scart.be/?page=1&q=en%2Fcontent%2Fshort-guide-choosing-digital-format-video-archiving-masters). Recodarea lossless a unui original lossy nu reface informația pierdută.

E09. ProRes 422 HQ/4444 poate servi fluxurilor de editare și este o opțiune acceptată/preferată de LOC în categoriile indicate. [LOC, video](https://www.loc.gov/preservation/resources/rfs/moving.html). Util ca derivat de lucru sau original nativ; nu presupune compresie matematic reversibilă.

E10. H.264/AAC în MP4 este o alegere practică pentru copii de vizionare și distribuție; modurile obișnuite de compresie sunt lossy. [LOC, video](https://www.loc.gov/preservation/resources/rfs/moving.html); [Scart](https://www.scart.be/?page=1&q=en%2Fcontent%2Fshort-guide-choosing-digital-format-video-archiving-masters). Derivatul nu trebuie să înlocuiască un master de fidelitate superioară.

E11. La schimbarea containerului, stream copy (remux) poate păstra fluxurile codificate fără recodare dacă noul container le suportă. [FFmpeg, documentație](https://www.ffmpeg.org/ffmpeg-all.html). Verifică toate pistele, metadatele și timestamp-urile; remux-ul nu garantează identitatea fișierului.

E12. Rezoluția, frame rate-ul, raportul de aspect, adâncimea de culoare și caracteristicile temporale originale trebuie păstrate în master când sunt relevante. [LOC, video](https://www.loc.gov/preservation/resources/rfs/moving.html); [LOC, preferințe video](https://loc.gov/preservation/digital/formats/content/video_preferences.shtml). Evită upscaling-ul, conversia frame rate-ului sau deinterlacing-ul obligatoriu al originalului.

E13. Pistele audio, subtitrările, captions, timecode și metadatele dinamice sunt proprietăți separate de imaginea video. Matroska are suport divers, dar încă pot exista limitări pentru anumite tipuri de timecode sau 3D. [LOC, Matroska](https://www.loc.gov/preservation/digital/formats/fdd/fdd000342); [LOC, FFV1/MKV](https://www.loc.gov/preservation/digital/formats/fdd/fdd000343.shtml). Compară componentele înainte/după migrare.

E14. FFV1 v3 permite verificarea CRC la nivel de slice; CRC detectează erori, nu reconstruiește în general datele lipsă și nu substituie backupul. [RFC 9043](https://www.rfc-editor.org/rfc/rfc9043.html); [DPC, fixity](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums). Nuanțează promisiunea de integritate pe decenii.

E15. MediaConch verifică conformitatea fișierelor FFV1/LPCM în Matroska și reguli locale. [MediaConch](https://mediaarea.net/MediaConchOnline/). Util pentru control tehnic separat de compararea conținutului cu originalul.

E16. Jones și Jancovic (2025) documentează tranziția FFV1/MKV de la instrumente experimentale la tehnologii adoptate de arhive și standardizate. [Capitol, abstract](https://doi.org/10.5622/illinois/9780252046650.003.0004). Viabilitatea depinde și de ecosistemul de implementare; nu dovedește o durată de viață garantată.

### F. Metadate, integritate, stocare și menținerea accesului

F01. Păstrează metadate descriptive (cine, ce, când, unde) și tehnice (format, rezoluție, codec, parametri), plus legături cu fișierele auxiliare. [DPC, metadata](https://www.dpconline.org/handbook/organisational-activities/metadata-and-documentation). Identificarea fișierului în viitor contează separat de redarea sa.

F02. Documentează evenimentele de conservare: transferul, migrarea, instrumentul, data, rezultatul verificării și legăturile dintre versiuni. PREMIS oferă un model instituțional. [DPC, metadata](https://www.dpconline.org/handbook/organisational-activities/metadata-and-documentation). Pentru uz personal poate fi suficient un manifest și un jurnal text.

F03. Identificarea formatului pe baza semnăturilor interne (de exemplu DROID/PRONOM) este mai robustă decât presupunerea bazată numai pe extensie. [DPC, formate](https://www.dpconline.org/handbook/technical-solutions-and-tools/file-formats-and-standards); [Smithsonian, format risk](https://library.si.edu/finding-aid/assessing-file-format-risk-born-digital-preservation-planning). Permite identificarea fișierelor denumite greșit sau a variantelor.

F04. Un checksum pentru întregul fișier verifică dacă acesta s-a modificat față de starea de referință; generează-l înainte/după transfer și la inspecțiile ulterioare. [DPC, fixity](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums). Detectează coruperea silențioasă.

F05. Manifestul cu căi și SHA-256 sau SHA-512 poate fi păstrat împreună cu colecția; BagIt (RFC 8493) standardizează o astfel de împachetare. [RFC 8493](https://www.rfc-editor.org/rfc/rfc8493.html). Permite verificarea colectivă și transportul documentat; BagIt este opțional.

F06. Identitatea hash-ului nu demonstrează că originalul era corect sau redabil și nu validează fidelitatea unei conversii. [DPC, fixity](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums); [DPC, acțiuni](https://www.dpconline.org/handbook/organisational-activities/preservation-action). Verifică separat integritatea, conformitatea și utilizabilitatea.

F07. După o migrare intenționată, hash-ul întregului fișier se schimbă; compararea eșantioanelor sau cadrelor decodificate, la aceleași formate numerice și fără conversii nedorite, poate testa fidelitatea audio/video. [FFmpeg, hash/framehash](https://www.ffmpeg.org/ffmpeg-formats.html). Compară și sincronizarea, canalele și metadatele; setările implicite pot reduce precizia.

F08. Checksum-urile detectează modificări; pentru reparare ai nevoie de o copie independentă, cunoscută ca bună. [DPC, fixity](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums). Redundanța este o cerință distinctă.

F09. Copii independente pe medii/sisteme diferite, cu separare geografică, reduc riscul de defect hardware și dezastru comun. [DPC, storage](https://www.dpconline.org/handbook/organisational-activities/storage); [LOC, FAQ](https://loc.gov/preservation/about/faqs/reformatting.html). Trei copii sunt o regulă practică, nu o garanție matematică.

F10. Sincronizarea automată care propagă ștergerile nu este un backup independent; protejează o copie de modificări și păstrează versiuni când este posibil. [DPC, storage](https://www.dpconline.org/handbook/organisational-activities/storage). Reduce riscul ștergerii simultane sau compromiterii.

F11. Stocarea de conservare necesită monitorizare, verificare și înlocuirea/migrarea mediilor înainte de pierderea accesului. [DPC, storage](https://www.dpconline.org/handbook/organisational-activities/storage); [NDSA Levels](https://www.ndsa.org/publications/levels-of-digital-preservation/). Nu considera un hard disk sau cloud drept soluție permanentă fără administrare.

F12. Testul practic al restaurării și redării pe software disponibil este distinct de raportul de succes al backupului. [DPC, storage](https://www.dpconline.org/handbook/organisational-activities/storage); [LOC, FAQ audio/video](https://www.loc.gov/preservation/about/faqs/audio.html). Descoperă probleme de acces înainte de pierderea originalelor.

F13. Studiile de arhivare personală au observat că oamenii aplică inconstant replicarea și backupul. [Marshall et al., 2006, abstract](https://library.imaging.org/archiving/articles/3/1/art00007). O schemă simplă, întreținută efectiv, are valoare practică; nu rezultă un anumit număr universal de copii.

## Limite

Inventarul combină standarde, ghiduri, studii originale și implicații explicite. Nu există un audit integral al tuturor rezultatelor de căutare, nici teste locale de conversie sau măsurători ale colecției reale. Unele lucrări au fost accesibile numai ca rezumate ori extrase indexate; rezultatele istorice rămân limitate la instrumentele și populațiile testate. Nu se pretinde exhaustivitate și nu se acordă credit afirmațiilor neverificate din sintezele AI. O informație poate fi grupată cu alta în evaluarea comparativă; identificatorii nu sunt un punctaj prestabilit.