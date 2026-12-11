# S7 bouwlog: `s7_finale.cmpgn`

> Stand: 11 dec 2026 (avond). Basis `Maptool/campaigns/5e/3nov.cmpgn` (niet gewijzigd, 15nov ook niet).
> De save zelf staat NIET in git (gitignored, bevat kaarten van derden). Alles is te herbouwen met
> `python3 scripts/maptool/build_s7_finale.py --fresh` (MapTool moet dicht zijn).

> **Correctie na visuele QA (11 dec, laat), zie `gm_tools/s7_visuele_qa.md`.** Een paar claims hieronder klopten
> niet in de echte MapTool: (1) "openingen klaar" was alleen op bestand getoetst; als speler kon je K-J en J-F niet
> door (deurtokens hadden eigen MBL) en N was onbereikbaar (muurstukjes in de gang M-N). (2) De hartslag-overlay
> "werkt" was alleen geregistreerd, niet zichtbaar. (3) `onInit` gaf een foutvenster bij laden. Alles is opgelost
> in de builder en daarna als speler met de muis nagelopen.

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
| Macro's (privacy, fouten, ontbrekende knoppen) | klaar, **in echte MapTool 1.18.8 gedraaid** (GM-server + speler-client) | zie "Macrotest" |
| Rode X bij nieuwe plaatjes | gevonden en opgelost (`assetMap`) | MapTool-log: 45 x "image not resolved" voor, 0 na |
| Eigenaar monsters/NPC's: alleen GM | klaar, getest als speler | speler bezit 5 PC-tokens, 0 andere |
| State `Lore2`, lore-popup (zonder audio) | gebouwd; popup zie "Lore" | |
| Beelden uit echte MapTool | 8 renders per kant (GM en speler), in /tmp | zie "Beelden" |
| Echte muisklik door een mens | **niet** gedaan | zie "Wat niet getest is" |

