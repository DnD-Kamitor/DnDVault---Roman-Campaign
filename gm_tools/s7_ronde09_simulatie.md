---
title: "Sessie 7, controleronde 9: de hele avond gesimuleerd, drie keer"
lang: nl
---

# Controleronde 9: de hele avond gesimuleerd (drie tafels)

> Gemaakt 12 dec 2026 door een checker die niets van dit werk gebouwd heeft. Bron aan tafel: `s7_avondboek.md`
> (versie `dae1c4b`; ronde 12 herschrijft het boek tegelijk, zie "Samenloop" onderaan). PC-getallen uit
> `s7_audit_spelers.md` §1 (level 7, prof +3). Mars-getallen uit het avondboek scène 7, plus de tuning die sinds
> 12 dec in de save staat (zie punt 1). Alle tijden zijn **tafeltijd** (0:00 = eerste voorleesstuk).
>
> **Oordeel per punt:** OK (klopt, met bewijs) · FIXED (vandaag in het avondboek aangepast, voor/na in deel 6) ·
> NEEDS CHRIS (keuze nodig, deel 7). Wat ik niet zelf zag: NIET GEVERIFIEERD.

---

## 1. In het kort (voor de auto)

- **Tafel A, snel en gefocust:** de campagne is af om ongeveer **3:15**, een half uur vóór het plan. Eindgraad meestal
  **Schoon**, soms Duur. **OK.**
- **Tafel B, kletsen en alles bekijken:** af om ongeveer **3:50**. De klok van 3:15 ("Enough") gaat bijna zeker af en
  kost één graad. Het past in vier uur, maar alleen als je bij 0:45 echt de korte Gaard-versie neemt en de zijkamers
  in één zin per kamer doet. Die laatste regel stond er niet. **FIXED.**
