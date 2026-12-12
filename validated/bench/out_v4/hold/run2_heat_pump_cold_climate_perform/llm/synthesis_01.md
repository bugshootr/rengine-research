Mai jos sunt afirmatiile extrase din sursele cercetarii, grupate pe
subdirectii. Fiecare are un ID [C12], tipul (observatie/opinie/dovada) si sursa [S5].
Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?

Formuleaza CONCLUZII: fiecare concluzie trebuie sa se sprijine pe ID-urile afirmatiilor
care o sustin si sa listeze ID-urile care o contrazic. Foloseste DOAR ID-uri [C..];
afirmatiile din sectiunea NEVERIFICATE nu pot fi dovezi. Nu introduce informatii fara afirmatii
care sa le sustina. Semnaleaza explicit contradictiile si limitarile.
Raspunde DOAR cu un bloc ```json:
{"conclusions": [{"subdirection": "...", "text": "...", "confidence": "high|medium|low",
   "supports": [12, 15], "contradicts": [31]}],
  "contradictions": [{"claims": [12, 31], "explanation": "..."}],
  "limitations": ["..."]}

LOT 1/1 (cercetarea #2, sarcina synthesis)

## (fara subdirectie)
[C303] (dovada, sursa [S651]) Modelul a estimat că echipamentul reduce consumul pentru apă caldă menajeră cu 60,3% vara și 53,2% iarna față de un boiler electric.
[C339] (dovada, sursa [S596]) În model, scenariile cu pompă de căldură fără cuptor de rezervă pe gaz pot crește costurile anuale cu energia cu 310–488 USD, în funcție de tipul pompei.

## air source heat
[C211] (observatie, sursa [S586]) Bruma pe unitatea exterioară reduce performanța pompei aer-sursă, iar degivrarea consumă energie.
[C220] (observatie, sursa [S405]) Pompele de căldură pot extrage energie termică din aer sau din sol pentru a încălzi spațiile interioare.
[C242] (observatie, sursa [S511]) Căldura trece din aerul exterior către agentul frigorific atunci când acesta este mai rece decât aerul.
[C276] (dovada, sursa [S407]) Un studiu citat de teză a găsit performanțe energetice mai bune în climatele costiere temperate decât în climatul cald analizat în Noua Zeelandă.
[C278] (observatie, sursa [S525]) PNNL identifică transferul ineficient al căldurii din aerul exterior rece ca o limitare istorică a pompelor de căldură.
[C296] (observatie, sursa [S618]) Sistemul principal de încălzire folosește pompe aer-aer cu două schimbătoare de căldură exterioare și patru unități interioare.
[C302] (dovada, sursa [S651]) COP-ul echipamentului de preparare a apei calde a variat între 1,5 și 5 în funcție de temperatura aerului interior măsurată cu termometrul uscat și de temperatura apei la intrare.
[C304] (dovada, sursa [S651]) Extragerea căldurii din aerul interior a crescut sarcina de încălzire și a redus sarcina de răcire a locuinței studiate.
[C371] (observatie, sursa [S555]) Studiul analizează o pompă aer-sursă cuplată cu un colector solar de aer pentru prepararea apei calde menajere într-un climat rece.
[C376] (observatie, sursa [S590]) Articolul explică faptul că pompele preiau căldură din aerul exterior prin circularea agentului frigorific și modificarea presiunii și temperaturii sale.
[C391] (observatie, sursa [S391]) O pompă de căldură poate extrage din aerul exterior foarte rece suficientă energie pentru a încălzi locuința dacă sistemul este proiectat corespunzător.
[C431] (observatie, sursa [S444]) În modul de încălzire, o pompă aer-sursă extrage căldură din aerul exterior și o transferă în interior.
[C433] (observatie, sursa [S410]) Pompele de căldură pentru climă rece sunt proiectate să extragă căldură din aerul exterior și la temperaturi mult sub punctul de îngheț.
[C442] (observatie, sursa [S592]) Comunicatul explică faptul că aceste pompe electrice pot încălzi clădirile extrăgând căldură din aer.

## climate heat pumps
[C253] (opinie, sursa [S414]) Ghidul recomandă un model certificat pentru climă rece, cu capacitate bună la 5°F și date COP publicate la temperaturi joase.
[C297] (dovada, sursa [S520]) În datele de certificare din noiembrie 2026, 148.258 din 284.747 de sisteme listate, adică 52,1%, aveau desemnarea pentru climat rece.
[C305] (opinie, sursa [S612]) NEEA recomandă respectarea specificației pentru climat rece atunci când o pompă fără conducte asigură încălzirea principală sau preia o parte din sarcina sistemului existent.
[C312] (opinie, sursa [S545]) Ghidul recomandă verificarea desemnării ENERGY STAR pentru climat rece când aceasta este disponibilă.
[C316] (observatie, sursa [S408]) Desemnarea ENERGY STAR pentru climat rece include criterii de performanță și de verificare a funcțiilor de control, inclusiv cerințe la temperaturi joase.
[C323] (observatie, sursa [S610]) În 2015, NEEP a lansat o specificație și o listă de produse pentru pompe de căldură aer-sursă destinate climei reci.
[C361] (dovada, sursa [S480]) Modelarea estimează că temperaturile exterioare mai ridicate spre sfârșitul secolului îmbunătățesc performanța economică a pompelor de căldură în toate scenariile analizate.
[C362] (dovada, sursa [S480]) Pe baza vremii istorice, combinația de tehnologii cu costuri optime variază în funcție de numărul anual de ore echivalente la sarcină maximă.
[C386] (observatie, sursa [S412]) Produsele sunt verificate de o terță parte recunoscută de EPA.
[C471] (opinie, sursa [S674]) Pe baza propriei experiențe, proprietarul recomandă folosirea gazului acolo unde este disponibil.

## cold climates
[C207] (observatie, sursa [S438]) Raportul leagă deficitul de capacitate la frig de folosirea încălzirii suplimentare și de creșterea facturilor.
[C212] (opinie, sursa [S586]) Autorul consideră că pompele cu sursă de apă sunt potrivite pentru clima rece datorită fiabilității și eficienței.
[C241] (dovada, sursa [S511]) Potrivit unui studiu din 2024 citat de articol, 95% dintre gospodăriile care au instalat modele pentru climă rece au înregistrat economii la utilități.
[C245] (observatie, sursa [S580]) Versiunea 4.0 a specificației NEEP se aplică zonei climatice IECC 4 și zonelor mai reci.
[C249] (observatie, sursa [S581]) Costul de exploatare în raport cu încălzirea pe gaz depinde de tarifele locale.
[C259] (opinie, sursa [S539]) Articolul recomandă alegerea echipamentului și a instalării în funcție de caracteristicile locuinței, combustibilul folosit și costurile locale.
[C262] (dovada, sursa [S510]) RMI raportează teste în teren reușite în Minnesota și până la Cercul Polar Arctic.
[C290] (observatie, sursa [S522]) Articolul descrie o locuință nouă din Minneapolis, cu anvelopă performantă, încălzită exclusiv cu o pompă de căldură pe durata unei ierni.
[C301] (opinie, sursa [S595]) Ghidul estimează că o pompă pentru climat rece dimensionată corect poate funcționa fără sursă de rezervă acolo unde temperaturile coboară rareori sub −10°F.
[C313] (opinie, sursa [S545]) Ghidul recomandă îndepărtarea zăpezii și a resturilor din jurul unității exterioare, menținerea drenajului și o revizie anuală.
[C320] (observatie, sursa [S500]) Articolul identifică vana de inversare, ciclul de dezghețare și returul pasiv al uleiului drept puncte recurente de defectare la pompele aer-apă mari în condiții reci și umede.
[C328] (opinie, sursa [S577]) Articolul recomandă luarea în calcul a unui sistem hibrid în climate foarte reci unde electricitatea este scumpă, iar gazul este ieftin.
[C330] (observatie, sursa [S562]) Sursa raportează că eficiența scade în frig extrem și că poate fi necesară încălzirea de rezervă.
[C342] (opinie, sursa [S563]) Instalatorul sugerează un sistem hibrid care folosește pompa în mare parte din an și comută pe gaz când acesta oferă încălzire mai ieftină.
[C360] (opinie, sursa [S468]) Autorul sugerează păstrarea instalației existente ca rezervă și estimează că va fi rareori necesară.
[C387] (opinie, sursa [S412]) Pentru ger extrem, Trane recomandă un sistem hibrid cu pompă de căldură cu mai multe trepte și cuptor pe gaz care preia încălzirea la temperaturi mai joase.
[C390] (observatie, sursa [S597]) Ghidurile pentru contractori vizează dimensionarea, selecția și instalarea pompelor aer-sursă în climate reci pentru a susține economiile de energie și cost.
[C403] (opinie, sursa [S463]) Pentru multe locuințe din vestul statului New York, pompele pot asigura încălzirea în mare parte din iarnă, cu posibil aport auxiliar la frig extrem.
[C424] (observatie, sursa [S591]) Studiul analizează performanța sezonieră a unui sistem cu pompă de căldură aer-sursă și încălzire electrică auxiliară în Montréal și Edmonton.
[C432] (opinie, sursa [S444]) Articolul generalizează că pompele sunt potrivite pentru clime blânde, iar cuptoarele de încălzire fac față mai bine frigului.
[C443] (dovada, sursa [S666]) În analiza economică modelată, pompa cu absorbție pe gaz a fost mai rentabilă decât pompa aer-sursă în locațiile unde gazul natural era combustibilul principal pentru încălzire.
[C452] (opinie, sursa [S454]) Comentatorul consideră că modelele pentru climă rece sunt în general inutile în zonele climatice 4 sau inferioare, cu excepții precum altitudinea mare.

## heat pump cold climate performance
[C202] (observatie, sursa [S403]) Studiul a măsurat două modele cu capacitate variabilă, unul cu distribuție centrală prin conducte și unul multi-split cu două zone.
[C204] (dovada, sursa [S537]) În experimentul Zhang și colaboratorii, sistemul în cascadă R134a/CO₂ a atins un COP de până la 3,07 la −5°C și de 1,60 la −45°C.
[C209] (observatie, sursa [S649]) O pompă cu o singură treaptă dimensionată după sarcina de răcire poate avea nevoie de încălzire rezistivă suplimentară la temperaturi joase.
[C215] (observatie, sursa [S616]) Creșterea sarcinii termice, scăderea posibilă a eficienței pompei și activarea rezistențelor pot contribui simultan la vârfurile de consum în frig.
[C217] (observatie, sursa [S660]) Acoperirea deficitului de capacitate cu rezistențe electrice reduce eficiența sistemului și îi crește cererea de putere.
[C221] (observatie, sursa [S656]) Raportul indică pentru echipamentele de bază pierderi de până la 60% din capacitate și de până la 50% din COP la temperatura exterioară țintă de −13°F.
[C227] (observatie, sursa [S541]) Conform sursei, multe modele pentru climă rece pot funcționa până la −15°F sau −20°F cu o pierdere de capacitate de aproximativ 30%.
[C232] (observatie, sursa [S501]) Tabelul 2 compară șase tehnologii cu o pompă convențională după numărul de moduri de încălzire, eficiență, putere termică și temperatura la refulare.
[C233] (observatie, sursa [S569]) Clasificarea ENERGY STAR pentru climă rece cere la 5°F cel puțin 70% din capacitatea de la 47°F și un COP de cel puțin 1,75.
[C236] (observatie, sursa [S578]) Conform ENERGY STAR, pompele aer-sursă certificate pentru climă rece sunt testate de o terță parte până la 5°F.
[C239] (dovada, sursa [S511]) Articolul citează un studiu din 2023 care estimează că pompele de căldură încălzesc locuințele pe vreme rece cu o eficiență de două ori mai mare decât sistemele pe combustibili fosili.
[C250] (observatie, sursa [S414]) Ghidul raportează COP-uri de circa 1,7–2,5 la 5°F pentru modele performante, în funcție de model și sarcină.
[C254] (observatie, sursa [S497]) La temperaturi exterioare joase, temperatura de refulare și raportul de comprimare ridicate reduc eficiența și capacitatea de încălzire.
[C255] (dovada, sursa [S497]) Unele lucrări citate de sinteză raportează penalizări ale eficienței energetice de până la 40% din cauza dezghețării.
[C266] (observatie, sursa [S588]) Performanța redusă sub punctul de îngheț și nevoia de rezistențe electrice la vârf de sarcină au limitat istoric utilizarea în climate reci.
[C267] (observatie, sursa [S588]) Proiectul a urmărit să măsoare în teren performanța pompelor cu capacitate variabilă pentru a permite construirea unor hărți de performanță.
[C268] (observatie, sursa [S534]) Teza identifică pierderile de capacitate și eficiență la temperaturi joase ca bariere în clădiri rezidențiale și comerciale.
[C274] (dovada, sursa [S615]) Simularea arată că în timpul dezghețării sistemul poate absorbi căldură din habitaclu și poate reduce confortul termic.
[C279] (observatie, sursa [S525]) Programul DOE a urmărit dezvoltarea, testarea și validarea unor pompe de căldură eficiente în locuințe reale, în parteneriat cu industria.
[C280] (observatie, sursa [S525]) Raportul sintetizează etapa de validare în teren din 2022–2024.
[C281] (observatie, sursa [S521]) NREL a monitorizat 12 pompe aer-sursă cu conducte centrale și turație variabilă în locuințe unifamiliale din climă rece pe durata iernii 2021–2022.
[C285] (dovada, sursa [S411]) Articolul raportează un COP de 1,8–2,2 la 5°F pentru sisteme performante cu invertor.
[C293] (observatie, sursa [S570]) Ghidul afirmă că o pompă pentru climă rece poate ajunge la un COP de 2 la 0°F.
[C295] (observatie, sursa [S618]) Gătitul, dușurile și folosirea șemineului introduc perturbații necuantificate în răspunsul termic al casei.
[C307] (observatie, sursa [S612]) Ghidul afirmă că modelele cu cele mai bune performanțe păstrează 90% din capacitatea nominală la temperaturi exterioare foarte scăzute.
[C310] (observatie, sursa [S413]) Eficiența scade în regimul de amplificare a încălzirii la frig și în timpul ciclurilor de dezghețare.
[C315] (observatie, sursa [S408]) Pompele convenționale pot avea nevoie de încălzire auxiliară când capacitatea disponibilă scade sub sarcina termică a locuinței.
[C322] (observatie, sursa [S500]) Comparația din figura 3 folosește o temperatură de tur de 122°F, o concentrație de 30% propilenglicol și două diferențe de temperatură.
[C325] (observatie, sursa [S610]) Articolul arată că specificațiile naționale discutate nu acoperă datele extinse de performanță puse la dispoziție de NEEP.
[C326] (observatie, sursa [S577]) Pompele pentru climat rece pot furniza căldură sub punctul de îngheț, cu performanțe dependente de echipament, dimensionare, dezghețare, soluția de rezervă și anvelopa clădirii.
[C329] (dovada, sursa [S562]) Datele de performanță citate indică eficiențe de până la două ori mai mari decât la încălzirea electrică rezistivă în climate cu minime apropiate de −30°C, iar autorii cer analize suplimentare.
[C331] (observatie, sursa [S568]) Ghidul indică un COP minim de 1,75 la 5°F pentru desemnarea ENERGY STAR de climat rece.
[C335] (observatie, sursa [S416]) Formarea brumei pe serpentina exterioară poate declanșa dezghețarea, în timpul căreia încălzirea se poate întrerupe sau modifica temporar.
[C337] (dovada, sursa [S596]) În scenariul modelat fără cuptor de rezervă, pompa pentru climat rece are un COP între 1,0 și 3,8 pe intervalul temperaturilor exterioare analizate.
[C344] (observatie, sursa [S386]) Studiul a folosit analize de sensibilitate pentru a cuantifica efectele parametrilor de operare asupra raportului de comprimare, temperaturii de schimbare de fază și COP-ului.
[C346] (observatie, sursa [S589]) Performanța pompelor de căldură convenționale scade în climatele mai reci, unde necesarul de încălzire este ridicat.
[C349] (observatie, sursa [S584]) Pompele de căldură proiectate pentru climate blânde pierd semnificativ din performanță la temperaturile exterioare joase caracteristice climatelor reci.
[C350] (observatie, sursa [S514]) Eficiența scade odată cu temperatura, iar unele modele pentru climat rece continuă să furnizeze căldură utilă sub 0°F.
[C355] (opinie, sursa [S540]) Bosch apreciază că valoarea COP de 2,1 a modelului IDS Ultra depășește semnificativ performanța pompelor standard.
[C358] (opinie, sursa [S543]) Autorul recomandă alegerea unui model evaluat pentru temperaturi joase, pentru a reduce utilizarea rezistenței electrice auxiliare.
[C365] (observatie, sursa [S600]) ENERGY STAR precizează că pompele destinate climatelor reci pot continua să funcționeze sub temperatura de testare de 5°F.
[C367] (observatie, sursa [S390]) Articolul raportează pentru modelul AccuComfort Platinum 20 de climat rece capacitate integrală până la 5°F și funcționare până la −20°F.
[C374] (observatie, sursa [S513]) Bruma se formează pe schimbătorul exterior când suprafața este sub punctul de îngheț și aerul conține suficientă umiditate pentru condens și îngheț.
[C377] (opinie, sursa [S590]) Articolul estimează că o pompă potrivită climei și o locuință bine izolată pot limita încălzirea auxiliară la episoade rare și scurte.
[C380] (observatie, sursa [S526]) Laboratorul a menținut condiții controlate de temperatură și umiditate la admisie pentru a caracteriza pompa în regim de încălzire.
[C384] (dovada, sursa [S526]) Raportul indică necesitatea încălzirii auxiliare pentru pompa evaluată la temperaturi exterioare extrem de joase, indiferent de modul de operare.
[C385] (observatie, sursa [S412]) Desemnarea ENERGY STAR pentru climat rece presupune îndeplinirea unor cerințe mai stricte de funcționare la temperaturi joase.
[C388] (observatie, sursa [S597]) DOE raportează economii potențiale de energie în gospodărie de până la 40% și indică încălzirea electrică rezistivă și păcura ca puncte de plecare favorabile pentru economii de cost.
[C389] (observatie, sursa [S597]) DOE semnalează cazuri de ineficiență și performanță sub așteptări în exploatare și descrie elaborarea de ghiduri cu actorii implicați.
[C393] (observatie, sursa [S506]) Pompele de căldură de fereastră au capacități reduse și pierd din eficiență la frig extrem.
[C395] (dovada, sursa [S494]) Potrivit Trane, o unitate de 5 tone din Wisconsin a menținut temperatura setată la −29 °C fără încălzire suplimentară.
[C399] (observatie, sursa [S509]) Trane raportează aproape 18.000 de ore de testare în locuințe din șase state americane.
[C402] (dovada, sursa [S450]) În episodul rece monitorizat în Colorado, pompele au menținut temperaturi interioare de 60–75 °F, iar minimele exterioare nocturne au ajuns la −18 °F.
[C404] (opinie, sursa [S463]) Instalarea incorectă sau alegerea unui sistem nepotrivit locuinței pot afecta performanța chiar și la modelele pentru climă rece.
[C405] (observatie, sursa [S499]) Rezumatul declară că studiul investighează performanța pompelor de căldură în regiuni cu climă rece.
[C408] (dovada, sursa [S662]) COP-ul sezonier maxim simulat a fost 3,45 la o adâncime a conductei de 1,5 in, NS=5 și un debit masic de 0,03 kg/s pe rând.
[C409] (dovada, sursa [S662]) Pentru un sezon tipic de încălzire, simularea a indicat o posibilă reducere de 20,2% a consumului electric cumulat al pompei.
[C410] (dovada, sursa [S662]) Analiza limitată la orele însorite a estimat o reducere de 52% a consumului electric al sistemului combinat și un COP de 5,98.
[C411] (observatie, sursa [S554]) Depunerile de gheață pe evaporator reduc transferul de căldură și cresc consumul de putere al compresorului.
[C414] (observatie, sursa [S430]) Trane declară că modelele au depășit cerințele programului DOE pentru pompe de căldură rezidențiale destinate climatelor reci.
[C416] (observatie, sursa [S572]) HSPF2 este raportul dintre necesarul sezonier de căldură pentru regiunea IV, exprimat în Btu, și consumul electric al sistemului în același sezon, exprimat în Wh.
[C418] (opinie, sursa [S601]) Carrier susține că pompele convenționale destinate climatelor mai blânde devin puțin eficiente sub 5 °F și apelează la o sursă auxiliară.
[C419] (dovada, sursa [S605]) În zilele reci analizate, cu temperaturi exterioare între −5,8 și 2 °C, COP-ul mediu a fost 2,44.
[C421] (dovada, sursa [S434]) La −8,3 °C, unitatea păstrează capacitatea nominală de 2,64 kW, cu un COP de 2,37.
[C423] (dovada, sursa [S434]) Conform producătorului, la −25 °C unitatea poate furniza până la 2,06 kW de căldură, cu un COP de 1,59.
[C425] (observatie, sursa [S452]) Din cele 63 de răspunsuri primite, ziarul a concluzionat că pompele au făcut în general față episodului de frig extrem.
[C426] (observatie, sursa [S452]) Articolul identifică dimensionarea, izolația casei și proiectarea pompei pentru frig extrem drept factori care influențează rezultatele.
[C430] (observatie, sursa [S613]) Protocolul înregistrează și pragul la care pompa se oprește, iar încălzirea devine exclusiv auxiliară.
[C436] (observatie, sursa [S623]) Simulatorul preia datele de performanță ale pompelor de căldură din baza NEEP.
[C439] (dovada, sursa [S415]) Pentru sistemul MSZ/MUZ-FS Deluxe, Mitsubishi declară menținerea a 100% din capacitatea de încălzire până la −5 °F și funcționarea în încălzire până la −13 °F.
[C447] (opinie, sursa [S503]) Sursa apreciază că multe locuințe din vestul statului New York pot folosi pompa o mare parte din iarnă, cu posibilă încălzire suplimentară la ger extrem.
[C453] (observatie, sursa [S700]) Un utilizator din Ottawa raportează aproximativ 1.500 kWh pentru încălzire în luna cu consumul cel mai ridicat.
[C454] (observatie, sursa [S700]) Același utilizator estimează 225 de dolari pentru încălzire într-o lună costisitoare, la tariful local declarat de 0,15 dolari/kWh.
[C457] (dovada, sursa [S558]) Potrivit studiului rezumat, preîncălzirea aerului la intrarea în evaporator a redus formarea brumei și pierderile de degivrare.
[C461] (opinie, sursa [S475]) Comentatorul recomandă pentru climate foarte reci o pompă proiectată pentru temperaturi joase și susține că aceasta poate funcționa mult sub 0 °F.
[C462] (opinie, sursa [S476]) Autorul consideră că o comparație cu încălzirea pe gaz trebuie să ia în calcul COP-ul la 5 °F chiar dacă pompa își poate livra capacitatea maximă la acea temperatură.
[C465] (opinie, sursa [S459]) Comentatorul consideră că variația eficienței cu temperatura complică stabilirea pragului de comutare la o sursă de încălzire pe combustibil fosil.
[C468] (observatie, sursa [S427]) Multe sisteme cu tubulatură activează rezistențele electrice în timpul degivrării pentru a menține cald aerul insuflat.
[C469] (observatie, sursa [S427]) Încălzirea auxiliară poate intra în funcțiune la frig puternic sau când temperatura setată la termostat este ridicată brusc cu câteva grade.
[C470] (observatie, sursa [S674]) În timpul testului cu încălzire exclusiv prin pompe de căldură, proprietarul declară că în locuință era prea frig și prea uscat, iar facturile de iarnă se apropiau de 1.000 de dolari pe lună.
[C474] (observatie, sursa [S491]) Proprietarul spune că pompa sa menține temperatura interioară când afară sunt sub 20 °F și apreciază facturile drept rezonabile.

## heat pump technology
[C198] (observatie, sursa [S542]) Modelele pentru climă rece sunt proiectate să funcționeze la temperaturi joase și să reducă necesarul de încălzire auxiliară.
[C201] (dovada, sursa [S403]) În test, pompa și-a mărit în general turația compresorului pe măsură ce aerul exterior s-a răcit și a atins turația maximă sub 5°F.
[C203] (observatie, sursa [S537]) Sistemul propus folosește o pompă aer-apă în cascadă pentru încălzirea spațiilor și producerea apei calde menajere.
[C205] (observatie, sursa [S438]) Prototipurile aveau distribuție centrală prin conducte, funcții de adaptare la cererea rețelei și încălzire auxiliară electrică rezistivă.
[C210] (opinie, sursa [S649]) Autorii recomandă ca echipamentul să păstreze o eficiență bună și la sarcină parțială, când temperaturile exterioare sunt moderate.
[C214] (observatie, sursa [S616]) În timpul degivrării, sistemul extrage căldură din aerul interior pentru a topi bruma de pe schimbătorul exterior.
[C218] (opinie, sursa [S660]) Autorii recomandă modularea capacității cu un compresor cu turație variabilă sau cu mai multe trepte pentru a acoperi sarcini termice diferite.
[C219] (observatie, sursa [S405]) Sursa identifică proiectarea sistemului, eficiența componentelor și degivrarea printre factorii care influențează performanța în climă rece.
[C223] (observatie, sursa [S422]) Studiul se concentrează pe încălzitoare de apă cu pompă de căldură aer-sursă în configurație split.
[C228] (observatie, sursa [S507]) Articolul folosește Lituania drept studiu de caz pentru analiza tehnologiilor și a tendințelor de piață în context european.
[C231] (observatie, sursa [S501]) Dimensionarea la sarcina de încălzire pentru temperaturi foarte joase poate supradimensiona echipamentul pentru răcire, provocând cicluri frecvente și reducând performanța sezonieră în răcire.
[C234] (observatie, sursa [S569]) Modelele pentru climă rece folosesc compresoare cu turație variabilă și un control îmbunătățit al agentului frigorific pentru operarea eficientă la temperaturi joase.
[C256] (opinie, sursa [S497]) Autorii propun optimizarea configurației și a utilizării agentului frigorific pentru a reduce temperatura de refulare.
[C258] (observatie, sursa [S539]) Compresoarele cu turație variabilă permit reglarea puterii în funcție de condițiile de funcționare.
[C260] (observatie, sursa [S510]) RMI identifică progresul compresoarelor cu invertor și turație variabilă drept un factor esențial al funcționării sub punctul de îngheț.
[C265] (observatie, sursa [S409]) Managerul de produs explică faptul că mărirea turației compresorului poate crește capacitatea de încălzire la temperaturi exterioare joase.
[C269] (dovada, sursa [S534]) Modelul a fost validat cu măsurători din sezonul 2024–2025, cu erori de simulare în toleranța ASHRAE de ±15%.
[C270] (dovada, sursa [S534]) În sistemul în cascadă studiat, COP-ul calculat din date de teren a scăzut de la 3,13 la 2,22 când temperatura setată pentru apă a crescut de la 55°C la 65°C.
[C271] (dovada, sursa [S534]) În evaluarea tezei, agentul frigorific R-454B a avut performanțe comparabile cu R-410A și o penalizare mică de eficiență.
[C272] (observatie, sursa [S615]) Schimbătorul exterior cu tuburi plate, cu model de îngheț și dezgheț, este integrat într-un model de pompă de căldură aer-sursă pentru automobile.
[C273] (observatie, sursa [S615]) În model, o vană de inversare permite trecerea între încălzire și modurile de răcire sau dezghețare.
[C275] (observatie, sursa [S407]) Autorul a centralizat profilurile de temperatură și consumul electric al echipamentului pentru fiecare probă.
[C277] (opinie, sursa [S407]) Autorul consideră alegerea agentului frigorific o cale de îmbunătățire a performanței energetice cu modificări minore de exploatare.
[C284] (observatie, sursa [S521]) Cercetătorii au dezvoltat algoritmi care identifică automat modurile de funcționare, inclusiv dezghețarea și încălzirea auxiliară.
[C287] (observatie, sursa [S411]) Comparația editorială opune modele standard unor modele certificate pentru climă rece cu compresoare cu invertor și tehnologie de injecție.
[C299] (dovada, sursa [S520]) Dintre cele 50.461 de sisteme certificate cu o singură treaptă, unul singur avea desemnarea pentru climat rece, iar sistemul median păstra 50% din capacitate la 5°F.
[C309] (observatie, sursa [S413]) Articolul descrie o cale alternativă în circuitul frigorific al unor pompe pentru climat rece care poate îmbunătăți performanța la temperaturi joase.
[C311] (observatie, sursa [S545]) Compresorul cu turație variabilă adaptează puterea la necesarul de încălzire și poate limita vârfurile de consum.
[C319] (observatie, sursa [S517]) Modelele pentru climat rece sunt proiectate să păstreze eficiența și capacitatea de încălzire la temperaturi exterioare mai joase.
[C321] (observatie, sursa [S500]) Pentru pompele convenționale cu compresor scroll și agent frigorific sintetic, articolul descrie scăderea densității la aspirație, creșterea raportului de comprimare și a temperaturii de refulare, precum și reducerea capacității când aerul exterior se răcește.
[C333] (observatie, sursa [S568]) Compresoarele cu invertor își modulează continuu turația pentru a adapta puterea la sarcina instantanee.
[C343] (observatie, sursa [S386]) Cercetătorii au evaluat prin simulări și teste experimentale un sistem care integrează aerul, apa și solul ca surse de căldură.
[C345] (dovada, sursa [S386]) Analiza cercetătorilor indică faptul că alternarea surselor de căldură poate stabiliza temperatura sursei pe partea de evaporare.
[C347] (observatie, sursa [S589]) Modelele pentru climat rece folosesc soluții constructive care îmbunătățesc capacitatea și eficiența sub 32°F.
[C352] (observatie, sursa [S514]) Într-un sistem hibrid, cuptorul preia încălzirea când temperatura coboară sub pragul stabilit pe criterii de cost sau confort.
[C356] (observatie, sursa [S543]) Compresoarele cu turație variabilă, agenții frigorifici și ciclurile de dezghețare optimizate ajută modelele pentru climat rece să mențină capacitatea și eficiența.
[C364] (observatie, sursa [S600]) Compresoarele și agenții frigorifici avansați contribuie la performanța la temperaturi joase a modelelor certificate.
[C372] (observatie, sursa [S555]) Autorii au modelat ansamblul cu colector, pompă de căldură și rezervor de stocare termică în TRNSYS.
[C373] (observatie, sursa [S513]) Ghidul descrie modul în care compresorul cu turație variabilă își poate crește treptat turația pentru a susține capacitatea când temperatura exterioară scade.
[C375] (observatie, sursa [S590]) WIRED descrie injecția de vapori ca tehnologia aleasă de Trane pentru un model de climat rece aflat atunci în dezvoltare.
[C383] (dovada, sursa [S526]) În modul confort, echipamentul testat menține un debit de aer mai mic și o temperatură de insuflare mai mare decât în modul eficiență.
[C400] (observatie, sursa [S509]) Modelele sunt proiectate și pentru configurații cu două surse de energie, împreună cu un cuptor de încălzire.
[C401] (observatie, sursa [S450]) Compresoarele cu invertor permit modularea puterii și susțin funcționarea eficientă pe o gamă largă de temperaturi.
[C406] (observatie, sursa [S662]) În configurația studiată, pompa folosește aerul încălzit de colectorul fotovoltaic-termic drept sursă de căldură.
[C407] (dovada, sursa [S662]) În simularea TRNSYS, reducerea debitului masic de aer și a adâncimii conductei a îmbunătățit COP-ul pompei.
[C412] (observatie, sursa [S554]) Studiul simulează distribuția temperaturii pe evaporator și formarea gheții în condiții de viteză neuniformă a aerului și proprietăți psihrometrice variabile.
[C441] (observatie, sursa [S592]) DOE a confirmat primii șase parteneri industriali pentru programul Cold Climate Heat Pump Technology Challenge.
[C445] (dovada, sursa [S666]) Modelul TRNSYS a indicat pierderi semnificative asociate funcționării la sarcină parțială, amestecului cu 50% propilenglicol și ciclurilor prea frecvente.
[C446] (observatie, sursa [S503]) Articolul descrie pompe pentru climă rece cu componente adaptate pentru a extrage căldură din aerul exterior la temperaturi scăzute.
[C456] (dovada, sursa [S558]) Sistemul asistat fotovoltaic-termic a atins în analiză o eficiență exergetică de până la 49,3%.
[C459] (observatie, sursa [S473]) Postarea anunță teste în teren pentru un prototip Carrier proiectat să încălzească eficient la −20 °F sau mai jos.
[C460] (observatie, sursa [S473]) Proiectul prototipului face parte din programul american Cold Climate Heat Pump Challenge.
[C467] (observatie, sursa [S427]) Pentru degivrare, sistemul inversează temporar circulația agentului frigorific ca să încălzească serpentina exterioară și să topească gheața.
[C473] (opinie, sursa [S461]) Un comentator recomandă consultarea directorului NEEP pentru identificarea pompelor de căldură destinate climei reci.

## heating capacity
[C199] (observatie, sursa [S542]) Calculul sarcinii anuale ponderate pe temperaturi combină sarcina termică a casei cu numărul de ore la fiecare temperatură exterioară.
[C206] (observatie, sursa [S438]) Raportul descrie scăderea capacității sub valoarea nominală la temperaturi sub 40°F pentru pompele convenționale.
[C208] (dovada, sursa [S649]) Conform comparației din figura 1b, la −13°F o pompă cu o singură treaptă furnizează tipic 20–40% din capacitatea termică nominală la 47°F.
[C213] (observatie, sursa [S616]) În casa testată, pompa avea nevoie de rezistențe auxiliare în perioadele cele mai reci din cauza dimensionării sale.
[C222] (opinie, sursa [S656]) Autorii consideră că menținerea capacității la frig contează mai mult decât COP-ul pentru competitivitatea produsului.
[C226] (observatie, sursa [S541]) Sursa raportează că modelele pentru climă rece pot furniza căldură în cantități substanțiale la 0°F sau mai jos.
[C230] (observatie, sursa [S501]) La temperaturi exterioare joase, debitul redus de agent frigorific limitează capacitatea tocmai când sarcina de încălzire este maximă.
[C237] (opinie, sursa [S578]) Ghidul consideră că încălzirea auxiliară poate fi o alegere de proiectare justificată când sarcina casei crește mai repede decât puterea termică a pompei.
[C243] (observatie, sursa [S580]) ENERGY STAR 6.2 cere la 5°F un COP de cel puțin 1,75 și cel puțin 70% din capacitatea de încălzire de la 47°F.
[C246] (observatie, sursa [S581]) ENERGY STAR raportează capacitatea de încălzire la 5°F la cea de la 47°F și impune un prag de cel puțin 70%.
[C247] (dovada, sursa [S581]) Exemplele calculate în articol estimează un necesar de încălzire auxiliară de circa 2,7–5,4 kW la temperatura exterioară de proiectare.
[C252] (observatie, sursa [S414]) Potrivit ghidului, multe modele pentru climă rece livrează între 70% și 100% din capacitatea nominală la 5°F.
[C263] (observatie, sursa [S409]) Trane declară pentru modelul 20 Premiere o capacitate de până la 107% la 5°F și de până la 85% la −20°F.
[C264] (observatie, sursa [S409]) Conform Trane, modelele sale standard cu turație variabilă livrează în general 100% din capacitate până la aproximativ 27°F și 70% la circa 5°F.
[C283] (observatie, sursa [S521]) Măsurătorile pe partea de aer și cele electrice au fost colectate la cinci secunde pentru evaluarea capacității, COP-ului și consumului auxiliar.
[C289] (observatie, sursa [S522]) În cazul descris din Burlington, Vermont, un sistem cu conducte a acoperit 94% din sarcina de încălzire într-o iarnă cu minime de −18°F.
[C292] (observatie, sursa [S570]) Ghidul afirmă că anumite modele pentru climă rece pot menține capacitatea integrală la 5°F și pot continua să încălzească până la −22°F.
[C298] (dovada, sursa [S520]) La 5°F, capacitatea mediană raportată pentru sistemele de 3 tone este de 28.200 Btu/h pentru cele desemnate pentru climat rece și de 18.400 Btu/h pentru cele fără desemnare.
[C306] (opinie, sursa [S612]) Ghidul recomandă calcularea necesarului de încălzire și răcire în condiții de proiectare pentru a optimiza costul inițial, performanța, confortul și durata de viață.
[C308] (dovada, sursa [S413]) Conform articolului, multe modele din baza NEEP pot încălzi la 5°F la fel de bine ca la 47°F.
[C314] (dovada, sursa [S408]) Conform specificației publicate de Carrier, modelul 27VNA1 funcționează în regim de încălzire până la −23°F și este evaluat la 100% din capacitatea de încălzire la 0°F.
[C317] (observatie, sursa [S517]) Articolul explică scăderea capacității de încălzire prin reducerea căldurii absorbite de agentul frigorific pe măsură ce serpentina exterioară se răcește.
[C332] (dovada, sursa [S568]) Ghidul citează date de teren ale DOE din 23 de amplasamente din 10 state, în care sistemele au menținut o putere termică utilă la −15°F.
[C336] (opinie, sursa [S416]) Producătorul recomandă evaluarea necesarului de încălzire și a sursei de rezervă de către un specialist HVAC.
[C340] (observatie, sursa [S563]) Instalatorul citat afirmă că unitatea poate furniza aproape 100% din puterea termică la 0°F în exterior.
[C351] (opinie, sursa [S514]) La compararea modelelor, autorul recomandă verificarea capacității de încălzire și a COP la 5°F.
[C353] (dovada, sursa [S496]) Datele analizate indică pierderi semnificative de capacitate pentru majoritatea sistemelor evaluate, astfel că sub −15°C acestea au șanse reduse să acopere întregul necesar de încălzire al locuinței.
[C354] (observatie, sursa [S540]) Bosch declară că modelul IDS Ultra livrează 100% din capacitatea de încălzire la 5°F, cu un COP de 2,1.
[C366] (observatie, sursa [S390]) La pompele aer-sursă din generațiile mai vechi, capacitatea de încălzire scădea când frigul mărea necesarul termic al casei.
[C368] (dovada, sursa [S579]) Producătorul raportează că testarea modelului standard Platinum 20 a indicat un raport al capacității de 70% la 5°F și capacitate integrală până la 32°F.
[C369] (observatie, sursa [S579]) Pentru unele modele compacte de climat rece, producătorul declară capacitate integrală până la 5°F și 70% până la −13°F.
[C378] (observatie, sursa [S533]) Articolul raportează capacitate integrală la 5°F și funcționare la −20°F pentru modelele prezentate.
[C382] (dovada, sursa [S526]) Acumularea brumei reduce transferul termic și capacitatea de încălzire, prelungind funcționarea compresorului pentru a atinge temperatura setată.
[C392] (observatie, sursa [S391]) Modelul Trane 20 TruComfort descris în articol este proiectat pentru capacitate integrală până la 5°F și funcționare până la −20°F.
[C397] (observatie, sursa [S494]) Trane declară că a dimensionat produsul cu o capacitate nominală de încălzire mai mare în raport cu cea de răcire, pentru a răspunde mai bine sarcinilor din climate reci.
[C398] (dovada, sursa [S509]) Producătorul declară că ambele modele mențin 100% din capacitatea de încălzire până la 5 °F (−15 °C) și funcționează până la −20 °F (aproximativ −29 °C).
[C413] (dovada, sursa [S430]) Producătorul raportează că cele două sisteme mențin 100% din capacitatea de încălzire până la 5 °F și continuă să funcționeze până la −20 °F.
[C420] (dovada, sursa [S434]) Conform specificațiilor Gradient, la 8,3 °C unitatea are o capacitate nominală de 2,64 kW, o capacitate maximă de 4,10 kW și un COP de 4,04 la sarcină nominală.
[C422] (dovada, sursa [S434]) La −15 °C, capacitatea de încălzire declarată scade la 2,11 kW, iar COP-ul este 2,06.
[C427] (observatie, sursa [S613]) Protocolul prevede evaluarea capacității livrate pe intervale de temperatură exterioară și calcularea raportului dintre capacitățile la 5 °F și 47 °F.
[C434] (opinie, sursa [S410]) Bryant recomandă dimensionarea pompei în funcție de sarcinile de încălzire și răcire ale locuinței.
[C437] (observatie, sursa [S623]) Modelul calculează sarcinile termice pasive în funcție de geometria clădirii, vreme și ora zilei.
[C438] (opinie, sursa [S415]) Sistemul ar trebui ales după capacitatea de a acoperi sarcina locuinței la temperatura exterioară locală de proiectare și după modul de distribuție a căldurii.
[C440] (opinie, sursa [S415]) Pentru dimensionarea unui sistem care să încălzească întreaga locuință, ghidul recomandă calcularea sarcinii pentru fiecare cameră și precizarea unității interioare care o deservește.
[C448] (opinie, sursa [S503]) Locuințele mari sau cu o compartimentare complexă pot necesita mai multe unități ori un sistem hibrid.
[C449] (observatie, sursa [S455]) Cumpărătorul relatează că specificațiile privind puterea termică la frig sunt greu de găsit în fișele tehnice ale mărcilor consultate.
[C450] (opinie, sursa [S454]) Comentatorul consideră că dimensionarea influențează semnificativ eficiența, performanța, confortul și costul instalării.
[C451] (opinie, sursa [S454]) Comentatorul recomandă evitarea dimensionării pompei prin simpla copiere a capacității nominale înscrise pe echipamentul existent pe gaz.
[C463] (opinie, sursa [S476]) Autorul atribuie anvelopei termoizolante a locuinței un rol important în scăderea temperaturii interioare.

## outdoor temperatures
[C197] (observatie, sursa [S542]) Extragerea căldurii din aerul exterior devine mai dificilă pe măsură ce temperatura scade.
[C200] (observatie, sursa [S403]) Testele de laborator au inclus temperaturi exterioare între −15°F și −25°F, în trepte de 5°F.
[C216] (observatie, sursa [S660]) COP-ul în încălzire scade la temperaturi exterioare joase din cauza diferenței mari de temperatură dintre sursa de căldură și mediul încălzit.
[C224] (dovada, sursa [S422]) Graficul studiului indică un COP de circa 1 pentru încălzirea apei când temperatura exterioară scade sub −20°C.
[C225] (dovada, sursa [S422]) Pentru sistemul de încălzire a apei analizat, COP-ul poate ajunge la 3 la o temperatură exterioară de 15°C.
[C229] (observatie, sursa [S507]) În Lituania, temperaturile diurne din ianuarie sunt de obicei în jur de −5°C și pot ajunge pentru scurt timp în jur de −20°C.
[C235] (observatie, sursa [S569]) Ghidul descrie scăderea capacității și a COP-ului odată cu scăderea temperaturii exterioare.
[C238] (opinie, sursa [S578]) NEEP consideră că indicatorii mai vechi de eficiență descriu insuficient comportamentul echipamentului la temperaturi joase.
[C240] (observatie, sursa [S511]) Articolul afirmă că majoritatea modelelor pentru climă rece rămân eficiente până la −15°F.
[C244] (observatie, sursa [S580]) HSPF2 reprezintă o medie pentru un climat moderat de referință, fără puncte de testare sub 17°F.
[C248] (observatie, sursa [S581]) Lista NEEP indică temperatura exterioară minimă catalogată pentru fiecare model.
[C251] (observatie, sursa [S414]) Capacitatea de încălzire și eficiența tind să scadă odată cu temperatura exterioară.
[C257] (dovada, sursa [S539]) Potrivit articolului, testele DOE au inclus 23 de amplasamente, iar echipamentele au funcționat până la −15°F cu respectarea cerințelor de eficiență.
[C261] (observatie, sursa [S510]) RMI afirmă că unele modele performante funcționează bine la temperaturi mult sub −10°F.
[C282] (observatie, sursa [S521]) Pentru șase unități, monitorizarea a continuat în iarna 2022–2023 pentru a obține mai multe date la temperaturi joase.
[C286] (observatie, sursa [S411]) Articolul arată că eficiența exprimată prin COP scade odată cu temperatura exterioară.
[C288] (dovada, sursa [S522]) Potrivit datelor atribuite de articol NEEP și AHRI, unele modele de vârf pot furniza căldură utilă până la −22°F.
[C291] (observatie, sursa [S570]) Ghidul susține că eficiența unităților standard scade sub 25–30°F, deși acestea continuă să funcționeze.
[C294] (observatie, sursa [S618]) În locuința studiată, sistemul de încălzire trebuie să funcționeze integral sau parțial în cea mai mare parte a anului.
[C300] (observatie, sursa [S595]) Ghidul afirmă că modelele de vârf pot furniza căldură până la temperaturi între −13°F și −23°F, cu eficiență mai scăzută în frig extrem.
[C318] (observatie, sursa [S517]) Articolul plasează aproximativ între 30°F și 40°F pragul sub care pompele standard își pierd din eficiență, în funcție de model și de cantitatea de agent frigorific.
[C324] (opinie, sursa [S610]) Autorul consideră necesare datele de performanță pe o gamă largă de temperaturi pentru dimensionare și selecție, mai ales când pompa acoperă întreaga sarcină de încălzire și răcire.
[C327] (opinie, sursa [S577]) Articolul recomandă alegerea echipamentului pe baza temperaturii exterioare locale de proiectare.
[C334] (observatie, sursa [S416]) Temperatura exterioară minimă de funcționare variază în funcție de model și trebuie identificată în specificațiile acestuia.
[C338] (dovada, sursa [S596]) În scenariul analizat, aproximativ 53% din necesarul de încălzire apare între pragul de 5°F pentru pompa de climat rece și pragul de comutare de 35°F pentru pompa standard.
[C341] (observatie, sursa [S563]) Articolul relatează că modelele recente pentru climat rece pot funcționa la temperaturi mult mai joase decât modelele mai vechi, care funcționau în general cel mai bine peste 40°F.
[C348] (observatie, sursa [S589]) DOE identifică performanța la 5°F și mai jos, dificultățile de instalare și impactul asupra rețelei ca bariere în calea adoptării.
[C357] (observatie, sursa [S543]) Ghidul indică pentru pompele aer-sursă moderne destinate climatelor reci temperaturi minime de încălzire eficientă între −5°F și −13°F.
[C359] (observatie, sursa [S468]) Articolul afirmă că unele modele pot furniza căldură la temperaturi exterioare de până la −22°F.
[C363] (observatie, sursa [S600]) Certificarea ENERGY STAR pentru climat rece cere verificarea performanței de către o terță parte, cu testare până la 5°F.
[C370] (dovada, sursa [S579]) Conform producătorului, prototipul său a funcționat la −23°F în contextul programului DOE.
[C379] (dovada, sursa [S533]) Programul de testare raportat a însumat aproape 18.000 de ore în locuințe din șase state și a inclus temperaturi de −21°F.
[C381] (observatie, sursa [S526]) Testele de înghețare au durat între 8 și 12 ore, cu temperatură exterioară constantă, umiditate ridicată și funcționare la capacitate minimă sau maximă.
[C394] (observatie, sursa [S506]) Unele modele de fereastră mai ieftine nu au evaluări de eficiență și nu funcționează la temperaturi exterioare foarte scăzute.
[C396] (dovada, sursa [S494]) O altă unitate a menținut temperatura setată până la aproximativ −23 °C fără aport auxiliar, iar la temperaturi mai joase pompa a continuat să funcționeze cu aport suplimentar.
[C415] (observatie, sursa [S572]) Procedura de verificare la 5 °F cere confirmarea performanței cu comenzile proprii ale echipamentului, în modul în care ar funcționa într-o locuință.
[C417] (observatie, sursa [S601]) Carrier afirmă că unele dintre modelele sale pot funcționa până la −22 °F (−30 °C).
[C428] (observatie, sursa [S613]) Echipa intenționează să urmărească capacitatea de încălzire pe toată plaja de funcționare, inclusiv la −15 °F și sub acest prag unde este cazul.
[C429] (observatie, sursa [S613]) Protocolul urmărește temperatura exterioară la care pornește prima dată încălzirea auxiliară.
[C435] (observatie, sursa [S623]) Simulatorul folosește pași de 20 de minute și poate modela până la un an cu datele meteorologice disponibile.
[C444] (dovada, sursa [S666]) Sistemul cu absorbție a depășit 100% eficiență de utilizare a gazului în încălzire doar de la −1,5 °C în sus.
[C455] (observatie, sursa [S700]) În instalația sa complet electrică, utilizatorul raportează că rezistența auxiliară intră în funcțiune sub aproximativ 0 °F.
[C458] (observatie, sursa [S558]) Analiza a acoperit temperaturi exterioare de la −10 la 10 °C, umidități relative de la 40% la 90% și temperaturi de preîncălzire de la 3 la 15 °C.
[C464] (observatie, sursa [S459]) Comentatorul indică pentru propriul sistem un COP de 3,4 la 47 de grade și de 2,4 la 17 grade.
[C466] (observatie, sursa [S427]) Pe vreme rece și umedă se poate forma brumă pe serpentina exterioară chiar și când aerul exterior este peste punctul de îngheț.
[C472] (observatie, sursa [S461]) Solicitantul caută un sistem cu patru zone pentru o locație ASHRAE 6a, cu o temperatură exterioară de proiectare pentru încălzire de −23,7 °C.
