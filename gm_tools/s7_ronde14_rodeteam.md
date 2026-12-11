---
title: "Sessie 7, controleronde 14: rode team"
lang: nl
---

# Controleronde 14: het rode team probeert de avond kapot te spelen

> 12 dec 2026, nacht. Gemaakt door een checker die niets van dit werk gebouwd heeft. Gelezen: `CLAUDE.md`,
> `s7_controlerondes.md`, `s7_START_HIER.md`, `s7_avondboek.md`, de rapporten van rondes 2-5, 9, 11 en
> `s7_audit_spelers.md`. Doel: vinden wat aan tafel ontploft, vóórdat het ontploft.
>
> **Regel:** fixes die geen verhaalkeuze zijn, staan nu in het avondboek (voor/na in deel 4). Verhaalkeuzes staan in
> deel 5 met een standaard. Alles wat ik zelf voorstel, staat in het boek met "(check met GM)" of "voorstel ronde 14".
> Wat al in `s7_START_HIER.md` deel 4 staat, noem ik niet opnieuw als nieuwe vondst.
>
> **De save was in beweging tijdens deze ronde.** Ik las een kopie van `Maptool/campaigns/5e/s7_finale.cmpgn` van
> 00:32:58 (md5 `f9edb5b9d53840d0d7dd8a2069c73006`); om 00:34 was de save alweer anders (md5 `6ebb2e1b...`), en er kwamen
> commits `f542b5f` en `b329f10` (MapTool-agent) bij. Wat ik over lagen en Notes zeg, geldt voor die kopie. Niets in de
> save aangeraakt.

---

## 1. Top 10 risico's (ernstigste eerst)

Kans en impact: H = hoog, M = midden, L = laag.

