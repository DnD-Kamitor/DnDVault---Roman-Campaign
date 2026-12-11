# Sessie 7 (zondag 13 dec): MapTool-audit, fase 1 (alleen lezen)

> Opgesteld 11 dec 2026. **Niets in een `.cmpgn` is aangepast.** Gebruikte tools: `cmpgn_inspect.py --check`,
> `cmpgn_diff.py` (15nov → 3nov), `cmpgn_render.py` (renders alleen in `/tmp/s7audit/`, niet in de repo), plus een
> eigen leesscript dat de VBL/MBL van *BloodOmenss* per vakje doorrekent (welke kamers met elkaar verbonden zijn).
> Hoort bij `s7_finale_plan.md` §6 en `s7_blood_omens_rooms_PROPOSAL.md` (aangenomen: ingang K → J → F, zuidhelft dicht).
> **Niet getest in de echte app** (`mt_screenshot.sh` niet gedraaid). Vooral het openen van deuren (ActionPads)
> kan alleen in MapTool zelf worden gecontroleerd; zie risico 1.

## 0. Kort: de vijf dingen die er toe doen

1. **Gebruik `3nov.cmpgn`, niet `15nov.cmpgn`.** De diff toont dat 3nov (opgeslagen 15 nov 19:38) gelijk is aan 15nov
   (18:00) plus de twee ontbrekende plaatjes (5 Zombies en Janus op *BloodOmenss*) en een paar VBL-lijnen. 15nov faalt
   `--check` (2 MISSING), 3nov slaagt (0 MISSING, 0 BROKEN). Het finaleplan §6, het voorstel en `CAMPAIGN_LOG.md`
   noemen 15nov: dat is het verkeerde bestand. De cheat card van hfst 5 noemt `3nov.cmpgn`: die heeft gelijk.
2. **De hoofdroute J → F zit dicht.** De VBL/MBL sluit de deur J → inham (D7) en de inham zelf af van J. Vanuit J kom
   je alleen in K en I, niet in F. Precies daar staat Janus.
3. **G → F (door de GM bevestigd) zit ook dicht**: een doorlopende VBL/MBL-lijn op de grens MT-kolom 14/15, rij 22-24.
4. **De deuren (ActionPads) werken waarschijnlijk niet.** Alle 11 deur-tokens op *BloodOmenss* zijn kopieën van één
   sjabloon: zelfde `apID` (EB03B7…) en zelfde opgeslagen positie (padX 769, padY 344, rond MT-vak 7,3), niet op hun
   eigen deur. Een deur aanklikken opent dan niets, of iets op de verkeerde plek. "VBL dicht bij een deur" betekent
   nu dus: een muur die aan tafel niemand open krijgt.
5. **Bijna niets van de finale staat op de kaart.** Op *BloodOmenss* staan alleen 6 Zombies en Janus, allemaal zichtbaar
   voor spelers, in kamer M (de cultusverblijven). Geen spelers, geen Mars, geen Vercingetorix, geen hoofdmannen,
   geen winches. Fog of war staat **uit**, vision **OFF**.

## 1. Coördinaten: twee stelsels (lees dit eerst)

Het voorstel en de deurlijst van de coördinator rekenen in de **getekende** vakken van de Dice Grimorium-kaart
(29×43 vakken van 140 px, kolom 0-28, rij 0-42). MapTool rekent in **MT-vakken** van 100 px. In de save staat het
plaatje op (291, 288) px en is het 2876×4270 px groot, dus één getekend vak = 99,2 × 99,3 MT-px.

```
MT-kolom = floor((291 + getekende_kolom × 99,2) / 100)      ≈ getekende kolom + 3
MT-rij   = floor((288 + getekende_rij   × 99,3) / 100)      ≈ getekende rij   + 3
```

Controle: alle tien door de coördinator genoemde deuren D1-D10 vallen met deze formule precies op een bestaand
ActionPad-token (zie §4). **Alle MT-coördinaten in dit document zijn `[kolom, rij]` zoals `cmpgn_inspect` ze toont.**
Het raster van het plaatje loopt ca. 0,3 vak uit tegen het MapTool-raster (handboek §2); tokens 1 vak groot vallen
daardoor onderaan de kaart soms net op een getekende lijn. Niet erg voor deze avond.

## 2. Inventaris van de save (`3nov.cmpgn`)