Stap 1-5 zijn op het bestand gecontroleerd. Stap 6-7 (macro's, eigenaar, lore) en de plaatjes zijn
daarnaast in de echte MapTool gedraaid, zie hieronder.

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
- **Spanning-teller:** token `S7 Tension` (Object-laag, zichtbaar) met property `Tension` en `setLabel()`
  ("Tension t/6"). Knoppen op het token: +1, -1, reset, Sun-Path reset, de vijf gaven, gaven reset.
- **Monster-macro's:** de bestaande knoppen van Melek's Simple 5e en de tokens blijven; alleen de opdracht in de
  knop is herschreven. Getallen gaan met de ingebouwde `broadcast(..., "gm")` naar de GM, de spelers krijgen
  een Engelse `/me`-regel. Geen automatisch raak/mis.
- **Winches:** de ingebouwde state `Restrained` = "vergrendeld"; telt 4/4 en zet dan Mars op fase 2.
- **Mars-fase, klok, Sun-Path, gaven:** token-properties (`MarsFase`, `KlokRonde`, `SunPath`, `Gift<naam>`).
- **Eigenaar:** het ingebouwde veld "owner" (ownerType). Niet-PC-tokens: alleen de GM.
- **Lore:** ingebouwde Notes, GM Notes, Portrait en een token state (`Lore2`), plus de kleine add-on library
  uit `s7_audio_spike.md` (zonder audio).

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
step 6 macro's       references 5920 (broken 0)  --check PASS  915 assets, 0 MISSING, 0 BROKEN, 0 NOT-IN-ASSETMAP
step 7 eigenaar/lore references 5920 (broken 0)  --check PASS  915 assets, 0 MISSING, 0 BROKEN, 0 NOT-IN-ASSETMAP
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

## Macrotest in echte MapTool (11 dec 2026)

Opzet: twee MapTool 1.18.8-programma's op deze computer, elk met een eigen lege profielmap. Een **GM-server**
(de save `s7_finale.cmpgn`) en een **speler-client** ("Player1", rol Player) die verbindt met localhost.
Server starten en verbinden gaat met een klein Java-startprogramma dat dezelfde functies aanroept als
*File > Start Server* en *Connect to Server* (zoals in de audio-spike). De knoppen worden afgevuurd met
`MacroButtonProperties.executeMacro(tokenId)`: de functie die MapTool zelf bij een klik op een knop gebruikt.
Beide programma's schrijven daarna hun chat weg. Testprogramma en uitvoer staan alleen in /tmp.

Uitkomst laatste volledige run (op de definitieve save): **358 keer afgevuurd**, echte dobbelstenen (elke klik
andere getallen): de 64 S7-knoppen (meestal 3 keer; fase-knoppen, Sun-Path-stappen en Voice 1 keer), alle
30 gewijzigde PC-knoppen (1 keer) en alle knoppen van drie monsters (Mars, Skeleton 1, Stone_Golem 3; 1 keer).
**0 fouten**, behalve 4 knoppen die een invulvenster openen (Take Damage, Heal Damage, Death Save,
Concentration): het venster opent, het testprogramma sluit het zonder invullen, MapTool meldt dan een fout.
Die knoppen zijn niet veranderd t.o.v. 3nov; met de hand invullen is niet getest.

**Gewijzigde PC-knoppen (alle 1 keer getest, geen fout):** Iris: Roll Initiative, Dagger ATK, Longbow ATK,
Guiding Bolt, Starry Archer, Primal Savagery. Julia Jana: Roll Initiative, Hastile Optio, Gladius ATK, Pugio ATK,
Toll the Dead, Guiding Bolt, Heavy Pilum, Light Pilum. Tanit: Roll Initiative, Pugio ATK, Vicious Mockery.
Rivia: Roll Initiative, Thunder Gauntlets ATK, Magic Stone, Thunder Gauntlets (STR), Booming Blade.
Ursula: Roll Initiative, Bipennis ATK, Francisca ATK, Reckless ATK, Frenzy Bonus ATK, Great weapon master, Mary,
Mary GWM. Verder geen enkele PC-knop aangeraakt.

| Groep | Knoppen (getest) | GM ziet | Speler ziet |
|---|---|---|---|
| Mars | Divine Pilum (fase 1/2/3: 3/2/1 aanvallen), War Cry, Pilum Strike, Divine Presence, Divine Smite (fase 3: niet beschikbaar), Summon the Fallen, fase 1/3, DEX, Perception, Hide, Stats, Voice | to-hit, schade, crit, DC | alleen de `/me`-zin |
| Winches | Lock 4x: telt 1/4..4/4, bij 4/4 Mars naar fase 2 (AC 16); Unlock | telling | "the chain snaps taut" |
| Vercingetorix | Dread Spatha, Fear Aura, Command the Fallen, Champion's Duel, Parry, CON | getallen | zin |
| Overige monsters | Skeleton (2), Chieftain Wraith, Yochlol, Glabrezu (2), Janus (+ Voice), Shadow Demon (+5, 2d6+3), Zombie Slam, Thusnelda (2 tokens), Stone_Golem Slam/Slow, Bone Naga Bite/Hold Person/Ray, Myling Bone Chill/Wail | getallen | zin |
| Ritueel | Tension +1/-1/reset, gaven (2e klik: "already spent"), gaven reset, Sun-Path goed (O-Z-W-N) en fout (reset), Thusnelda-klok 2 rondes | uitkomst | "Tension: t / 6" en de vuurschaal-zin |
| PC-cantrips (lvl 5+) | Vicious Mockery 2d4, Toll the Dead 2d8/2d12, Primal Savagery 2d10, Booming Blade +1d8 | zoals voorheen | openbaar (PC-worpen) |

**Speler-chat gecontroleerd:** geen to-hit, schade, DC of recharge van monsters; geen GM-teksten (Tension-uitkomst,
Sun-Path-stand, winch-telling, Mars-fase). Wel de PC-worpen (die zijn bedoeld openbaar).

**Fouten die de test vond en die zijn opgelost:**
- `[h: ...]/me ...` zet in MapTool letterlijk "/me" in de chat: een slash-opdracht werkt alleen als eerste tekst
  van de macro. Alle S7-knoppen (en 56 PC-knoppen met dezelfde fout) beginnen nu met `/me`.
- Variabelen `d0`, `c0` worden als dobbelsteen gelezen ("d0"): parse-fout in elke aanval. Hernoemd.
- `[h, if(... functie(a, b) ...), code: ...]`: komma's in een functie binnen de roll-optie breken de optie.
  Eerst in een variabele, dan `if(go)`.
- MTScript `if(a, b, c)` rekent beide kanten uit: `substring(..., -1)` crashte de lore-popup. Nu `[h, if(...): ...]`.
- **Rode X**: 45 nieuwe plaatjes (markers, Mars, winches, ...) stonden wel in de zip maar niet in `<assetMap>`.
  MapTool laadt alleen wat daar staat. `cmpgn_inspect.py --check` keurde dit goed; nu meldt het NOT-IN-ASSETMAP.
  Na de fix: 0 keer "image not resolved" in het MapTool-log van GM en speler.
- `broadcast()` mag alleen in een "vertrouwde" macro. Melek's Unarmed ATK/DMG (31 monsters) stonden op
  "spelers mogen bewerken" en gaven daardoor "You do not have permission to call the broadcast function".
  Alle 63 knoppen die getallen naar de GM sturen staan nu op "spelers mogen niet bewerken".

## Eigenaar, Lore2 en lore-popup

- 437 niet-PC-tokens van "iedereen" naar alleen GM. Getest bij de speler-client: Player1 is eigenaar van
  5 tokens op Fort Vindula (Iris, Julia Jana, Tanit, Rivia, Ursula) en van 0 op BloodOmenss.
- State **Lore2** (gouden stip, alleen GM ziet hem) in Campaign Properties.
- Add-on library `net.shadowofmars.lore` (macro's `lore` en `listen` uit de spike) zit in de save.
  `Lib:ShadowOfMars`: `tierState = Lore2`, `audioBase` leeg. Zolang `audioBase` leeg is, toont de popup
  **geen** Listen-knop.
- Elk S7-object heeft de GM-knop **"Lore: link to players"** (spelers mogen hem niet bewerken). Die zet een link
  in de chat; een speler die erop klikt krijgt de popup op zijn eigen scherm. Getest: link kwam aan bij Player1,
  geopend, venster "The teeth (Greek letters)" verscheen bij de speler.
- Spelers zijn geen eigenaar van objecten en zien dus geen knoppen op objecten. De Notes van een object op de
  Object-laag zijn de ingebouwde hover (niet apart getest; spike: alleen broncode).

## Beelden (echte MapTool, niet het scherm)

Het scherm gaf bij elke schermafdruk alleen zwart terug (ook buiten MapTool), dus geen echte screenshots.
In plaats daarvan tekent MapTool zelf de kaart naar een plaatje (`ZoneRenderer.paint`, zelfde tekencode als
het venster), bij de GM en bij de speler. Bestanden in `/tmp/claude-1000/s/139620774795/scratchpad/gui/run5/`
(`gm_out/` en `pl_out/`): overzicht, J naar F, F met Mars, B-A schuine muur, F-H, M-boog.
- GM: alle tokens met plaatje, geen rode X. Mars staat Large in F, de vier winches eromheen.
- Speler: alles zwart behalve kamer K (Fog werkt), GM-tokens onzichtbaar.
- De drie ontwerp-plekken zijn zichtbaar als getekende muren; VBL zelf tekent MapTool alleen met de VBL-tool
  open. De VBL-controle blijft dus die op het bestand (zie "Drie controles").

## Sfeer en ritueel (stap 8, prior-art top 10)

Alles in de add-on `net.shadowofmars.lore` 0.2.0 (`scripts/maptool/s7_ritual.py`). Alleen de opbouw is
geleend van Tdue21/MapTool-Notebook (MIT) en icarean/Time_tracker (CC0); geen code van AGPL of zonder licentie.
Getest met de GM-server en een speler-client in MapTool 1.18.8 (`executeMacro`/`commitCommand`, dezelfde
weg als een klik), uitslag per probe in de speler-client gelezen.

| # | Onderdeel | Status | Bewijs (speler-client tenzij anders) |
|---|---|---|---|
| 1 | Hartslag-overlay (`html.overlay` "S7 Heartbeat") | werkt | overlay aanwezig; fase 0/1/2/3 = 20s / 3s / 1.4s dubbel / stil; dekking wisselt tussen twee metingen (dus het pulseert); "uit" sluit hem bij spelers |
| 2 | Rode gloed vanuit F (lichtgroep S7, 10/25/45 ft) | werkt | token "S7 Red Glow" heeft 1 licht na elke fase-wissel; beeld niet bekeken (render van de speler bleef zwart, zie onder) |
| 3 | Portaal South Grove > schedelheuvel > K | werkt | portaal 1: 5 PC's op de heuvel (240,103 e.o.); portaal 2: speler wisselt naar BloodOmenss, PC's in K (7-8,17-19); HP gelijk |
| 4 | GM-ritueelpaneel (spanning, stappen, gaven, sabotage max -2) | werkt | frame "S7 Ritual" alleen bij de GM, niet in de framelijst van de speler; sabotage-limiet, stappen, gaven (Feather 1x) in chat |
| 5 | Vision NIGHT | als knop, standaard UIT | aan: zicht Normal + fakkel; uit: oud zicht terug (Ursula Darkvision 120 terug) |
| 6 | Omgevingsgeluid | overgeslagen (opdracht) | |
| 7 | Initiatief "Hide NPCs" | aan op 7 kaarten | speler ziet "Myling(hidden)", "Mars(hidden)" |
| 8 | Halo's | werkt | winch op slot = goud, Mars fase 3 = rood, Vercingetorix grijs, Aderloper rood; terugzetten werkt |
| 9 | Lore-popups met tier 2 (geen Listen-knop) | werkt | 27 objecten met tier-2-tekst; knop zet state Lore2, controle in GM Notes klopt |
| 10 | Fog en templates | handmatig | MapTool 1.18 heeft geen rechthoek-`exposeFOW`; kijk-knoppen per kamer staan in het paneel; templates teken je zelf |

Fouten onderweg en opgelost: `json.get` op `macro.args` (args kwamen als array), `setLabel`/`moveToken`
met een kaartnaam-argument (bestaat niet in 1.18; nu eerst naar de juiste kaart wisselen en daarna terug),
`html.overlay` gaf een URISyntaxException (nu de `[overlay(...)]`-rolloptie).

Niet bekeken: het hartslag-effect met het oog op de kaart (de kaart-render van de speler in de test bleef zwart;
de overlay zelf is via de pagina gelezen). Dat kijk je het snelst zelf.

## Handouts-kaart (stap 9)

Bron: `scripts/maptool/s7_handouts_people.json` (per regel een verwijzing naar `CAMPAIGN_LOG.md`).

- Namen staan niet onder de NPC-tokens (hover of de naam-optie van MapTool).
- Rijen per sessie met labels ("Session 1" .. "Session 6"); links de handouts, rechts "People we met".
- 7 handouts die echt gegeven zijn liggen zichtbaar, met plaatje als Handout + Portrait en Engelse Notes.
- 24 niet gegeven of prive (alleen voor een speler) liggen op de GM-laag, onzichtbaar. Prive tonen:
  rechtsklik > Show Handout, of het token zichtbaar maken.
- 17 NPC's met portret, Notes (wat de groep weet) en GM Notes (geheimen, NL), status als state
  Alive/Dead (nieuw: Alive groen, Missing oranje; Dead bestond al). 13 levend, 4 dood.
- De 19 oude handout-achtergronden staan nu op de GM-laag, verborgen (niet weggegooid).
- Eigenaar: GM. Getest als speler: speler ziet 24 tokens, bezit er 0 (kan niet verplaatsen).
- `--check`: 0 missing, 0 not-in-assetMap.

Te checken door Chris: handout 04 (gegeven?), Wight-General "dood", Hild ontmoet; zie de JSON-notities.

Op chris-mainmachine (11 dec, 20:26): nieuwe `s7_finale.cmpgn` in `~/dnd/DnDVault---Roman-Campaign/Maptool/campaigns/5e/`,
`--check` daar PASS (950 assets, 0 missing), md5 gelijk aan de bouw hier. De vorige versie staat ernaast als
`s7_finale.cmpgn.bak-20261211` (voor het geval je vanavond in die save hebt opgeslagen). MapTool daar niet aangeraakt.

## Wat niet getest is

- Een echte muisklik door een mens (de knoppen gingen via dezelfde functie als een klik).
- Spelers op een andere computer; meer dan één speler.
- Audio (geen URL).
- De ingebouwde marker-hover met Notes voor spelers.
- Lopen met een token door de openingen in MapTool (beweging met MBL): alleen op het bestand getoetst.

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
- **Winches:** GM Notes vervangen door de S7-regels (knoppen Lock/Unlock chain).
- **Sue en Hero** (Fort Vindula) zijn nu GM-tokens. Was een van beide toch een speler, zet dan bij dat token
  de eigenaar terug (rechtsklik > Edit > Ownership).
- **PC-macro's:** ook bij de PC's stond `[h: ...]/me ...`, wat in MapTool letterlijk "/me" in de chat zet.
  In 56 PC-knoppen is alleen de `/me` naar voren gezet (zelfde dobbelstenen, zelfde tekst).
- **Initiatief** van monsters blijft openbaar (Melek's knop, ongewijzigd).

## Wat Chris zelf moet bekijken (in MapTool)

1. Open `s7_finale.cmpgn`, kaart BloodOmenss: geen rode X, Fog dicht behalve K.
2. Loop met een token K naar J naar F, en via de oostgang naar H: kom je er overal door?
3. De schuine muur B-A: kom je er niet doorheen?
4. Als speler: kun je de Notes van een S7_Obj-token lezen (hover)? De GM Notes mogen niet zichtbaar zijn.
5. Klik zelf een paar monsterknoppen (Mars, een Skeleton) met een speler verbonden: speler ziet alleen de zin.
6. Alle niet-PC-tokens zijn nu van de GM, ook `Spear_of_Mars` en Thusnelda. Wil je dat de spelers die
   zelf bewegen, zet dan bij dat token de eigenaar terug (rechtsklik > Edit > Ownership).
7. Mars-plaatje: de rptok heeft een vrouw met een witte hoofddoek. Vervang het als dat niet de bedoeling is.
