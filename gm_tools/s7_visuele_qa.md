# S7 visuele QA: `s7_finale.cmpgn` echt in MapTool getest

## STAND NU (12 dec 2026, ronde 5: D2, audit, rondes 9, 11 en 14)

**Save:** `Maptool/campaigns/5e/s7_finale.cmpgn`, md5 `9194706258c870a7a72cd330235b8895` (build 10, stap 1-10).
`--check`: 954 assets, 0 missing, 0 broken. Dezelfde md5 staat in de privé-repo. Server (chris-mainmachine): was offline om 12 dec; sync volgt zodra hij online is (backup eerst).

**D2 opgelost (de blokkade).** Oorzaak: de dobbelsteen-bibliotheek (`Lib:DiceOverlay`) maakte bij een nieuwe naam
een token aan op de computer van de speler. MapTool 1.18.8 op de computer van de GM (die ook de server is) zag dat
token twee keer binnenkomen en gaf bij de eerste keer de foutmelding. Nu vraagt de speler de GM om het token te maken
(nieuwe macro `makePlayerLib`). Getest met 8 namen: Zephyrine, Kord7, Bramwellow (nieuw) en Julia, Tanit, Rivia,
Ursula, Iris. Elke keer: 0 foutmeldingen bij GM en speler, het token `Lib:<naam>` bestaat, chat zegt
"Lib:DiceOverlay - Loaded for <naam>". Schermafdrukken `r5_d2_gm_<naam>.png` en `r5_d2_pl_<naam>.png`.

**Met eigen ogen gezien (12 dec):**
- Mars: `MarsT2`=1, knop `Mars phase 1` toont "Divine Pilum x4 (tuning T2 ON)", geen LR terug na een glippende pal.
  `Divine Pilum` rolt 4 aanvallen. `Lair (T1)` zegt nu welke twee knoppen je dan klikt.
- Yochlol 40/40 HP. Golem-notes HP 178, Myling CR 1/2 (ook in `npcs/*.json`, zodat een nieuwe build het niet terugzet).
- Portaal 1 werkt ook als de PC's niet in de steenring staan (PC's op 20,20 gezet, daarna op de heuvel). Portaal 2 naar K.
- Vercingetorix staat op de Token-laag in J; de speler ziet hem zodra J in beeld is.
- Lore van de vier winches (F2): de speler opent de popup. Nieuwe objecten T2, I1 (alleen Iris, laag 2), B2.
- Onthul-knoppen in het GM-paneel (groep Onthul): alle 8 getest, de speler ziet hoofdmannen, Thusnelda, Janus, Mars.
  Mars-knop verbergt de glabrezu weer.
- Mars-plaatje: marmeren hoofd met helm (was een vrouw met witte hoofddoek), op de kaart en op Handouts.
- Notes die spelers bij hover zien: GM-tekst (CR, HP, AC, DC, audio-paden) weg bij 261 NPC-tokens op alle kaarten,
  verplaatst naar GM Notes. Oude zichtbare "Thusnelda" op Fort Vindula staat nu verborgen.
- Audit §6 (28 punten) en walkthrough §7 in builder-stap 10 (`scripts/maptool/s7_fixes.py`), PC's op level 7.

**Nog open, keuze voor Chris:** strict token ownership (D10); Mars-plaatje goedkeuren (A5); stukje J zichtbaar vanuit
K (D17); stem-macro's tonen spelers "AUDIO: ..." (D16). Portaal 2 zet de PC's nu op vrije vakjes in K (8,17-20 en 7,20), naast de hoofdmannen (7,17 en 7,19):
getest, beide hoofdmannen zichtbaar na `Onthul: hoofdmannen (K)`.

**Niet getest:** zuidkamers lopend (E, D, C, B, A), geluid, strict-modus, Chris' eigen computer.

## Hoe ik test

1. Twee virtuele schermen (Xvfb `:77` GM, `:78` speler, 1920x1080) en voor de laptop-test `:79` op 1366x768.
   MapTool 1.18.8 met software-rendering.