| # | Wat ontploft er | Kans | Impact | Fix | Status |
|---|---|---|---|---|---|
| 1 | **Spelers zien de NPC's niet.** Thusnelda 1, de hoofdmannen, Janus, de glabrezu en Mars staan op de GM-laag en onzichtbaar (`Thusnelda 1 GM false`, `Chieftain Wraith 1/2 GM false`, `Janus (Threshold Vision) GM false`, `Mars GM false`, `Glabrezu (bargain only) GM false`). Het avondboek zei alleen bij de golems en de naga's "zichtbaar maken". Chris leest *"two suits of mail turn together"* of *"Mars steps out"* en de spelers zien een lege kaart, of hij zoekt midden in de climax naar een menu. | H | M (spel loopt door, maar het is precies het soort hapering dat stress geeft) | Regel **Onthullen** onder de checkpoints in de spiekbrief (`s7_avondboek.md:47`), plus per scène het token met naam en "zichtbaar maken" (r. 353, 461, Janus in scène 6, Mars vóór de voorleestekst). | FIXED (boek). Menu "Change to → Token" niet in MapTool nagelopen: MapTool-lijst 1. |
| 2 | **Chris raakt het overzicht kwijt in F.** Vijf spelers, Mars met 4 pilums + 2 legendary, War Cry, Spanning, stap per ronde, max 2 per PC, nooit op wie neer ligt. Ronde 9 rekent 10-12 minuten per ritueelronde. Na de vorige keer is dit het grootste menselijke risico. | H | H | (a) **"Mars waits"** in A3 (r. 194): zeg de zin, neem een minuut, niemand verliest iets. (b) **Elke ronde in F, in deze volgorde**: vijf regels vóór de Spanning-alinea in scène 7 (r. 809). (c) Indexregel "jij het overzicht kwijt bent". | FIXED |
| 3 | **Een speler is er niet** (ziek, laat, moet vroeg weg). Nergens geregeld. Elke PC draagt een eigen sleutel: Rivia draagt de box, Julia's Twilight Sanctuary halveert Mars' schade (ronde 9: ≈ 60 ruw, ≈ 30 met Sanctuary), Janus spreekt Julia letterlijk aan, Tanit is de enige die de naam Brutus losmaakt (r. 472), Ursula is het duel. | M | H | Tabel "Ontbreekt er een speler" in A3 (r. 197): per PC wie het overneemt, wat wegvalt, en **zonder Julia of met 2+ afwezig: `Tuning T2 off`**. Voorstel, check met GM. | FIXED (voorstel) |
| 4 | **De rules lawyer staat in F met Banishment, Polymorph, Hold Monster, grijpen, Dispel, Augury.** Het avondboek had één regel ("Tiny Hut werkt niet in F, summons alleen Help"). De volledige tabel stond alleen in `s7_audit_spelers.md` §2, en aan tafel geldt één document. Fase 2-3 heeft geen Legendary Resistance meer, dus Banishment/Polymorph zou op een natuurlijke 1 de climax wegnemen. | M | H | Nieuwe **A7 Snelkaart** (r. 275): per scène wat werkt en wat niet, met de zin die je zegt. Plus "geankerd / werkt niet in zijn eigen tempel" voor Banishment, Polymorph, Hold, grijpen; Counterspell = niets om te countern; Augury = Janus, nooit een naam. | FIXED |
| 5 | **Iemand anders in de zetel zetten.** Tanit gebruikt Suggestion op Thusnelda ("sit"), Iris zet een dier of Polymorph-gedaante neer, of twee spelers willen tegelijk. Niets zei wie de zetel neemt. | M | H (de hele boog draait om de vrije keuze) | Scène 7 (r. 801): **de zetel neemt alleen wie zelf kiest**; anders *"The arms do not close."* Twee tegelijk: wie eerst aan de beurt is. A4.5 verduidelijkt: zetel kiezen vóór stap 3 = stabiel op 0, de zetel neemt haar als stap 3 opengaat. | FIXED (check met GM) |
| 6 | **De speler in de zetel krijgt geen epiloog.** "Een jaar later" had haakjes per PC maar niets voor wie in het ijzer zit: de belangrijkste speler van de avond. Sulk-risico op het laatste moment. | H (iemand gaat zitten, dat is het einde) | M | Scène 8 (r. 963): die speler is als laatste aan de beurt, met een vraag (*"A year later, in the dark, what do you hear? Who comes to visit?"*). Ook een regel voor een PC die stierf. | FIXED |
| 7 | **Ursula verliest haar moment als het duel geschrapt wordt.** A2 stap 5 zei alleen "Vercingetorix knielt zonder duel". START_HIER 11 had de standaard al (hij knielt voor Ursula), maar het boek niet. | M | M | A2 stap 5 (r. 172): hij knielt voor Ursula, zij geeft de zon-slag. | FIXED |
| 8 | **"Duel gebroken" had geen gevolg.** De index wees naar scène 5, maar daar stopte de zin bij "breekt het duel". Aan tafel: wat nu? | M | M | Scène 5 (r. 631): één ronde vol gevecht, daarna biedt hij het knielen weer aan (START_HIER 12). Openlijke hulp breekt niets. | FIXED |
| 9 | **Lang rusten vóór de baas.** Spelers met lege slots vragen in K of na J een long rest, of een tweede short rest (Channel Divinity en Font of Inspiration komen dan terug). Niets geregeld; elke discussie kost minuten vóór checkpoint 1:40. | M | M | Pauze (r. 580): lang rusten kan niet (de hartslag), tweede short rest na J voorstel **nee**. | FIXED (voorstel) |
| 10 | **Mars zegt hardop privé-dingen.** Zijn vijf zinnen gaan voor de hele tafel. Ursula: *"Your mother fed me for twenty years"* (r. 890) noemt haar moeder altijd, terwijl START_HIER 41 voor Vercingetorix zegt: alleen als Ursula het zelf vertelde. Iris' Carthago is half-geheim (fragment I-1). Een speler die haar boog privé hield, voelt zich blootgesteld. | M | M | Niet aangepast (verhaalkeuze). Vraag 1 in deel 5. | NEEDS CHRIS |

**Nét buiten de top 10 (ook gedaan):** Thusnelda-token met de verkeerde naam (de zichtbare "Thusnelda" in het dorp
heeft de klok-knop niet, alleen `Thusnelda 1` in de ring; r. 353 aangepast) · indexregels voor alles hierboven
(r. 128-146) · onderhandelen met Mars of de speer willen houden (A7, voorstel).

---

## 2. Aanvallen per hoek (wat ik probeerde, wat er gebeurde)

### 2a. Rules lawyers (PC-vermogens uit `s7_audit_spelers.md` §1)

