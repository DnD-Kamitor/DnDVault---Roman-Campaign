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

> **Wat is er veranderd (doorloop met Chris, 12 dec avond; staat ook in `CAMPAIGN_LOG.md`)**
>
> - **Iris speelt niet** (speler afwezig). Haar momenten gaan naar de anderen; zie [A3](#a3). Aan tafel: 4 spelers.
>   Mars: `Tuning T2 off (3 pilums)` (check met GM).
> - **Geen gevechten bij falen.** Elke scène heeft een label (gevecht, vaardigheidsuitdaging, val, raadsel, rollenspel)
>   en een **beloning** en **straf** met mechaniek. Straf = schade, Spanning, corruptie, max HP, nooit extra gevecht.
> - **Monsters nog maar vier soorten:** skeletten, wraiths (de hoofdmannen), Vercingetorix, de oorlogsgod met twee
>   schaduwwolven. **Weg:** golems, Bone Naga's, yochlol, glabrezu. Hun knoppen in MapTool negeren.
> - **Gaard:** klok af = Thusnelda's bloed bereikt de steen (geen golems). **Brug:** pelgrimsrite (geen naga's).
> - **K:** poortwachters met raadsel; **TIWAZ** = doorgelaten, **OTHALAN** = eerlijk fout maar ze worden vrij en biechten,
>   **FEHU** = fout. Fout = elke wraith één Life Drain (MM Wraith). Geen initiatief.
> - **Galerij van Kampioenen** tussen K en J, met **Caesars geest** vóór de drempel van Janus.
> - **I (de pomp) blijft erin.** **J:** Vercingetorix zegt nooit "Gaul"; laatste vraag over **Gergovia**. Ursula's bijl
>   wordt in het gouden vuur **gereinigd**.
> - **Janus is vastgespijkerd** aan de spectrale Poorten van de Oorlog en is een **bondgenoot**. Bevrijden =
>   vaardigheidsuitdaging, 3 successen vóór 2 mislukkingen.
> - **De oorlogsgod doet zelf het koopje** (geen demon) en **wil niet dat de speer breekt**. Al zijn regels zijn nieuw.
> - **F:** het altaar wordt een **aambeeld** (niet in het midden), dode graankorrels, levende vloer. **Bloedstap DC 16**
>   (was 14). Na de kettingen: **aambeeld-pad** (Duur) of verborgen **ploeg-pad** (Schoon).
> - **De zetel = de post van de deurwachter.** Janus (als bevrijd), Thusnelda, of een PC die het zelf kiest.
> - **Schoon einde = echte alternatieve geschiedenis**: de deuren van Janus dicht, oorlog alleen via de fetiaal-rite.
> - Privéberichten per speler (WhatsApp) staan **niet** in dit boek: privébestand in de privé-repo.

> Lees dit blad vóór je begint. Aan tafel: kijk hier eerst, klik dan door naar de scène (de links springen erheen).
> Tijden zijn **tafeltijd** (0:00 = het eerste voorleesstuk). Knopnamen staan er letterlijk zoals in MapTool.

### Tijdplan en knoppen per scène {#tijdplan}