2. Elke MapTool draait in een eigen zandbak met een kopie van de save. De echte save en Chris' MapTool worden niet aangeraakt.
3. Een klein Java-hulpje (`scripts/maptool/qa/QA.java`) draait in MapTool zelf en leest opdrachten uit een bestand:
   kaart kiezen, inzoomen, server starten, verbinden, macro's draaien, tokens tonen, links zoeken, opslaan.
4. Klikken gebeurt met de echte muis (`xdotool`). Het hulpje geeft de plek van elke link in het paneel of de chat,
   zodat ik op de juiste link klik.
5. Elk resultaat is een schermafdruk die ik heb bekeken, of tekst uit de chat of het popup-venster.
6. Scripts in `scripts/maptool/qa/`: `run.sh` (start), `hx.sh` (opdrachten en schermafdruk), `lore_all.sh` (37 lore-popups),
   `iso.sh` (elke S7-macro los, chat van GM en speler apart), `rm_all.sh` (alle macro's in één keer).
   Nodig: `dnf install xorg-x11-server-Xvfb xdotool ImageMagick`. Zet `QA_DIR` op een werkmap.

Let op: de eerste klik in een zwevend MapTool-paneel geeft alleen focus. Klik dan nog een keer.

## Checklist (uit de save zelf)

Bron: `cmpgn_inspect --json`: 7 kaarten, 802 tokens, 65 campagne-macro's, 26 GM-macro's, 37 lore-objecten,
4 lieren, 4 vuurschalen, S7 Tension, 22 monsters/NPC's met eigen macro's op BloodOmenss.

| # | Check | Uitkomst | Bewijs (in `shots/`) |
|---|---|---|---|
| 1 | Laden zonder foutmelding (GM) | PASS (na fix D1) | `r4_gm_00_load.png` |
| 2 | Speler verbindt zonder foutmelding | PASS | `r4_pl_01_connect.png` |
| 3 | Alle 7 kaarten tonen een beeld (GM en speler) | PASS (ronde 2) | `r2_gm_maps.jpg`, `r2_pl_maps.jpg` |
| 4 | Speler ziet bij start alleen K; GM-tokens onzichtbaar | PASS | `r3_pl_02_K.png` |
| 5 | Grote monsters Large/Huge | PASS (ronde 1) | `gm_20_K_s.jpg` |
| 6 | Handouts: rijen, labels, "People we met" | PASS | `r2_pl_21_s.jpg`, `r2_pl_22_s.jpg`, `r2_pl_23_s.jpg` |
| 7 | Handout openen als speler | PASS | `r2_pl_25_s.jpg` |
| 8 | Lore-popup laag 1, alle 37 objecten | PASS: 37/37 juiste titel, tekst en plaatje | `lore_results.txt`, `r3_pl_22_lore.png` |
| 9 | Lore laag 2 verborgen tot de state aan staat | PASS: 27/27 extra tekst alleen met state; 10 objecten hebben geen laag 2 (klopt met het ontwerp) | `lore_results.txt` |
| 10 | Lore-popup als speler op een andere kaart staat | PASS (na fix D14) | `r4_pl_12_D14.png` |
| 11 | Hartslag zichtbaar bij speler, alle fasen | PASS (na fix D8) | `r2_pl_53_hbframes.jpg` |
| 12 | Hartslag uit = weg bij speler | PASS | meting rand-rood 0 |
| 13 | Rood licht uit F (GM aan/uit) | PASS (na fix D9) | `r2_gm_57_F_onoff.jpg` |
| 14 | Rood licht uit F zichtbaar voor speler | PASS | `r2_pl_62_JF_redlight.jpg` |
| 15 | Late speler ziet hartslag direct | PASS | `r3_pl_01_latejoin.png` |
| 16 | Portaal 1: speler ziet heuvel zonder klik | PASS (na fix D6) | `r4_pl_10_portal1.png` |
| 17 | Portaal 2: speler in K | PASS; ziet ook een stuk J (D17) | `r4_pl_11_portal2.png` |
| 18 | Portaal zonder PC's op de kaart | PASS (na fix D12) | GM-chat ronde 3 |
| 19 | Lopen K, J, F (via kolom 15) | PASS (na fix D7) | `r2_pl_60_s.jpg`, `r2_pl_63_s.jpg` |
| 20 | Lopen F en G heen en terug | PASS | `r2_pl_64_s.jpg` |
| 21 | Lopen J naar M | PASS | `r2_pl_67_s.jpg` |
| 22 | Lopen M naar N | PASS (na fix D11) | `r3_pl_11_N.png` |
| 23 | Lopen J, oostgang, I en H | PASS | `r2_pl_73_s.jpg`, `r2_pl_74_s.jpg` |
| 24 | Uit K slepen naar west (3,20) en noord (8,8) | West: PASS, token stopt op 5,20 bij de muur. Noord: token bewoog niet; kan ook een gemiste sleep zijn, dus geen bewijs | `r4_pl_21_leak.png` |
| 25 | Lopen naar de zuidkamers (E, D, C, B, A) | **NIET GETEST** (tot gang 20,29 onder F) | `r2_pl_75_s.jpg` |
| 26 | Ritual-paneel alleen bij GM | PASS | ronde 1 |
| 27 | Speler typt zelf de GM-macro's | PASS: "GM only." en "S7 ritual panel: GM only." | `r3_pl_40_gmlink.png` |
| 28 | Paneel leesbaar | PASS (na fix D3) | `r2_gm_31_panel.png` |
| 29 | Geen lege chatregel naar spelers | PASS (na fix D4) | spelerchat leeg |
| 30 | Tension 7x +1 snel: stopt op 6; 8x -1: stopt op 0 | PASS | chat |
| 31 | Sabotage 4 vinkjes: "spelers kiezen 3"; H+M samen max -2 | PASS | `r2_gm_81_panel.png` |
| 32 | Sabotage "apply now" twee keer | PASS (na fix D13): de link verdwijnt na de eerste klik ("applied; Tension reset clears this"); een tweede aanroep geeft een melding en trekt niets af | chat ronde 3 |
| 33 | Na sabotage zien spelers de nieuwe Tension | PASS: speler kreeg "Tension: 2 / 6" | chat ronde 4 |
| 34 | Ritual step next/back | PASS: stopt op stap 3 en op "not started" | chat ronde 3 |
| 35 | Sun-Path reset, gaven doorstrepen en reset, nachtmodus aan/uit, preview aan/dicht | PASS | `r3_gm_30_gifts.png`, `r3_gm_3233.jpg` |
| 36 | Monsteraanvallen: GM getallen, speler alleen de zin | PASS | `gm_70_s.jpg`, `pl_70_s.jpg` |
| 37 | Alle 99 eigen S7-macro's op BloodOmenss los gedraaid | PASS voor 98: geen foutmelding, geen getallen bij speler (alleen tokennaam en "30 ft"). Zombie "Undead Fortitude" vraagt invoer; mijn hulpje sluit dat venster, daardoor een fout: met de hand niet getest. Halo-macro's (Aderloper, Vercingetorix) geven geen chat; de halo zelf niet bekeken. Zie D16 | `iso_results.txt` |
| 38 | Initiatief: speler ziet geen verborgen NPC's | PASS (ronde 1) | `pl_72_s.jpg`, `gm_72_s.jpg` |
| 39 | Opslaan en opnieuw openen | PASS: alles bewaard, geen foutmelding | `r2_sv_01_reopen.png` |
| 40 | Scherm 1366x768: paneel en lore-popup | PASS: alles past, Close-knop bereikbaar | `r4_lo_01_panel.png`, `r4_lo_02_lore.png` |
| 41 | Strict token ownership | **NIET GETEST** | |

Over de macro's: Simple5e-knoppen met een invoervenster (Take Damage, Undead Fortitude) gaven in de automatische run
een fout, omdat mijn hulpje het venster dichtklikt. Dat zegt niets over echt gebruik; met de hand niet nagelopen.

## Fouten

| ID | Wat was er mis | Ernst | Bewijs | Status |
|---|---|---|---|---|
| D1 | Foutmelding "Unknown Lib: token ShadowOfMars" bij laden en bij elke speler | HOOG | `r2_gm_00_onInit_LibShadowOfMars_error.png` | OPGELOST, gezien in ronde 2, 3 en 4 |
| D2 | Foutvenster "LibraryNotValidException" bij de GM als een speler met een **nieuwe** naam verbindt | LAAG | `r3_gm_03_D2.png` | BUITEN SCOPE: komt uit Melek's framework. Oplossing: vaste spelernamen (Julia gaf geen venster, `r3_gm_20_s.jpg`) |
| D3 | Links in het ritual-paneel onleesbaar | MIDDEL | `gm_76_s` | OPGELOST |
| D4 | Lege regel "S7 Tension:" naar spelers | LAAG | | OPGELOST |
| D5 | Token Thusnelda toont een man met baard | Chris | `thus_img` | OPEN: keuze Chris |
| D6 | Na portaal 1 zag de speler zwart tot hij een token aanklikte | MIDDEL | `r3_pl_0304.jpg` | OPGELOST en gezien: `r4_pl_10_portal1.png` |
| D7 | Spelers konden K-J en J-F niet door (deurtokens hadden eigen muur) | HOOG | `pl_33/34/36` | OPGELOST |
| D8 | Hartslag-overlay onzichtbaar | HOOG | `pl_85_s` | OPGELOST |
| D9 | Rood licht uit F nauwelijks te zien | MIDDEL | `pl_86_cmp` | OPGELOST |
| D10 | Strict ownership uit: speler ziet monsterstats bij hover en kan handouts verslepen | Chris | `r2_pl_24_s.jpg` | OPEN: keuze Chris |
| D11 | N onbereikbaar: muurstukjes dwars in de gang M-N | HOOG | `r2_pl_69_s.jpg` | OPGELOST, `r3_pl_11_N.png` |
| D12 | Portaal zonder PC's: lege melding en toch beeld omgezet | LAAG | | OPGELOST |
| D13 | "apply now" twee keer trok twee keer af | MIDDEL | | OPGELOST |
| D14 | Lore-link faalde als speler op een andere kaart stond | MIDDEL | `r3_pl_21_s.jpg` | OPGELOST en gezien: `r4_pl_12_D14.png` |
| D15 | Kamerlinks K J F I H M N B in het paneel zijn klein en staan dicht op elkaar | LAAG | `r4_lo_01_panel.png` | NIET GEFIXT: cosmetisch, klikbaar op 1366x768 (schermafdruk). Fix kost een nieuwe build; vraag 5 voor Chris |
| D16 | Stem-macro's (Mars, Vercingetorix, Wraith, Glabrezu) tonen spelers "AUDIO: audio/clips/...mp3" | LAAG | `iso_results.txt` | OPEN: zo ontworpen in `link_token_audio.py`; keuze Chris |
| D17 | Vanuit K zien spelers door de opening bij het botten-gordijn een wig van J (portaal en lopen leggen zicht bloot) | Chris | `r4_pl_11_portal2.png` | OPEN: dicht te maken met een zichtmuur (VBL) op het gordijn; lopen blijft dan kunnen |

## Vragen voor Chris

1. Strict token ownership aan of uit? Aan: spelers zien geen monsterstats en kunnen handouts niet slepen, maar elke PC
   moet dan een eigenaar krijgen.
2. Ander plaatje voor Thusnelda?
3. Moet J verborgen blijven tot de spelers door het botten-gordijn gaan?
4. Mag de regel "AUDIO: ...mp3" weg bij de spelers, zodat alleen de gesproken zin blijft?
5. Moeten de kamerlinks in het paneel groter (D15)?
