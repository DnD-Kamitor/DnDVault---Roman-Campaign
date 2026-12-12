---
title: "Sessie 7, zondag 13 dec 2026: het avondboek"
lang: nl
---

# Sessie 7: het avondboek (de finale)

> **Eén bron aan tafel.** Dit boek vervangt aan tafel alle andere S7-documenten (plan, audits, bogen, kamers, build-log).
> Waar die elkaar tegenspreken, staat hier één keuze; de lijst achterin (deel C) zegt welke en waarom.
> Bij twijfel wint `CAMPAIGN_LOG.md` (de GM-besluiten van 10 en 11 dec). Opgesteld 11 dec 2026, bijgewerkt 12 dec
> (controleronde 12: spiekbrief bovenaan, tijden gelijkgetrokken, knoppen volgens de save van 12 dec, fragmenten in deel F).
> Keuzes met **(check met GM)** zijn voorstellen: Chris beslist.

**Wat vaststaat (log, 10 en 11 dec):** laatste sessie. De groep heeft al gekozen: de speer wordt **vernietigd**. Er is
één einde, in drie graden (Schoon, Duur, Bijna mislukt). Corruptie staat bij iedereen op 0. De kerker is de tempel van
de oorlogsgod (voor Rome heet hij Mars), Janus staat alleen op de drempel. De kerker is grotendeels leeg: geen gevechten
buiten J en F. Aan tafel: Iris, Julia Jana, Tanit, Rivia, Ursula (Brian speelt niet). Level 7.

**Server starten:** File > Start Server. Het vinkje **Strict token ownership** moet aan staan (sinds 12 dec standaard aan in je instellingen). Zonder dat vinkje zien spelers bij hover HP/AC van NPC's en kunnen ze NPC's slepen.

**Spelers één voor één laten verbinden** (opstarttest 13 dec): verbinden er twee tegelijk, dan kreeg de laatste een venster
*An unexpected error has occurred* (NullPointerException, "zone is null"; zat ook al in de save van vóór 13 dec). Wacht tot *"Naam has connected"* in de chat
staat voor de volgende verbindt. Komt het venster toch: speler klikt **Close** en verbindt zo nodig opnieuw (alleen verbonden: geen fout).
Klik in het **S7 Ritual**-paneel eerst één keer op de titel van het paneel; de eerste klik op een link werd in de test soms gemist.

**MapTool:** open `s7_finale.cmpgn` (niet `15nov`, niet `3nov`). GM-knop **S7 Ritual panel** opent het paneel met
hartslag, Spanning, sabotage, ritueelstap, gaven, portal en "Show players room". Knopnamen in dit boek staan er letterlijk. Let op: **Show players room** verschuift alleen het beeld van de spelers; fog open je met de hand.

---

## 0. Spiekbrief: de hele avond op één blad {#spiek}

> Lees dit blad vóór je begint. Aan tafel: kijk hier eerst, klik dan door naar de scène (de links springen erheen).
> Tijden zijn **tafeltijd** (0:00 = het eerste voorleesstuk). Knopnamen staan er letterlijk zoals in MapTool.

### Tijdplan en knoppen per scène {#tijdplan}