| Tijd | Scène | MapTool (kaart · knoppen) | Moet erin |
|---|----|---------|----|
| 0:00-0:10 | [0 Ontwaken](#s0) | Fort Vindula · gaven-kaartjes op tafel | 4 gaven uitdelen (Iris' veer blijft liggen) |
| 0:10-0:40 | [1 Zuidelijke Gaard](#s1) | Fort Vindula · Thusnelda `Ritual clock: start (2 rounds, village hostile)`, dan `Ritual clock: next round` · paneel Portal `South Grove → skull hill` | Thusnelda doorzien of zijn bloed bereikt de steen |
| 0:40-0:55 | [2 Pelgrimspad](#s2) | Fort Vindula, de heuvel · paneel Portal `skull hill → K` | de rite leren of breken |
| 0:55-1:20 | [3 K, poortwachters](#s3) | BloodOmenss · paneel Show players room `K` · Heartbeat `0 slow` | raadsel: TIWAZ, OTHALAN of FEHU |
| 1:20-1:30 | [4 I, de pomp](#s4) | Show players room `I` | de groei kalmeren of de pilaar verbranden |
| 1:30-1:40 | [Pauze](#pauze) | | short rest in K |
| 1:40-1:50 | [Galerij](#galerij) | gang K → J, verteld | alkoven, geen gevecht |
| **1:50-2:25** | [5 J, Vercingetorix](#s5) | Show players room `J` · Heartbeat `1 fast` · Vercingetorix `Champion's Duel`, `Dread Spatha (×3 Multiattack)` · vuurschalen `Light the bowl` · na zijn dood Heartbeat `2 double` | duel, Zonnepad, bijl reinigen, laatste minuut |
| 2:25-2:30 | [Caesars alkoof](#caesar) | gang J → drempel, verteld | Caesar |
| 2:30-2:45 | [6 Janus, F, de oorlogsgod](#s6) | Heartbeat `3 silence` · Janus `Voice: Threshold of Janus` (oude tekst, zie scène 6) · Show players room `F`, Heartbeat `2 double` | Janus bevrijden (3 vóór 2), het koopje |
| **2:45-3:25** | [7 Ritueel](#s7) | Mars `Mars phase 1: chains loose` · paneel Tension, Sabotage `apply now`, Ritual step `next` · winches `Lock chain` | kettingen, bloed, aambeeld of ploeg |
| **3:25-3:50** | [8 Speer breekt, epiloog](#s8) | Heartbeat `off` | graad, prijs, een jaar later |

**Harde checkpoints** ([A1](#a1)): **1:50** scène 5 begint (in J, iemand spreekt Vercingetorix aan) · **2:45** initiatief in F · **3:25** speer gebroken (anders "Enough", [A4.1](#a4)).

**Onthullen** (ronde 14, getest 12 dec): alle NPC's staan verborgen op de GM-laag. Eén klik in het **GM-paneel**, groep
**Onthul**: `Onthul: Thusnelda 1 (Gaard)` bij aankomst in de Gaard · `Onthul: hoofdmannen (K)` bij binnenkomst in K ·
`Onthul: Thusnelda in K (kwam mee)` · Vercingetorix staat al zichtbaar in J · `Onthul: Janus (drempel)` ·
`Onthul: Mars (verbergt Glabrezu)` als hij uit het licht stapt. **Niet meer klikken:** `Onthul: golems 3+4 (klok 0)`,
`Onthul: 2 naga's (brug)`, `Onthul: Glabrezu (koopje)` (die monsters zijn geschrapt). Zien spelers zwart: **Show players
room** schuift alleen het beeld, fog open je met de hand (Expose). Lees gewoon voor; het token is bijzaak.

**Schrapvolgorde** ([A2](#a2)): lore-clips en ○-momenten → galerij op 3 alkoven → Gaard 10 min → pelgrimspad 5 min → duel weg →
Janus' uitdaging op 1 worp → "een jaar later" één regel. **Nooit schrappen:** I (de pomp), Caesars alkoof, Janus' vraag,
ritueel, laatste minuut van Vercingetorix, ●-momenten in F, epiloog.

### Wie krijgt welk moment {#momenten}

● = groot moment (niet schrappen) · ○ = klein (eerst schrappen). Fragmenttekst: [deel F](#fragmenten).

| Tijd | Wie | Waar en wat | Fragment |
|--|---|------|---|
| 0:00 | iedereen | gave (kaartje) | |
| 0:10 | Ursula, Tanit | Ursula grijpt Thusnelda; Tanit leest de tekens | |
| 0:40 | Ursula ○ · Julia Jana ○ | "spread out" (afstand houden is de rite) · zij kent de pelgrimsgebeden | |
| 0:55 | **Tanit ●** | lost het raadsel van de poortwachters op; belofte aan de hoofdmannen | T-2 als de streep valt |
| 0:55 | Rivia ○ · Ursula ○ | OTHALAN in de nis · TIWAZ, de god van haar volk | |
| 1:20 | **Rivia ●** | de pomp: ze ziet hoe het werkt en zet hem stil (was Iris) | |
| 1:40 | iedereen ○ | een alkoof per speler in de galerij | |
| 1:50-2:15 | **Ursula ●** | het duel, de gereinigde bijl, de genadeklap | U-2 (alleen als ze haar naam gaf) |
| ≈ 2:15 | **Tanit ●** | de as drijft naar het oosten | T-1 |
| ≈ 2:20 | **Rivia ●** | hand op de box: zelf openen of dicht | R-1 |
| 2:25 | Julia Jana ○ · Tanit ○ | Caesars geest: zij kennen de grenzen die hij brak | |
| 2:30 | **Julia Jana ●** | Janus bevrijden: de naam Clusivius, de offerande | J-1 |
| 2:45 | **Rivia ●** | gebarsten pal op een winch (stap 1) | R-2 |
| 2:45 | Tanit ○ | hoornsignaal: voordeel op één winch-ronde | |
| stap 2 | Julia Jana ○ · Tanit ○ | het bloed op het aambeeld, of de waarheid | |
| stap 3 | **Ursula ● / Rivia ●** | de slag met de gereinigde bijl · of Rivia stript de speer tot de obsidiaan (ploeg) | J-2 bij de zetel |
| 3:25 | iedereen | "een jaar later", burgerschap per PC | |

### DC's op één plek {#dcs}

| Scène | Worp |
|-|--------|
| 1 Gaard | doorzien Religion/History of Arcana DC 14 · overtuigen met bewijs Persuasion DC 14 (voordeel), alleen woorden DC 18 · vastpakken Athletics DC 13 · klok af: Thusnelda's bloed op de steen |
| 2 Pelgrimspad | de rite leren: Religion/History DC 13 · nadoen of faken: Performance/Deception DC 13 · gebroken: 3d6 zuur, DC 12 Wis of +1 corruptie |
| 3 K | raadsel (geen worp, antwoord in de nis) · hint History DC 13 · fout: elke wraith Life Drain +6, 4d8+3 necrotic, DC 14 Con of max HP omlaag |
| Zijkamers | box daar Con DC 14 · pijlplaat C1 DC 15 Dex of 3d6 · naald N2 DC 12 Con of 2d6 |
| 4 I | de groei begrijpen Nature/Investigation DC 14 · mislukt: DC 13 Con of poisoned tot short rest · pilaar: vuur of radiant, geen worp |
| Galerij | relikwie aanraken: DC 13 Wis of 2d6 necrotic (of +1 corruptie) |
| 5 J | Zonnepad hint Investigation DC 13 · duel: hij +9, 1d8+5 + 2d8 necrotic · Fear Aura DC 15 Wis (alleen vol gevecht) |
| 6 Janus | naam Religion/History DC 15 (Julia DC 13, voordeel) · volgorde DC 15 Wis · offerande Religion DC 14 · biecht History/Persuasion DC 15 · spijker Str DC 16 · mislukt: 2d6 necrotic + 1 Spanning |
| 7 Ritueel | kettingen DC 13 · **bloed DC 16** (+2 met amber OTHALAN) · speer AC 10 of DC 15 Str · War Cry DC 18 Wis · Ursula één keer DC 14 Wis (vervalt als de bijl gereinigd is) |
| 8 Naar boven | Duur DC 12 (2d6) · Bijna mislukt DC 15 (4d6) · Bijna: iedereen DC 14 Wis of +1 corruptie |

### Spanning, gaven en Mars in het kort {#kort}

- **Spanning** ([details](#spanning)): start +1 per bron (Thusnelda's bloed op de steen · speer op de stenen · koopje aangenomen · speer en bijl nog
  samen bij initiatief · mislukte Janus-worpen · bloed op de drempel), dan sabotage (max −2). **+1** per mislukte ritueelworp · **+1** eerste keer dat een PC door
  Mars naar 0 gaat · **+1** per volle ronde na stap 2 zonder iemand in de zetel.
  **0-1 Schoon · 2-3 Duur · 4+ Bijna mislukt · 6 = de zetel sluit** ([A4.3](#a4)).
- **Gaven:** één herrol per PC, tegen Mars of de speer. Knop op token S7 Tension (`Gift: Feather (Iris)` enz.) of het paneel.
- **Mars (de oorlogsgod):** AC 22, **16** zodra 4 kettingen vast · fase 1/2/3 = **3**/2/1 Pilum (met 4 spelers T2 uit;
  zie [Mars](#mars)) · twee schaduwwolven doen zijn legendary actions · nooit meer dan 2 aanvallen per PC per ronde · nooit op wie neer ligt of in de zetel zit.
- **Eén ritueelstap per ronde.** Stap te vroeg: actie weg, geen Spanning.

### Als ... dan (snel opzoeken) {#index}

| Als | Ga naar |
|-----|----|
| het 3:25 is en de speer is nog heel | [A4.1 "Enough"](#a4) |
| iedereen neer ligt | [A4.2](#a4) |
| Spanning 6 bereikt | [A4.3 en A4.4](#a4) |
| een PC de derde death save mist | [A4.5](#a4) |
| ze terug naar het noorden willen | [A4.6](#a4) |
| Mars op 0 HP staat | [A4.7](#a4) |
| de box opengaat (wanneer dan ook) | [A3 Ursula's vloek](#a3) · [box in F](#s6) |
| ze niet naar de Gaard gaan | [scène 1](#s1) |
| ze Thusnelda slapen of betoveren | [scène 1](#s1) |
| ze de pelgrimsrite breken of de brug aanvallen | [scène 2](#s2) |
| ze TIWAZ, OTHALAN of FEHU kiezen, of de hoofdmannen weg zijn | [scène 3](#s3) |
| ze de hoofdmannen aanvallen | [scène 3](#s3) |
| de groep splitst | [A3](#a3) |
| ze een zijkamer in gaan | [Zijkamers](#zijkamers) |
| I is overgeslagen | [scène 4](#s4): niets |
| ze een relikwie in de galerij pakken | [Galerij](#galerij) |
| ze Janus willen bevrijden | [scène 6](#s6) |
| niemand Vercingetorix wil doden | [scène 5, "Wil niemand"](#s5) |
| ze weigeren met hem te praten | [scène 5, volledig gevecht](#s5) |
| iemand het duel breekt | [scène 5](#s5) |
| ze Vercingetorix willen meenemen | [scène 5](#s5) |
| iemand F in wil vóór zijn dood | [scène 6, zachte grendel](#s6) |
| ze Janus aanvallen | [scène 6](#s6) |
| de oorlogsgod zijn koopje doet | [scène 6](#s6) |
| ze de ploeg vinden of willen ploegen | [scène 7, ploeg-pad](#ploeg) |
| Brian toch meedoet | [A3, als Brian meedoet](#a3) |
| iemand een stap te vroeg doet, de speer te vroeg wil breken, of niemand gaat zitten | [scène 7](#s7) · [Spanning](#spanning) |
| de speer om 3:25 niet in F is | [A4.1](#a4) |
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
| **1:50** | Galerij voorbij, **scène 5 begint** (iemand spreekt Vercingetorix aan of loopt naar de baar) | Pauze korter (10 min). Galerij op 3 alkoven. Zijkamers: één zin per kamer. Duel op 2 rondes. |
| **2:45** | **Initiatief in F** | Janus' uitdaging op één worp (de naam), koopje in twee zinnen. |
| **3:25** | **De speer is gebroken** | Vangnet "Enough" (A4, punt 1). Geen discussie, direct doen. |

Tussenstappen (zacht, telkens uiterlijk), met wat je dan schrapt: 0:40 uit de Zuidelijke Gaard (zo niet: nu de
10-min-versie) · 0:55 over het pelgrimspad, in K (zo niet: één worp per speler) · 1:30 pauze begint · 1:40 galerij ·
2:25 uit J, bij Caesar (zo niet: Vercingetorix knielt bij de volgende treffer; ○-momenten aan de wanden weg) · 2:30 bij
Janus · 3:35 epiloog begonnen.

### A2. Schrapvolgorde bij uitloop (in deze volgorde) {#a2}

0. Lore-extra's (de clips) en de ○-momenten aan de wanden van J (Ursula's ever-standaard).
   Zijkamers die de spelers toch willen zien: één zin en één object per kamer, geen clip.
1. De galerij naar 3 alkoven (Vercingetorix, de legaat, Romulus' voor). Caesar blijft.
2. Zuidelijke Gaard naar 10 minuten (de 10-min-versie, zie scène 1).
3. Pelgrimspad naar 5 minuten (één worp per speler).
4. Vercingetorix knielt zonder duel (zon-geraakt wapen laten zien, belofte, klaar). Hij knielt **voor Ursula**; zij
   geeft de zon-slag. Zo houdt ze haar moment.
5. Janus' uitdaging op één worp: de naam (Clusivius). Gelukt = vrij, mislukt = blijft genageld (hij helpt toch).
6. "Een jaar later": één regel per speler.

**Nooit schrappen:** kamer I (de pomp), Caesars alkoof, Janus' vraag, het ritueel, de laatste minuut van Vercingetorix,
de ●-momenten in F, de epiloog.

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
  **Is de bijl gereinigd in het gouden vuur van J** (scène 5), dan geldt de vloek niet meer voor die bijl.
- **Labels, beloning en straf** (GM-besluit 12 dec): elke scène begint met **Type**, **Beloning** en **Straf**. Straf is
  altijd schade, Spanning, corruptie, een conditie of max HP: **nooit een extra gevecht**. Is iets onduidelijk aan tafel,
  dan geldt: de tempel is een werkende tempel. Wie de rite volgt, komt veilig door; wie de rite breekt, krijgt de straf.
- **Box binnen 30 ft:** nadeel op kalmerende Persuasion (Religion niet), +2 Intimidation, ondoden voelen de groep
  van verder weg.
- **Regels 2014** (DMG 2014, de DC's zijn daarop gebouwd), tenzij Chris anders zegt (zie deel D).
- **"Mars waits" (voor jou):** ben je het overzicht kwijt, zeg dan *"Mars waits. He is in no hurry."* Neem een
  minuut, of vijf. Niemand verliest er iets door: geen Spanning, geen extra aanval. Je mag altijd pauze nemen; het
  boek wacht.
- **Ontbreekt er een speler** (voorstel ronde 14, check met GM): die PC loopt mee maar doet niets dat telt. Mars valt
  haar niet aan, ze kan niet in de zetel en ze doet geen ritueelworp. Haar fragmenten en ○-momenten vallen weg.
  Per speler:
  - **Iris (zondag afwezig, Chris 12 dec):** ze is er niet; laat haar ook niet als figurant meelopen (zeg in de fictie:
    ze bleef bij de schedelmond op wacht, of verkent boven; zij kan het epiloog-bericht later krijgen). Haar momenten
    gaan naar: **de pomp (I) → Rivia** (Investigation DC 14 in plaats van Nature) · **de kloof (T2) en "Clusivius" →
    Julia Jana** (lore, DC 13 met voordeel) · **de Spaanse ketting** (voordeel eerste winch) **→ Tanit** (het verhaal
    van Sparta's geketende god, History DC 12) · **de groei langs de voor sturen → Julia Jana** (Twilight: licht laat
    de groei wijken) · **Carthago (I-1) en de beenfiguurtjes (I-2): vervallen.** Gave "veer": blijft liggen.
    Mars: `Tuning T2 off (3 pilums)` (4 spelers; check met GM).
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
- **Als Brian meedoet** (misschien, Chris 12 dec; speelde sinds sessie 2 niet): half-ork **Berserker**, Foederatus,
  Folk Hero; spreekt gebroken Latijn (woorden van hooguit 2 lettergrepen), begrijpt alles. Zijn blad staat op level 4:
  **speel hem op level 7** (snel: HP 45 + 3×(1d12 gem. 7 + 3) = **75**, Extra Attack, Feral Instinct (voordeel op initiatief),
  Mindless Rage (immuun charmed/frightened in razernij), AC 17, Athletics +7, Str save +6). Geen MapTool-token op
  BloodOmenss: kopieer een PC-token en hernoem (of gebruik een fiche). Zet Mars dan terug op `Tuning T2 on (4 pilums)`.
  Momenten voor hem (alle ○, behalve één ●):
  - **Gaard:** de tweede grijper; Thusnelda meeslepen met voordeel.
  - **Pelgrimspad:** hij kent de krijgersrite van zijn eigen volk (Tiwaz): voordeel voor wie hem nadoet.
  - **K:** de hoofdmannen spreken hem aan als een van hun eigen mannen: *"You could have stood with us."*
  - **J:** het duel is van Ursula; hij bewaakt de vuurschalen. Fear Aura raakt hem niet in razernij.
  - **F ●:** de zwaarste winch (de vastgeroeste, uit F2): hij trekt hem in één keer vast (Athletics, voordeel). En bij het
    ploeg-pad trekt hij vooraan, als de os.
  - Gave: hij heeft er geen kaartje voor; geef hem de schakel samen met Ursula (één herrol voor hen samen), of laat het.
- **Splitst de groep:** wissel elke 5 minuten van groep; de klokken in A1 lopen voor iedereen. Wie de box draagt,
  bepaalt waar de hartslag en de box-regels gelden.

### A4. Vangnetten: de speer breekt altijd {#a4}

1. **3:25, "Enough".** Kijk aan het eind van de ronde die om 3:25 loopt. Is de speer dan nog heel: Mars laat zijn
   pilum zakken. Alle open stappen lukken meteen. Is de speer niet in F (iemand rende ermee weg): hij ligt vanzelf op
   het aambeeld.
   Zit niemand in de zetel: eerst mag iemand vrijwillig gaan zitten, anders wie de speer het laatst aanraakte, anders
   wie het dichtst bij de zetel staat. De volgende slag op het aambeeld lukt vanzelf. **De graad gaat één stap omlaag.**

   > *The war god's spear sinks a hand's breadth. Not by his choice: the chains are heavier than he is tonight, and he
   > knows it before you do. He strains against them until the iron sings. "No," he says, to no one. "Not yet. Not to
   > you." The chains hold.*

   (De oorlogsgod geeft nooit toe en nodigt nooit uit: hij verliest, en hij weet het.)
2. **Iedereen neer.** Mars stopt. Iedereen staat op met 1 HP, Spanning wordt minstens 4, Mars valt niet meer aan.

   > *The last of you hits the stone. The red light dims, as if it is holding its breath. The war god stands over you
   > and does not strike. "Corpses do not pray," he says. "Get up. I want you kneeling, not dead." He steps back to the
   > anvil and waits for you to choose him.*
3. **Spanning 6.** De zetel sluit zich op wie de speer het laatst aanraakte (vlak daarvoor mag iemand vrijwillig
   gaan zitten, als reactie). Graad: Bijna mislukt.
4. **Spanning 6 en er staan nog stappen open:** de speer maakt ze zelf af aan het eind van de ronde. Daarna punt 3.
5. **Derde mislukte death save:** is de zetel leeg, dan kiest de speler: sterven of de zetel nemen (vóór stap 3: ze
   blijft stabiel op 0 HP liggen en de post neemt haar zodra stap 3 opengaat; dat telt als stap 3a). Is de post bezet:
   eerst Myling's Rest of Spare the Dying; anders sterft de PC. (Mars slaat niemand die neer ligt, dus dit is zeldzaam.)
6. **Terug naar het noorden (langs Janus naar J) kan niet**, zeker niet met de speer. *"A door closes from one side. Not
   this one. Not yet."* Geen worp, terug. G (west), gang C naar B (zuidwest) en de gang naar E (zuidoost) mogen wel: dat
   zijn de renroutes van het ritueel.
7. **Mars op 0 HP:** hij knielt, de vloer barst onder zijn knie (*"You cannot kill war. You can only stop feeding it. And you will not."*). Het ritueel moet nog af; zijn aanvallen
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
| I | de groei kalmeren (Rivia) of de pilaar verbranden | Investigation DC 14 of actie, vuur | −1 Spanning |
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
| Pelgrimspad | vliegen (Radiant Soul), Misty Step | over, maar dat breekt de rite: het pad geeft niet mee, wel DC 12 Wis of +1 corruptie (de tempel ziet een indringer) |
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
| F | Dispel Magic op Mars, speer, aambeeld | het is geen spreuk: *"The binding runs through blood, not magic."* |
| F | Counterspell | niets om te countern: Mars gebruikt geen spreuken |
| F | iemand onderhandelt met de oorlogsgod (bondgenoot worden, liegen, een deal) | hij luistert; hij wil maar één ding: de speer heel. Neemt een PC een deal aan, dan zoals het koopje: 2 corruptie en +1 Spanning. Hij houdt zich aan zijn kant (oorlog betaalt altijd), maar de anderen kunnen de speer toch breken |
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

### Scène 1. De Zuidelijke Gaard, zeven stenen (0:10-0:40) {#s1}

**Type:** rollenspel/sociaal met een klok. **Beloning:** Thusnelda leeft en gaat mee (in F: voordeel op één ritueelworp
per ronde, en hij kan de post van de deurwachter nemen). **Straf (klok af):** zijn bloed bereikt de middensteen: hij
sterft (of ligt zwaar gewond, als iemand hem op 0 vasthoudt), het ritueel begint met **+1 Spanning** en **War Cry
opgeladen**. Geen golems (geschrapt, 12 dec).

**Lees voor (aankomst):**

> *South of the village the oaks give way to birch and then to nothing. Seven standing stones in a ring, carved with
> marks that look old until you look closer. In the centre, a flat stone stained dark. Thusnelda stands on it barefoot,
> the flint knife in his hand. He looks at the box, not at you.*
>
> *"Put the spear on the stone. My blood breaks it, and the war ends with me. Isn't that what you came for?"*

Als hij alleen ging (standaard): hij bloedt al een tijdje, zijn handen trillen. Het bloed loopt in de groeven van de
steen naar het midden. Zeg elke klokronde hoe ver het is (*"a finger's width from the centre"*).

**Gaan ze niet naar de Gaard:** hij sterft daar alleen; afloop "Dood" hieronder. Ze horen het zingen stoppen.

**MapTool:** Fort Vindula, de steenring (ForestRitualSite). Token **Thusnelda 1** (GM-laag, in de ring): eerst
zichtbaar maken (`Onthul: Thusnelda 1 (Gaard)`), dan knop `Ritual clock: start (2 rounds, village hostile)` bij
binnenkomst, dan elke ronde `Ritual clock: next round`. **De golems niet onthullen** (de knop `Onthul: golems 3+4 (klok
0)` negeren; de klokknop kan bij 0 nog "golems" noemen: negeren). Daarna in het paneel bij **Portal**: `South Grove →
skull hill`.

**De klok:** **2 rondes** (het dorp is vijandig). Eén klokronde = iedere speler doet of zegt één ding.

| Wat | Worp |
|---|---|
| Doorzien (één is genoeg) | Religion/History DC 14 (TIWAZ over oude zonnetekens) · Arcana DC 14 (kracht stroomt de steen in) · ΗΛΙΟΣ onder de krassen lezen: geen worp |
| Overtuigen | met bewijs Persuasion DC 14, voordeel · alleen woorden DC 18 · box binnen 30 ft: nadeel |
| Vastpakken (zet de klok stil, hij verzet zich) | Athletics DC 13 (contest) |

**Overtuigd (gelukt):** hij laat het mes zakken. *"Then I was feeding it. For twenty years, I fed it."* Hij gaat mee
naar beneden en kan zich in F melden voor de post.

**Sleep, Command, Suggestion of Charm Person op hem:** werkt (Wis +3). Sleep op niveau 1 haalt meestal niet zijn 27 HP.
Uitkomst: gered, niet overtuigd: hij wacht bij de schedelmond en zingt; hij gaat niet mee.

**Speer op de steen gelegd:** klok direct naar 1, de box schreeuwt, en het ritueel begint met **+1 Spanning**.

**Klok af (lees voor):**

> *The blood finds the last groove and runs into the centre of the stone, and the stone drinks it. You hear it: a long
> swallow, somewhere under the ring. Thusnelda's knees go. He smiles at the box as he falls, as if it had finally
> thanked him. Far to the south, under the skull-faced hill, something that was starving has just eaten.*

Vangt iemand hem op (geen worp): hij leeft, op 0 HP en stabiel, maar kan niet mee naar beneden. Anders sterft hij:
*"Tell Hild... tell her I was trying."* In beide gevallen: **+1 Spanning en War Cry opgeladen** bij de start van het
ritueel.

**Hintladder (Thusnelda's valse ontbinding):** (1) *"Those marks were not here when I was six."* · (2) Religion/History
DC 14, of iemand herinnert aan de botten van de jongen · (3) *"They should be singing."* Daarna: de 10-min-versie.

**Persoonlijk moment:** Ursula is de voor de hand liggende grijper; Tanit leest de tekens (TIWAZ over de zon).
Brian (als hij er is): de tweede grijper.

**Schrappen bij uitloop (10-min-versie):** hij twijfelt al. Eén bewijsstuk of één goede zin is genoeg. Geen klok.

---

### Scène 2. Het pelgrimspad over de botbrug (0:40-0:55) {#s2}

**Type:** val/hindernis met een rite (vaardigheidsmoment, geen gevecht). **Beloning:** wie de rite volgt (of goed
faket) loopt er ongedeerd over, en snel. **Straf:** wie de rite breekt, voelt de brug onder zich wegzakken in de gal:
**3d6 zuur** en **DC 12 Wis of +1 corruptie**. Geen naga's (geschrapt, 12 dec), geen bliksem.

**Hoe de tempel het bedoelt:** dit is het pad van de pelgrims. Een krijger die de god komt eren, loopt **alleen, met
afstand tot de volgende, zoals de doden lopen**, het wapen **getrokken met de punt omlaag**, en noemt bij de eerste schedel
**de naam van de god** (Tiwaz; Romeinen zeggen Mars, en dat werkt ook) en zijn eigen naam. Voor wie dat doet, houdt de
brug. Voor de onwaardigen geeft hij mee.

**Lees voor:**

> *The bone road runs out over a lake of green bile, one skull wide, straight into the mouth of the hill. Along both
> edges, ribs stand up like the stakes of a fence, and every ninth rib is carved: a small figure, walking, spear held
> point down. The bones under your feet are worn smooth in the middle, the way a temple step is worn. Many people have
> walked here. They walked it one at a time.*
>
> *Rivia's box grows heavy, then light, then heavy, like something breathing in its sleep. The hill knows what you are
> carrying.*

Vraag dan: **"How do you cross?"**

**De rite leren (drie aanwijzingen, één is genoeg):**
- De gesneden figuurtjes op elke negende rib: alleen, punt omlaag (Investigation of Perception DC 12, of gewoon kijken).
- Thusnelda (als hij mee is) kent de oude rite: *"One at a time. Point down. Say his name at the first skull. He likes
  to hear it."*
- Religion/History DC 13: zo liepen Germaanse krijgers naar een offerplaats van Tiwaz.
- Ursula's visioen: *"spread out"* = afstand houden; dat is de helft van de rite.
- Brian (als hij er is): zijn eigen volk loopt zo; voordeel voor wie hem nadoet.

**Nadoen zonder het te geloven:** mag. Performance of Deception DC 13 per speler (wie de rite kent: geen worp).

**De draai (stil vertellen):** de groep draagt de speer van de god zelf. Voor de tempel zijn ze pelgrims met de grootste
gift in tweehonderd jaar. Volgen ze de rite, dan lezen ze voor:

> *At the first skull you say his name, and the bones under you lift, very slightly, the way a dog lifts its head when
> its master comes home. The road carries you. All the way to the mouth of the hill, it carries you, gently, as if you
> were something precious it had been waiting for.*

**Gebroken (met z'n tweeën tegelijk, wapen in de schede, gerend, gevlogen, geen naam):**

> *The bones under you do not break. They simply stop holding you. The bile is warm, and it knows your name now.*

Uit de gal klimmen kost niets extra. Iedereen komt aan de overkant.

**MapTool:** `SkeletonFortressEntrancePublic`. **Geen naga's onthullen** (`Onthul: 2 naga's (brug)` negeren). Daarna
paneel **Portal**: `skull hill → K`.

**Aan de overkant (lees voor):**

> *The last of you steps off the bones onto stone. Inside the skull's mouth a stair turns down into the dark, and from
> somewhere below comes a slow pulse, like a heart that has been starving for a very long time.*

**Hintladder:** (1) de figuurtjes op de ribben · (2) Religion/History DC 13 · (3) Thusnelda, of een stem in hun hoofd:
*"You have dreamed this road. One at a time."*

**Persoonlijk moment:** Ursula's "spread out" ○. Julia Jana ○: zij kent de Romeinse pelgrimsgebeden; Mars noemen werkt.

**Schrappen bij uitloop (5 min):** één worp per speler (Religion, Perception of Acrobatics DC 12), door.

---

### Scène 3. K: de poortwachters, twee hoofdmannen (0:55-1:20) {#s3}

> **Waarom dit ertoe doet (voor jou):**
> - Deze twee leidden de overval op het fort in sessie 2.
> - Vorig jaar vroegen ze de oorlogsgod om kracht tegen Rome, betaald met Brutus' zilver. De prijs was hun hele
>   strijdschaar, man voor man door de pomp. Zij maakten de tempel wakker.
> - Ze zijn een waarschuwing: zo duur is een deal met de oorlogsgod, vlak voordat hij de groep zijn eigen deal aanbiedt.
> - Hun vraag *"Why did it hear us?"* is het thema: Romes vrede liet de oorlogsgod verhongeren, en zij waren de enigen
>   die nog om oorlog baden.

**Type:** rollenspel en raadsel, met straffende poortwachters. **Het is geen barrière:** wie faalt, mag toch verder.
**Beloning:** zie de drie nissen. **Straf (fout antwoord):** **elke wraith gebruikt één keer Life Drain op één PC**
(MM Wraith: +6, 4d8+3 necrotic, DC 14 Con of max HP omlaag met de schade tot een long rest; die max HP blijft omlaag in
de finale). Geen initiatief, geen gevecht.

**Lees voor:**

> *The stair ends in a round room, and its floor is a second skull, smaller than the hill, teeth picked out in inlaid
> bone. Around it, bones. Not scattered. Sorted: skulls with skulls, hands with hands, by size and by age, with a care
> that took someone years. In the far wall, three niches, each cut with one rune. And between you and the niches stand
> two suits of good Germanic mail with nobody inside them. They turn together.*
>
> *"Pilgrims," says one, in a voice like wind in an empty longhouse. "You carry his spear. Then you know his name.
> Answer, and pass."*
>
> *"Both sides feed me, and I belong to neither. I end every feast and begin the next. Name me. Put my rune in the
> wall."*

**MapTool:** BloodOmenss. Paneel **Show players room**: `K`. Fog: alleen K is open. Hartslag `0 slow` (A5).
`Onthul: hoofdmannen (K)`: **Chieftain Wraith 1** en **2** (statblok = **MM Wraith**). Kwam Thusnelda mee:
`Onthul: Thusnelda in K (kwam mee)`. Op elk object: knop `Lore: link to players`. Life Drain: knop op de wraith-token
(rolt +6 en 4d8+3).

**De drie nissen (antwoord = de rune in de nis zetten; uitspreken mag ook):**

| Nis | Wat het betekent | Wat er gebeurt |
|---|---|---|
| **TIWAZ** (oorlog) | het antwoord van een aanbidder; het juiste antwoord op het raadsel | **Doorgelaten, onopgemerkt.** Het botgordijn naar J gaat open zonder worp. De hoofdmannen blijven gebonden; geen biecht. |
| **OTHALAN** (thuis) | het eerlijke antwoord: wat ze echt wilden | **Fout voor de tempel, maar de hoofdmannen worden vrij.** Geen Life Drain: zij slaan niet meer. Ze biechten (zie hieronder). Botgordijn open zonder worp. |
| **FEHU** (vee, zilver) | het zilver waarmee ze betaald werden | **Fout.** Life Drain (elke wraith één keer). Daarna laten ze de groep door; botgordijn DC 12 Wis of +1 corruptie. |

Een ander antwoord (hardop, fout): ook Life Drain, en ze stellen het raadsel één keer opnieuw.

**De biecht (na OTHALAN, of Religion/Persuasion DC 14 na TIWAZ):** een Romein met de brede purperen streep betaalde het
zilver. Brutus' naam pas als Tanit belooft het na te vertellen. **Wie de biecht hoorde: voordeel op de Bloedstap in F.**
Het amberen OTHALAN-teken van Rivia mag in de nis en daarna weer mee: de +2 in F blijft.

**Meer woorden (hun eigen stem; ze zeggen Tiwaz, nooit Mars):**

- "Who are you?" *"We led the spears against your fort last winter. We were chieftains of the village above."*
- "Why attack the fort?" *"Rome took the river and the young men. We asked for strength, and it was given."*
- "What did it cost?" *"Every man who followed us, one by one into the pit. We did not see it until we were the last."*
- Antwoordt iemand op *"Why did it hear us?"* (bv. "omdat niemand anders nog om oorlog bidt"): *"Then we fed it. We were
  the only ones still asking."*
- Het dorp: *"Tell Gerlind we sold her sons. Tell her we were wrong."*
- Vercingetorix: *"The bound king below does not want this war. He has never been allowed to stop."*
- De oorlogsgod: *"It does not care who wins. Only that someone bleeds."*
- "Can we free you?" *"Break it. Then we can go home."* (In de epiloog vervagen ze als de speer onklaar is.)

**Vallen ze de hoofdmannen aan** (of Turn Undead): elk één Life Drain, dan vervagen ze in de botten. Geen gevecht, geen
biecht. **Charm/Suggestion:** *"They do not bend. They are already bound."*

**Juiste nis (TIWAZ, lees voor):**

> *The rune takes the bone like a lock takes a key. The skull's jaw grinds open in the east wall. The two chieftains bow
> their empty helms to you, the way they once bowed to him. "Go down, brothers," one says. "He is hungry." They do not
> move again.*

**OTHALAN (lees voor):**

> *The rune sits in the wall, and nothing opens, and for a moment nothing happens at all. Then one of the helms tilts,
> as if listening to a voice from very far away, a woman calling children in for supper. "Home," it says. "That was the
> word. We forgot the word." The mail sags. Something that was holding it upright lets go.*

**Hintladder (het raadsel):** (1) de box zoemt bij TIWAZ en wordt koud bij OTHALAN · (2) Tanit, of History DC 13 (de
runen) · (3) Thusnelda: *"They want the name of the god. They need the name of home."* Lukt niets: na twee foute
antwoorden laten ze de groep door (met de straf).

**Persoonlijk moment:**

- **Tanit ●:** het raadsel; en haar belofte. De hoofdman: *"The stripe on his sleeve was dyed in your mother's city."*
  Fragment **T-2** als de streep genoemd wordt.
- **Rivia ○:** OTHALAN in de nis zetten. **Ursula ○:** TIWAZ, de god van haar volk.

**Lore-extra's (één zin per object, knop `Lore: link to players`, tier 2 met state Lore2):** K1 de tanden (Griekse
letters): clip helvetii_01, na History DC 13 · K3 de drie nissen: clip tiwaz_01, na History DC 13 of via Thusnelda.
(K2 en K5 waren voor Iris: vervallen zondag.)

**Schrappen bij uitloop:** de hoofdmannen stellen het raadsel en geven één hint; geen extra dialoog. Lore weg.

---

### Zijkamers (alleen als ze gaan; geen vaste tijd) {#zijkamers}

**De route in woorden** (lees of vertel het zo): *"From the ossuary the stair-skull opens east into a long low hall:
that is J, the hub. From J three ways lead off. North, a passage to the cult quarters: the dormitory, the cages, and a
locked room that smells of good wax (M, L, N). East, a warm corridor where the walls start to sweat: the pump and the
reservoir (I, H), and a hot crack in the rock (T2). South-west, the way narrows toward a doorway full of red light: the
threshold (T), and beyond it the god's room (F). The southern half (A to E, G) you only reach through F."*

**Type per kamer:** verkenning met een kleine val. **Beloning:** lore, buit of sabotage (−1 Spanning). **Straf:** in elke
kamer is er één ding dat een onvoorzichtige hand straft (zie de tabel). Geen gevechten.

| Kamer | Beloning | Straf (onvoorzichtig) |
|---|---|---|
| **M** cultusverblijven | M2 eedketting kapot: −1 Spanning (Athletics DC 12 / tools DC 10) | de ketting slaat terug: DC 12 Dex of 2d6 |
| **L** kooien | namen onder de kooien (clip chieftains_04, Perception DC 10): voordeel op de biecht in N | een naam hardop lezen: DC 12 Wis of +1 corruptie |
| **N** Brutus' kamer | N1 brieftablet, N3 dagboek (tweede biecht DC 14, voordeel); trigger T-2 | N2 de naald in de beurs: DC 12 Con of 2d6 gif |
| **H** reservoir | sabotage H: −1 Spanning (vuur, of 2 spelers Athletics DC 13) | daarna DC 12 Con of poisoned tot short rest |
| **G** wachterskamer | G1 kist: slinger (voordeel één winch), olie ×2, zalf 2×(2d4+2) | de kist is van de god: wie neemt zonder te groeten, DC 12 Wis of +1 corruptie |
| **B** seizoensklok | sabotage B: War Cry laadt niet extra op (Religion/Investigation DC 13) | mislukt: +1 Spanning |
| **C, E** | E2 de heldere klingen met het ram-oog (magisch wapen voor de slag) | C1 pijlplaat DC 15 Dex of 3d6 |

- **Olie:** de kruiken in G liggen achter F (pas in het ritueel). Vóór F: eigen fakkel of lamp, een vuurspreuk, of radiant.
- **Box in een zijkamer:** Con DC 14 in plaats van 12 (de hartslag is daar sterker).
- **De hoofdmannen drijven mee** (alleen na OTHALAN of als ze nog gebonden zijn): in N krijgen ze een tweede kans op de
  biecht: DC 14, voordeel met het dagboek N3. De gouden ring in N is van Brutus, niet van de Jana's.
- **Komen ze door J vóór scène 5**, lees dan alleen: *"A long hall, its roof low enough to touch. At its centre, a slab of
  grey stone like a bier, and at each of the four walls an iron fire-bowl, cold, packed with old pitch. A tall man in
  rusted armour two centuries out of fashion stands at the head of the bier. He watches you, and says nothing."* Hij houdt
  niemand tegen. Scène 5 begint pas als iemand naar de baar loopt, hem aanspreekt of een schaal aansteekt.

---

### Scène 4. I: de pomp (1:20-1:30; niet meer schrappen) {#s4}

**Type:** vaardigheidsmoment (verkenning en natuur). **Beloning:** de pomp staat stil zonder vuur: **−1 Spanning** (telt
als sabotage, zelfde plafond). **Straf (mislukt):** de groei slaat uit: **DC 13 Con of poisoned tot de volgende short
rest** (of, als de speler dat liever heeft, +1 corruptie). Geen gevecht, geen yochlol (geschrapt).

**Lees voor:**

> *The walls stop being stone. Dark red growth, wet-looking and veined, covers them like ivy on a ruin, and swells into
> clusters of glossy sacs in three corners of the room. In the middle a single pillar rises, smooth and dark, and every
> few heartbeats the whole room pulls tight, and the veins in the floor run red towards the west. It is not attacking
> you. It is working.*

**Wat het is:** de pomp. Al een jaar pompt de groei het bloed van de geofferde strijdschaar uit de veenput naar F, naar
de vloer en de schat van de god. Het is een levend ding met één taak.

**Rivia ● (Iris' moment, zondag naar Rivia):** ze ziet dat het een machine is, alleen dan van vlees: kleppen, een slag,
een terugloop. **Investigation DC 14** (of tinker's tools): ze vindt de klep en zet hem dicht. Een ander mag met **Nature
DC 14** of Medicine DC 14 hetzelfde (de groei kalmeren, zoals je een dier kalmeert). Julia's Twilight-licht: voordeel.

**Gelukt (lees voor):**

> *The next beat comes, and the room tries to pull tight, and can't. The veins in the floor go slack and pale. Somewhere
> to the west, far off, something that was being fed is not being fed anymore.*

**Of met vuur:** één actie met vuur of radiant op de pilaar: hij brandt weg, geen worp, ook −1 Spanning. Maar het
brandt: wie binnen 10 ft staat, DC 13 Con of poisoned (de rook).

**MapTool:** paneel **Show players room**: `I`. Het token *Yochlol* en de Aderloper **niet** onthullen.

**Lore-extra's:** I2 de bronzen schaal (patera_01, open) · I3 de aderknoop (geen clip). (I1 was Iris-only: vervalt.)

**Schrappen bij uitloop:** niet schrappen. Hooguit één worp, één zin.

---

### Pauze (1:30-1:40): korte rust in K {#pauze}

Iedereen houdt een **short rest** in K. Hit dice, kort spelregel-overleg, eten. **Lang rusten kan niet:** onder de
heuvel slaapt niemand, de hartslag houdt je wakker. Nog een short rest na J: **nee**, het rode licht kruipt al de gang in.

---

### De Galerij van Kampioenen (1:40-1:50; de gang van K naar J) {#galerij}

**Type:** verkenning en lore. **Beloning:** aanwijzingen voor het ritueel, het Zonnepad, de Janus-rite en het verborgen
ploeg-pad. **Straf:** wie een relikwie onvoorzichtig aanraakt (pakt, meeneemt): **DC 13 Wis of 2d6 necrotic** (of +1
corruptie, keuze van de speler). Groeten, eren of alleen kijken is veilig.

**Waar:** de lange gang achter het botgordijn, van K naar J. Geen kaartwijziging: vertel het (check met GM; alternatief:
leg de alkoven in de noordkamers M en L).

**Wat het is:** de hele tempel is de **schatkamer van de oorlogsgod**: alles wat hij door de eeuwen nam, in lagen als
aardlagen. Vuursteen en bot, bronzen schilden, Romeinse standaarden, Carthaagse buit, de kerfstokken. **Alles is
spectraal** (je hand gaat erdoorheen), **behalve wat er echt toe doet: het aambeeld, de ploeg en de speer** (in F). Dat
is zelf een hint.

**Lees voor (begin):**

> *Behind the bone curtain the passage is lined with alcoves, like the tombs along a road outside a city. In each, a
> thing that should be rusted or rotted shines as if it was taken yesterday, and when you reach for it your hand closes
> on cold air. Between the alcoves, now and then, someone walks past you the other way: a man in old armour, then a
> woman with a torch, then nobody. They do not see you. They have walked this way a very long time.*

**De alkoven** (één zin per alkoof voorlezen; laat de spelers kiezen waar ze blijven staan):

1. **Vercingetorix:** een gebroken Arverner zwaard en een ketting van zes schakels. *Alesia; zes jaar geketend in Rome;
   gewurgd in 46 v.C.* Hint: *"The chains are older than the man. They were made to hold something that does not die."*
2. **Pompeius:** een lauwerkrans, een afgehakt touw. *Farsalos; vermoord in Egypte, zijn hoofd naar Caesar gestuurd.*
   Hint: hij was een slachtoffer, geen drager: de speer maakt ook wie hem tegenkomt kapot.
3. **De legaat** (de Wight uit sessie 1): een zegelring met een lege plek. *Na de moord op Caesar stuurden Brutus en
   Cassius de speer met hem naar het noorden.*
4. **Brutus en Cassius:** twee dolken, schoon. *Ze hielden hem, maar hij kreeg hen nooit; Filippi, 42 v.C.* Hint: wie
   hem draagt zonder hem te gebruiken, blijft zichzelf.
5. **De twee hoofdmannen:** een zak zilver, nog warm. De laatsten die een koopje sloten.
6. **Sparta's geketende god:** een bronzen beeld van een krijger, in boeien (echt: Pausanias 3.15.7, Enyalios). *Sparta
   hield de oorlogsgod geketend, zodat de oorlog de stad nooit verliet. Toen Sparta zijn eden brak (382 v.C.), werden de
   boeien los; bij Leuctra (371 v.C.) viel Sparta.* Hint: **kettingen houden hem alleen als er een eed in zit.** Tanit
   (History DC 12) kent het verhaal (zondag Iris' moment): **voordeel op de eerste winch in F.**
7. **Romulus' voor:** een lege plek in de vorm van een ploegschaar, en een strook aarde die niet rood is. *Het asiel van
   Romulus vond een obsidiaanpunt, de eerste speer die in woede op een mens werd geheven, en zette hem in de bronzen
   ploegschaar die Romes eerste grens trok (Plutarchus, Romulus 11). Toen was de god nog getemperd: ook een beschermer
   van akkers.* De ploegschaar zelf is er niet. Hint voor het **ploeg-pad**: *waar is de ploeg gebleven?* (In F, roestig,
   tussen de buit: voor de god was het alleen buit.)

**MapTool:** geen tokens. Laat het beeld in K of J staan.

**Schrappen bij uitloop:** alleen alkoof 1, 3 en 7.

---

### Scène 5. J: Vercingetorix en het Zonnepad (1:50-2:25) {#s5}

**Type:** gemengd: een duel (gevecht, kort en begrensd) plus een raadsel (het Zonnepad) plus rollenspel (de laatste
minuut). **Beloning:** Vercingetorix sterft en vertelt hoe het ritueel werkt (voordeel op de Bloedstap), de vuurschalen
reinigen Ursula's bijl, en F gaat open. **Straf:** verkeerde volgorde van de schalen = alles dooft en **wie de laatste
schaal aanstak, krijgt 2d6 vuur**; elke treffer in het duel kost HP die in F blijven ontbreken.

**Waarom een zonnepuzzel in een oorlogstempel:** de tempel is gebouwd op een ouder heiligdom van de zon (Grannus,
Belatucadrus). De oorlogsrune in K is over een ouder zonneteken gehakt; de vier vuurschalen zijn wat er van dat oude
heiligdom over is. Vercingetorix is een Arverner: alleen de oude zon kan hem laten gaan. (Zo uitleggen als iemand het
vraagt; Religion/History DC 13 of Tanit.)

**Lees voor:**

> *A long hall, its roof low enough to touch. At its centre, a slab of grey stone like a bier, and at each of the four
> walls an iron fire-bowl, cold, packed with old pitch. He stands at the head of the bier. His armour is Arvernian work two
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

**De bijl reinigen (GM-besluit 12 dec):** zodra de vierde schaal goud brandt, mag iemand Ursula's grote bijl uit de box
halen en in het gouden vuur houden (één actie; de box gaat daarvoor open, dus Ursula gooit nu haar DC 14, A3). De bijl
wordt **zon-geraakt** en de vloek is eruit gebrand: hij mag de genadeklap geven en later op het aambeeld slaan. Daarna
geldt de razernij-save niet meer voor die bijl; **de speer ermee slaan raakt automatisch, en de bijl blijft heel.** De
spelers kregen de hint in drie stukjes (Ursula, Tanit, Rivia; privéberichten).

> *The iron goes into the gold and screams, very thin, like a kettle. Something red runs off the blade and hisses on
> the floor and is gone. When you pull it out, the axe is only an axe. Heavy. Honest. Warm the way a tool is warm after
> a day's work.*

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

> *"Below there are four winches. Caesar's engineers forged them, the same men who built the walls at Alesia. They
> were made to hold a god still. Lock all four rings and his armour opens. Then cut him from the spear: speak the
> binding backwards, at the anvil, the way the priests spoke it forwards. Then break it on the anvil. Or find what it
> was before it was a spear, and give it back its first work. But hear me. Something has to hold the door shut from the far side, or they find each other again. Someone has to stay."* He looks at each of you
> in turn. *"I would have. They never let me choose."*

Als laatste: **"Tell me... do the Arverni still light their fires on Gergovia?"** Laat een speler eerlijk antwoorden. Dan as.
(Hij zegt nooit "Gaul", "Gauls" of "Gallic": dat zijn Romeinse woorden. Hij was **koning van de Arverni**; bij
**Gergovia** versloeg hij Caesar.)
Wie zijn laatste woorden hoorde: voordeel op de Bloedstap.

**Na zijn dood:** hartslag `2 double` (A5). De zachte grendel naar F valt weg (zie scène 6). In zijn laatste minuut
noemt hij "altar": zeg "anvil" (zie scène 7; het altaar is nu een aambeeld).

**Persoonlijk moment:**

- **Ursula ● (1:40-2:05):** het duel en de genadeklap; of laten knielen zonder slag; of een ander laten afmaken.
  Gaf ze hem haar naam of het verhaal van haar moeder: *"They took your mother to Rome too..."* en *"Outlive it."*
  Fragment **U-2** (strookje, alleen in dat geval).
- **Tanit ● (≈ 2:10):** de as valt op de steen en drijft naar het oosten. Fragment **T-1** (opgenomen clip).
  Keuze: precies zeggen wat ze ziet / het zachter maken (Mars stelt het later bloot, het brood wordt koud) / het alleen
  aan Ursula zeggen.
- **Ursula ○:** de verse Marcomannische ever-standaard aan de wand. Fragment **U-1** (opgenomen clip).
- **Rivia ● (≈ 2:15, einde J):** ze legt haar hand op de box. Fragment **R-1** (opgenomen clip). Keuze:
  A zelf openen en speer en bijl scheiden (Ursula gooit nu haar DC 14; de bijl kan het vuur in) /
  B wachten op het koopje van de oorlogsgod (scène 6) / C dicht laten (+1 Spanning bij het ritueel). Denkt niemand eraan, geef Rivia: *"The nail in your pocket is warm. Part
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