**Bestand:** 75 MB zip, `content.xml` 93 MB, 870 assets, MapTool 1.18.8. Opent op kaart *Fort Vindula*. 65 campagne-
en 25 GM-macro's. Framework: Melek's Simple 5e (Lib:Addon5e, Lib:Simple5eHelp) plus Lib:ActionPads, Lib:Slide,
Lib:MonsterMaker, Lib:Bootup en Lib:ShadowOfMars, 27 Lib-tokens in totaal (veel leeg, bv. `Lib:wqdq`), allemaal op
*0.0 Simple 5e Library*. Geen add-on libraries.

| Kaart | Raster | Fog | Vision | Lagen (aantal) | VBL/MBL | Initiatief |
|---|---|---|---|---|---|---|
| **Fort Vindula** | 100 px | aan | NIGHT | 35 achtergrondplaatjes, 252 tokens | ja (679/404 curves) | Tanis, Iris, Julia Jana, **Myling**, Ursula, Rivia |
| 0.0 Simple 5e Library | 100 px | uit | OFF | 33 tokens (Lib + PC-kopieën) | nee | Tanit |
| Tombe | 98 px, offset −472,−110 | aan | DAY | 31 bg, 166 tokens | ja | oude vault-strijd |
| Vision Test | 100 px | aan | DAY | 10 | ja | - (niet zichtbaar voor spelers) |
| Handouts | 100 px | uit | OFF | 19 handouts | nee | - |
| attack | 100 px | aan | OFF | 10 bg, 123 tokens | ja | oude fortaanval (o.a. *Vercingetorix the Red*) |
| **BloodOmenss** | 100 px | **uit** | **OFF** | 1 bg, 11 object, 7 token, **0 GM** | ja (779 curves, MBL = VBL) | leeg |

**Sessie 6/7-kaarten zitten als plaatjes op *Fort Vindula*** (geen eigen kaarten), oostelijk deel (MT-kolom 183-260):

| Scène | Plaatje op Fort Vindula | MT-vakken | Wat er al op staat |
|---|---|---|---|
| Noordelijk Woud (ontwaken) | `SacredTreePublic` | kol 238-260, rij −2..31 | de 5 PC's (kol 252-253, rij 4-12) en de **Myling** (253,3) |
| Dorp | `AbandonedVillagePublic` | kol 235-258, rij 28-59 | `Thusnelda 1` (238,40), zichtbaar |
| Zuidelijke Gaard | `ForestRitualSitePublic` | kol 226-249, rij 51-80 | **6** `Stone_Golem` (kol 232-239, rij 62-69); `Stone_Golem 1` is **zichtbaar** |
| Botbrug | `SkeletonFortressEntrancePublic` (groene gal) | kol 224-254, rij 76-106 | **3** `Bone Naga` (kol 236-241, rij 99-101), verborgen |
| Moeraspad (sessie 6) | `SwampPathPublicJPG` ×2 | kol 183-232, rij 15-47 | 10 Wraiths (deels zichtbaar): oud sessie-6-gevecht |

Let op: tussen de Gaard en de botbrug ligt een MBL-balk op rij ±78 (tokens kun je er niet overheen slepen; de GM
verplaatst ze dan per stuk).

**Spelers** (dubbel geteld per GUID: één set per kaart; de set op Fort Vindula is de actuele):

| PC (naam in save) | Klasse/ras | Niveau (`charlevel`) | HP / max | AC | Eigenaar | Zicht/licht |
|---|---|---|---|---|---|---|
| Iris | Druid, Shadar-kai | 5 | 38/38 | 17 | ALL | zicht, 0 licht |
| Julia Jana | Cleric, Aasimar | 5 | 38/38 | 21 | ALL | zicht, 2 licht |
| Tanis bint Abdmelqart | Bard, Halfling | **4** | 23/23 | 15 | ALL | zicht, 0 licht |
| Rivia Calida Mendera | Artificer, Rock Gnome | 5 | 38/38 | 21 | ALL | zicht, 0 licht |
| Ursula Günther | Barbarian, Half-orc | 5 | **0**/60 | 17 | ALL | zicht, 1 licht |

