# S7 bouwlog: `s7_finale.cmpgn`

> Stand: 11 dec 2026. Basis `Maptool/campaigns/5e/3nov.cmpgn` (niet gewijzigd, 15nov ook niet).
> De save zelf staat NIET in git (gitignored, bevat kaarten van derden). Alles is te herbouwen met
> `python3 scripts/maptool/build_s7_finale.py --fresh` (MapTool moet dicht zijn).

## Status in het kort

| Onderdeel | Status | Bewijs |
|---|---|---|
| Kopie 3nov naar s7_finale | klaar | builder stap 0, backups per stap in `/tmp/.../mt/build/` |
| Openingen D1-D11 in VBL en MBL | klaar, op bestand gecontroleerd | `--check` PASS, AreaTool `conn` (hieronder) |
| Fog of War aan, alleen K zichtbaar | klaar op bestand | `hasFog=true`, exposedArea = K |
| Finale-tokens BloodOmenss | klaar op bestand | `cmpgn_diff`, render |
| South Grove (Fort Vindula) | klaar op bestand | `cmpgn_diff` |
| PC's (Tanit, Ursula) | klaar op bestand | `cmpgn_diff` |
| Kamer-objecten uit `s7_kamers_ontwerp.md` (36 + 3) | klaar op bestand | render |
| De 3 controles uit het ontwerp | op bestand gecontroleerd | zie "Drie controles" |
| Macro's (privacy, fouten, ontbrekende knoppen) | NOG NIET gedaan | volgt in de volgende ronde |
| Screenshots in echte MapTool | NOG NIET gedaan | een andere MapTool-test draaide; volgt |
| Speler-client: zien spelers Notes, en geen getallen | NOG NIET getest | volgt |

**Nog niets hiervan is in de echte MapTool bekeken.** Alles hieronder is gecontroleerd op het bestand
(XML, assets, verwijzingen, geometrie), niet in de applicatie.

## Hoe gebouwd (welke MapTool-functie per keuze)

- **Muren/openingen:** MapTool's eigen VBL en MBL (`topology`, `topologyTerrain`). Bewerkt met
  `java.awt.geom.Area.subtract/add`, dezelfde klasse waarin MapTool VBL opslaat, via MapTool's eigen
  XStream-jar (`scripts/maptool/java/AreaTool.java`). Geen eigen deursysteem.
- **Deuren weg:** de 11 Door ActionPads staan op de GM-laag en zijn onzichtbaar (niet verwijderd: andere kaarten
  verwijzen naar posities in de tokenlijst). AP10 had eigen token-VBL: die is weg.
- **Fog:** MapTool's eigen Fog of War (`hasFog`), blootgesteld gebied = kamer K. Vision blijft OFF, de GM legt
  kamers bloot met de standaard fog-tools.
- **Verbergen:** GM-laag + "Visible to players" uit (standaard tokenvelden).
- **Objecten:** gewone MapTool-tokens op de Object-laag, met de standaardvelden **Notes** (spelers, Engels) en
  **GM Notes** (Nederlands). Eigen ronde markers (code als K1, J4E): eigen werk, geen beeld van derden.
- **Spanning-teller:** token `S7 Tension` (Object-laag, zichtbaar) met property `Tension`. De knoppen komen bij
  de macro-ronde; de GM Notes van het token beschrijven nu wat er straks komt.

## Commando's

```bash
python3 scripts/maptool/build_s7_finale.py --work /tmp/claude-1000/s/139620774795/scratchpad/mt/build --fresh
python3 scripts/maptool/cmpgn_diff.py Maptool/campaigns/5e/3nov.cmpgn Maptool/campaigns/5e/s7_finale.cmpgn
python3 scripts/maptool/cmpgn_render.py Maptool/campaigns/5e/s7_finale.cmpgn --map BloodOmenss --out /tmp/...png --cell 70 --bbox 3,0,30,29
python3 scripts/maptool/s7_objects.py      # objectenlijst uit het ontwerp, met MapTool-coordinaten
```

Uitkomst per stap (laatste bouw):

```
step 1 walls+fog     references 5072 (broken 0)  --check PASS  870 assets, 0 MISSING, 0 BROKEN
step 2 BloodOmenss   references 5779 (broken 0)  --check PASS  875 assets, 0 MISSING, 0 BROKEN
step 3 Fort Vindula  references 5779 (broken 0)  --check PASS
step 4 PC's          references 5779 (broken 0)  --check PASS
step 5 objecten      references 5857 (broken 0)  --check PASS  914 assets, 0 MISSING, 0 BROKEN
```