| Aanval | Scène | Voor ronde 14 | Nu |
|---|---|---|---|
| Julia vliegt (Steps of Night, Radiant Soul), Iris teleporteert 2×, Tanit Misty Step | brug | niet in het boek | A7: automatisch over, zeg wat het kost |
| Turn Undead / Silence op een naga | brug | niet in het boek | A7 |
| Turn Undead op de hoofdmannen zonder waarschuwing | K | boek: "één ronde Life Drain" | A7: eerst waarschuwen met de zin uit de audit |
| Zone of Truth, Speak with Dead op de botten, Charm op wraiths | K | niet in het boek | A7 |
| Zone of Truth op Thusnelda | Gaard | niet | A7: hij gelooft het zelf |
| Suggestion "kneel", Banishment, Speak with Dead op Vercingetorix | J | niet | A7 (Speak with Dead: er is alleen as) |
| Augury / Divination "wie moet zitten?" | overal | niet | A7: Janus, *"Weal and woe, both."*, nooit een naam |
| Banishment, Plane Shift, grijpen, Polymorph, Hold Monster op Mars (fase 2-3 zonder LR) | F | niet | A7: geankerd / werkt niet in zijn tempel |
| Counterspell | F | niet | niemand heeft hem; Mars gebruikt geen spreuken |
| Polymorph-dier of summon doet een ritueelworp of gaat zitten | F | "alleen Help" | + zetel: alleen wie zelf kiest |
| Readied action: slaan zodra iemand zit | F | stap 3 staat (a) en (b) in dezelfde ronde toe | OK, geen fix nodig |
| Splitting damage / focus op Tanit | F | max 2 per PC | OK (ronde 9: Tanit is het verwachte Spanning-punt, dat is bedoeld) |

### 2b. Sociaal

| Aanval | Wat er gebeurt | Oordeel |
|---|---|---|
| Een PC sluit een deal met Mars of liegt tegen hem | stond nergens | A7, voorstel: zoals het koopje (2 corruptie, +1 Spanning), Mars houdt zich nooit aan zijn kant, de speer breekt toch. Check met GM. |
| Een speler weigert het plot (wil de speer houden, rent weg) | A4.1 en A4.6 dekken het al (speer ligt bij "Enough" vanzelf op het aambeeld) | OK; indexregel toegevoegd |
| Suggestion op Thusnelda om te gaan zitten | niets | FIXED (zetel: vrije keuze) |
| Speler sulkt omdat haar boog weg is | A2 schrapt eerst ○-momenten; ● blijven. Ursula's duel was het gat | FIXED (A2 stap 5) |
| Speler ontbreekt | niets | FIXED (A3) |
| Mars' zinnen raken privé-bogen | zie risico 10 | NEEDS CHRIS |

### 2c. Logica (wat een scherpe speler opmerkt)