- Het plan gaat uit van **level 7**; de tokens staan op 5 (Tanit 4) en de max-HP horen bij dat niveau.
- Ursula staat op **0 HP** (overblijfsel van sessie 6).
- Naam wisselt: *Tanis* op Fort Vindula en de bibliotheek-kopie, *Tanit* op Tombe/attack. Macro's die op naam zoeken
  kunnen struikelen.
- **Eigenaar = ALL**: iedere speler kan elke PC verplaatsen. Niet per speler ingesteld.
- `corruptionlevel` staat bij iedereen op 0 (vraag het plan in §7, vraag 6, toch aan tafel op).
- Niet aanwezig (goed): Brian/Sue en Varro staan alleen op *attack*/Fort Vindula, niet op *BloodOmenss*.

**Laag-gebruik:** in de hele save staat **geen enkel token op de GM-laag**. Verborgen monsters (golems, nagas) staan op
de TOKEN-laag met "zichtbaar voor spelers" uit. Dat werkt ook, maar het plan vraagt de GM-laag.

## 3. BloodOmenss: kamers in beide stelsels (gecontroleerd op de render)

| Kamer | Voorstel (getekend) | Gemeten op de render (MT) | Opmerking |
|---|---|---|---|
| **K** Schedelrotonde | kol 1-6, rij 13-17 | kol 4-8, rij 16-20 | trapje in de kaak op MT [7,18]. Klopt. |
| **J** Hal van de Steen | kol 7-14, rij 13-16 | kol 10-16, rij 16-18 (7×3) | schuine steen/baar op MT [12-14, 16-17]. Klopt. |
| Inham J → F | kol 14, rij 16-18 | kol 14-16, rij 19-21 | smalle gang **achter deur D7**, opent zonder deur naar F op rij 21/22 |
| **F** Altaar van Mars | kol 11-18, rij 16-25 | kol 14-20, rij 22-26 + kol 14-18, rij 27-28 | pilaren [15,23] [18,23] [15,26] [18,26]; altaar [16-17, 24-25] |
| **I** Bloedgroei | kol 21-28, rij 13-18 | kol 24-30, rij 16-20 | pilaar op [27,18] |
| **M** Cultusverblijf | kol 9-14, rij 5-12 | kol 12-16, rij 8-14 | hier staan nu 6 Zombies + Janus |
| **L** Cellen | kol 15-18, rij 11-14 | kol 18-20, rij 14-16 | |
| **N** Hoofdmannen | kol 15-20, rij 1-4 | kol 18-21, rij 4-6 | |
| **G** Voorraad | kol 5-11, rij 19-22 | kol 8-13, rij 22-24 | **deur naar F bestaat (D8)**, GM bevestigt |
| **H** Uitloper | kol 18-24, rij 19-23 | kol 21-26, rij 22-25 | **geen deur F → H** op de kaart; H hangt aan de gang naar I. Voorstel "F oost: H" klopt niet. |
| Zuidhelft A-E | rij 28-42 | rij 28-45 | buitendeur A op MT [18,44] |

Afwijking van het voorstel: 0 tot 1 vak, behalve de deur J → F (zie §4, D7): die zit op MT [14,19], niet rond
"kol 14, rij 16" getekend (= MT [17,19]).

## 4. Deuren en VBL/MBL per deur

Rekenmethode: VBL (topology) en MBL (topologyTerrain) zijn in deze kaart identiek (779 curves elk). Per deur is
getest of een rechte lijn tussen de vakken aan weerszijden door VBL/MBL gaat. "Open" = er zit een gat in de muur
(de deur is dan altijd open). "Dicht" = muur, en de deur-pad kan hem niet openen (risico 1).