Extra controle: per kaart is `tokenOrderedList` gelijk aan `tokenMap` (alle 7 kaarten: aantal gelijk, uniek, geen gat).
"references" = elke XStream-verwijzing in de save wijst naar een echt element (nul kapot).

## Muren en openingen (BloodOmenss)

Coordinaten: MapTool-vak = ontwerp-vak + 3 (kolom en rij), nagemeten op de render (K, J, het altaar in F).

| Plek | Wat gedaan |
|---|---|
| D1, D2, D3, D4, D6, D7 (J-F), D8 (G-F), D9, D10, D11 | gat in VBL en MBL: het ActionPad-vak plus 45 px rand |
| D5 (K-J) | **niet** gesneden: was al open; snijden verbond K alleen met de donkere ruimte buiten de kamers |
| Buitenpoort A (ActionPad 11) | **niet** geopend: het ontwerp zegt O13, onder puin |
| Ingang H (gang uit I, ontwerp kol 19 rij 16-18) | gat gesneden: de getekende gang is 1 vak breed maar een half vak verschoven, beide vakmiddens raken een muur; MapTool liet er niemand door. **H was in 3nov onbereikbaar.** |
| Gang F naar E (ontwerp kol 16-17 rij 24) | gat gesneden: een muurband over de gang (y 2817) sloot E af van F |
| Schuine muur B-A (O12) | VBL+MBL **toegevoegd**: de muur stond op de kaart maar had geen VBL. Ontwerp: dichtgemetseld. |
| Oostmuur van B | VBL+MBL **toegevoegd** (zelfde reden: B liep open in de zigzaggang) |

**Bereikbaarheid** (AreaTool `conn`, 4-buren: zo toetst MapTool beweging, van vakmidden naar vakmidden).
Groepen = vakken die samen bereikbaar zijn. Meetpunten in MapTool-vakken: K (6,18), J (12,17), F (16,25),
G (9,23), N (19,5), M (14,11), H (24,23), I (26,17), A (18,40), B (14,36), oostgang Ec (22,19), L (19,15),
D (17,31), E (21,30), zigzag (19,35), C (13,29); donker buiten de kamers: v5_26, v10_44, v28_40, v25_8, v8_8, v3_20.

```
3nov (voor):  [K J I Ec] [N v28_40 v25_8] [D E zigzag] [M L] [A B] [v5_26 v10_44] [F] [G] [H] [C] [v8_8] [v3_20]
na de bouw:   [K J F G N M H I A B Ec L D E zigzag C  v5_26 v10_44 v28_40 v25_8] [v8_8] [v3_20]
```

- In 3nov waren F, G, H en C los (onbereikbaar); dat was de "corner-leak"-situatie uit de audit: met 8-buren
  leek J-F open, met 4-buren (zoals MapTool) dicht.
- Na de bouw is alles wat bereikbaar moet zijn met elkaar verbonden.
- **Bevinding (al in 3nov):** de VBL van deze kaart is grof getekend: losse lijnen en rechthoeken, niet langs
  alle muren. In 3nov liep N al door naar de donkere ruimte oost; na de bouw kan een token ook vanuit de
  F/G/C-hoek de donkere ruimte west in. Met Fog aan ziet een speler daar niets, maar een speler kan zijn token
  er wel heen slepen. **Chris: kijk of dat je stoort.** Oplossing als het moet: met MapTool's VBL-tools de
  buitenmuren van F, G en C natrekken (of vraag het in de volgende ronde).

## Drie controles uit het ontwerp

| Controle | Uitkomst (op bestand) |
|---|---|
| Schuine balk B-A | Had **geen** VBL/MBL: B en A waren een open ruimte. Nu dichtgemaakt (zie tabel). Lokaal raster kol 12-21, rij 33-41: voor = B en A zelfde groep, na = B en A apart. |
| F-H zonder opening | Klopt: geen doorgang F-H (H en F zijn ook na de bouw alleen via de oostgang verbonden). |
| Open boog M-noordgang (ontwerp kol 14 rij 7 = MT 17,10) | Klopt: in 3nov al open (M en de noordgang in dezelfde groep). |

Nog te doen: dezelfde drie plekken in de echte MapTool bekijken (screenshot).

## Tokens

**BloodOmenss (alles GM-laag en onzichtbaar, tenzij anders gezegd):**