| Punt | Waar | Oordeel |
|---|---|---|
| Brutus' naam valt in K als Tanit belooft (r. 472), maar START_HIER 42 zegt "Brutus niet bij naam noemen" | avondboek vs START_HIER | botst; vraag 2 |
| "Enough" kan iemand onvrijwillig in de zetel zetten, terwijl de graad Duur in de prijs-tabel zegt "Vrij gekozen" (r. 927) | A4.1 vs scène 8 | vraag 3 |
| Speak with Dead na zijn dood: er is geen lijk | J | A7 |
| Players weten sinds sessie 6 al dat de speer "een deur" is (Janus' antwoord aan Julia, Handouts-kaart) | log | geen probleem: het maakt de laatste minuut van Vercingetorix een bevestiging, geen verrassing. Het verkleint ook het risico van ronde 2 (niemand doodt hem). |
| Mars' zin tegen Julia: "nine hundred years" (753 v.Chr. tot 175 = 928) | scène 7 | klopt |
| "Seventeen days" (Carthago brandde zeventien dagen) | I-1, Mars-zin | klopt |
| Tijd: "two hundred years" (Alesia 52 v.Chr. tot 175 = 227) | overal | klopt (rond); START_HIER 47 al open |

### 2d. Logistiek (MapTool en spiekbrief)

| Punt | Bewijs | Oordeel |
|---|---|---|
| NPC's niet onthuld | dump van de kopie, zie risico 1 | FIXED in het boek; MapTool-lijst 1 |
| Oude zichtbare "Thusnelda" op Fort Vindula met Notes *"Vercingetorix's contact in the vicus"* (spelers zien Notes bij hover) en zonder klok-knop | dump: `Thusnelda TOKEN true`, macro's zonder `Ritual clock: start` | boek wijst nu naar `Thusnelda 1`; token zelf: MapTool-lijst 2 |
| Vercingetorix is sinds `f542b5f` zichtbaar in J; spelers zien vanuit K een stukje J (D17). Zijn Notes in mijn kopie: *"This is his true and final form -- reveal only once the party has earned it. CR 11, adapted Death Knight chassis..."* plus audiopaden. `b329f10` verving "Session 5" maar niet deze tekst | dump | MapTool-lijst 3 (hover lekt GM-tekst) |
| Notes van `Chieftain Wraith 1/2`: *"CR 5. Life drain reduces HP max. Creates specter thralls."* | dump | MapTool-lijst 4 (zichtbaar zodra je ze onthult) |
| Fog: "Show players room" opent geen fog | boek zei het al bovenaan; nu ook in de Onthullen-regel | OK |
| Splitsen: Show players room verschuift het beeld van **alle** spelers | niet geregeld | kleine tip, niet aangepast: bij splitsen geen Show players room gebruiken, spelers scrollen zelf |
| Zondagochtend-test "staat de knop `Tuning T2 off` erop" bewijst niet meer dat het de laatste save is (er kwamen daarna nog fixes) | START_HIER deel 5 punt 3 | coördinator/ronde 15: md5 van de eindsave publiceren en daartegen checken |

### 2e. Eindes

| Einde | Bereikbaar? | Bevredigend? |
|---|---|---|
| Schoon (0-1) | ja, tafel A uit ronde 9 | ja |
| Duur (2-3) | ja, normaal einde met "Enough" | ja; botsing "vrij gekozen" bij gedwongen zetel (vraag 3) |
| Bijna mislukt (4+) / Spanning 6 | ja, tafel C | ja, mits de gedwongen-zetel-regel (START_HIER 18) door de speler gedragen wordt |
| Iedereen neer | A4.2 | ja |
| PC sterft (derde death save) | A4.5 | nu met epiloogregel |
| Thusnelda in de zetel | ja | ja (Gerlind zingt); nu ook een epiloogvraag |
| Niemand doodt Vercingetorix | START_HIER 10 (standaard: hij steekt zelf aan) | ja, mits Chris akkoord |

---

## 3. Wat ik bewust NIET aanpaste

- Sabotage zonder startwaarde levert niets op (ronde 9 vraag 8, START_HIER 17): staat al open.
- Gedwongen zetel bij Spanning 6 (START_HIER 18): staat al open; wel raakt het vraag 3 hieronder.
- Mars' vijf zinnen en de Brutus-naam: verhaalkeuze, deel 5.
- Geen `.cmpgn` aangeraakt.

---

## 4. Wijzigingen in het avondboek (voor en na)

Commits: `e5afa99` (15 edits + HTML) en `925dfe4` (elke ronde in F + indexlink + HTML). HTML opnieuw gemaakt met
dezelfde methode als eerdere rondes: de eigen `<style>` uit de kop van `s7_avondboek.html` (r. 170-204) via `-H`,
`pandoc -s gm_tools/s7_avondboek.md -H head.html --metadata title="Sessie 7: het avondboek" -o gm_tools/s7_avondboek.html`.
Eerst getoetst op de onveranderde .md: alleen inspringing in de stijlregels verschilt. Na afloop: 0 dode ankers, titel
"Sessie 7: het avondboek", A3 en de spiekbrief in Firefox (headless) bekeken.

| # | Waar | Voor | Na |
|---|---|---|---|
| E1 | Spiekbrief, onder de checkpoints | niets over onthullen | **Onthullen**: welk token wanneer zichtbaar, menu-pad (niet nagelopen), "Show players room opent geen fog", "lees gewoon voor" |
| E1b-d | Scène 3, 6 (Janus), 6 (Mars) | "Tokens: de twee hoofdmannen" · "token **Janus**" · "**Mars stapt uit het rode licht:**" | exacte tokennamen + "GM-laag: zichtbaar maken"; Thusnelda (if with the party) in K; glabrezu weer verbergen |
| E2 | "Als ... dan"-index | 34 regels | +10 regels: speler afwezig, overzicht kwijt, token niet zichtbaar, slimme spreuk, rust, onderhandelen met Mars, iemand anders laten zitten, twee in de zetel, zetel-PC in de epiloog |
| E3 | A3 | splitsregel als laatste | + "Mars waits" (GM-ademruimte) + tabel "Ontbreekt er een speler" (voorstel) |
| E4 | A4.5 | "sterven of de zetel nemen" | + vóór stap 3: stabiel op 0, de zetel neemt haar als stap 3 opengaat |
| E5 | Pauze | alleen short rest | + lang rusten kan niet; tweede short rest na J voorstel nee |
| E5b | Scène 7 | "Wie in de zetel zit, vecht niet meer" | + de zetel neemt alleen wie zelf kiest; twee vrijwilligers |
| E6 | Mars, spreuken | Tiny Hut + summons | + verwijzing naar A7 |
| E7 | Nieuw A7 | - | snelkaart met 22 regels (zie 2a) |
| E8 | Scène 5 | "breekt het duel." | + één ronde vol gevecht, dan weer knielen; openlijke hulp breekt niets |
| E9 | A2 stap 5 | "knielt zonder duel" | + voor Ursula, zij geeft de zon-slag |
| E12 | Scène 8, een jaar later | vijf PC's | + wie in de zetel zit (als laatste, met vraag) + een PC die stierf |
| E15 | Scène 1 | "Token **Thusnelda**: knop" | "Token **Thusnelda 1** (GM-laag, in de ring; niet de oude zichtbare ...): eerst zichtbaar maken, dan knop" |
| E16 | Scène 7 | - | "Elke ronde in F, in deze volgorde" (5 regels, geen nieuwe regels) |

---

## 5. Vragen voor Chris (met standaard)

1. **Mars' vijf zinnen zijn openbaar.** Ursula's zin noemt haar moeder; Iris' zin noemt Carthago. Moeten ze dezelfde
   trigger volgen als de fragmenten (alleen als de speler het zelf al aan tafel bracht)? **Standaard (voorstel):** ja;
   anders zegt Mars tegen Ursula *"Your people fed me for twenty years. Rome only finished the meal."* en tegen Iris
   *"Seventeen days a city burned. I remember every one of them. Do you?"*
2. **Brutus bij naam?** Scène 3 laat de naam vallen als Tanit belooft; START_HIER 42 zegt "niet bij naam". **Standaard
   (voorstel):** de hoofdmannen noemen alleen de purperen streep; de naam Brutus komt pas uit Tanit's eigen mond of uit
   kamer N. Zo blijft het spoor naar Julia's vader open.
3. **"Enough" en de zetel.** Bij "Enough" zonder vrijwilliger zit iemand onvrijwillig, terwijl Duur "vrij gekozen"
   zegt. **Standaard (voorstel):** bij een gedwongen zetel lees je de zetel-tekst van Bijna mislukt ("hij trekt"), de
   rest van de graad blijft Duur.
4. **Ontbrekende speler** (A3): akkoord met de tabel, ook `Tuning T2 off` zonder Julia? **Standaard:** ja.
5. **Tweede short rest na J:** nee? **Standaard:** nee (het rode licht kruipt). Te streng als de tafel leeg is na een
   vol gevecht met Vercingetorix: dan één short rest in J, en Mars begint met War Cry opgeladen.
6. **Onderhandelen met Mars** (A7): zoals het koopje, 2 corruptie en +1 Spanning? **Standaard:** ja.
7. **De zetel neemt alleen wie zelf kiest** (scène 7). **Standaard:** ja.

---

## 6. Voor de MapTool-agent (niets hiervan door mij veranderd)

| # | Token (kaart) | Wat | Waarom |
|---|---|---|---|
| 1 | alle te onthullen NPC's (BloodOmenss, Fort Vindula) | in de echte app één keer nalopen: rechtsklik → Change to → Token, en zichtbaar voor spelers. Klopt het menu-pad in het avondboek (r. 47)? Zo niet: de juiste woorden doorgeven | boek noemt het pad, niet getest |
| 2 | `Thusnelda` (Fort Vindula, TOKEN, zichtbaar) | verbergen of naar de GM-laag; Notes *"Vercingetorix's contact in the vicus"* weg | dubbel token, oude GM-informatie in hover, heeft de klok-knop niet |
| 3 | `Vercingetorix, Bound` (BloodOmenss, sinds `f542b5f` zichtbaar) | Notes vervangen door een spelerstekst (bijv. *"A tall man in rusted Gallic armour. He is not breathing."*); "reveal only once...", "CR 11, adapted Death Knight chassis" en de audiopaden naar GM Notes | hover lekt GM-tekst, en spelers zien hem vanuit K |
| 4 | `Chieftain Wraith 1/2` | Notes "CR 5. Life drain... Creates specter thralls." → spelerstekst (*"Two suits of good Germanic mail with nobody inside them."*) | lek zodra onthuld |
| 5 | `Glabrezu (bargain only)`, `Janus (Threshold Vision)` | Notes nalopen op GM-taal (Janus' Notes zeiden in mijn kopie nog "Session 5 Scene 4"; `b329f10` vervangt dat) | lek zodra onthuld |
| 6 | `Mars` op de kaart Handouts (TOKEN, zichtbaar) | welk plaatje? Als het dezelfde vrouw met witte hoofddoek is als `S7_Mars.rptok`: vervangen of verbergen | dubbel probleem uit E/ochtendlijst |
| 7 | eindsave | md5 van de laatste save publiceren (ronde 15) en de zondagochtend-check in START_HIER deel 5 daarop laten wijzen in plaats van "staat de T2-knop erop" | er kwamen na de T2-knop nog fixes (`f542b5f`, `b329f10`) |

---

## 7. Commits van deze ronde

`e5afa99` avondboek + HTML (15 edits) · `925dfe4` elke ronde in F + HTML · rapport en rij 14 in
`s7_controlerondes.md`: zie de commit die dit bestand toevoegt.
