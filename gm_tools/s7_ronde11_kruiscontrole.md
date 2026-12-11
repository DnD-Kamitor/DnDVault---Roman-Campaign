# Sessie 7, controleronde 11: kruiscontrole van alle S7-documenten tegen elkaar en tegen de save

> 12 dec 2026. Mechanisch: alles via scripts, niets op het oog. Save alleen gelezen.
> Scripts: `scripts/maptool/qa/s7_dump_save.py` (dumpt elk token, elke macro en de lore-bibliotheek uit de save naar JSON)
> en `scripts/maptool/qa/s7_crosscheck.py` (vergelijkt). Opnieuw draaien:
>
> ```
> python3 scripts/maptool/qa/s7_dump_save.py Maptool/campaigns/5e/s7_finale.cmpgn /tmp/save.json
> python3 scripts/maptool/qa/s7_crosscheck.py /tmp/save.json
> ```
>
> Gecontroleerde save: `s7_finale.cmpgn`, md5 `72edf5c2c2aadceadc5ce1650590e2a8`, 12 dec 00:23 (802 tokens).
> Begin van de ronde: 43 verschillen. Na de fixes: 22, en die staan hieronder allemaal als "bewust", "MapTool-agent"
> of "vraag voor Chris". Wat wint: `CAMPAIGN_LOG.md`, dan het jongste besluit van Chris, dan het avondboek.

## 1. Wat het script vergelijkt

| Sectie | Wat | Bronnen |
|---|---|---|
| objects | 36 objecttokens: Notes, GM Notes, clip, laag-2-tekst | `s7_kamers_ontwerp.md` (via `s7_objects.parse()`), `s7_kamers_audio.json`, save |
| buttons | elke `code`-naam en vette tokennaam in het avondboek; exacte knopnaam of alleen een begin | avondboek, alle tokenmacro's, campagnemacro's, lore-bibliotheek in de save |
| rooms | kamerletters en -namen, openingen O1-O13 | kamerontwerp (kop en tabel), `s7_kamers.html`, avondboek |
| npcs | HP/AC per wezen, Notes tegen eigenschappen | save, `npcs/*.json`, `final_statblocks.html`, avondboek |
| pcs | level, HP, AC | `players/*.json`, save, `s7_audit_spelers.md` |
| times | tijdplan en harde checkpoints | `chapter06_finale.qmd`, avondboek (spiekbrief, A1) |
| questions | vraagnummers in de boekpagina's | `campaign_so_far.qmd`, `chapter06_finale.qmd`, `s7_OPEN_VRAGEN.md` |
| handouts | handoutnummer en titel | avondboek, `handouts_data/`, kaart Handouts in de save |
| kamershtml | staat de huidige .md-tekst in de HTML? | kamerontwerp, audio-json, `s7_kamers.html` |
| avondhtml | is de HTML de pandoc-render van de .md? | `s7_avondboek.md`, `s7_avondboek.html` |

Let op: de GM-notes-check bewijst alleen save = kamerontwerp (de save is uit `s7_objects.parse()` gebouwd).

## 2. Tabellen

### Kamers (kop = overzichtstabel = HTML, 0 verschillen)

A The Old Hall of Pillars · B The Room of Seasons · C The Dry Conduit · D The Trophy Store · E The Armoury of the God ·
F The Altar of Mars · G The Keepers' Store · H The Brood-Room · I The Blood-Growth · J The Hall of the Stone ·
K The Mouth (Ossuary) · L The Cells · M The Testing-Room · N The Chieftains' Room · T The Threshold.
Openingen: O1 N↔noordgang, O2 noordgang↔L, O3 M↔L, O4 M↔J, O5 K↔J, O6 J↔oostgang, O7 J↔inham F, O8 G↔F, O9 D↔E,
O10 gang C↔B, O11 zigzaggang↔A, O12 B↔A, O13 A↔buiten.

### Wezens (HP/AC)