| Deur (coördinator) | Getekend | MT | ActionPad in save | VBL/MBL | Nodig voor de route? |
|---|---|---|---|---|---|
| D1 N ↔ gang | 18.5, 1.5 | [21,4] | AP1 | open | nee |
| D2 L ↔ gang naar N | 17.5, 10.5 | [20,13] | AP2 | **dicht** | nee (verteld) |
| D3 M ↔ L | 14.5, 11.4 | [17,14] | AP3 | open | nee |
| D4 M ↔ J (noord) | 13.5, 12.5 | [16,15] | AP4 | **dicht** | nee; mag dicht blijven |
| **D5 K ↔ J** | 6.5, 15.5 | [9,18] | AP7 | **open** | **ja**, werkt |
| D6 J-oost ↔ gang naar I | 14.5, 15.4 | [17,18] | AP5 | open | alleen als I gespeeld wordt |
| **D7 J ↔ inham ↔ F** | 11.5, 16.5 | [14,19] | AP6 | **dicht**, ook de inham zelf is aan de J-kant afgesloten | **ja: route kapot** |
| **D8 G ↔ F** | 10.9, 21.3 | [13-14,24] | AP8 op [14,24] | **dicht**: VBL-lijn op grens kol 14/15, rij 22-24 (getekende muur ligt op kol 13,7-14) | GM wil hem open |
| D9 zuid | 16.5, 29.7 | [19,32] | AP9 | open | nee (zuidhelft) |
| D10 zuid | 11.5, 31.0 | [14,33] | AP10 (enige met eigen token-VBL) | dicht | nee |
| D11 zuid | 16.5, 33.9 | [19,36] | **geen** ActionPad | dicht | nee |
| (extra) buitendeur A | - | [18,44] | AP11 | open | nee |

**Smalle doorgang naar F (coördinator: getekend kol 14, rij 16-18, geen deur):** met de formule is dat MT kol 17,
rij 19-21. Op de render zie ik daar geen vloer (alleen de oostmuur van de inham en zwart). De smalle gang die ik wél
zie is de inham MT kol 14-16, rij 19-21, die zonder deur in F uitkomt. Die inham is aan de F-kant open en aan de
J-kant (rij 18/19) dicht. **Even op de kaart bevestigen welke van de twee bedoeld is**; voor de bouwlijst maakt het
niet uit: de verbinding J → F moet open.

**Welke kamers zijn nu met elkaar verbonden (door VBL/MBL heen):**
- K + J + gang + I: één gebied (de route K → J werkt, J → I ook).
- Inham + F (+ gang zuidwaarts tot rij 33): één gebied, **los van J**.
- M + L: één gebied, los van J. G: los. H: los. Zuidhelft B + A: één gebied.
- **Lekken naar buiten:** de westkant van J (MT [10,16-17]) ligt buiten de VBL van J: de VBL-lijn loopt binnen de hal
  op x ≈ 1055 px (kol 10,5) en sluit bovenaan niet aan. Ook N en de zone rond de kaart vormen één open gebied. Met
  fog aan en vision aan zien spelers dan in de leegte; met vision OFF (zie §6) maakt het weinig uit.
- De VBL is met de hand getekend en ligt op veel plekken 0,5-1 vak naast de getekende muren (bv. binnen M en L).

## 5. Per scène: wat er is en wat er mist

| Scène | Kaart in save | Tokens nodig (plan §6) | Stand nu | Mist / fout |
|---|---|---|---|---|
| **Ontwaken (Noordelijk Woud)** | `SacredTreePublic` op Fort Vindula | 5 PC's | 5 PC's staan er + de Myling | Ursula op 0 HP; level 5 i.p.v. 7; Myling staat nog in het initiatief (weg als de Rite of Rest gedaan is) |
| **Zuidelijke Gaard** | `ForestRitualSitePublic` (of `s4_sacred_grove`: Chris kiest) | Thusnelda, Stone Golem ×2 (verborgen tot klok af) | 6 golems, waarvan 1 zichtbaar; Thusnelda staat in het dorp (238,40) | 4 golems te veel; `Stone_Golem 1` zichtbaar; golems zijn **1×1** maar Large; golem-HP 120 (SRD 178, geen eigen stat block in `final_statblocks.html`); Thusnelda niet bij de stenen |
| **Botbrug** | `SkeletonFortressEntrancePublic` | Bone Naga ×2 als decor | 3 nagas, verborgen | 1 naga te veel; nagas zijn **1×1** maar Large (property zegt Large) |
| **K Ossuarium** | BloodOmenss | Wraith ×2 (hoofdmannen), 3 nissen | niets | wraiths ontbreken (de 10 Wraiths op Fort Vindula zijn oude moerasvijanden, niet gebruiken); 3 nissen ontbreken (geen token) |
| **I Bloedgroei** (optioneel) | BloodOmenss | Yochlol (+ opdracht: 2 Dretch) | niets | yochlol ontbreekt. **Tegenstrijdig:** de opdracht noemt 2 dretches, het plan §6 zegt `S6_Dretch` niet nodig. Chris kiest. |
| **J Vercingetorix** | BloodOmenss | Vercingetorix Bound, 4 vuurschalen, Skeleton ×1d4 (reserve) | niets | alles ontbreekt; de enige Vercingetorix in de save is *Vercingetorix the Red* (CR 5, HP 21/112) op kaart *attack*: niet gebruiken |
| **Drempel van Janus** | BloodOmenss | Janus op deur J → F, GM-laag | Janus staat in M op [16,12], TOKEN-laag, **zichtbaar** | verplaatsen naar D7 [14,19], verbergen; stats (AC 20, HP 100) kloppen met het .rptok |
| **F Altaar van Mars** | BloodOmenss | Mars, 4 winches, glabrezu, zetel, Thusnelda (optie), Wight-generaal (optie), Spear_of_Mars | niets; `Spear_of_Mars` staat op *Tombe* (−235,−26) | alles ontbreekt; geen token voor de ijzeren zetel |
| **Epiloog** | - | - | - | niets nodig in MapTool |
| (oud) | BloodOmenss kamer M | - | 6 Zombies (Zombie en Zombie 1 gestapeld op [16,11]), zichtbaar | GM wil een lege kerker: weghalen of verbergen |