| Token | Plek (MT-vak) | Bron |
|---|---|---|
| Vercingetorix, Bound | 13,17 (de baar, ontwerp 10,14) | S7_Vercingetorix_Bound.rptok |
| Skeleton 1-4 | 11,16 / 12,18 / 16,16 / 16,18 | S7_Skeleton.rptok (alleen bij volledig gevecht) |
| Chieftain Wraith 1, 2 | 7,17 en 7,19 (nissen in K) | S6_Wraith.rptok |
| Thusnelda (if with the party) | 7,18 | S7_Thusnelda.rptok |
| Yochlol (optional) | 27,18 (pilaar I) | S6_Yochlol.rptok |
| Aderloper | 27,19 | eigen marker, GM Notes = regels uit het ontwerp [voorstel] |
| Janus (Threshold Vision) | 16,21 (ontwerp 13,18) | bestaande save-token verplaatst (uit M); macro's blijven |
| Mars | 16,26, **Large** | S7_Mars.rptok |
| Glabrezu (bargain only) | 19,22, **Large** | S6_Glabrezu.rptok |
| Chain Winch NW/NE/SW/SE | 15,23 / 18,23 / 15,26 / 18,26, **Object-laag, zichtbaar** | S7_Caesar_Chain_Winch.rptok |
| S7_Obj_T0_Soft_Lock | inham T, Object-laag | eigen marker, GM Notes = de zachte grendel |
| S7 Tension | F oost, Object-laag, zichtbaar | eigen marker, property Tension = 0 |
| 36 x S7_Obj_* | volgens het ontwerp (C1 op de GM-laag) | eigen markers, Notes/GM Notes uit het ontwerp |
| 6 zombies | geparkeerd 34-36, 2-3 (buiten de kaart), GM-laag | niet verwijderd |

Objecten op hetzelfde vak (K1 en de OTHALAN-nis; J2 en vuurschaal N) staan een half vak uit elkaar.

**Fort Vindula (South Grove):** Stone_Golem 3 en 4: Large, GM-laag, HP/MaxHP **178**. Stone_Golem, 1, 2, 5:
hernoemd "(spare)" en geparkeerd. Thusnelda 1: van het dorp naar de steenkring (237,64), GM-laag.
Bone Naga x3: Large, GM-laag. Myling: AC 11, HP 13/13, CR 1/2.

## Keuzes en notities voor Chris

- **Stone Golem HP 178:** `final_statblocks.html` heeft geen golem. 178 komt uit de cheat card ch4 (Monster
  Manual); `creature_stats.json` zegt 120. AC is nog open (audit macro's §3).
- **Myling:** op de waarden van `final_statblocks.html` gezet (was AC 12, HP 22, CR 1).
- **Tanit:** het PC-token op Fort Vindula heet nu "Tanit bint Abdmelqart". De library-tokens `Lib:Tanis` en
  `Lib:Tanit` zijn niet hernoemd (macro's kunnen erop wijzen). In de ShadowOfMars/initiative-properties staat
  nog "Tanis" als tekst.
- **Eigenaar per speler:** niet gezet. De namen in `players/*.json` (Julia, Gyto/Iris, Tanit, Ursula, Tess,
  Brian) zijn geen bevestigde MapTool-loginnamen. Tokens staan op "iedereen".
- **Level:** niet aangepast; de spelers levelen zelf naar 7.
- **Ursula:** HP terug op MaxHP (Fort Vindula en de library-kopie).
- **Geen PC-kopieen op BloodOmenss:** kopieen lopen uit de pas (HP, level). Knip/plak de PC's zelf naar de kaart.
- **Mars-token:** de afbeelding in `S7_Mars.rptok` is een vrouw met een witte hoofddoek. Bekijk dat voor de onthulling.
- **Winches:** hun GM Notes komen nog uit de oude S5-versie (AC 22 naar 19 naar 16). Wordt bijgewerkt bij de macro-ronde.

## Wat Chris zelf moet bekijken (in MapTool)

1. Open `s7_finale.cmpgn`, kaart BloodOmenss: geen rode X, Fog dicht behalve K.
2. Loop met een token K naar J naar F, en via de oostgang naar H: kom je er overal door?
3. De schuine muur B-A: kom je er niet doorheen?
4. Als speler: kun je de Notes van een S7_Obj-token lezen (hover of rechtsklik)? De GM Notes mogen niet zichtbaar zijn.