| Wezen | Save-token | Save | npcs/*.json | Avondboek |
|---|---|---|---|---|
| Mars | Mars | 300/22 | 300/22 | AC 22, 16 na 4 kettingen |
| Vercingetorix | Vercingetorix, Bound | 150/18 | 150/18 | 150/18 |
| Stone Golem | Stone_Golem 3, 4 | 178/17 | **120/17** | 178/17 |
| Bone Naga | Bone Naga, 1, 2 (GM) | 58/15 | 58/15 | (geen gevecht) |
| Yochlol | Yochlol (optional) | **68/15** | 68/15 | **40 HP** in het ritueel |
| Glabrezu | Glabrezu (bargain only) | 157/17 | 157/17 | (geen gevecht) |
| Thusnelda | Thusnelda 1 / (if with the party) | 27/12 | 27/12 | 27 |
| Hoofdmannen | Chieftain Wraith 1, 2 | 67/13 | 67/13 | (geen gevecht) |
| Janus | Janus (Threshold Vision) | 100/20 | 100/20 | (geen gevecht) |
| Shadow Demon | Shadow Demon (GM, in F) | 66/13 | 66/13 | niet vanavond (C6) |
| Myling | Myling | 13/11 | **22/12** | 13/11 (C8) |

### PC's

| PC | players/*.json | Save (Fort Vindula en Simple Library) | audit_spelers level 7 |
|---|---|---|---|
| Iris | L4, 31 HP, AC 17 | 52/52, AC 17, prof +3 | ≈52 / 17 |
| Julia Jana | L4, 31, 21 | 52/52, 21, +3 | ≈52 / 21 |
| Rivia | L4, 31, **17** | 52/52, **21**, +3 | ≈52 / 21 (Arcane Armor) |
| Tanit | Bard 4 / Warlock 1, 30, 15 | 42/42, 15, +3 | ≈42 / 15 (Bard 6 / Warlock 1) |
| Ursula | L4, 49, 17 | 80/80, 17, +3 | ≈80 / 17 |

### Tijden (na de fix)

| chapter06 | avondboek tijdplan |
|---|---|
| 0:00 ontwaken | 0:00-0:10 |
| 0:10 Zuidelijke Gaard | 0:10-0:45 |
| 0:45 botbrug | 0:45-1:00 |
| 1:00 K | 1:00-1:25 |
| 1:20 I (beslissen 1:15) | 1:15 beslis · (1:20-1:30) I |
| 1:25 pauze (met I 1:30) | 1:25-1:40 |
| 1:40 J | 1:40-2:20 |
| 2:20 Janus | 2:20-2:30 |
| 2:30 F | 2:30-3:15 |
| 3:15 speer breekt | 3:15-3:45 |

Harde checkpoints 1:40 / 2:30 / 3:15: overal gelijk.

### Overig

- **Objecten:** 36/36 gelijk (Notes, GM Notes, clip, laag 2). Extra in de save: `S7_Obj_T0_Soft_Lock` (bewust, staat in het avondboek).
- **Vraagnummers:** A2, A3, A4, C1, C3, C5, D2 in de boekpagina's bestaan in `s7_OPEN_VRAGEN.md` met hetzelfde onderwerp.
- **Handouts:** alleen Handout 10 *The Mark of Mars* in het avondboek; bestaat in `handouts_data/handout_10.json` en als token op kaart Handouts (GM-laag).

## 3. Verschillen en wat ermee gedaan is

| # | Wat | Welke bron zegt wat | Wat klopt | Fix (commit) |
|---|---|---|---|---|
| 1 | Lore-clip pump_01 | Avondboek: op I3 (aderknoop). Json, kamerontwerp, geschiedenis: op I1 (pilaar) | I1 | Avondboek: "I1 de pilaar (pump_01, alleen Iris) · I3 de aderknoop (geen clip)" (8f9a3ad) |
| 2 | Knopnamen niet letterlijk | Avondboek `Dread Spatha`, `Slow`, `Hold Person`, `Ray of Enfeeblement`, `Command the Fallen`, `Pincer`, `Fist`, `War Cry` | Save-labels | Volledige labels in het avondboek, bijv. `Dread Spatha (×3 Multiattack)` (één klik = één aanval), `Slow (Recharge 5-6)`, `War Cry (recharge 5-6)` (8f9a3ad) |
| 3 | Naga's | Avondboek E: "twee zichtbare naga's". Scène 2 en save: drie, alle op GM-laag | Scène 2 en save | E: "drie naga's (GM-laag; twee maak je in scène 2 zichtbaar)" (8f9a3ad) |
| 4 | Yochlol-HP | Avondboek (C5): 40 HP in het ritueel. Token: 68 HP | Avondboek (C5) | Avondboek scène 4: "staat op 68 HP, zet hem op 40". Token zelf: zie MapTool-lijst (8f9a3ad) |
| 5 | Clips zonder token | Avondboek noemt T2 cleft_01 en F2 caesar_01 "open"; I1 pump_01 en B2 song_01 ook. Geen token in de save draagt ze | - | Avondboek: "geen lore-token in de save: lees de tekst uit `s7_kamers.html` zelf voor". Token: MapTool-lijst (8f9a3ad) |
| 6 | `s7_kamers.html` verouderd | 12 blokken nog van 11 dec 17:51 (O12, T soft-lock, sabotage K en I, voorlees J en F, J4 Notes/GM, F2 GM, I1 Doen/GM) | Kamerontwerp .md | HTML per blok gepatcht naar de .md (geen generator in de repo); nu 0 verschillen (558c95b) |
| 7 | Kamerontwerp open punt 8 | "geen van de S7_Obj-tokens bestaat al" | Ze bestaan (36 + T0) | Punt 8 herschreven, met tabel plannaam → savenaam (`S7_Vercingetorix_Bound` = `Vercingetorix, Bound`, `S6_Wraith` = `Chieftain Wraith 1/2`, enz.) (558c95b) |
| 8 | Tijden | chapter06: brug 0:40, K 0:55, I-besluit 1:05, Janus 2:15. Avondboek (ronde 12): 0:45, 1:00, 1:15, 2:20 | Avondboek | chapter06-tabel gelijkgetrokken (2ff3fa8) |
| 9 | `s7_avondboek.html` | Bij begin van de ronde 4 inhoudsverschillen; ronde 9 had hem al hersteld | .md | Opnieuw gemaakt na mijn wijzigingen; tekst = .md (8f9a3ad) |

Al opgelost door andere rondes tijdens deze ronde (gecontroleerd, niets meer te doen): C21 Janus-knop, deel E "niet getest",
tokennaam `Vercingetorix, Bound`, `(NOT TONIGHT) Summon the Fallen`, Mars T1/T2 (avondboek zegt nu 4 Pilum met T2, standaard aan;
T1 optioneel), kamerontwerp sabotage I "Geen yochlol in het ritueel".

**Bewust gelaten (geen fout):** `Tension` is de paneelregel (de knoppen heten `Tension +1/-1`); `players/` is een pad;
**S7 Ritual panel** is een GM-knop, geen token; `S7_Obj_J4_Firebowl_E/_S/_W/_N` is een afkorting van vier tokens;
tijdrij 1:15 is het I-besluit, geen scène.

**Gemeld, niet aangepast (oude of bronbestanden):**
- `npcs/stone_golem.json` 120 HP en `npcs/myling.json` 22/12 wijken af van save en avondboek (178, 13/11). Dit zijn bouwbronnen; aanpassen zou bij een herbouw de tokens veranderen. Beslissing hoort bij de bouwer.
- `players/*.json` staan op level 4 (Rivia AC 17); de save heeft de level-7-schatting uit de audit. Zie vraag 2.
- `chapter06_finale.qmd` en het avondboek noemen Mars "AC 22, 16 na kettingen"; `final_statblocks.html` zegt "Four Divine Pilum" en 3 legendary actions, het avondboek 2. Het avondboek wint (fase-tabel).

## 4. Voor MapTool-agent

Exact: token · eigenschap · oud → nieuw. Niets hiervan is door mij in de save veranderd.

| Token (kaart) | Eigenschap | Oud | Nieuw |
|---|---|---|---|
| Yochlol (optional) (BloodOmenss) | HP / MaxHP | 68 / 68 | 40 / 40 (avondboek C5), of laat 68 en laat de GM het zetten |
| Yochlol (optional) | Notes | "CR 10. Shapechanger …" | "CR 6 …" (eigenschap CR is 6) |
| Stone_Golem 3, Stone_Golem 4 (Fort Vindula) | Notes | "… AC 17. HP 120. …" | "… AC 17. HP 178. …" (eigenschap HP is 178) |
| Myling (Fort Vindula) | Notes | "CR 1 …" | "CR 1/2 …" (eigenschap CR is 1/2) |
| Mars (BloodOmenss) | Notes | "… Legendary actions x3 … Session 5 only." | Fase-regels uit het avondboek (2/2/1 legendary actions) |
| Mars | GM Notes | "Session 5 final encounter … Summon Undead … three possible outcomes …" | Eén uitkomst (speer vernietigd); Summon niet vanavond |
| Mars | macro `Mars phase 1: chains loose` | "… Multiattack 3 …" | "… Multiattack 4 (T2 aan) …" (de Pilum-knop gooit al 4 zolang `MarsT2` niet "0" is) |
| Vercingetorix, Bound; Bone Naga; Chieftain Wraith 1/2; Janus (Threshold Vision) | Notes/GM Notes | verwijzen naar "Session 5" | sessie 7 / avondboek |
| Chain Winch NW/NE/SW/SE (BloodOmenss) | GM Notes + macro `Lore: link to players` | geen lore, geen clip | lore F2 uit het kamerontwerp met `<!--audio:s7_trace_caesar_01.wav-->` |
| nieuw S7_Obj_T2_Cleft (BloodOmenss, T) | token | bestaat niet | Notes/GM T2 uit kamerontwerp, clip `s7_trace_cleft_01` |
| nieuw S7_Obj_I1_Pillar (BloodOmenss, I) | token | bestaat niet (clip niet op Yochlol) | Notes/GM I1, clip `s7_trace_pump_01` (alleen Iris) |
| nieuw S7_Obj_B2_… (BloodOmenss, B) | token | bestaat niet | clip `s7_trace_song_01` (zuidhelft, na de finale; laagste prioriteit) |
| Shadow Demon (BloodOmenss, GM, in F) | plaats | staat klaar in F | mag blijven (C6: niet vanavond); eventueel naar een hoek buiten beeld |

## 5. Vragen voor Chris

1. **Janus' gave aan Julia Jana.** Het log (Session 6) zegt: "advantage, *of* één metgezel gaat ongetest door". Het avondboek geeft alleen voordeel op één worp. Hoort de tweede keuze erbij?
2. **Level 7-waarden.** De save heeft schattingen uit de audit (Iris/Julia/Rivia 52 HP, Tanit 42, Ursula 80; Rivia AC 21). De spelersbestanden staan op level 4. Komen de echte bladen nog (vraag A2), of spelen we met de schatting?
3. **Voorleestekst K en J.** Het avondboek leest "The stair ends in a round room…" en "A long hall, its roof low enough to touch…"; het kamerontwerp en de clipteksten "The stair ends inside a second skull…" en "A long hall, cold as a cellar…". Beide zijn live voorlezen (geen opname). Aan tafel geldt het avondboek; moet het kamerontwerp mee?
4. **Yochlol-token:** zelf op 40 HP zetten, of moet de MapTool-agent dat vooraf doen?

## 6. Commits van deze ronde

d1060ac scripts (dump + eerste vergelijking) · 20dc3c2 script uitgebreid (wezens, PC's, tijden, vragen, handouts,
HTML-versheid) · 558c95b `s7_kamers.html` + kamerontwerp punt 8 · 8f9a3ad avondboek + HTML · 2ff3fa8 chapter06-tijden.