**Stat blocks van de finale-tokens** (`Maptool/maps/campaign/FINAL_Sessions_6_7/*.rptok`) tegen `final_statblocks.html`:
Mars AC 22 / HP 300 (AC 16 na de kettingen) ✓, Vercingetorix Bound CR 11 / AC 18 / HP 150 ✓, Yochlol HP 68 ✓,
Glabrezu AC 17 / HP 157 ✓, Wraith (Chieftain Spirit) AC 13 / HP 67 ✓, Bone Naga AC 15 / HP 58 ✓, Thusnelda AC 12 /
HP 27 ✓. Twee punten:
- **Geen enkel .rptok heeft een footprint ingesteld** (`sizeMap` leeg). Mars, Glabrezu en Bone Naga landen als **1×1**,
  ook al zegt hun property *Large*. Na het neerzetten: rechtermuis → Size → Large.
- De **sessie-7-afzwakking van Mars** (Multiattack 3/2/1, 2/1 legendary) zit niet in de macro's. De GM past die met de
  hand toe; de macro-knop "Multiattack" rolt de originele 4 aanvallen.

## 6. Bouwlijst voor fase 2

Werk op een **kopie** van `3nov.cmpgn` (bv. `13dec.cmpgn`), met MapTool dicht voor scripts, en test daarna met
`--check`, `cmpgn_diff.py 3nov 13dec` en een render (handboek §6). Alle coördinaten MT `[kolom, rij]`.

### 6a. BloodOmenss: kaartinstellingen en VBL/MBL (eerst)

| # | Wat | Waar | Hoe |
|---|---|---|---|
| 1 | **J → F openen** | MT [14,18]-[14,19] (deur D7) en de VBL-stukken in de inham rond [14-17, 19-20] | VBL **en** MBL weggummen tot een tokenpad van J [14,17] via [14,19] naar F [15,22] vrij is. Of: ActionPad-deur opnieuw aanmaken met de ActionPads Designer en in de app testen. |
| 2 | **G → F openen** (GM-bevestiging) | grens kol 14/15, rij 24 (deur D8, AP8) | VBL+MBL-gat van 1 vak op rij 24. De rest van de muur (rij 22-23) laten staan. |
| 3 | J-west dichtzetten | MT kol 10, rij 16-17 | VBL-lijn van J verleggen naar de getekende westmuur (x ≈ 1000 px) en bovenaan aansluiten. Alleen nodig als fog + vision gebruikt worden. |
| 4 | Fog of war **aan** | Map Properties van BloodOmenss | Vision **OFF** laten en de GM onthult per kamer (Expose). Zo hangt de avond niet af van de rommelige VBL. Bij binnenkomst alleen K onthullen. |
| 5 | Deuren die dicht moeten blijven | D4 [16,15] (M), D2 [20,13], D10/D11 zuid | niets doen: staan al dicht. D3, D6, D9 en A [18,44] zijn open; met fog onthult de GM toch alleen wat hij wil. |
| 6 | ActionPad-deuren | alle 11 | niet op vertrouwen. Of opnieuw registreren (Designer), of laten liggen als plaatje. Na wijziging één deur in de echte app testen. |