- **Tafel C, chaos (splitsen, NPC's aanvallen, dingen overslaan, Vercingetorix niet willen doden):** af om ongeveer
  **3:50**, eindgraad meestal **Bijna mislukt**. **Maar alleen als jij het voorstel goedkeurt** dat Vercingetorix zichzelf
  in het goud zet als niemand hem wil doden. Zonder dat voorstel gaat F nooit open, en dan werkt géén enkel vangnet
  (die zitten allemaal in F). **NEEDS CHRIS**, vraag 1.
- **Grootste vondst:** het boek zei dat Mars in fase 1 **3** pilums gooit. De save gooit er **4** (tuning T2 staat aan,
  zonder dat het boek het wist). Ook de nieuwe knop `Lair (T1): pawl slips` stond nergens. Ronde 12 zette tegelijk
  4 pilums en de T1/T2-knoppen in het boek. Wat nog ontbrak, en wat ik toevoegde: wat er gebeurt als de pal glipt (de
  unlock-knop zet de fase niet terug; stap 1 gaat weer open). **FIXED.**
- **Tweede vondst:** op versie `dae1c4b` liep de HTML-versie van het avondboek twee wijzigingen achter op de .md.
  Zo stond in de HTML nog "klik **niet** op `Voice: Threshold of Janus`", terwijl die knop sinds 12 dec juist de goede
  tekst geeft. Ronde 12 maakte de HTML daarna opnieuw; ik ook, na mijn wijzigingen. **Les: print pas zondag.**

---

## 2. De getallen die ik gebruikte

### De vijf PC's (level 7, uit `s7_audit_spelers.md` §1)

| PC | HP | AC | Wis-save | Belangrijk voor de finale |
|---|---|---|---|---|
| Ursula (Barbaar 7) | 80 | 17 | +0 (in rage immuun voor Frightened) | rage = helft van Mars' pilum-steek; Reckless; 3 aanvallen per ronde met Frenzy |
| Iris (Druïde 7) | 52 | 17 | +6 | Guiding Bolt (radiant), Starry Form Archer (radiant), Cosmic Omen |
| Julia Jana (Cleric 7) | 52 | 21 | +7 | **Twilight Sanctuary** (1d6+7 = 10,5 temp HP per ronde, of Frightened weg), Spirit Guardians (radiant) |
| Rivia (Artificer 7) | 52 | 21 | +0 (Gnome Cunning) | tools +10 met voordeel (spijker), **Flash of Genius +4** (4× per dag) |
| Tanit (Bard 6 / Warlock 1) | 42 | 15 | +2 (Brave) | Silver Tongue: Persuasion nooit onder 19; Performance voor de Bloedstap |

### Mars zoals de save hem nu speelt (gecontroleerd)

**Bewijs:** in `Maptool/campaigns/5e/s7_finale.cmpgn` (alleen gelezen) rolt de macro `Divine Pilum`
`n = if(f==1, if(getProperty("MarsT2") == "0", 3, 4), ...)`. Er is **geen** eigenschap `MarsT2` gezet (het woord
komt 3 keer voor, alleen in macro's). Een lege eigenschap is niet "0", dus: **fase 1 = 4 pilums**. De knoppen
`Lair (T1): pawl slips` en `Legendary: Spatha (1), full fight only` bestaan ook. Ingebouwd in commit `f99e3be`.

| | Fase 1 (kettingen los) | Fase 2 (4 winches vast) | Fase 3 (bloedlijn door) |
|---|---|---|---|
| Aanvallen per ronde | 4 Pilum + 2 legendary = **6** | 2 + 2 = 4 | 1 + 1 = 2 |
| Kans om te raken (+10) | AC 15: 80% · AC 17: 70% · AC 21: 50% | idem | idem |
| Schade per treffer | 2d6+5 + 1d6 radiant = **15,5** (Ursula in rage: 9,5) | idem | idem |
| Verwacht per ronde (ruw) | **≈ 60** | ≈ 40 | ≈ 20 |
| Na Twilight Sanctuary | ≈ 30 echt | ≈ 20 echt | ≈ 10 echt |

**Tanit is het zwakke punt, en dat is goed zo.** De doelkeuze zegt: Multiattack op wie het laatst aan het ritueel
werkte. Doet Tanit de Bloedstap (ronde 2, fase 2), dan krijgt zij beide pilums plus Divine Smite: gemiddeld
31 + 13,5 = **44,5 schade op 42 HP**. Kans dat beide raken: 64%. Zonder Sanctuary of Armor of Agathys valt ze dan
meestal (+1 Spanning). Met 10,5 temp HP overleeft ze bijna altijd (alleen een kritieke treffer, ≈ 1 op 5, haalt haar
neer). Dit is de meest waarschijnlijke Spanning-punt van de avond.

**War Cry (DC 18 Wis):** Iris haalt hem 45%, Julia 50%, Tanit ≈ 35% (met voordeel), Rivia ≈ 15-25%, Ursula in rage
immuun. Frightened kost één beurt nadeel op ritueelworpen: Sanctuary haalt het weg aan het eind van die beurt.

### Ritueelworpen (kans per poging)

| Stap | Wie | Kans |
|---|---|---|
| 1, DC 13 | Rivia, tools +10 met voordeel | ≈ 99% (op de gebarsten pal, DC 16: ≈ 96%) |
| 1, DC 13 | Ursula, Athletics +7, in rage voordeel | ≈ 94% |
| 1, DC 13 | Iris, Sleight of Hand +4 | 60%, met Flash of Genius 80% |
| 1, DC 13 | Tanit, Sleight of Hand (≈ +3) | 55%, met Help 80% |
| 1, DC 13 | Julia, Athletics (≈ +0) | ≈ 40%; beter: Help geven |
| 2, DC 14 | Tanit, Performance met voordeel (biecht, laatste woorden of Janus) | ≈ 95% |
| 3 | Ursula slaat met de bijl | automatisch |

**Eén ritueelronde aan tafel:** vijf spelers (± 1,5 minuut elk) plus Mars (6 aanvallen, War Cry, Spanning bijhouden)
≈ **10-12 minuten**. Minimaal 3 rondes = ± 35 minuten; met een mislukte winch of T1 4-5 rondes = 45-55 minuten.

---

## 3. Tafel A: snel en gefocust

Ze lezen de hints, werken samen, geen zijpaden behalve I.

| Tijd | Wat gebeurt er | Worpen (DC uit het boek) | Tegen het boek |
|---|---|---|---|
| 0:00-0:08 | Ontwaken, gaven | geen | op tijd |
| 0:08-0:28 | Zuidelijke Gaard. Iris' visioen, Tanit praat. | Tanit Persuasion DC 18 (alleen woorden, nadeel van de box): Silver Tongue maakt elke d20 minstens 10, dus **19, altijd raak**. Eén klokronde. | 17 min vóór (uit om 0:45) |
| 0:28-0:38 | Botbrug. "Spread out." | 5× DC 12-13; bliksem 8d6 (28), DC 12 Dex half, één PC | 22 min vóór |
| 0:38-0:55 | K. Tanit belooft, biecht, OTHALAN. | biecht DC 14 met voordeel (belofte): Silver Tongue → raak | |
| 0:55-1:05 | I. Iris' fakkel: pilaar weg. | geen worp (vuur) | |
| 1:05-1:20 | Pauze, short rest | | 20 min vóór |
| 1:20-1:50 | J. Duel Ursula, Zonnepad parallel (4 PC's, 1 ronde). Laatste minuut, clips. | Vercingetorix +9 tegen AC 17 met Reckless (voordeel): 88%, ≈ 14 schade per ronde in rage. Ursula 3 aanvallen, 75%: 3 treffers in ronde 2. | checkpoint 1:40 ruim gehaald |
| 1:50-2:00 | Rivia opent de box (keuze A). Ursula DC 14 Wis (+0): 35%, faalt meestal: één beurt razernij op de baar. Janus, Mars stapt uit. | | koopje vervalt (box open) |
| 2:00-2:45 | Ritueel, 4 rondes (één winch mist, of T1 glipt) | zie deel 2 | checkpoint 2:30 ruim gehaald |
| 2:45-3:15 | Epiloog | | **af om ≈ 3:15** |

**Spanning:** start 0. Winch-misser ≈ 0,6 verwacht. Tanit naar 0: ≈ 0,3 met Sanctuary. Eind **≈ 1: Schoon**
(soms 2: Duur). **Oordeel: OK.**

**Opzoeken:** alles stond waar je het zoekt. Eén ding vond ik pas na lang zoeken: Ursula's vloek staat op **vier**
plekken (in `dae1c4b`: A3, scène 5 bij Rivia's keuze, scène 6 "Box nog dicht", scène 7 bij Ursula's bijl). Ze zeggen hetzelfde, maar aan tafel weet je niet
of je alles hebt. Ronde 12 zet een "Als ... dan"-index bovenaan die naar A3 wijst; dat lost het op.

---

## 4. Tafel B: kletsen en alles bekijken

Ze willen elke clip, elke zijkamer, en praten lang met elke NPC.

| Tijd | Wat gebeurt er | Wat de GM moet doen | Tegen het boek |
|---|---|---|---|
| 0:00-0:15 | Ontwaken, over de gaven praten | | 5 min achter |
| 0:15-0:55 | Gaard: lang overleg, 2 klokrondes | **Om 0:45: de 10-min-versie** (hij twijfelt al). Stond als "zacht" zonder actie; nu staat de actie erbij. | 10 min achter |
| 0:55-1:10 | Botbrug | 1:00 nog niet over: één worp per speler, één bliksem | |
| 1:10-1:40 | K met alle vier de clips (K1, K2, K3, K5) | 1:05/1:15 (beslispunt I): ze zijn nog in K, dus **I vervalt** (niets, geen yochlol: C5) | 30 min achter |
| 1:40-2:00 | Ze lopen door J (Vercingetorix kijkt) naar M, N, H | **Gat:** de schrapvolgorde noemde zijkamers niet. Nu: één zin en één object per kamer, geen clip. | |
| 2:00-2:10 | Pauze, 10 min | | |
| 2:10-2:35 | J: duel op 2 rondes, Zonnepad, laatste minuut. Om 2:20: ○-momenten weg (Iris I-1, Ursula U-1). Tanit T-1 en Rivia R-1 blijven. | | checkpoint 1:40 gemist met 30 min |
| 2:35-2:42 | Janus in één regel, koopje weg, Mars | | checkpoint 2:30 gemist met 12 min |
| 2:42-3:25 | Ritueel, 4 rondes. Om 3:15 is ronde 4 bezig. | **Gat:** wanneer kijk je precies om 3:15? Midden in een ronde? Nu: aan het eind van de lopende ronde. | "Enough" bijna zeker, **graad −1** |
| 3:25-3:50 | Epiloog, "een jaar later" in één regel | | **af om ≈ 3:50** |

**Spanning:** sabotage H en M gedaan (−2), maar de start is al 0 en de vloer is 0: **de sabotage levert niets op**.
Juist deze tafel doet de moeite en merkt dat ("we verbrandden het reservoir en er gebeurde niets"). Zie vraag 8.
Eind ≈ 0-1, maar "Enough" zet hem één graad lager: meestal **Duur**. **Oordeel: OK binnen vier uur, FIXED** (zijkamers in de schrapvolgorde, de 0:45-actie,
3:15 aan het eind van de ronde).

**Opmerking:** bij deze tafel gaat de tijd verloren in de Gaard en in K, vóór het eerste harde checkpoint (1:40). De
oude A1 had daar geen harde actie. Nu wel (zie deel 6, fix 1).

---

## 5. Tafel C: chaos

Ze splitsen, vallen NPC's aan, willen dingen overslaan en weigeren Vercingetorix te doden.

| Tijd | Wat ze doen | Wat het boek zegt | Oordeel |
|---|---|---|---|
| 0:00 | Twee spelers willen meteen naar de schedelheuvel, de rest naar de Gaard | **Niets** over splitsen. | FIXED: A3 "wissel elke 5 minuten; de klokken lopen voor iedereen; wie de box draagt bepaalt de box-regels" |
| 0:00 | Of: niemand gaat naar de Gaard | **Niets.** Wat gebeurt er met Thusnelda? | FIXED als voorstel: hij sterft daar alleen, afloop "Dood" (Mars begint met War Cry opgeladen). Check met GM. |
| 0:15 | Ursula grijpt Thusnelda, Julia Command | Staat er: gered maar gesleept, hij wacht bij de schedelmond | OK |
| 0:40 | Iemand valt een naga aan | Staat er: één ronde, bliksem op de aanvaller | OK |
| 0:55 | Ze vallen de hoofdmannen in K aan | Boek zei alleen "zijn de hoofdmannen weg". Hoe lang duurt dat gevecht, welke getallen? **Stond niet in het avondboek**, wel in `s7_audit_encounters.md` ("ze vervagen"). | FIXED: één ronde, elk één Life Drain (+6, 4d8+3, DC 14 Con), dan vervagen ze. Daarna de terugval (Rivia's box; Thusnelda is er niet, die wacht buiten). |
| 1:00 | Ze slaan de puzzel over | Botgordijn: DC 12 Wis of +1 corruptie | OK |
| 1:35 | Ursula valt Vercingetorix aan zodra ze J in lopen | Volledig gevecht: CR 11, AC 18, HP 150 | OK, maar zie hieronder |
| 1:35-2:10 | Volledig gevecht: 3 rondes. Hij: 3 aanvallen ≈ 39 + de nieuwe legendary spatha ≈ 13 = **≈ 52 per ronde**. Op Tanit gericht kan ze in ronde 1 vallen (3 × 0,8 × 18,5 = 44). Groep: 50-75 per ronde tegen AC 18; laatste klap radiant (Julia of Iris). | De nieuwe knop `Legendary: Spatha (1), full fight only` stond niet in het boek. Er was ook geen harde "hij knielt" voor het volle gevecht (alleen voor het duel, A2 stap 5). | FIXED: knop genoemd; om 2:20 knielt hij bij de volgende treffer en begint de laatste minuut |
| 1:35 | **Of:** ze weigeren hem te doden ("we bevrijden hem") | Voorstel: hij steekt zelf de laatste schaal aan. **Maar:** lees je dan nog "De laatste minuut"? Dat is de enige plek waar het ritueel uitgelegd wordt (winches, bloed, zetel). Janus' hint "He told you" hangt ervan af. | FIXED in het voorstel: eerst de laatste minuut, dan as. **Het voorstel zelf: NEEDS CHRIS** (vraag 1) |
| 1:40 | Ze willen hem meenemen naar F | **Niets.** | FIXED als voorstel: hij kan J niet uit, de baar houdt hem (check met GM) |
| 2:15 | Iemand haalt de DC 15 Wis en loopt F in vóór zijn dood | Elke beurt 2d6 vuur. Maar verschijnt Mars dan? | FIXED: nee, het altaar gloeit alleen; zetel en winches doen nog niets |
| 2:25 | Ze vallen Janus aan | **Niets** ("houdt niemand tegen") | FIXED: het wapen gaat door hem heen als door een open deur; hij stelt de vraag opnieuw |
| 2:30 | Rivia houdt de box dicht, iemand neemt het koopje aan, of valt de glabrezu aan | Staat er: aannemen = +1 Spanning en 2 corruptie; aanvallen = Mars trekt hem weg | OK |
| 2:40 | Iemand slaat de speer kapot vóór stap 3 (of al in J) | Alleen "stap te vroeg" in F | FIXED: geldt overal; de klap komt terug in de arm, geen schade |
| 2:50 | Iemand rent met de speer naar E | Mars kan F niet uit; ritueel ligt stil. Maar "Enough" zegt "de volgende slag op het aambeeld lukt vanzelf": de speer ligt er niet. | FIXED: bij "Enough" ligt hij vanzelf op het aambeeld |
| 2:40-3:25 | Niemand wil zitten, missers, War Cry | Spanning +1 per ronde na stap 2 zonder zetel; bij 6 sluit de zetel op wie de speer het laatst aanraakte | OK |
| 3:25-3:50 | Epiloog | | **af om ≈ 3:50**, graad **Bijna mislukt** |

**Spanning:** start +1 (box dicht of koopje), Thusnelda dood (War Cry opgeladen), 2 missers, 1 PC naar 0, 1-2 rondes
zonder zetel = 5-6, of "Enough" eerder. **Oordeel: de avond eindigt, mits vraag 1 ja is. NEEDS CHRIS.**

---

## 6. Wat ik in het avondboek veranderde (voor en na)

Kleine, chirurgische wijzigingen. Alles staat in `s7_avondboek.md`; de HTML is opnieuw gemaakt op dezelfde manier
(pandoc met de eigen `<style>` uit de kop via `-H`, titel "Sessie 7: het avondboek"; eerst getoetst op de oude .md:
alleen inhoudsverschillen, geen opmaakverschillen).

| # | Waar | Voor | Na |
|---|---|---|---|
| 1 | A1, tussenstappen | zachte tijden zonder actie | per tijd wat je dan schrapt: 0:45 → 10-min-versie Gaard · 1:00 → brug in één worp · beslispunt I → I vervalt · 2:20 → hij knielt bij de volgende treffer (ook vol gevecht), ○-momenten weg |
| 2 | A1, checkpoint 1:40 | "Schrap I" (te laat: I speelt vóór de pauze) en "○-momenten weg" bij 2:30 (te laat: die spelen ≈ 2:10) | 1:40: "scène 5 begint"; pauze 10 min, zijkamers één zin, duel 2 rondes. 2:30: koopje weg, Janus één regel |
| 3 | A2, stap 0 | geen zijkamers | "Zijkamers: één zin en één object per kamer, geen clip" |
| 4 | A3 | niets over splitsen | splitsregel (om de 5 minuten wisselen) |
| 5 | A4 punt 1 | "Is de speer om 3:15 nog heel" | "Kijk aan het eind van de ronde die om 3:15 loopt"; speer niet in F → ligt vanzelf op het aambeeld |
| 6 | Scène 1 | niets als ze niet gaan | voorstel: hij sterft alleen, afloop "Dood" (check met GM) |
| 7 | Scène 3 | geen regel voor aanvallen | één ronde Life Drain, dan vervagen |
| 8 | Scène 5, weigering | "hij steekt zelf de laatste schaal aan" | hij steekt de koude schalen aan, **en je leest toch de laatste minuut**; meenemen kan niet (check met GM) |
| 9 | Scène 5, vol gevecht | (knop al gezet door ronde 12) geen harde stop | om 2:20 knielt hij bij de volgende treffer |
| 10 | Scène 6 | niets over vroeg in F, niets over Janus aanvallen | Mars verschijnt nog niet; aanval gaat door Janus heen |
| 11 | Scène 7, stap te vroeg | alleen in F | ook de speer breken vóór stap 3, waar dan ook |
| 12 | Scène 7, Mars-tabel | (al gedaan door ronde 12: 4 Pilum, T1/T2-knoppen) | regel erbij: "Ronde 9 las de save: zonder eigenschap `MarsT2` rolt de knop 4" (ronde 12 schreef "niet met de hand nagelopen") |
| 13 | Scène 7, T1 | "Niet willen: gewoon nooit klikken." (gevolg onbekend) | "Glipt er een pal": `Unlock chain` + `Mars phase 1`, AC 22 en 4 Pilum, geen LR terug, stap 1 weer open, stap 2 pas als alle vier weer vast; geen Spanning (check met GM) |
| 14 | `s7_avondboek.html` | | opnieuw gemaakt na mijn wijzigingen (commit `1c5f12d`) |

---

## 7. Vragen voor Chris

1. **Niemand wil Vercingetorix doden.** Mag hij dan zelf de schalen aansteken en in het goud knielen (na zijn laatste
   minuut)? Zonder ja loopt tafel C vast: F blijft dicht en geen vangnet helpt. **Standaard: ja.** (Ook in ronde 2.)
2. **Mars-tuning:** T2 (4 pilums in fase 1) staat al aan in de save. Laten staan? En klik je T1 (de pal glipt)?
   Mijn som: met T2 en T1 samen valt er gemiddeld één PC (meestal Tanit na de Bloedstap), het ritueel duurt ± 10 min
   langer. **Standaard: T2 aan, T1 alleen als het ritueel te soepel gaat.**
3. **T1-gevolg:** gaat Mars bij een glippende pal echt terug naar fase 1 (AC 22, 4 pilums)? Ik schreef ja, maar zonder
   Legendary Resistance terug. Anders: alleen de winch los, Mars blijft in fase 2.
4. **Niemand gaat naar de Gaard:** sterft Thusnelda dan alleen (Mars met War Cry opgeladen)? **Standaard: ja.**
5. **Vercingetorix meenemen:** kan hij J niet uit? **Standaard: nee, de baar houdt hem.**
6. **Zon-geraakt wapen in het duel:** "bij het vierde vuur is een wapen in de vlam zon-geraakt". Ursula staat dan
   midden in het duel. Mag een andere speler haar wapen in de vlam houden, of moet zij zelf naar de noordschaal (geen
   actie, wel verplaatsing)? Niet aangepast; aan tafel beslissen. **Voorstel: wie binnen 5 ft van de noordschaal
   staat, mag één wapen in de vlam houden.**
7. **Eindtijd:** het spelersbericht zegt "ongeveer vier uur". Tafels B en C eindigen rond 3:50. Is vier uur een harde
   grens (laatste trein, oppas)? Zo ja: "een jaar later" al bij 3:30 in één regel.
8. **Sabotage zonder startwaarde:** sabotage wordt bij de start van het ritueel afgetrokken met vloer 0. Een tafel die
   saboteert maar niets fout deed, heeft er dus niets aan. Optie: sabotage als buffer bewaren en pas bij het tellen van
   de graad aftrekken (nog steeds niet onder 0). Niet aangepast. **Standaard: zoals het staat.**
9. **Mijn wijziging van "Enough"** ("kijk aan het eind van de ronde die om 3:15 loopt") maakt het vangnet tot ± 12
   minuten zachter. Akkoord? Anders: precies om 3:15, midden in de ronde.
10. **Mijn eigen regels** (check met GM): Janus aanvallen gaat door hem heen; vroeg in F verschijnt Mars nog niet;
   hoofdmannen vervagen na één ronde; de speer breken vóór stap 3 werkt nergens.

---

## 8. Voor de MapTool-agent

1. **Uitknop T2:** staat op het Mars-token in groep Tuning (`Tuning T2 off (3 pilums)`). Zet de standaard expliciet
   (`MarsT2 = 1`), dan hangt het niet af van "lege eigenschap is niet 0". Nu werkt het, maar per ongeluk-veilig.
2. **`Unlock chain`** zet Mars niet terug naar fase 1 (de macro zegt het zelf). Bij T1 moet de GM dus twee knoppen
   klikken. Overweeg: `Lair (T1)` doet beide.
   **Let op:** `Mars phase 1: chains loose` zet alleen `MarsFase` = 1 en AC 22, maar de tekst die hij toont zegt nog
   "Legendary Resistance 3/day, Multiattack 3" (`s7_macros.py` r. 69). Na een glippende pal heeft Mars volgens het
   boek géén LR terug en 4 pilums (T2). Tekst aanpassen, of het boek zegt aan tafel: negeer die regel.
3. **Portal `South Grove → skull hill`:** werkt het ook als de PC's niet in de steenring staan (tafel C sloeg de Gaard
   over)? NIET GEVERIFIEERD.
4. **Vercingetorix vóór scène 5 zichtbaar** (al gevraagd in ronde 2, punt 7): bij tafel C valt Ursula hem aan zodra ze J
   in loopt; dan moet het token er staan.

---

## 9. Samenloop met andere rondes

- Ronde 12 herschreef tegelijk het begin van het avondboek (spiekbrief, ankers, tijden gelijkgetrokken; commit
  `b062f0f`). Een deel van mijn vondsten zat daar al in: "1:00 over de brug", beslispunt I op 1:15, 4 pilums, T1/T2 en
  de spatha-knop. Mijn wijzigingen staan op hún versie (commit `1c5f12d`), niet ernaast. Hun versie verschoof ook de
  tijden (brug 0:45-1:00, K 1:00-1:25, I 1:20-1:30, Janus 2:20-2:30); mijn tijdlijnen in deel 3-5 vallen daarbinnen.
- Niets in MapTool aangeraakt. Geen `.cmpgn` veranderd (alleen gelezen, uitgepakt in een tijdelijke map).