| Tijd | Scène | MapTool (kaart · knoppen) | Moet erin |
|---|----|---------|----|
| 0:00-0:10 | [0 Ontwaken](#s0) | Fort Vindula · gaven-kaartjes op tafel | 5 gaven uitdelen |
| 0:10-0:45 | [1 Zuidelijke Gaard](#s1) | Fort Vindula · Thusnelda `Ritual clock: start (2 rounds, village hostile)`, dan `Ritual clock: next round` · paneel Portal `South Grove → skull hill` | Thusnelda doorzien of ontsnappen |
| 0:45-1:00 | [2 Botbrug](#s2) | Fort Vindula, de heuvel · Draw tools, Line (bliksem) · paneel Portal `skull hill → K` | één worp per speler, één bliksem |
| 1:00-1:25 | [3 K, Ossuarium](#s3) | BloodOmenss · paneel Show players room `K` · Heartbeat `0 slow`, na K `1 fast` | biecht of OTHALAN |
| 1:15 | **beslis over I** | | achter? I schrappen |
| (1:20-1:30) | [4 I, Bloedgroei](#s4) (optioneel) | Show players room `I` | pilaar verbranden |
| 1:25-1:40 | [Pauze](#pauze) (met I: 1:30-1:40) | | short rest in K |
| **1:40-2:20** | [5 J, Vercingetorix](#s5) | Show players room `J` · Vercingetorix `Champion's Duel`, `Dread Spatha (×3 Multiattack)` (één klik = één aanval) · vuurschalen `Light the bowl` · na zijn dood Heartbeat `2 double` | duel, Zonnepad, laatste minuut |
| 2:20-2:30 | [6 Janus, F, Mars](#s6) | Heartbeat `3 silence` · Janus `Voice: Threshold of Janus` · Show players room `F`, Heartbeat `2 double` | Janus' vraag |
| **2:30-3:15** | [7 Ritueel](#s7) | Mars `Mars phase 1: chains loose` · paneel Tension, Sabotage `apply now`, Ritual step `next` · winches `Lock chain` | 3 stappen, één per ronde |
| **3:15-3:45** | [8 Speer breekt, epiloog](#s8) | Heartbeat `off` | graad, prijs, een jaar later |

**Harde checkpoints** ([A1](#a1)): **1:40** scène 5 begint (in J, iemand spreekt Vercingetorix aan) · **2:30** initiatief in F · **3:15** speer gebroken (anders "Enough", [A4.1](#a4)).

**Onthullen** (ronde 14, getest 12 dec): alle NPC's staan verborgen op de GM-laag. Eén klik in het **GM-paneel**, groep
**Onthul** (de knop zet het token op de Token-laag en zichtbaar; de speler zag het meteen):
`Onthul: Thusnelda 1 (Gaard)` bij aankomst in de Gaard · `Onthul: golems 3+4 (klok 0)` · `Onthul: 2 naga's (brug)` ·
`Onthul: hoofdmannen (K)` bij binnenkomst in K · `Onthul: Thusnelda in K (kwam mee)` · Vercingetorix staat al zichtbaar
in J (ronde 9) · `Onthul: Janus (drempel)` · `Onthul: Glabrezu (koopje)` · `Onthul: Mars (verbergt Glabrezu)` als hij
uit het licht stapt. Zien spelers zwart: **Show players room** schuift alleen het beeld, fog open je met de hand
(Expose). Lees gewoon voor; het token is bijzaak.

**Schrapvolgorde** ([A2](#a2)): lore-clips en ○-momenten → I → koopje → Gaard 10 min → brug 5 min → duel weg →
Janus één regel → "een jaar later" één regel. **Nooit schrappen:** Janus' vraag, ritueel, laatste minuut van
Vercingetorix, ●-momenten in F, epiloog.

### Wie krijgt welk moment {#momenten}

● = groot moment (niet schrappen) · ○ = klein (eerst schrappen). Fragmenttekst: [deel F](#fragmenten).

| Tijd | Wie | Waar en wat | Fragment |
|--|---|------|---|
| 0:00 | iedereen | gave (kaartje) | |
| 0:10 | Iris, Ursula | Iris' visioen helpt doorzien; Ursula grijpt Thusnelda | |
| 0:45 | Ursula | "spread out" op de brug | |
| 1:00 | Tanit ● | belofte aan de hoofdmannen (K) | T-2 als de streep valt |
| 1:00 | Iris ○ · Rivia ○ · Ursula ○ | beenfiguurtjes · OTHALAN in de nis · TIWAZ | I-2 |
| 1:40-2:05 | **Ursula ●** | het duel en de genadeklap | U-2 (alleen als ze haar naam gaf) |
| ≈ 2:10 | **Tanit ●** | de as drijft naar het oosten: zeggen, zachter, of alleen aan Ursula | T-1 |
| ≈ 2:10 | Iris ○ · Ursula ○ | Carthaagse steen · ever-standaard aan de wand van J | I-1 · U-1 |
| ≈ 2:15 | **Rivia ●** | hand op de box: zelf openen / koopje / dicht | R-1 |
| 2:20 | **Julia Jana ●** | Janus-munt op de drempel | J-1 |
| 2:30 | **Rivia ●** | gebarsten pal op een winch (stap 1) | R-2 |
| ≈ 2:40 | **Iris ●** | waarheid in plaats van bloed (stap 2) | |
| stap 3 | **Julia Jana ●** | de deur van de zetel | J-2 |
| 3:15 | iedereen | "een jaar later", burgerschap per PC | |

### DC's op één plek {#dcs}

| Scène | Worp |
|-|--------|
| 1 Gaard | doorzien Religion/History of Arcana DC 14 · overtuigen met bewijs Persuasion DC 14 (voordeel), alleen woorden DC 18 · vastpakken Athletics DC 13 · ontsnappen Athletics/Acrobatics DC 13, sleper DC 15 · Slam 3d8+6 |
| 2 Brug | Acrobatics DC 12 · Athletics DC 12 · Perception DC 13 · Arcana/Religion DC 13 (voordeel op de save) · bliksem 8d6, DC 12 Dex half · uitglijden 3d6 zuur |
| 3 K | biecht Religion/Persuasion DC 14 · botgordijn DC 12 Wis · runen History DC 13 |
| Zijkamers | box daar Con DC 14 · pijlplaat C1 DC 15 Dex of 3d6 · naald N2 DC 12 Con of 2d6 |
| 4 I | pilaar: vuur of radiant, geen worp · anders AC 10, 30 HP |
| 5 J | Zonnepad hint Investigation DC 13 · duel: hij +9, 1d8+5 + 2d8 necrotic · Fear Aura DC 15 Wis (alleen vol gevecht) |
| 6 Janus | soft lock vóór zijn dood DC 15 Wis |
| 7 Ritueel | kettingen DC 13 · bloed DC 14 (+2 met amber OTHALAN) · speer AC 10 of DC 15 Str · War Cry DC 18 Wis · Ursula één keer DC 14 Wis |
| 8 Naar boven | Duur DC 12 (2d6) · Bijna mislukt DC 15 (4d6) · Bijna: iedereen DC 14 Wis of +1 corruptie |

### Spanning, gaven en Mars in het kort {#kort}

- **Spanning** ([details](#spanning)): start +1 per bron (speer op de stenen · koopje aangenomen · speer en bijl nog
  samen bij initiatief), dan sabotage (max −2). **+1** per mislukte ritueelworp · **+1** eerste keer dat een PC door
  Mars naar 0 gaat · **+1** per volle ronde na stap 2 zonder iemand in de zetel.
  **0-1 Schoon · 2-3 Duur · 4+ Bijna mislukt · 6 = de zetel sluit** ([A4.3](#a4)).
- **Gaven:** één herrol per PC, tegen Mars of de speer. Knop op token S7 Tension (`Gift: Feather (Iris)` enz.) of het paneel.
- **Mars:** AC 22, **16** zodra 4 kettingen vast · fase 1/2/3 = **4**/2/1 Pilum (fase 1: 4 met tuning T2, standaard
  aan; zie [Mars](#mars)) · nooit meer dan 2 aanvallen per PC per ronde · nooit op wie neer ligt of in de zetel zit.
- **Eén ritueelstap per ronde.** Stap te vroeg: actie weg, geen Spanning.

### Als ... dan (snel opzoeken) {#index}

| Als | Ga naar |
|-----|----|
| het 3:15 is en de speer is nog heel | [A4.1 "Enough"](#a4) |
| iedereen neer ligt | [A4.2](#a4) |
| Spanning 6 bereikt | [A4.3 en A4.4](#a4) |
| een PC de derde death save mist | [A4.5](#a4) |
| ze terug naar het noorden willen | [A4.6](#a4) |
| Mars op 0 HP staat | [A4.7](#a4) |
| de box opengaat (wanneer dan ook) | [A3 Ursula's vloek](#a3) · [box in F](#s6) |
| ze niet naar de Gaard gaan | [scène 1](#s1) |
| ze Thusnelda slapen of betoveren | [scène 1](#s1) |
| ze een naga aanvallen | [scène 2](#s2) |
| ze de verkeerde nis kiezen, of de hoofdmannen weg zijn | [scène 3](#s3) |
| ze de hoofdmannen aanvallen | [scène 3](#s3) |
| de groep splitst | [A3](#a3) |
| ze een zijkamer in gaan | [Zijkamers](#zijkamers) |
| I is overgeslagen | [scène 4](#s4): niets, geen yochlol |
| niemand Vercingetorix wil doden | [scène 5, "Wil niemand"](#s5) |
| ze weigeren met hem te praten | [scène 5, volledig gevecht](#s5) |
| iemand het duel breekt | [scène 5](#s5) |
| ze Vercingetorix willen meenemen | [scène 5](#s5) |
| iemand F in wil vóór zijn dood | [scène 6, zachte grendel](#s6) |
| ze Janus aanvallen | [scène 6](#s6) |
| de glabrezu zijn koopje doet | [scène 6](#s6) |
| iemand een stap te vroeg doet, de speer te vroeg wil breken, of niemand gaat zitten | [scène 7](#s7) · [Spanning](#spanning) |
| de speer om 3:15 niet in F is | [A4.1](#a4) |
| er een pal glipt (T1) | [Mars, tuning](#mars) |
| je wilt weten wie Mars aanvalt | [Mars, doelkeuze](#mars) |
| iemand Tiny Hut of een summon gebruikt | [Mars, spreuken](#mars) |
| je twijfelt over een regel uit een ander document | [deel C](#c) |
| je een fragment wilt voorlezen | [deel F](#fragmenten) |
| een speler er niet is (of vroeg weg moet) | [A3, ontbreekt er een speler](#a3) |
| jij het overzicht kwijt bent | [A3, "Mars waits"](#a3) · [elke ronde in F](#spanning) |
| spelers een NPC-token niet zien, of alleen zwart | [Onthullen](#tijdplan) |
| iemand een slimme spreuk probeert (Banishment, Polymorph, Augury, Speak with Dead, vliegen, Zone of Truth ...) | [A7 snelkaart](#a7) |
| ze lang willen rusten, of nog een short rest na J | [Pauze](#pauze) |
| iemand met Mars wil onderhandelen, of de speer wil houden | [A7](#a7) |
| iemand een ander in de zetel wil laten zitten (charm, Suggestion, dier) | [A7](#a7) · [scène 7](#s7) |
| twee mensen tegelijk willen gaan zitten | [scène 7](#s7) |
| de PC in de zetel bij "een jaar later" | [scène 8](#s8) |

---

## A. Bovenaan: tijd, schrappen, vangnetten

### A1. Drie checkpoints (hard) {#a1}

| Tafeltijd | Moet gebeurd zijn | Zo niet |
|---|---|---|
| **1:40** | Pauze voorbij, **scène 5 begint** (iemand spreekt Vercingetorix aan of loopt naar de baar) | Pauze korter (10 min). Zijkamers: één zin per kamer (A2, stap 0). Duel op 2 rondes. |
| **2:30** | **Initiatief in F** | Glabrezu weg, Janus in één regel. |
| **3:15** | **De speer is gebroken** | Vangnet "Enough" (A4, punt 1). Geen discussie, direct doen. |

Tussenstappen (zacht, telkens uiterlijk), met wat je dan schrapt (ronde 9: elke schrap op het vroegste moment waarop
hij nog iets doet): 0:45 uit de Zuidelijke Gaard (zo niet: nu de 10-min-versie) · 1:00 over de brug, in K (zo niet:
brug in één worp per speler) · 1:15 beslissen over I (nog niet klaar in K: I vervalt) · 1:25 pauze begint (met I:
1:30) · 2:20 uit J, bij Janus (zo niet: hij knielt bij de volgende treffer, ook in een volledig gevecht; ○-momenten
aan de wanden weg) · 3:25 epiloog begonnen.

### A2. Schrapvolgorde bij uitloop (in deze volgorde) {#a2}

0. Lore-extra's (de clips) en de ○-momenten aan de wanden van J (Iris' buit, Ursula's ever-standaard).
   Zijkamers die de spelers toch willen zien: één zin en één object per kamer, geen clip.
1. Kamer I (Bloedgroei).
2. Het Glabrezu-koopje (vervalt toch al als Rivia de box in J opent).
3. Zuidelijke Gaard naar 10 minuten (de 10-min-versie, zie scène 1).
4. Botbrug naar 5 minuten (één worp per speler, één bliksem).
5. Vercingetorix knielt zonder duel (zon-geraakt wapen laten zien, belofte, klaar). Hij knielt **voor Ursula**; zij
   geeft de zon-slag (START_HIER 11). Zo houdt ze haar moment.
6. Janus in één regel (zijn vraag, iemand antwoordt, door).
7. "Een jaar later": één regel per speler.

**Nooit schrappen:** Janus' vraag, het ritueel, de laatste minuut van Vercingetorix, de ●-momenten in F, de epiloog.

### A3. Vaste regels voor de hele avond {#a3}

- **Gaven** (op tafel als kaartje): veer (Iris), sleutel (Julia Jana), spijker (Rivia), korst brood (Tanit),
  schakel (Ursula). Elk: **één keer een reddingsworp tegen Mars of de speer opnieuw gooien.**
  MapTool: op token **S7 Tension**, groep Gifts: `Gift: Feather (Iris)` enz. (tweede klik zegt "already spent"), of
  in het paneel bij **Gifts**.
- **Mars valt één PC hooguit 2 keer per ronde aan** (Multiattack en legendary samen).
- **Eén ritueelstap per ronde.** De volgende stap kan pas de ronde daarna beginnen. Het ritueel duurt dus minstens
  3 rondes.
- **Ursula's vloek: één keer DC 14 Wis**, op het moment dat de box opengaat (de schakel mag herrollen). Mislukt:
  1 beurt razernij. Daarna geen nieuwe saves per treffer. In razernij valt ze altijd Mars aan als hij in zicht is.
- **Box binnen 30 ft:** nadeel op kalmerende Persuasion (Religion niet), +2 Intimidation, ondoden voelen de groep
  van verder weg.
- **Ares-bloed (Iris):** alleen voordeel op Cha als Iris Mars toespreekt. Het oude nadeel vervalt. (check met GM)
- **Regels 2014** (DMG 2014, de DC's zijn daarop gebouwd), tenzij Chris anders zegt (zie deel D).
- **"Mars waits" (voor jou):** ben je het overzicht kwijt, zeg dan *"Mars waits. He is in no hurry."* Neem een
  minuut, of vijf. Niemand verliest er iets door: geen Spanning, geen extra aanval. Je mag altijd pauze nemen; het
  boek wacht.
- **Ontbreekt er een speler** (voorstel ronde 14, check met GM): die PC loopt mee maar doet niets dat telt. Mars valt
  haar niet aan, ze kan niet in de zetel en ze doet geen ritueelworp. Haar fragmenten en ○-momenten vallen weg.
  Per speler:
  - **Iris:** stap 2 zonder haar keuze (gewone Bloedstap). Geen I-1/I-2.
  - **Julia Jana:** Janus kijkt naar de hele groep (laat *"The old one looks at Julia Jana..."* en *"Child of my
    house"* weg); zijn voordeel gaat naar wie eerlijk antwoordt. Geen J-1/J-2. **Geen Twilight Sanctuary: zet Mars op
    `Tuning T2 off (3 pilums)`.**
  - **Rivia:** wie de box draagt, krijgt haar keuze in J (R-1 wordt gewoon de vraag: openen, koopje, dicht). De
    gebarsten pal is een gewone winch (DC 13). Geen R-1/R-2.
  - **Tanit:** de biecht kan iedereen krijgen; de naam van de betaler valt als **iemand** belooft het na te vertellen.
    Het voorteken van de as (T-1) vertel je zelf, één zin. Geen T-2.
  - **Ursula:** geen duel; Vercingetorix knielt voor wie het zon-geraakte wapen laat zien (A2, stap 5). Haar bijl blijft
    in de box; de vloek (DC 14) vervalt. Geen U-1/U-2.
  - **Twee of meer weg:** ook `Tuning T2 off`. Mars blijft verder gelijk.
- **Splitst de groep:** wissel elke 5 minuten van groep; de klokken in A1 lopen voor iedereen. Wie de box draagt,
  bepaalt waar de hartslag en de box-regels gelden.

### A4. Vangnetten: de speer breekt altijd {#a4}

1. **3:15, "Enough".** Kijk aan het eind van de ronde die om 3:15 loopt. Is de speer dan nog heel: Mars laat zijn
   pilum zakken. Alle open stappen lukken meteen. Is de speer niet in F (iemand rende ermee weg): hij ligt vanzelf op
   het aambeeld.
   Zit niemand in de zetel: eerst mag iemand vrijwillig gaan zitten, anders wie de speer het laatst aanraakte, anders
   wie het dichtst bij de zetel staat. De volgende slag op het aambeeld lukt vanzelf. **De graad gaat één stap omlaag.**

   > *Mars lowers his pilum. He looks at you the way a teacher looks at a slate full of mistakes, and the right answer
   > scratched in at the bottom. "Enough," he says. "Finish it. I am tired of watching you almost."*
2. **Iedereen neer.** Mars stopt. Iedereen staat op met 1 HP, Spanning wordt minstens 4, Mars valt niet meer aan.

   > *The last of you hits the stone. The red light dims, as if it is holding its breath. Mars stands over you and does
   > not strike. "No," he says. "Not like this. I want witnesses, not corpses." He steps back to the altar. "Get up.
   > Finish it, if you can."*
3. **Spanning 6.** De zetel sluit zich op wie de speer het laatst aanraakte (vlak daarvoor mag iemand vrijwillig
   gaan zitten, als reactie). Graad: Bijna mislukt.
4. **Spanning 6 en er staan nog stappen open:** de speer maakt ze zelf af aan het eind van de ronde. Daarna punt 3.
5. **Derde mislukte death save:** is de zetel leeg, dan kiest de speler: sterven of de zetel nemen (vóór stap 3: ze
   blijft stabiel op 0 HP liggen en de zetel neemt haar zodra stap 3 opengaat; dat telt als stap 3a). Is de zetel bezet:
   eerst Myling's Rest of Spare the Dying; anders sterft de PC. (Mars slaat niemand die neer ligt, dus dit is zeldzaam.)
6. **Terug naar het noorden (langs Janus naar J) kan niet**, zeker niet met de speer. *"A door closes from one side. Not
   this one. Not yet."* Geen worp, terug. G (west), gang C naar B (zuidwest) en de gang naar E (zuidoost) mogen wel: dat
   zijn de renroutes van het ritueel.
7. **Mars op 0 HP:** hij knielt (*"Good. Now finish what you started."*). Het ritueel moet nog af; zijn aanvallen
   geven geen Spanning meer.

### A5. De hartslag (vier fasen) {#a5}

MapTool: paneel **S7 Ritual panel**, regel **Heartbeat**: `0 slow` · `1 fast` · `2 double` · `3 silence` · `off`.
De knop zet de overlay bij alle spelers en het rode licht uit F (10 / 25 / 45 ft). Met `preview on my screen` zie je
het zelf eerst.

| Fase | Klik wanneer | Lees voor |
|---|---|---|
| 0 | Binnenkomst in K | *"Far below, something beats once, slow and heavy, like a heart that has gone a long time without food. You wait. It beats again."* |
| 1 | Na K (de box gaat J in) | *"The red veins in the walls swell with every beat now, and the crack in the floor breathes out air as warm as a forge, smelling of iron."* |
| 2 | Na Vercingetorix' dood | *"When the gold fades, the red rushes in to fill it. The beat doubles. The walls sweat, and from the south a light the colour of a fresh wound comes creeping up the passage."* |
| 3 | Bij Janus | *"Then nothing. The beat stops between one breath and the next, as if the whole hill were standing at a door, listening."* |

Stierf hij zonder Zonnepad (door radiant): lees fase 2 vanaf *"The beat doubles."* (er is geen goud dat dooft).

In F begint de slag weer: fase 2 aanzetten bij aankomst in F. Na de epiloog: `off`.

### A6. Sabotage (maximaal −2 Spanning) {#a6}

Alleen als de spelers het zelf bedenken. Niet aansturen. MapTool: paneel, regel **Sabotage**: aanvinken, en bij de
start van het ritueel `apply now`.

| Waar | Wat | Worp | Effect |
|---|---|---|---|
| K | de botten omgooien (na de biecht) | Athletics DC 10 | Alleen sfeer: Summon the Fallen wordt vanavond toch niet gebruikt (zie C6) |
| I | de pilaar verbranden | actie, vuur | Geen yochlol in het ritueel |
| I3 | de aderknoop | vuur automatisch, of Athletics DC 13 | Mars heeft in fase 1 maar 1 legendary action |
| H | het reservoir | vuur, of 2 spelers Athletics DC 13; daarna DC 12 Con | −1 Spanning |
| M | de eedketting | Athletics DC 12 / tools DC 10 | −1 Spanning |
| B | de seizoensklok | Religion of Investigation DC 13 | War Cry laadt niet extra op door mislukte worpen |

**Plafond:** samen hooguit **−2 Spanning**, nooit onder 0. Hooguit **3** sabotage-effecten tellen (bij meer kiezen de
spelers er 3). Sabotage K telt niet mee voor die 3 (alleen sfeer).

### A7. Snelkaart: slimme spreuken en slimme spelers (ronde 14) {#a7}

Regel: een slim plan is een spotlight. Laat het werken als het kan, zeg vóór de worp wat niet kan (dan kost het geen
slot), en ga door. Bron: `s7_audit_spelers.md` §2.

| Waar | Probeert | Wat er gebeurt |
|---|---|---|
| Gaard | Detect Magic, Iris' visioen | telt als doorzien, geen worp |
| Gaard | Zone of Truth op Thusnelda | hij zegt de waarheid zoals hij die gelooft; hij weet niet dat het fout is |
| Brug | vliegen (Steps of Night, Radiant Soul), Iris' teleport (2×), Misty Step | automatisch over; zeg wat het kost (Radiant Soul 1×/dag, teleports 3×/dag) |
| Brug | Turn Undead of Silence op een naga | die naga gooit geen bliksem |
| K | Turn Undead op de hoofdmannen | **waarschuw eerst** (*"they look at you like men waiting to be heard"*); doet ze het toch: zie scène 3 |
| K | Zone of Truth · Speak with Dead op de botten | biecht automatisch · derde weg naar de biecht (*"Home. We wanted to go home."*) |
| K | Charm, Suggestion op de hoofdmannen | werkt niet: *"They do not bend. They are already bound."* |
| J | Suggestion "kneel" | hij knielt, maar geen voordeel uit zijn laatste woorden |
| J | Banishment op hem | zinloos, hij komt na een minuut terug; zeg het vooraf |
| J | Speak with Dead op hem | er is geen lijk, alleen as |
| J | Daylight op een vuurschaal | telt als aansteken, volgorde blijft O-Z-W-N |
| overal | Augury, Divination | Janus antwoordt, één zin uit de hintladder: *"Weal and woe, both."* Nooit een naam voor de zetel |
| Janus | aanvallen, liegen, Silver Tongue | gaat door hem heen; geen worp, geen voordeel |
| F | Greater Invisibility, Mirror Image, Darkness | Truesight: *"He looks straight through the spell, at you."* |
| F | Heat Metal, vuur · Charm, Suggestion, Hypnotic Pattern, Fear | immuun |
| F | Banishment, Plane Shift, wegduwen, grijpen | geankerd zolang de speer in F is; grijpen lukt nooit (een god in zijn eigen tempel) |
| F | Polymorph, Hold Monster op Mars | werkt niet in zijn eigen tempel (zelfde regel als Tiny Hut) |
| F | Dispel Magic op Mars, speer, altaar | het is geen spreuk: *"The binding runs through blood, not magic."* |
| F | Counterspell | niets om te countern: Mars gebruikt geen spreuken |
| F | iemand onderhandelt met Mars (bondgenoot worden, liegen, een deal) | voorstel ronde 14 (check met GM): hij luistert en lacht; neemt de PC een deal aan, dan zoals het koopje: 2 corruptie en +1 Spanning. Mars houdt zich nooit aan zijn kant, en de speer breekt toch |
| F | iemand wil de speer houden of wegrennen | A4.1 (hij ligt bij "Enough" vanzelf op het aambeeld) en A4.6 |
| F | een gecharmde NPC, een dier of een summon in de zetel | *"The arms do not close."* (scène 7) |

---

## B. De avond, scène voor scène {#b}

Elke scène heeft dezelfde vakken: tijd · lees voor · MapTool · DC's · gelukt/mislukt · hintladder · persoonlijk
moment · lore-extra · schrappen bij uitloop.

**Hintladder (overal hetzelfde):** trede 1 = de wereld laat iets zien · trede 2 = een worp of een herinnering ·
trede 3 = een NPC zegt het. Zit de tafel 2-3 minuten vast: één trede omhoog.

---

### Scène 0. Ontwaken in het Noordelijk Woud (0:00-0:10) {#s0}

**Lees voor:** "On waking" uit `s6_grove_visions.html` (de vijf gaven). Daarna de overgang:

> *You eat the bread standing up. Nobody says much. South of the grove the oaks give way to birch, and the birch gives
> way to nothing, and in the nothing, faint as a fly in a closed room, you hear a man singing. It is Thusnelda's voice.
> He has gone ahead without you.*

**MapTool:** Fort Vindula, `SacredTreePublic`. Leg de vijf gaven-kaartjes op tafel. Controleer of de PC-tokens op
level 7 staan en of Ursula niet meer op 0 HP staat.

**Regels:** level 7. Een lange rust hier haalt 1 exhaustion weg bij de drager van de Myling (als de Rite of Rest
gedaan is, draagt niemand hem nog).

**Persoonlijk moment:** iedere speler krijgt haar gave (kaartje). De veer van Iris is een ravenveer (van de Raven
Queen-zegen). (check met GM)

**Schrappen bij uitloop:** niets; deze scène is al kort.

---

### Scène 1. De Zuidelijke Gaard, zeven stenen (0:10-0:45) {#s1}

**Lees voor (aankomst):**

> *South of the village the oaks give way to birch and then to nothing. Seven standing stones in a ring, carved with
> marks that look old until you look closer. In the centre, a flat stone stained dark. Thusnelda stands on it barefoot,
> the flint knife in his hand. He looks at the box, not at you.*
>
> *"Put the spear on the stone. My blood breaks it, and the war ends with me. Isn't that what you came for?"*

Als hij alleen ging (standaard): hij bloedt al een tijdje, zijn handen trillen.

**Gaan ze niet naar de Gaard** (voorstel, check met GM): hij sterft daar alleen; afloop "Dood" hieronder. Ze horen het
zingen stoppen. Verder naar scène 2.

**MapTool:** Fort Vindula, de steenring (ForestRitualSite). Token **Thusnelda 1** (GM-laag, in de ring; niet de oude zichtbare "Thusnelda" in het
dorp, die heeft de klok-knop niet): eerst zichtbaar maken, dan knop
`Ritual clock: start (2 rounds, village hostile)` bij binnenkomst, dan elke ronde `Ritual clock: next round`.
Golems: `Stone_Golem 3` en `Stone_Golem 4` (Large, verborgen op de GM-laag; de andere vier heten "(spare)" en blijven
weg). Pas zichtbaar maken bij klok 0. Golem-knoppen: `Slam`, `Slow (Recharge 5-6)`.
Daarna in het paneel bij **Portal**: `South Grove → skull hill` (verplaatst de 5 PC's, HP blijft).

**De klok:** **2 rondes** (het dorp is vijandig). Eén klokronde = iedere speler doet of zegt één ding.

**DC's:**

| Wat | Worp |
|---|---|
| Doorzien (één is genoeg) | Religion/History DC 14 (TIWAZ over oude zonnetekens) · Arcana DC 14 (kracht stroomt de steen in) · ΗΛΙΟΣ onder de krassen lezen: geen worp |
| Overtuigen | met bewijs Persuasion DC 14, voordeel · alleen woorden DC 18 · box binnen 30 ft: nadeel |
| Vastpakken | Athletics DC 13 (contest) |
| Ontsnappen (klok af) | DC 13 Athletics of Acrobatics · Thusnelda meeslepen DC 15 (Help = voordeel) |

**Overtuigd (gelukt):** hij laat het mes zakken. *"Then I was feeding it. For twenty years, I fed it."* Hij gaat mee naar beneden
en kan zich in F melden voor de zetel.

**Sleep, Command, Suggestion of Charm Person op hem:** werkt (Wis +3). Let op: Sleep op niveau 1 haalt gemiddeld
22 HP en hij heeft er 27, dus dat lukt meestal niet; vanaf niveau 2 wel. Uitkomst: gered maar gesleept. Niet
overtuigd, dus hij gaat niet mee naar beneden.

**Speer op de steen gelegd:** klok direct naar 1, de box schreeuwt, en het ritueel begint straks met **+1 Spanning**.

**Klok af: de golems (geen gevecht, ontsnappen).**

> *The grinding stops. For one breath there is no sound at all. Then the two tallest stones split down the middle like
> bread, and what steps out of them has a face carved by the same hand that cut the war-rune. They do not look at the
> spear. They look at the blood on the centre stone, and then, slowly, at you.*
>
> *"Run," says Thusnelda, very calmly. "Run, and leave me. I have earned it."*

- Eén ontsnapronde. Ieder gooit DC 13 Athletics of Acrobatics; wie Thusnelda sleept DC 15.
- Mislukt = één Slam, **3d8+6** (gemiddeld 19), maar je komt er toch uit. Gooi die met de hand (de knop `Slam` rolt er
  één).
- **Niemand sterft hier.** Op 0 HP word je naar buiten gesleept, stabiel op 1 HP.
- De golems komen niet verder dan 30 ft buiten de ring. Stone Golem: AC 17, HP 178 (doet er niet toe).
- Buiten de ring, trillend: *"...Thank you."*

**Afloop:** gered en overtuigd = gaat mee naar beneden. Gered maar gesleept = wacht bij de schedelmond en zingt.
Dood = de stenen drinken; Mars begint de finale met War Cry opgeladen. Stervend: *"Tell Hild... tell her I was trying."*

**Hintladder (Thusnelda's valse ontbinding):** (1) *"Those marks were not here when I was six."* · (2) Religion/History
DC 14, of iemand herinnert aan de botten van de jongen · (3) *"They should be singing."* Daarna: de 10-min-versie.

**Persoonlijk moment:** Iris' visioen helpt het doorzien. Ursula is de voor de hand liggende grijper.

**Lore-extra:** geen (de clips beginnen in K).

**Schrappen bij uitloop (10-min-versie):** hij twijfelt al. Eén bewijsstuk of één goede zin is genoeg. Geen klok.

---

### Scène 2. De botbrug (0:45-1:00) {#s2}

**Lees voor:**

> *The serpents of spine and skull hang over the bone road, one on each side, green fire running down them like water.
> They do not come onto the road. They watch where you put your feet. The air between them starts to tick, the way a
> roof ticks before a storm.*

Vraag dan: **"How do you cross?"**

**MapTool:** `SkeletonFortressEntrancePublic`. Volgens de build-log staan er drie Bone Naga's (Large, GM-laag); maak er twee zichtbaar als decor (knoppen `Bite`, `Hold Person (spell)`,
`Ray of Enfeeblement (spell)` niet nodig). Bliksem: knop `Lightning Bolt` op een naga (rolt 8d6 voor jou, zegt de spelers
"Dexterity saving throw"), en de lijn met Draw tools, Line. Daarna paneel **Portal**: `skull hill → K`.

**DC's (ieder één worp, eigen aanpak):** Acrobatics DC 12 (losse botten) · Athletics DC 12 (iemand vasthouden) ·
Perception DC 13 (zien waar de gal bolt) · Arcana/Religion DC 13 (de bliksem zien komen: voordeel op de Dex-save).
Sluipen kan niet (de box). Vallen ze een naga aan: één ronde, die naga gooit de
bliksem op de aanvaller, en beide zakken terug in de gal. Geen gevecht.

**De bliksem (één keer):** Lightning Bolt 8d6, DC 12 Dex voor de helft. In een rij: iedereen in de lijn. Wie zei
"spread out" (Ursula's visioen): maar één PC geraakt.

**Mislukt:** uitglijden in de gal: 3d6 zuur, en de eerste keer DC 12 Wis of +1 corruptie.

**Aan de overkant (lees voor):**

> *The last of you steps off the bones onto stone. Behind you, the serpents hiss once, together, and sink back into the
> bile until only the green fire in their eyes shows. They were never guarding the door. They were guarding the order of
> the bones. Inside the skull's mouth a stair turns down into the dark, and from somewhere below comes a slow pulse, like
> a heart that has been starving for a very long time.*

**Hintladder:** (1) de naga's knetteren, de lucht tikt · (2) Arcana DC 13 · (3) een stem in hun hoofd: *"You have
dreamed this road."*

**Persoonlijk moment:** Ursula's "spread out".

**Schrappen bij uitloop (5 min):** één worp per speler, één bliksem, door.

---

### Scène 3. K: het Ossuarium en de twee hoofdmannen (1:00-1:25) {#s3}

**Lees voor:**

> *The stair ends in a round room, and its floor is a second skull, smaller than the hill, teeth picked out in inlaid
> bone. Around it, bones. Not scattered. Sorted: skulls with skulls, hands with hands, by size and by age, with a care
> that took someone years. In the far wall, three niches, each cut with one rune. And between you and the niches stand
> two suits of good Germanic mail with nobody inside them. They turn together.*
>
> *"We asked," says one, in a voice like wind in an empty longhouse. "It heard us. Why did it hear us?"*

**MapTool:** BloodOmenss. Paneel **Show players room**: `K`. Fog: alleen K is open. Hartslag `0 slow` (A5).
Tokens: de twee hoofdmannen (**Chieftain Wraith 1** en **2**, GM-laag: zichtbaar maken bij binnenkomst), de drie nissen.
Kwam Thusnelda mee: token **Thusnelda** (BloodOmenss; "if with the party" staat nu in het veld GM Name van het token) staat al in K, ook zichtbaar maken. Op elk object: knop `Lore: link to players`.

**DC's:**

| Wat | Worp |
|---|---|
| Biecht van de hoofdmannen | Religion of Persuasion DC 14 · Lucius' houten paardje laten zien = automatisch · Tanit belooft "ik vertel het zoals het was" = voordeel |
| Raadsel zonder biecht | OTHALAN in de muur zetten (geen worp). Het amberen teken mag erin en daarna weer mee: het gordijn blijft open, de +2 in F blijft. |
| Botgordijn naar J (O5) | DC 12 Wis of +1 corruptie, tenzij OTHALAN gezet of de biecht gehoord |

**De biecht (gelukt):** een Romein met de brede purperen streep betaalde het zilver. Brutus' naam pas als Tanit het
belooft. Mars gaf precies wat ze vroegen; de prijs was de hele strijdschaar, man voor man de veenput in. Daarna zeggen
ze zelf: *"Home. Put the home-rune in the wall."* Wie de biecht hoorde: voordeel op de Bloedstap in F.

**Verkeerde nis (geen skeletten, geen gevecht):**

> *The bones shift all at once, with a sound like rain on a roof. In Rivia's arms the box hums, loud and pleased.
> Somewhere below, something has heard you knock.*

Na twee verkeerde pogingen zeggen de hoofdmannen het zelf.

**Vallen ze de hoofdmannen aan** (of Turn Undead): één ronde, elk één Life Drain (Wraith, +6, 4d8+3 necrotic, DC 14
Con of max HP omlaag), dan vervagen ze in de botten. Geen gevecht. Daarna geldt de terugval in de hintladder.

**Juiste nis (OTHALAN):**

> *The rune takes the bone like a lock takes a key. The skull's jaw grinds open in the east wall, and cold air comes
> through it smelling of iron and old ash. The two chieftains step aside. "Tell it true," one says. "That is all we have
> left to ask."*

**Hintladder (OTHALAN):** (1) de box gloeit bij de OTHALAN-nis · (2) Tanit, of History DC 13 (runen) · (3) de
hoofdmannen zeggen het. Zijn de hoofdmannen weg (Turn Undead, aangevallen): Thusnelda leest de rune, of Rivia herkent
dezelfde rune in haar box. Lukt niets: het botgordijn kost alleen de Wis-worp. Niemand zit vast.

**Persoonlijk moment:**

- **Tanit ●:** haar belofte. De hoofdman: *"The stripe on his sleeve was dyed in your mother's city."* Fragment
  **T-2** als de streep genoemd wordt (strookje).
- **Iris ○:** ze telt de beenfiguurtjes. Fragment **I-2** (strookje, tekst in [deel F](#fragmenten)).
- **Rivia ○:** OTHALAN in de nis zetten.
- **Ursula ○:** TIWAZ, de god van haar volk.

**Lore-extra's (één zin per object, knop `Lore: link to players`, tier 2 met state Lore2):**

- K1 De tanden (Griekse letters): clip helvetii_01, na History DC 13.
- K2 Lakonische regel bij de trap: clip sparta_01, alleen Iris. **Niet** tier 2 vrijgeven (dan leest elke speler het): knop `Lore: Iris-only text (GM)` zet de tekst in jouw GM-chat; lees voor aan Iris of stuur met `/w`.
- K3 De drie nissen: clip tiwaz_01, na History DC 13 of via Thusnelda.
- K5 De tiendhaken: clip carthage_01 (de hanger van de godin Tanit), alleen Iris. Zelfde knop `Lore: Iris-only text (GM)`.

**Na K:** hartslag `1 fast`.

**Schrappen bij uitloop:** geen raadsel; de hoofdmannen zeggen het meteen. Lore-extra's weg.

---

### Zijkamers (alleen als ze gaan; geen vaste tijd) {#zijkamers}

De kerker is leeg: geen gevechten. Gaan ze een zijkamer in, gebruik dan deze regels. Elke kamer kost tijd die uit de
pauze of uit I komt. MapTool: paneel **Show players room** (`M`, `N`, `H`, `B`); fog met de hand.

- **Alle zijkamers lopen via J** (M via O4, I en H via O6). Komen ze door J vóór scène 5, lees dan alleen: *"A long
  hall, its roof low enough to touch. At its centre, a slab of grey stone like a bier, and at each of the four walls an
  iron fire-bowl, cold, packed with old pitch. A tall man in rusted Gallic armour stands at the head of the bier. He
  watches you, and says nothing."* Hij houdt niemand tegen. Scène 5 begint pas als iemand naar de baar loopt, hem
  aanspreekt of een schaal aansteekt. Hartslag fase 1 gaat hier al aan (de box is in J).
- **Olie:** de kruiken in G liggen achter F (pas in het ritueel). Vóór F: eigen fakkel of lamp, een vuurspreuk, of radiant.
- **Box in een zijkamer:** Con DC 14 in plaats van 12 (de hartslag is daar sterker).
- **De hoofdmannen drijven mee:** K, dan J, dan M, dan N. In N krijgen ze een tweede kans op de biecht: DC 14, voordeel
  met het dagboek N3.
- **M, de cultusverblijven:** M1 bak en horde (clip chieftains_02, na Religion of History DC 12) · M2 de eedketting
  (clip chieftains_03, open; sabotage M: Athletics DC 12 of tools DC 10, −1 Spanning).
- **L, de kooien:** L1 namen onder de kooien (clip chieftains_04, na Perception DC 10).
- **N, Brutus' kamer:** N1 de brieftablet · N2 de beurs in purper gestreepte wol (val: naald, DC 12 Con of 2d6;
  trigger voor Tanit's fragment **T-2**) · N3 het dagboek (voordeel op de tweede biecht). De gouden ring hier is van
  Brutus, niet van de Jana's.
- **H, het reservoir:** H1 de grote tros (clip reservoir_01, open; sabotage H: vuur, of 2 spelers Athletics DC 13, dan
  DC 12 Con; −1 Spanning) · H2 de man in de zak (clip auxiliary_01, open; het hulptroepen-diploma).
- **G, de wachterskamer (ook tijdens het ritueel bereikbaar):** G1 de kist (slinger, olie, zalf; zie scène 7) · G3 de
  tabletten.
- **B en A (zuidhelft, standaard dicht):** B1 de vier tegels (sabotage B: Religion of Investigation DC 13) · A1/A2
  pilaren en schedels.
- **C en E:** C1 de pijlplaat (DC 15 Dex of 3d6) · E2 de heldere klingen met het ram-oog (telt als magisch wapen voor
  stap 3 van het ritueel).

---

### Scène 4. I: Bloedgroei (optioneel, 1:20-1:30; beslis om 1:15) {#s4}

**Standaard: overslaan als je achterloopt.** Wordt I overgeslagen omdat de tijd op is, dan gebeurt er **niets** (geen
yochlol in F).

**Lees voor (als ze gaan):**

> *The walls stop being stone. Dark red growth, wet-looking and veined, covers them like ivy on a ruin, and swells into
> clusters of glossy sacs in three corners of the room. In the middle a single pillar rises, smooth and dark, and inside
> it, pressed against its skin, something with too many limbs turns over in its sleep. Every few heartbeats the whole
> room pulls tight, and the veins in the floor run red towards the west.*

**MapTool:** paneel **Show players room**: `I`. Token *Yochlol* (GM-laag; staat op 68 HP, zet hem op 40 als hij in het ritueel komt), Aderloper (GM-laag).

**Regels:** één actie met vuur (fakkel, lampolie, vuurspreuk) of radiant (Guiding Bolt, Sacred Flame): de pilaar brandt
weg, geen worp (sabotage I). Alleen gewone wapens: AC 10, 30 HP. Wie het binnen 10 ft doet: één Slam +6, 1d6+2 + 3d6
gif. Van verder weg: geen risico.

**Alleen als de groep er bewust langs liep** (wist dat hij er was en liet hem staan): in het ritueel komt de yochlol
erbij met **40 HP en 1 Slam** (+6, 1d6+2 + 3d6 gif), en Mars verliest 1 legendary action. Geen Dretch.

**Aderloper (vein-crawler, voorstel):** DC 12 Dex of gegrepen, 1d6 necrotic; sterft aan vuur, radiant of 5 schade.
Wordt I niet bezocht, dan geen Aderloper (zelfde reden als C5). (check met GM)

**Lore-extra's:** I1 de pilaar (pump_01, alleen Iris; token `S7_Obj_I1_Pillar`, knop `Lore: Iris-only text (GM)`: de tekst komt alleen in jouw chat, lees hem voor aan Iris of stuur hem met /w) · I2 de bronzen schaal (patera_01, open) · I3 de aderknoop (geen clip; sabotage I3).

**Schrappen bij uitloop:** de hele kamer (stap 1 van A2).

---

### Pauze (1:25-1:40; met I 1:30-1:40): korte rust in K {#pauze}

Iedereen houdt een **short rest** in K. Hit dice, kort spelregel-overleg, eten. **Lang rusten kan niet:** onder de
heuvel slaapt niemand, de hartslag houdt je wakker (zeg het in de fictie). Nog een short rest na J: voorstel **nee**, het
rode licht kruipt al de gang in (check met GM, zie ronde 14). Na de pauze staan ze in J (checkpoint
1:40).

---

### Scène 5. J: Vercingetorix en het Zonnepad (1:40-2:20) {#s5}

**Lees voor:**

> *A long hall, its roof low enough to touch. At its centre, a slab of grey stone like a bier, and at each of the four
> walls an iron fire-bowl, cold, packed with old pitch. He stands at the head of the bier. His armour is Gallic work two
> centuries out of fashion, rusted through where a living man would have died ten times over. He is not breathing. He
> raises his sword, not in threat, but the way a man raises a hand to greet someone he has waited for.*
>
> *"Again," he says, in Latin thick with an accent older than the Empire. "Always again. Tell me this time is the one
> that ends it."*

**MapTool:** paneel **Show players room**: `J`. Token **Vercingetorix** (S7_Vercingetorix_Bound): knoppen
`Champion's Duel`, `Dread Spatha (×3 Multiattack)` (één klik = één aanval), `Parry (reaction)`. De vier vuurschalen (**S7_Obj_J4_Firebowl_E/_S/_W/_N**, midden
op elke wand): knop `Light the bowl`. Opnieuw beginnen: `Sun-Path reset` (token S7 Tension of het paneel).

**Het zonnewapen (nodig om hem te laten sterven), drie wegen:**
1. De Belatucadrus/Grannus-zegen uit sessie 6 (als die er is).
2. **Het Zonnepad:** de vier koude vuurschalen aansteken in de loop van de zon, **oost, zuid, west, noord**. Eén actie
   per schaal. Verkeerde volgorde = alles dooft, opnieuw. Bij het vierde vuur is een wapen in de vlam zon-geraakt tot
   het einde van de sessie. Daylight op een schaal telt als aansteken.
3. Radiant schade (Julia Jana).

**Zonnepad gelukt:**

> *The north bowl catches last, and the fire in it is not red. It is gold. The light runs along the walls like water
> finding its level, and for the first time in two hundred years there is noon under the hill. Vercingetorix lowers his
> sword and closes his eyes, and turns his face toward it.*

**Verkeerde volgorde:**

> *The flames gutter, all four at once, and the dark comes back thicker than before. Somewhere a sun has been asked to
> rise in the wrong place, and has refused.*

**Hintladder (Zonnepad):** (1) elke schaal heeft een zonnetje op de rand, op een andere hoogte (opkomend, hoog,
ondergaand, weg); neurie het slaapliedje · (2) Investigation DC 13 (roet laat de oude volgorde zien) · (3) *"Born,
tallest, bleeding, asleep."*

**Het kampioensduel (standaard; Ursula ligt voor de hand).** Hij houdt zijn skeletten terug. Hij vecht om gedood te
worden: **één Dread Spatha per ronde** (+9, 1d8+5 slash + 2d8 necrotic), geen Fear Aura.

- **Het duel stopt na 3 treffers, of na 3 rondes, of als hij onder de helft zakt (75 HP)**, wat het eerst komt.
- Ursula's grote bijl zit in de box. Standaard vecht ze met haar **francisca** of een geleende gladius.
- Het Zonnepad loopt parallel: de anderen steken de schalen aan terwijl het duel loopt.
- Een vijandige daad van een ander tijdens het duel breekt het duel: **één ronde vol gevecht** (3 aanvallen, Fear
  Aura), daarna biedt hij het knielen weer aan (START_HIER 12). Openlijke hulp (Bless, Inspiration, genezen) breekt het
  duel niet.
- De laatste slag moet zon-geraakt of radiant zijn. Anders: *"He should be dead. He isn't."*

**Duel klaar:**

> *He steps back and lets the point of his sword touch the floor. "Enough. You stood. That is all I asked of anyone." He
> kneels beside the bier and bares his neck. "With the sun, warrior. Not with iron. Iron has tried."*

**Hij knielt ook zonder duel** als iemand een zon-geraakt wapen laat zien en belooft de speer te breken. Geen worp.

**Wil niemand de laatste slag geven** (voorstel, check met GM): hij steekt zelf de koude schalen aan, in de goede
volgorde, en knielt in het goud. **Lees dan toch "De laatste minuut"** (zijn uitleg is de enige bron voor het ritueel),
daarna as. Het verhaal stopt niet op een weigering; F gaat open.

**Willen ze hem meenemen:** hij kan J niet uit; de baar houdt hem. *"Two hundred years I have tried that door."*
(check met GM)

**Volledig gevecht** alleen als de groep weigert te praten: CR 11, AC 18, HP 150, 3 aanvallen, Fear Aura (DC 15 Wis; knop rolt de recharge alleen in jouw chat, jij zegt de save),
`Command the Fallen (1/day)` (1d4 skeletten), Relentless. Gebruik **niet** het token *Vercingetorix the Red*. Valt het vol
gevecht te makkelijk uit (Twilight Sanctuary, Spirit Guardians): de knop `Legendary: Spatha (1), full fight only` geeft
hem één extra Dread Spatha aan het eind van de beurt van een ander (nooit in het duel; check met GM).
Om 2:20 (A1): hij knielt bij de volgende treffer en de laatste minuut begint.

**De laatste minuut (nooit schrappen):**

> *He goes down on one knee, and this time he does not get up. The red light in his eyes goes out, and for the first
> time something looks out of them that is only a tired man. "Caesar would not listen either," he says. "Listen to me."*

Hij beantwoordt drie vragen eerlijk (Alesia, Caesar, wat Mars wil). Dan, uit zichzelf:

> *"At the altar there are four winches. Caesar's engineers forged them, the same men who built the walls at Alesia.
> They were made to hold a god still. Lock all four rings and his armour opens. Then cut him from the spear: speak the
> binding backwards, the way the priests spoke it forwards. Then break it on the anvil. But hear me. Something has to
> hold the pieces, or they find each other again. Someone has to stay."* He looks at each of you in turn. *"I would
> have. They never let me choose."*

Als laatste: **"Tell me... does Gaul still stand?"** Laat een speler eerlijk antwoorden. Dan as.
Wie zijn laatste woorden hoorde: voordeel op de Bloedstap.

**Na zijn dood:** hartslag `2 double` (A5). De zachte grendel naar F valt weg (zie scène 6).

**Persoonlijk moment:**

- **Ursula ● (1:40-2:05):** het duel en de genadeklap; of laten knielen zonder slag; of een ander laten afmaken.
  Gaf ze hem haar naam of het verhaal van haar moeder: *"They took your mother to Rome too..."* en *"Outlive it."*
  Fragment **U-2** (strookje, alleen in dat geval).
- **Tanit ● (≈ 2:10):** de as valt op de steen en drijft naar het oosten. Fragment **T-1** (opgenomen clip).
  Keuze: precies zeggen wat ze ziet / het zachter maken (Mars stelt het later bloot, het brood wordt koud) / het alleen
  aan Ursula zeggen.
- **Iris ○ (≈ 2:10):** de Carthaagse buit aan de wand. Fragment **I-1** (opgenomen clip). Trigger: zie C19.
- **Ursula ○:** de verse Marcomannische ever-standaard aan de wand. Fragment **U-1** (opgenomen clip).
- **Rivia ● (≈ 2:15, einde J):** ze legt haar hand op de box. Fragment **R-1** (opgenomen clip). Keuze:
  A zelf openen en speer en bijl scheiden (het koopje vervalt; Ursula gooit nu haar DC 14) /
  B het koopje van de glabrezu (scène 6) / C dicht laten (+1 Spanning bij het ritueel). Denkt niemand eraan, geef Rivia: *"The nail in your pocket is warm. Part
  them."* Mislukt Ursula hier haar DC 14 (geen Mars in zicht): één beurt slaat ze op de steen of de baar, nooit op een
  bondgenoot.

**Lore-extra's:** J1 de baar (alesia_01, na History DC 10 voor Romeinen, DC 13 voor anderen) · J2 zes schakels
(alesia_02, Insight of History DC 12) · J3 de gouden torque (geen clip; 75 gp na zijn dood) · J4 de vuurschalen
(geen clip) · J5 de warme barst (geen clip; voel de hartslag).

**Schrappen bij uitloop:** hij knielt zonder duel. De ○-momenten aan de wanden weg. Duel op 2 rondes.

---

### Scène 6. De drempel van Janus, de box, het koopje, Mars (2:20-2:30, initiatief om 2:30) {#s6}

**De zachte grendel (al de hele avond):** vóór Vercingetorix' dood kan niemand F in. Wie de inham of de kloof in
stapt: DC 15 Wis of bang en terug. Gelukt: je mag F inkijken, maar elke beurt in F kost 2d6 vuur. Vercingetorix:
*"Not before me."* Na zijn dood: geen worp. MapTool: token **S7_Obj_T0_Soft_Lock** (GM Notes). Wie vroeg in F
staat: Mars verschijnt nog niet, het altaar gloeit alleen; de zetel en de winches doen nog niets.

**Janus (lees voor):** hartslag `3 silence`.

> *The south door is not a door anymore. A figure stands in it, too tall for the frame, with a face on each side of his
> head: one, old and tired, turned toward you and the gold light; the other, young, turned toward the red light beyond.
> Both faces open their eyes at the same moment. The old one looks at Julia Jana and almost smiles.*
>
> *"Child of my house. You came the long way." Then, to all of you, both voices a breath apart: "A door closes from one
> side. Who will stand on the far side?"*

**MapTool:** token **Janus** (op BloodOmenss; staat in de inham, GM-laag: zichtbaar maken). De knop `Voice: Threshold of Janus` toont sinds 12 dec precies deze tekst. Lees
de vraag hierboven.

**Gevolg:** een eerlijk antwoord (een naam, of "we don't know yet, but someone will") = de deur gaat open en Julia Jana
krijgt voordeel op één ritueelworp. Liegen of weglachen: hij laat ze toch door (*"Then you will answer it inside."*),
zonder voordeel. Janus houdt niemand tegen. Vallen ze hem aan: het wapen gaat door hem heen als door een open deur;
hij stelt de vraag opnieuw. Tegen Julia alleen: *"Hold it open for them as long as you can. Then let
them close it themselves."*

**Hintladder (Janus):** (1) hij wacht, beide gezichten kijken · (2) *"Say who might pay it."* · (3) *"Then you will
answer it inside."*

**Persoonlijk moment:**

- **Julia Jana ● (2:20):** ze legt een Janus-*as*-munt op de drempel: voordeel op haar volgende Wis-save. Fragment
  **J-1** (opgenomen clip).

**Lore-extra:** T1 de kerfstokken (chieftains_01, na History DC 13 of via Thusnelda; ook terugvaloptie voor het
Bloedstap-voordeel) · T2 de kloof (cleft_01, open; token `S7_Obj_T2_Cleft`, knoppen `Lore: link to players` en `Lore: tier 2 on/off`).

**F, aankomst (lees voor):**

> *A square chamber, four round pillars, and at its centre an altar that glows red from the inside like iron left in a
> forge. Chains run from rings in the altar to four great winches at the foot of the pillars, every link scored and
> stretched. On the north side of the altar stands a chair of black iron with four iron arms, open, waiting.*

**MapTool:** paneel **Show players room**: `F`. Hartslag `2 double`.

**Het koopje (alleen als de box nog dicht is; anders overslaan):**

> *Something large and polite rises from beside the altar: four arms, a dog's head, pincers folded like a clerk's hands.
> It speaks in very good Latin. "Soldiers. Let us not be crude. Every one of you wants something. I can give it. The
> price is only a lid."*

Hij biedt: Ursula vrij van de bijl, Rivia haar box-fout ongedaan, iedereen burgerschap, rang, de stem van een dode
vriend. Prijs altijd: open de box, laat de speer liggen. **Aannemen:** de box gaat open (Ursula's DC 14 nu), die PC
krijgt 2 corruptie, het ritueel begint met **+1 Spanning**. **Weigeren of aanvallen:** duisternis, en Mars trekt hem
het licht in. Nooit uitvechten. Token *Glabrezu*: knoppen `Pincer (part of Multiattack)`, `Fist (part of Multiattack)` (niet nodig).

**Box nog dicht als het ritueel begint:** openen is één actie binnen 5 ft van het altaar, geen worp; de speer gaat op
het aambeeld. Ursula's DC 14 valt dan (in razernij valt ze Mars aan). Mars' volgende aanval gaat naar wie de speer
aanraakte.

**Mars stapt uit het rode licht** (MapTool: token **Mars** zichtbaar maken; de glabrezu weer verbergen):

> *The red light in the altar leans toward you, the way a fire leans toward a draught. The demon stops talking. A hand
> comes out of the light, larger than a man's, in bronze that glows like a forge, and closes on the demon's shoulder,
> and the demon is simply not there anymore. Then he steps out after it. Armoured, crested in red, a bundle of pilum
> across his back. He is thin. Even a god can be thin.*
>
> *"You were bought," says Mars, to the place where the demon stood. "I am paid." Then he looks at the box, and smiles.*

**Zonder koopje** (box al open): lees de eerste zin, dan *"A hand comes out of the light, larger than a man's, in bronze
that glows like a forge. Then he steps out. Armoured, crested in red, a bundle of pilum across his back. He is thin.
Even a god can be thin."* Laat "You were bought" weg.

**Mars' woorden (vóór initiatief, kosten geen rondes):**

- *"Two hundred years of your peace. Do you know what a god eats in peace? Nothing."*
- (tegen het plan) *"You will break it? Then break it. I will still be here. War does not need a spear. It needed only you."*
- Lees **niet** de oude "MORTALS ... now choose"-tekst: er is geen keuze meer. De regel tegen "een PC met corruptie 5"
  vervalt (iedereen staat op 0).

**Schrappen bij uitloop:** het koopje weg. Janus in één regel.

---

### Scène 7. Het Ontbindingsritueel (2:30-3:15, speer gebroken om 3:15) {#s7}

**Initiatief** zodra iemand de box of een winch aanraakt, of Mars aanvalt. MapTool: zet Mars op fase 1
(`Mars phase 1: chains loose`). In het paneel: `Tension` op de startwaarde, sabotage `apply now`,
**Ritual step** `next` bij elke klare stap.

**Startwaarde Spanning (+1 per bron):** speer op de stenen gelegd · koopje aangenomen · speer en bijl nog samen in de
box bij initiatief. Daarna sabotage (max −2).

**De drie stappen (één stap per ronde, volgorde vast):**

| Stap | Actie | Worp | MapTool |
|---|---|---|---|
| **1. Kettingen** | 1 actie per winch, bij een pilaar, naast het altaar. Meerdere PC's per ronde mogen. | **DC 13** Athletics, smith's/thieves'/tinker's tools of Sleight of Hand. Rivia voordeel (spijker). Help = voordeel. | Winch-token: `Lock chain`. Bij 4/4 gaat Mars vanzelf naar fase 2 (AC 16, geen LR). |
| **2. Bloed** | 1 actie binnen 5 ft van het altaar, de ronde na stap 1. | **DC 14** Religion, Arcana of Performance. Voordeel (één, stapelt niet): Vercingetorix' woorden gehoord, of de biecht, of Janus' voordeel. **+2** met het amberen OTHALAN-teken. | Mars: `Mars phase 3: bloodline severed` |
| **3. Lijst** | (a) iemand gaat in de ijzeren zetel zitten (actie, geen worp), (b) daarna, ook in dezelfde ronde, slaat een andere PC de speer op het aambeeld. | (b) aanval tegen **AC 10** met een magisch, zon-geraakt of spreuk-wapen (Rivia's handschoenen tellen; de ram-oog-kling uit E telt), of **DC 15 Str** met iets anders. | Paneel: Ritual step `next` |

- Stap te vroeg: *"Not yet. You have not even held me."* Actie weg, geen Spanning. Dat geldt ook voor de speer
  breken vóór stap 3, waar dan ook: hij buigt niet, de klap komt terug in de arm (geen schade).
- Wie in de zetel zit, vecht niet meer en wordt niet aangevallen.
- **De zetel neemt alleen wie zelf kiest** (ronde 14, check met GM). Gecharmd, Suggestion, een dier, een opgeroepen
  wezen of een Polymorph-gedaante: *"The arms do not close."* Actie weg, geen Spanning. Thusnelda mag (hij kiest zelf).
  **Twee vrijwilligers tegelijk:** wie het eerst aan de beurt is, zit. De ander mag haar hand vasthouden.
- Ursula mag de speer breken met haar bijl (automatisch raak, de bijl breekt mee; daarna DC 14 Wis of 1 ronde
  razernij), of de bijl houden.
- Thusnelda in F (als hij meekwam): hij zingt; **één ritueelworp per ronde krijgt voordeel**. Hij mag zich melden voor
  de zetel: *"I came to the grove to pay a debt with my death. Let me pay it with my life instead."*

**Elke ronde in F, in deze volgorde** (ronde 14; alleen een geheugensteun, geen nieuwe regels):

1. Begin van de ronde: is het na 3:15 en de vorige ronde klaar? Dan [A4.1](#a4). T1 alleen als je hem wilt (initiatief 20).
2. Een speler doet een ritueelworp: gelukt = `Lock chain` of Ritual step `next`; mislukt = `Tension +1`, en War Cry
   mag die ronde één keer extra opladen (niet als sabotage B gedaan is).
3. Mars' beurt: eerst War Cry (recharge 5-6), dan Pilum op wie het laatst aan het ritueel werkte. Hooguit 2 per PC,
   nooit op wie neer ligt of in de zetel zit. Gaat een PC voor het eerst naar 0: `Tension +1`.
4. Legendary (2 / 2 / 1 per fase) na de beurt van een ander, op een ander.
5. Eind van de ronde: stap 2 is af (niet in deze ronde) en de zetel is leeg = `Tension +1`. Spanning 6 = [A4.3](#a4).

[]{#spanning}**Spanning** (paneel `+1` / `-1`, of token S7 Tension):

- **+1** per mislukte ritueelworp (ook een gemiste aanval tegen AC 10).
- **+1** de **eerste** keer dat een PC door Mars naar 0 HP gaat (per PC één keer).
- **+1** per volle ronde ná de ronde van stap 2 waarin niemand in de zetel zit (de ronde van stap 2 zelf telt niet:
  zitten kan pas de ronde daarna).
- **0-1 Schoon · 2-3 Duur · 4+ Bijna mislukt.** Bij 6: A4, punt 3.

**Kettingen vast (lees voor):**

> *The fourth chain snaps taut with a sound like a great bow being strung. All four winches groan at once. The bronze on
> Mars cracks along every seam, and for the first time you can see what is under it: not flesh. Heat, and hunger.*

**Bloedlijn door:**

> *The last word of the binding, spoken backwards, does not echo. It is simply gone, and something goes with it: a thread
> you did not know you could feel, running from the spear in the box to every war you have ever heard of. Mars staggers.
> One of his hands goes slack around its pilum.*

**Iemand gaat zitten:**

> *The iron is warm, the way a chair is warm when someone has only just stood up from it. The four arms close, not
> roughly. Gently. The way you would close a door on a sleeping child.*

**Hintladder (ritueel):** (1) Mars spot met wat ze vergeten · (2) een gratis herinnering, DC 10 · (3) *"Chains. Blood.
Frame. He told you."*

#### Mars vanavond (Uitgehongerde Avatar, afgesteld op 5 PC's level 7) {#mars}

- **AC 22**, **16 zodra alle vier de kettingen vast zitten.** HP 300 (doet er niet toe). Speed 40 ft, kan F niet uit.
- Saves Str +16, Con +14, Wis +12, Cha +13. Resistent tegen niet-magisch B/P/S. Immuun vuur, gif; charmed, exhaustion,
  frightened, paralyzed, poisoned. Truesight 120 ft.
- **Legendary Resistance 3/dag**, weg zodra de kettingen vast zitten.
- **Divine Pilum:** +10, reach 10 ft of 60 ft, 2d6+5 piercing + 1d6 radiant. Knop: `Divine Pilum (phase: 4 / 2 / 1; T2)`
  (rolt het aantal van de fase).

| Fase | Wanneer | Multiattack | Legendary | Extra |
|---|---|---|---|---|
| 1 | kettingen los | **4 Pilum** (3 zonder T2) | 2 | AC 22, LR |
| 2 | 4 winches vast | 2 Pilum | 2 | AC 16, geen LR, speed 0 |
| 3 | bloedlijn door | 1 Pilum | 1 | geen Divine Smite |

- **Tuning (controleronde 5: Mars was te makkelijk; check met GM):**
  **T2 staat standaard aan**: fase 1 rolt 4 Pilums (volgens het bouwscript; de knop is niet met de hand nagelopen).
  Te zwaar? Klik op Mars `Tuning T2 off (3 pilums)`; terug met `Tuning T2 on (4 pilums)`. De regel "hooguit 2
  aanvallen per PC per ronde" blijft.
  **T1 is optioneel** (alleen als het ritueel te makkelijk loopt): knop `Lair (T1): pawl slips`, op initiatief 20, fase 1
  en 2, hooguit één keer per ritueel. Eén vastgezette winch springt los, tenzij er iemand binnen 5 ft van die winch
  staat. Niet willen: gewoon nooit klikken. **Glipt er een pal** (ronde 9, check met GM): klik `Unlock chain` op die
  winch en `Mars phase 1: chains loose` (de unlock-knop zet de fase niet zelf terug). Mars heeft weer AC 22 en 4 Pilum,
  maar **geen** Legendary Resistance terug. Stap 1 is weer open (DC 13); stap 2 kan pas de ronde nadat alle vier weer
  vast zitten. Geen Spanning. (Ronde 9 las de save: zonder eigenschap `MarsT2` rolt de knop 4.)

- **War Cry (Recharge 5-6):** binnen 30 ft, DC 18 Wis of frightened 1 minuut (opnieuw redden eind eigen beurt).
  Frightened = nadeel op aanvallen **en** ability checks zolang hij in zicht is. Immuun: Ursula in rage en de drager
  van Myling's Rest. Gaven mogen herrollen. **Extra opladen na een mislukte ritueelworp: hooguit één keer per ronde**
  (niet als sabotage B gedaan is). Knop `War Cry (recharge 5-6)`: rolt de d6 alleen in jouw chat (READY of not ready, met
  deze regels erbij); spelers zien alleen een sfeerregel. Is hij opgeladen, dan zeg jij de save (de GM-regel geeft de tekst).
- **Legendary:** `Legendary: Pilum Strike (1)` · `Legendary: Divine Presence (1)` (DC 18 Wis of frightened tot eind
  volgende beurt) · `Legendary: Divine Smite (2)` (volgende Pilum-treffer +3d8 radiant, alleen fase 1-2).
  **`(NOT TONIGHT) Summon the Fallen` vanavond niet gebruiken** (zie C6).
- **Doelkeuze:** Multiattack op wie het laatst aan het ritueel werkte, legendary op een ander. **Nooit meer dan 2 keer
  per ronde op dezelfde PC.** Nooit op wie neer ligt, nooit op wie in de zetel zit.
- **Spreuken:** Tiny Hut werkt niet in F. Opgeroepen wezens mogen alleen Help doen. De rest: [A7](#a7).

**Persoonlijke momenten in het ritueel (de juiste minuut):**

- **Eerste rondes, ieder één zin van Mars** (voorstel, check met GM):
  - Iris: *"Seventeen days your city burned. I remember every one of them. Do you?"*
  - Julia Jana: *"Your house kept my doors open for nine hundred years, daughter of Janus. Close them, and see who thanks you."*
  - Tanit: *"Write it down, little scribe. Rome wrote Carthage down too."*
  - Rivia: *"You built me a fine house, smith. I lived in it very well."*
  - Ursula: *"Your mother fed me for twenty years. Rome only finished the meal."*
- **Rivia ● (stap 1, begin F):** ze ziet als eerste de gebarsten pal op een winch. Fragment **R-2** (strookje). Het is de
  winch met de vastgeroeste pal uit F2: olie uit G geeft voordeel op die winch.
  Keuze: A repareren (gewone DC 13) / B de banden van de box gebruiken (die winch automatisch vast) / C laten
  (die winch DC 16).
- **Iris ● (stap 2, ≈ 2:40):** waarheid in plaats van bloed. Keuze: A haar kwelling hardop uitspreken / B het laten
  voorlezen uit haar dagboek / C toch bloed geven. A of B = de Bloedstap met voordeel.
- **Julia Jana ● (stap 3):** de deur van de zetel. Fragment **J-2** (strookje) als iemand gaat zitten. Keuze:
  A de deur openhouden zo lang het kan / B hem zelf dichtdoen / C zelf gaan zitten.
- **Ursula:** de bijl en de slag (zie boven).

**Lore-extra's F en G:** F1 de rand met namen (mars_01, na Religion of History DC 13) · F2 de winches (caesar_01,
open; op elke Chain Winch-token: knoppen `Lore: link to players` en `Lore: tier 2 on/off`) · F3 de ijzeren zetel (keepers_01, open) · G1 de kist (keepers_02, open: slinger (zwengel) = voordeel op één winch,
olie ×2, zalf 2×(2d4+2)) · G3 de tabletten (storeman_01, na History DC 13).

**Schrappen bij uitloop:** niets in het ritueel zelf. Om 3:15 geldt A4, punt 1.

---

### Scène 8. De speer breekt en de epiloog (3:15-3:45) {#s8}

**De speer breekt (altijd):** het brons barst met een geluid als een deur die dichtvalt. Het rode licht trekt het
altaar in. Mars staat er nog even, kleiner dan ooit. Zijn laatste woorden:

| Graad | Mars zegt |
|---|---|
| Schoon (0-1) | *"Well struck. ... I will be hungry for a very long time."* Hij buigt, bijna, en is weg. |
| Duur (2-3) | *"You paid more than you meant to. Remember that. I will."* Weg. |
| Bijna mislukt (4+) | Hij lacht, zonder vreugde. *"You closed it. Badly. I will hear every creak."* Weg. |

De Wight-generaal (alleen als hij in sessie 1 gespaard is): rijst één keer, *"I am glad I do not have to decide"*, en
is vrij. MapTool: hartslag `off`.

**Prijs per graad:**

| | Schoon | Duur | Bijna mislukt |
|---|---|---|---|
| **De zetel** | Vrij gekozen; de deur sluit zacht. Wakker, in vrede. | Vrij gekozen, maar de deur sluit hard. | Bij 6 Spanning nam de zetel wie de speer hield; anders vrijwillig, maar hij trekt. |
| **De anderen** | Iedereen −1 corruptie (alleen wie vanavond corruptie kreeg). | Eén PC (wie de slag sloeg) krijgt Handout 10: The Mark of Mars. | Iedere PC DC 14 Wis of +1 corruptie die blijft. Wie de slag sloeg: Handout 10. |
| **Naar boven** | Rustig. | Groepsworp Athletics/Acrobatics DC 12; mislukt = 2d6. | Instortend: groepsworp DC 15; mislukt = 4d6, de gaven zijn op. |
| **De wereld** | Vrede aan de grens, lang. | Eén laatste seizoen oorlog aan de Donau, dan rust. | De Marcomannische oorlog laait op; jaren. |

**De groepsworp kan niemand doden:** op 0 HP word je naar buiten gedragen, met een litteken (de speler beschrijft het).

**Naar boven (lees voor):**

> *The stair is longer going up. Nobody counts the steps. Behind you, the red light is gone, and in the dark where it
> was, someone is sitting very still in an iron chair, keeping watch. Then there is grey light ahead, and rain, the
> ordinary northern kind, and the skull's mouth, and outside it, the world.*

**Thusnelda** (als hij leeft) bij de schedelmond: *"The debt is paid. Not the way I thought."* Schoon: hij zingt ze
terug naar het dorp, en Hild kijkt hen voor het eerst aan. Duur/Bijna: hij zingt voor wie in de zetel bleef. Zit hij
zelf in de zetel: Gerlind zingt.

**Vindolanda:**

> *Vindolanda smells of woodsmoke and wet wool and bread. Legate Corvinus receives you in the principia with the door
> shut. He reads his own sealed orders in your hands, says nothing for a long time, and then reaches for Lucius's
> letters and his seal. He reads each name aloud as he presses the wax.*

**Burgerschap is een keuze per PC.** Julia is al burger. Vraag Iris, Tanit, Rivia en Ursula: aannemen of niet. Lees
elke naam voor die aanneemt. Augur Cassia zet een klein altaar neer voor wie in de zetel bleef. Aan de noordpoort
staat een bekertje wijn voor Varro's deur.

**Een jaar later.** Vraag eerst de speler: *"Where are you a year later?"* Verzin geen nieuwe feiten. Haakjes:

- **Iris:** Schoon/Duur: haar schaduw loopt naast haar; ze brengt de waarheid naar het juiste oor. Bijna: de schaduw
  wacht nog.
- **Julia Jana:** ze hield de deur open zo lang ze kon. Haar vader (senator in Rome) en Tanit's bewijs over de purperen
  streep. Gaan de deuren van Janus' tempel deze winter dicht?
- **Rivia:** de box is leeg, het OTHALAN-teken zit er nog in. Wat bouwt ze? Duur/Bijna: ze bewaart de box.
- **Tanit:** ze vertelt het zoals het was. Aan wie, waar? Gaat ze naar huis, naar het brood?
- **Ursula:** ze gaf een koning zijn rust. De bijl: gebroken, begraven of bij haar? Waar zingt ze, in welke taal?
- **Wie in de zetel zit** (ronde 14): die speler is **als laatste** aan de beurt, en krijgt de langste. Vraag: *"A year
  later, in the dark, what do you hear? Who comes to visit?"* Zij vertelt; de anderen mogen één ding zeggen dat ze
  meenemen naar de heuvel. Zit Thusnelda er: vraag de tafel wie hem bezoekt.
- **Een PC die stierf:** vraag de speler wie haar begraaft, en wat ze op de steen zetten.

**Schrappen bij uitloop:** "een jaar later" in één regel per speler. De epiloog zelf nooit.

---

## C. Tegenstrijdigheden: wat ik koos en waarom {#c}

Elke regel: **(check met GM)**. Mijn keuze staat al in deel B verwerkt.

| # | Wat botst | Keuze | Waarom |
|---|---|---|---|
| C1 | **Stone Golem HP:** 178 (cheat card ch4, build-log) of 120 (`creature_stats.json`, token). **AC:** 17 (cheat card) of 26 (oude macro), "open" in de nieuwe macro. | AC 17, HP 178 | SRD-waarden. Doet er vanavond weinig toe: ze ontsnappen, niemand vecht. |
| C2 | **Golem Slow:** DC 17 **Wis** (cheat card ch4) of DC 17 **Con** (macro). | Wis | Komt uit het statblok op de cheat card. Met de ontsnapregel speelt Slow bijna nooit. |
| C3 | **Shadow Demon:** +4, 2d6+2 (oude macro) of +5, 2d6+3 (statblok, nu ook in de macro). | +5, 2d6+3 | Statblok wint; de rest van de macro's volgt het statblok. Speelt alleen als Summon toch gebruikt wordt (C6). |
| C4 | **Dretch:** de opdracht noemde "Yochlol + 2 Dretch"; plan en MapTool-audit zeggen "niet nodig". | Geen Dretch | Log 11 dec: de kerker is leeg, geen gevechten buiten J en F. |
| C5 | **Yochlol:** plan = verschijnt altijd in ritueelronde 2 (68+40 HP, Slam 1d6+2 + **6d6** gif). Audit = alleen als de groep er bewust langs liep, 40 HP, 1 Slam 1d6+2 + **3d6** gif. De MapTool-knop rolt sinds 12 dec 3d6 (nieuwe knop `Slam (finale: 1x, 3d6)`). | Audit: alleen bij bewust erlangs, 40 HP, 3d6. Bij schrappen om tijd: niets. | Schrappen om tijd mag de spelers niet straffen. Rol de 3d6 gif met de hand. |
| C6 | **Summon the Fallen:** plan = max 1; macro en build hebben een verborgen Shadow Demon in F. Audit §2.7 = vanavond niet. Sabotage K = "geen Summon". Sinds 12 dec heet de knop `(NOT TONIGHT) Summon the Fallen` en zegt `Mars phase 1` "Summon the Fallen: NOT tonight". | Niet gebruiken. Knop negeren. Sabotage K is alleen sfeer. | De yochlol-regel vervangt Summon. Minder bijhouden in het drukste deel van de avond. |
| C7 | **Tanit of Tanis.** Het PC-token heet nu "Tanit bint Abdmelqart"; in MapTool bestaan nog `Lib:Tanis`, `Lib:Tanit` en "Tanis" in eigenschappen. Fragment T-1 eindigt op *"Accurate, Tanis."* De godin heet ook Tanit. | De PC heet **Tanit**. "Tanis" in T-1 laten staan: het is het koosnaampje van haar moeder. Zeg bij de godin altijd "de godin Tanit". | Spelerbestand `players/Tanit.json` zegt Tanit. De Lib-namen zijn alleen een MapTool-detail; niet aan tafel noemen. |
| C8 | **Myling:** token AC 12 / HP 22 / CR 1, of eindwaarden AC 11 / HP 13 / CR 1/2. | AC 11, HP 13 | De build zette de eindwaarden. Na de Rite of Rest speelt hij niet meer. |
| C9 | **Thusnelda-klok:** cheat card ch4 = 3 rondes (2 als vijandig); plan en macro = 2. | 2 rondes | Het dorp is vijandig sinds 15 nov. Knop `Ritual clock: start (2 rounds, village hostile)`. |
| C10 | **Speer op de steen:** cheat card ch4 = klok naar 1 en Mars begint met War Cry opgeladen. Plan = klok naar 1 en +1 Spanning. | Plan: klok naar 1 en +1 Spanning. War Cry opgeladen alleen als Thusnelda sterft. | Plan is nieuwer (10 dec) en past bij het Spanning-systeem. |
| C11 | **Duel:** plan = na 3 eerlijke treffers. Audit = 3 treffers of 3 rondes of onder de helft. | 3 treffers of 3 rondes of onder de helft (75 HP) | Zonder rondeplafond kan het duel 30 minuten duren. |
| C12 | **Wanneer gaat de box open?** Bogen: Rivia zelf, einde J (≈ 2:15). Audit: bij het altaar in F. Plan: de prijs van de glabrezu. | Eén moment, wanneer het ook is. Standaard: Rivia aan het einde van J. Ursula's DC 14 valt op dat moment, één keer. Is de box al open, dan vervalt het koopje. | Box vooraf open is de grootste knop voor de graad (Duur wordt het normale einde). Het koopje schrappen scheelt 5 minuten. |
| C13 | **Ursula's vloek:** DC 15 Wis bij elke treffer (`players/` JSON) of één keer DC 14 bij het openen. | Eén keer DC 14 | Aangenomen fix. Elke treffer een save haalt de spotlight weg van het ritueel. |
| C14 | **Ritueelstappen:** audit §3.2 = stappen mogen in dezelfde ronde op elkaar volgen. Spelers-audit = één stap per ronde. | Eén stap per ronde (minstens 3 rondes) | Aangenomen fix; anders kan een sterke ronde het ritueel in één klap beslissen. |
| C15 | **War Cry extra opladen:** plan = na elke misser. Audit = hooguit één keer per ronde. Optie B = alleen na mislukte bloedstap. | Hooguit één keer per ronde (sabotage B zet het uit) | Voorkomt de lus misser, War Cry, nadeel, misser. |
| C16 | **Spanning bij PC naar 0:** spelers-audit = elke keer. Encounter-audit = de eerste keer per PC. | Eerste keer per PC | Geen op-en-neer-teller door genezen. |
| C17 | **Vuurschalen:** "in each corner" (oude J-read-aloud, voorstel) of midden op elke wand (fix, kamers J4). | Midden op de wand. Read-aloud aangepast ("at each of the four walls"). | De tokens in `s7_finale.cmpgn` staan midden op de wand (build leest kamers J4). |
| C18 | **Verkeerde nis in K:** oude prep = skeletten. Nu = geen gevecht. | Geen skeletten; botten schuiven, box zoemt | Log 11 dec: geen gevechten buiten J en F. |
| C19 | **Iris' Carthago-spoor:** kamers K5 = hanger van de godin Tanit aan de tiendhaken in K (staat in MapTool, met clip carthage_01). Bogen = Punische steen aan de wand van J als trigger voor fragment I-1 (≈ 2:10). | Beide laten staan: K5 als lore in K. I-1 afspelen aan de wand van J, ook als daar geen token staat (vertel de steen). Bij uitloop: I-1 in K bij K5. | K5 bestaat al in de save; de wand van J is het eerste dat geschrapt wordt. |
| C20 | **Mars' regel tegen "een PC met corruptie 5":** vervalt (iedereen 0). | Vijf persoonlijke Mars-zinnen, één per PC | Voorstel uit de bogen. |
| C21 | **Janus' knop `Voice: Threshold of Janus`** zei "Mars is neither good nor evil... Choose how you cross". Er is geen keuze meer. | Opgelost 12 dec: de knop toont nu de vraag uit scène 6. Lees de vraag zelf voor; de knop zet hem in de chat. | De oude tekst botste met het besluit van 10 dec. |
| C22 | **Iris' oorlog:** oude prep = "ouder dan Rome". Log 11 dec = Rome tegen Carthago. | Carthago | GM-besluit. Het verbond met Hades blijft oud; haar oorlog is Carthago. |
| C23 | **Julia's vader:** sessie 3-4 = aan de Rijn. Spelerbestand = senator in Rome. | Senator in Rome | Spelerbestand wint. De ring in N is van Brutus, niet van de Jana's. |
| C24 | **Burgerschap:** plan = iedereen wordt *civis Romanus*. Bogen = keuze per PC. | Keuze per PC | Ursula, Tanit en Iris komen uit volken die Rome versloeg. |
| C25 | **Welke save?** Plan en log noemen `15nov.cmpgn`; cheat card ch5 noemt `3nov`. | `s7_finale.cmpgn` | Gebouwd vanaf 3nov (15nov mist 2 plaatjes). |

---

## D. Open vragen voor Chris (belangrijkste eerst) {#d}

Zonder antwoord geldt de standaard. De volledige, ontdubbelde lijst (alle rapporten samen) staat in
`s7_START_HIER.md`, deel 4.

| # | Vraag | Standaard |
|---|---|---|
| 1 | Spelen we de regels van **2014 of 2024**? | 2014 (DMG 2014; alle DC's en Mars' getallen zijn daarop gebouwd). |
| 2 | **Tanit naar level 7:** hoe verdelen? | Bard 6 / Warlock 1 (alternatief Bard 5 / Warlock 2). |
| 3 | **Wanneer gaat de box open?** | Rivia aan het einde van J; het koopje vervalt; Ursula's DC 14 dan. |
| 4 | **Summon the Fallen** aan of uit? | Uit (de yochlol-regel vervangt het). |
| 5 | **Stone Golem AC en HP?** | AC 17, HP 178 (en ze vechten toch niet). |
| 6 | **Yochlol** alleen als de groep er bewust langs liep, en geen Dretch? | Ja. |
| 7 | **Speer op de steen:** +1 Spanning (plan) of War Cry opgeladen (cheat card)? | +1 Spanning. |
| 8 | **Nachtmodus** (fakkels, Vision NIGHT) aan? | Uit. Fog met de hand per kamer. |

De drie vragen aan de spelers (Myling's Rest, Hild's lied, de raadsels van het boslicht) staan in
`s7_bericht_spelers_CONCEPT.md`.

---

## E. Vóór zondag in MapTool (kort) {#e}

- Laad `s7_finale.cmpgn`. Loop K → J → F door met de knoppen van het paneel.
- Kijk als speler of de hover op Notes werkt.
- Controleer het plaatje van het Mars-token vóór de onthulling (het is nu een vrouw met een witte hoofddoek).
- De PC's staan niet op BloodOmenss: knip en plak ze, of gebruik het portal in het paneel.
- **BloodOmenss is voor spelers verborgen tot het portal** (sinds 13 dec; anders kon een speler K al vooraf openen). Het
  paneel-portal `skull hill → K` en `Show players room` maken de kaart zelf zichtbaar. Werkt dat niet: menu **Map**,
  vinkje **Player Visible** aan terwijl BloodOmenss open staat.
- PC-tokens staan sinds 12 dec op level 7 (bouwscript, waarden uit `s7_audit_spelers.md`). Vergelijk de HP met de
  bladen van de spelers zelf; niet raden.
- Controleer op Fort Vindula: twee golems (Large, GM-laag) en drie naga's (GM-laag; twee maak je in scène 2 zelf zichtbaar); de oude save had er 6 en 3.
- **Wat in MapTool gezien is** (controleronde 1, `s7_visuele_qa.md`): laden zonder fout, speler verbindt, beide portals,
  het paneel en de lore-popups, de hartslag, lopen K → J → F. **Niet gezien:** de zuidkamers lopend, geluid, strict
  ownership (ronde 8/10: nu gezien, zie `s7_ronde08_10_hertest.md`), jouw eigen computer, en de knoppen die op 12 dec bijkwamen (Mars-tuning T1/T2, `Legendary: Spatha (1),
  full fight only`). Die komen uit het bouwscript; rondes 7 en 8 testen ze.
- Spelers zien vanuit K door de opening bij het botgordijn een stukje van J (D17). Geeft niets: Vercingetorix staat stil.
- **Na wijzigen van de .md:** maak de HTML opnieuw met pandoc. De stijl staat in de `<head>` van `s7_avondboek.html`;
  bewaar die en geef hem mee met `-H`.

---

## F. De privé-fragmenten (tekst om voor te lezen) {#fragmenten}

Er zijn nog **geen opnames** van deze fragmenten (geen bestand in `audio/clips/`). Overal waar dit boek "opgenomen clip"
of "strookje" zegt: lees het fragment zachtjes voor aan die ene speler, of geef haar je scherm of een geprint
strookje. Elk fragment is voor één speler. Na afloop kiest zij wat ze deelt; vraag nooit "wat hoorde je?".
Bron: `s7_persoonlijke_bogen.md` §8 (daar staan ze ook; houd beide gelijk). Alles hier is voorstel, check met GM.

#### Iris {#f-iris}

**I-1. "Seventeen days"** · *Trigger:* ze raakt de Punische steen met het teken van de godin Tanit aan de wand van J (≈ 2:10).
*Wat alleen zij weet:* de god herinnert zich Carthago en biedt haar wraak aan; de godin Tanit wijst haar de andere weg.
*Leidt naar:* §1, de keuze bij stap 2 (hardop, dagboek of bloed).

> The stone is warm, like a hearth someone left a moment ago. You hear a voice you know from nightmares: easy, patient, hungry. "I was there. Seventeen days. I ate well." It laughs. "Give me one more war, little shadow, and I will give you every Roman who ever held a torch. Your family will be paid in full." Under the laugh, very far away, the sea. Then another voice, a woman's, the moon in it. "He offered me the same, daughter, once. I said no, and I am still here. He is the one who is starving." Your shadow leans toward the red light. It does not move without you. Not yet. It is waiting to see which of them you feed.

**I-2. "They are all there"** · *Trigger:* ze telt de beenfiguurtjes in K (≈ 1:05).
*Wat alleen zij weet:* haar figuurtjes zijn compleet; iets onder de grond telt ook.
*Leidt naar:* de epiloog-vraag "who did you find, when you went home?" en haar zetel-twijfel.

> You count them twice, because your fingers do not believe it the first time. All there. Not one missing. Somewhere far from here, someone you love has just woken in the dark, frightened, and does not know why. Then it passes, and they sleep again. Below you, something else is counting too. It counts the way a merchant counts coins he has not been paid. It has your name on a list. It has a great many names. "You could make the list shorter," the shadow says, in your own voice. "Or you could go home." It does not say which one is braver.

#### Julia Jana {#f-julia}

**J-1. "Which way"** · *Trigger:* ze legt een Janus-munt op de drempel (2:20).
*Wat alleen zij weet:* Janus laat haar haar vaders twee gezichten zien: trots en angst. En: de deur sluit alleen met iemand erachter.
*Leidt naar:* §2, de zetel-keuze (openhouden, dichtdoen, zelf zitten).

> The coin is cold, then warm. For a heartbeat you are on the stair from your dream, and the faces on the door are your father's again. But this time they speak one after the other. The old face: "Come home with a name the Senate cannot ignore." The young face, quieter: "Come home." He did not tell you about the second one. He never would. Then Janus himself, both voices a breath apart: "Child of my house. You asked how to close my doors. Tonight you will see the price walk up to a chair and sit down. You will want to keep it open. You may. For a while. A door that never closes is only a wound."

**J-2. "Last of the name"** · *Trigger:* iemand gaat in de ijzeren zetel zitten (F, stap 3).
*Wat alleen zij weet:* als zij zit, eindigt de naam; Janus zegt niet wat juist is.
*Leidt naar:* de laatste beslissing in §2.

> The iron arms begin to close, slow as a gate in winter. Only you hear it: the hinge. Every door you have ever guarded had this sound. "For as long as Rome has had gates," Janus murmurs, "a Jana has stood at them. You can hold this one open. You can close it. Or you can stand behind it yourself, and the name ends here, in the dark, doing the one thing it was made for." A pause. "I will not tell you which. Your father would. That is the difference between us."

#### Tanit {#f-tanit}

**T-1. "The ash"** · *Trigger:* de as van Vercingetorix valt op de steen (einde J, ≈ 2:10). Dit is het voorteken uit §3.
*Wat alleen zij weet:* als het ritueel slecht gaat, gaat de oorlog naar de Donau, naar Ursula's volk.
*Leidt naar:* §3, precies zeggen, zachter maken of alleen aan Ursula.

> The ash does not fall the way ash falls. It drifts, all of it, east. The four fires bend after it like reeds in a current. You have read a hundred signs for officers who wanted good news, and you have never once given them anything but what you saw. You see this: if the door closes badly, the hunger goes east. To the great river. To the people who still sing in the old tongue. To her people. Behind you someone asks, "What do the signs say?" You can smell bread. Your mother's voice, very close: "Accurate, Tanis. Even now."

**T-2. "The purple"** · *Trigger:* de hoofdmannen noemen de streep, of ze vindt de purperen wol in N.
*Wat alleen zij weet:* de verf op de mouw van de man die betaalde kwam uit haar eigen stad.
*Leidt naar:* de laatste bladzijde van haar kroniek (epiloog).

> You know this colour by smell before you know it by sight: the sea, the rot of shells, the vats behind your family's house. Your family's purple, on the sleeve of the man who bought this war. Not your family's hand. Their dye. Their profit. The chronicle is heavy in your bag. Rome erased Carthage by writing it down wrong. You could write this down wrong too. A small omission. Nobody would know. Your own voice answers before you can stop it: "Knowledge is the only authority that can't be revoked." Then the question is not whether you write it. It is whether you can still go home after you do.

#### Rivia {#f-rivia}

**R-1. "Not something that bargains"** · *Trigger:* ze legt haar hand op de box in J, voordat de glabrezu spreekt (≈ 2:15).
*Wat alleen zij weet:* ze kan hem zelf openen, en Vulcan zegt dat dat de enige eerlijke manier is.
*Leidt naar:* §4, de box-keuze (zelf openen, koopje, dicht laten).

> The box hums against your palm, two hungers grinding against each other like bad gears. You built this. Every joint is yours. Then a sound under the hum: a hammer, far below, keeping time. "You are going to hear an offer," Vulcan says, without looking up. "Someone will open this for you, and call it fair. It will not be fair. It never is." The hammer rings once. "It is your lid, little smith. Open it yourself, part them yourself, and nobody owns a piece of you afterward. Or keep it shut and carry the weight to the end. Both are honest work. Only one is a trade."

**R-2. "On time"** · *Trigger:* ze ziet de gebarsten pal op Caesars winch (F, begin).
*Wat alleen zij weet:* deze keer is ze vóór de ramp bij het kapotte ding.
*Leidt naar:* §4, repareren, de box slopen of laten.

> A cracked pawl. You see it before anyone else has even seen the winches. Your hands are already moving. Somewhere, a long time ago, there was a city, and a gate nobody fixed, and you were too small and too slow. This is not that city. Under the crack, beside the charging bull of Caesar's legions, is a mark you know: hammer and tongs. Someone made this for exactly tonight, two hundred years early, and left one flaw, as if they knew who would come. "There," says the smith's voice, almost proud. "You are on time. For once, you are on time. Now choose what you mend it with."

#### Ursula {#f-ursula}

**U-1. "Daughter of the boar"** · *Trigger:* ze ziet de verse ever-standaard van de Marcomannen aan de wand van J (na het duel).
*Wat alleen zij weet:* de god eet haar volk nu, deze winter; de graad van het ritueel raakt hen.
*Leidt naar:* haar motief in het ritueel (§5) en de burgerschap-keuze in de epiloog.

> The boar is new. The blood on the cloth is still dark. This year. This river. Your people. A voice you know from the box, your own voice only happier: "Take the axe back. Go home and finish it. Your mother's war is still warm." And under it, the old king's voice, tired, kind: "That is what he wants you to hear. Every border war is a meal. Starve him, and the boar lives to grow old." You think of the song your grandmother sang in the old tongue. Nobody in this room knows the words but you.

**U-2. "Outlive it"** · *Trigger:* de laatste minuut van Vercingetorix, alleen als zij hem haar naam of het verhaal van haar moeder gaf.
*Wat alleen zij weet:* hij spreekt haar persoonlijk aan, als dochter van een leider zoals hij.
*Leidt naar:* de bijl (mee op het aambeeld of houden) en de zetel-vraag.

> His hand is lighter than ash. "They took me to Rome too," he says, so only you can hear. "They walked me through the streets and the people cheered. They will have cheered for her as well." He almost smiles. "She won every fight but the last. So did I. That is not losing, girl. That is being outnumbered by time." His grip tightens once. "Do not finish our war. It has no end, I looked for one for two hundred years. Outlive it. Sing at somebody's wedding. That is a victory he can never eat."