### 6b. BloodOmenss: tokens

Laag: **GM** = verborgen tot het moment; **Object** = rekwisieten; **Token** = spelers.

| # | Token (bron) | Laag | MT-vak | Opmerking |
|---|---|---|---|---|
| 7 | Zombie, Zombie 1-5 (in save) | - | M [12-16, 9-13] | **verwijderen** (of naar GM-laag); kerker leeg zoals de GM wil |
| 8 | Janus (Threshold Vision) (in save, niet dubbel maken) | GM | [14,19] (deur D7) | verplaatsen vanaf [16,12]; naar Token-laag als hij verschijnt |
| 9 | 5 PC's: Iris, Julia Jana, Tanit, Rivia, Ursula (kopiëren van Fort Vindula) | Token | K: [6,17] [7,17] [6,18] [7,19] [6,19] | trap op [7,18]; level en HP eerst bijwerken (zie 6c) |
| 10 | `S6_Wraith` ×2 (hoofdmannen) | GM | K: [5,17] en [5,19] | "twee kale harnassen": zichtbaar maken bij binnenkomst als decor, of pas bij de biecht |
| 11 | 3 nissen FEHU / TIWAZ / OTHALAN (nieuw: simpel object-token met label) | Object | K-wand: [6,16] (noord), [4,18] (west), [6,20] (zuid) | geen token in de repo; label-token is genoeg |
| 12 | `S7_Vercingetorix_Bound` | GM | J [15,17], naast de steen | **niet** *Vercingetorix the Red* gebruiken |
| 13 | 4 vuurschalen (nieuw object-token met label) | Object | J: West [10,17], Noord [15,16], Oost [16,17], Zuid [11,18] | lichtbron optioneel: met vision OFF tekent MapTool geen licht |
| 14 | `S7_Skeleton` ×1d4 | GM | reserve, J [11,16] [12,18] [16,16] [16,18] | alleen bij volledig gevecht |
| 15 | `S6_Yochlol` (optioneel) | GM | I [26,18], naast de pilaar [27,18] | Dretch ×2 alleen als Chris dat wil: [25,19] en [29,19] |
| 16 | `S7_Mars` | GM | F [16,26] als **Large** (vakken 16-17, 26-27), zuidkant van het altaar | Size → Large na het neerzetten |
| 17 | IJzeren zetel (nieuw object-token met label) | Object | F [16,23], noordkant van het altaar | |
| 18 | `S7_Caesar_Chain_Winch` ×4 | Object | op de pilaren [15,23] [18,23] [15,26] [18,26] | |
| 19 | `S6_Glabrezu` (koopje, schrappen mag) | GM | F [19,24] als **Large** (19-20, 24-25) | |
| 20 | `S7_Thusnelda` (als hij meegaat) | GM | bij de spelers zetten als hij meeloopt | |
| 21 | `S7_Wight_General_(Centurion_Cameo)` (alleen als gespaard) | GM | F [19,27] | |
| 22 | `Spear_of_Mars` (kopiëren van Tombe) | Token | bij de drager | |

Niet plaatsen: `S6_Dretch` (tenzij Chris kiest), `S6_Shadow_Demon`, `S6_Skeleton`, `S7_Shadow_Demon`, `S7_Wraith`,
`S7_Zombie`, `S7_Wight`, `S7_Specter`.

### 6c. Fort Vindula en spelers

| # | Wat | Waar | Hoe |
|---|---|---|---|
| 23 | Golems: 2 houden, 4 weg | ForestRitualSite, kol 232-239, rij 62-69 | `Stone_Golem 1` onzichtbaar maken; houd 2 golems, zet ze op Size Large, verberg ze (GM-laag) |
| 24 | Thusnelda bij de stenen | `Thusnelda 1` van (238,40) naar de steenring op ForestRitualSite | Chris wijst de ring aan |
| 25 | Nagas: 2 houden, 1 weg | Skeleton Fortress, kol 236-241, rij 99-101 | Size Large, als decor in de gal |
| 26 | PC's naar level 7 | alle 5 PC-tokens | `charlevel`, max-HP en proficiency bijwerken volgens de karakterbladen (niet raden); Ursula's HP terugzetten |
| 27 | Myling uit initiatief | Fort Vindula | als de Rite of Rest gedaan is |
| 28 | Eigenaar per speler | 5 PC-tokens | optioneel: owner = spelernaam i.p.v. ALL |

