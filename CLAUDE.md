# CLAUDE.md — Whyforia ep. 008 (GTA 6 și viața care trece)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Subiect (proprietarul, 18 dec 2026, 12:08) | direct pe GTA 6 și cum îți ruinează viața, **fix pe modelul TikTok-ului trimis** (o viață întreagă, 2026 → 2074, „one more mission”) |
| Research | `research/ep008-topic.md` (citirea 1: 18 dec, 12:10; citirea 2 a vitezei: de făcut) |
| Drepturi | fără imagini din joc, fără logo-ul GTA VI, fără Jason/Lucia/Vice City desenate; jocul = ecran generic; „GTA 6” doar ca nume în titlu/text |
| Thumbnail (proprietarul, 18 dec 2026, 12:46) | **„GTA 6 CHANGES YOU”** — trei panouri 24 → 50 → 80 (fețe `face08`), un controller mare în spatele lor, săgeți bloc aliniate cu vârstele (`thumbnails/make_ep008_ages.py`, `GTA_TEXT=2`; `thumbnails/final/ep008_thumb_final_gta6_changes_you.png`) |
| Titlu (ales de proprietar, 18 dec 2026, 13:05) | **GTA 6 Ruined His Life** |
| Reguli de grafică (proprietarul, 13:05, obligatorii) | mâinile stau pe lângă corp dacă scena nu cere un gest; obiectele stau corect în mâini; orice TV/ecran are ceva pe el; bebelușul ținut natural în brațe/în marsupiu/în spate; nimic plutind degeaba în aer; fiecare scenă analizată în detaliu (vezi `whyforia-core` CLAUDE.md, 18 dec) |
| Acord | 18 dec 2026, 12:16: proprietarul a creat repo-ul, „ai toate drepturile din partea mea” |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-18 | Repo pornit din uneltele ep. 007 (motor, kit02/kit27, voce, mix, workflow-uri); research de cerere copiat din `whyforia-core/research/gta6-topic-2026-12-18.md` |
| 2026-12-18 | Research de thumbnail (ce se apasă acum pe „gta 6 ruin/addiction”): un om cu controller în camera plină de gunoaie (Dez2fly 235k), lipit de canapea cu controller-ul (444k), un cuvânt uriaș („ADDICTED” 252k) sau un citat scurt (2,6M); paletă apus/neon. 3 schițe `thumbnails/make_ep008_sketch.py`: A „“ONE MORE MISSION.”” (Dan bătrân), B „2026 / 2074”, C „ADDICTED SINCE 2026.”; titluri propuse, de ales de proprietar |
| 2026-12-18 | Proprietarul (12:22–12:25): îi place varianta 24 → 50 → 80, dar părul și fețele „arată urât”: fețele trebuie lucrate atent, să arate cu adevărat tânăr / vârstă mijlocie / bătrân. Personaj nou, desenat din față: `graphics/motion/face08.py` (bust cu urechi, nas, ochi cu iris și pleoape, sprâncene, gură cu buze; 24: păr des, obraji plini; 50: tâmple grizonate și retrase, barbă nerasă, cute nazo-labiale, pungi sub ochi; 80: chelie cu păr alb pe laterale, ochelari, riduri, fălci lăsate, pete de vârstă). Thumbnail `thumbnails/make_ep008_ages.py` |
| 2026-12-18 | Thumbnail final ales (12:46) după iterații: controller unic în spatele personajelor, sus; săgețile pe linia vârstelor; textul „GTA 6” doar ca nume, cu fontul nostru |
| 2026-12-18 | Proprietarul (12:46): **fără cifre, doar o poveste pornind de la TikTok**. Script v1 `episodes/008-gta6.md`: Dan 24 → 80 (2026–2082), lansarea GTA 6, Maya pleacă (2028), Sam, tatăl (pescuitul, moartea), mama (tava de la ușă), serverele se închid la 80 de ani, apoi trezirea în noaptea lansării: lasă controller-ul jos („Yeah. I'm coming.”). 92 de replici, ~1.230 de cuvinte; personaje cu voci proprii (Maya, mama, tata, Sam, Dan la trei vârste) |
| 2026-12-18 | **Script v2** (proprietarul, 12:50: Dan trebuie să treacă printr-o etapă în care nu-și vede copilul crescând, din cauza GTA 6): Maya rămâne, se naște Leo (2028); Dan ratează primii pași, prima zi de școală, mingea pe scări, serbarea (scaun gol), „Can we play together? Just once?” la 14 ani, plecarea la facultate; Maya pleacă după; nunta lui Leo; nepoata pe care n-o cunoaște. 92 de replici, ~1.320 de cuvinte. Vocile v1 (script v1) anulate și repornite |
| 2026-12-18 | **Script v3** (proprietarul, 12:56: toate scenele din v1 rămân, se adaugă povestea cu Leo; plus Maya care cară cumpărăturile singură, în ploaie, cu bebelușul în marsupiu): Sam (ziua lui, poza fiului, mesajul de la 60 de ani), Maya pleacă după ce Leo merge la facultate, Dan se mută la mama lui (tava de la ușă), Maya găsită online la 50, crew-ul fără nume, drona cu mâncare, mama moare, ultima seară pe acoperiș la închiderea serverelor. 132 de replici, ~1.920 de cuvinte (~12–13 min), capitole a–i. Vocile pornite din nou |
| 2026-12-18 | Titlul ales (13:05): **GTA 6 Ruined His Life**. Regulile de grafică repetate de proprietar, trecute și în `whyforia-core` |
| 2026-12-18 | Distribuția nouă `graphics/motion/people08.py` (corp întreg, din față, fețele din thumbnail): Dan 24/30/40/50/60/80, Maya, Maya cu Leo în marsupiu + sacoșe, Leo 1/5/7/14/18/34, Sam, mama, tata; poze: în picioare cu mâinile pe lângă corp, controller, tavă, sacoșe, minge, telefon, salut, bebeluș în brațe, așezat. Foaia: `plans/ep008_cast_sheet.png` (trimisă proprietarului spre aprobare) |
| 2026-12-18 | Distribuția `people08` **aprobată de proprietar** (13:16: „totul pare corect acum”) |
| 2026-12-18 | Proprietarul (13:17): controller-ul era ținut invers → acum e oglindit corect (văzut din față, crucea e sub mâna lui stângă, adică în dreapta ecranului); poze noi cu controller-ul într-o singură mână: `pad_one_up` (la piept) și `pad_one` (pe lângă corp, ținut de un mâner). `plans/ep008_pad_poses.png` |
| 2026-12-18 | Proprietarul (13:19): cu două mâini controller-ul trebuie întors → `pad(flip=True)`: mânerele spre el (sus în imagine), butoanele spre el, mâinile pe mânere |
| 2026-12-18 | Proprietarul (13:25): tot nu-i place cum ține controller-ul cu două mâini, „fii creativ” → `pad_back`: din față vedem SPATELE controller-ului (trăgaci și butoane de umăr sus, bara de lumină în culoarea jocului, degetele încolăcite pe mânere, arătătorii pe trăgaci; degetele mari sunt pe partea cealaltă, ascunse) + `pov_pad`: prim-plan din ochii lui, cu degetele mari pe cruce și pe butoane, pentru cadrele de legătură. `plans/ep008_pad_v4.png` |
| 2026-12-18 | Proprietarul (13:27): pozele cu controller-ul sunt OK acum. **Atenție la încadrare: capul personajelor nu are voie să fie tăiat sus** (în foaia de probă era tăiat) — în video capetele intră întregi în cadru (verificat la fiecare scenă) |