### 6d. Documenten (repo, niet de save)

| # | Bestand | Wat |
|---|---|---|
| 29 | `s7_finale_plan.md` §6 | "nieuwste save 15nov" → `3nov.cmpgn`; de zin over de cheat card ("verouderd") schrappen |
| 30 | `s7_blood_omens_rooms_PROPOSAL.md` | save-naam → 3nov; MT-coördinaten uit §3 erbij; F → H is geen deur; D7-positie |
| 31 | `CAMPAIGN_LOG.md` | regel "MapTool save: 15nov.cmpgn" aanvullen met: werkbestand is 3nov (15nov mist 2 plaatjes) |

## 7. Risico's

1. **Deuren werken niet aan tafel.** 11 gekloonde ActionPads met één ID en verkeerde opgeslagen positie. Niet getest
   in de app. Daarom in 6a: VBL/MBL-gaten met de hand, fog-onthulling door de GM, deuren niet gebruiken.
2. **Verkeerde save openen.** 15nov mist 2 plaatjes (Zombies en Janus krijgen een rood kruis; eerder liet één kapot
   asset MapTool stoppen met plaatjes laden). Altijd 3nov of de nieuwe kopie openen; plan en log noemen nog 15nov.
3. **Grootte en snelheid.** 75 MB zip, 93 MB `content.xml`, 870 assets; *Fort Vindula* heeft 35 grote kaartplaatjes en
   252 tokens op één kaart. Laden duurt lang en spelers die via de server verbinden krijgen alle assets binnen.
   Zaterdag al één keer openen met de spelers verbonden, zodat de assets in hun cache staan. Niet nog meer kaarten
   op *Fort Vindula* stapelen: de kerker heeft zijn eigen kaart.
4. **Autosave.** Na een crash vraagt MapTool eerst om de autosave te herstellen en negeert dan het gekozen bestand
   (handboek §4). Bij twijfel: nee, en het juiste bestand openen.
5. **Launcher.** Handboek §7: de launcher crashte op 10 dec. Zaterdag testen, niet zondag om 19:55.
6. **Footprints.** Large monsters landen als 1×1 (geen `sizeMap` in de .rptok's). Bij vergeten: Mars past dan in een
   gang en de winches staan "naast" hem.
7. **Mars-afzwakking zit niet in de macro's.** De GM moet bij elke aanvalsbeurt zelf het aantal aanvallen afstellen.
8. **Level/HP van de PC's.** Tokens staan op level 5 (Tanit 4) en Ursula op 0 HP. Zonder update kloppen de knoppen
   (saves, aanvallen, HP-balk) niet met de bladen.
9. **MBL = VBL.** Tokens slepen loopt vast op dezelfde rommelige lijnen als het zicht. Elke gap die in 6a niet gemaakt
   is, voelt aan tafel als "ik kan er niet door". De GM kan tokens met de hand verplaatsen (Shift-slepen of per stuk).
10. **Rastertolerantie.** Het getekende raster loopt onderaan 0,3 vak uit tegen MapTool; tokens in rij 40+ staan niet
    precies in een getekend vak. De finale speelt in rij 16-28: geen probleem.

## Bijlage: zo is het gemeten (herhaalbaar)

```bash
python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/15nov.cmpgn --check   # 2 MISSING
python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/3nov.cmpgn --check    # 0 MISSING, 0 BROKEN
python3 scripts/maptool/cmpgn_diff.py Maptool/campaigns/5e/15nov.cmpgn Maptool/campaigns/5e/3nov.cmpgn
python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss --all
python3 scripts/maptool/cmpgn_render.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss --out /tmp/s7audit/blood_full.png --cell 30
python3 scripts/maptool/cmpgn_render.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss --out /tmp/s7audit/jf.png --cell 110 --bbox 12,16,19,22
```

De deur- en verbindingscontrole (§4) is een los leesscript (niet in de repo): het vult de VBL-vorm van de kaart in op
2 px nauwkeurig en kijkt per paar buurvakken of de lijn ertussen door VBL gaat. Het meet de VBL in het bestand, niet
wat MapTool aan tafel doet; een test in de app blijft nodig.
