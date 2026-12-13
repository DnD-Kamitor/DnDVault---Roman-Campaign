# S7 ronde 24-30: `s7_finale_v2.cmpgn` (13 dec 2026)

Vraag van Chris: ritueelruimte te klein, dorp niet af, meer MapTool-functies gebruiken, en een kopie bewaren.
De oude save is niet aangeraakt (md5 `49061296`); v2 is een apart bestand (md5 `2da9bda5`).

| Ronde | Wat | Bewijs |
|---|---|---|
| 24 | Rode Hal op BloodOmenss, cellen 40-69 × 8-37: kruisvormige vloer van 25 vakjes, muren (VBL + MBL) | render in MapTool; spelerclient ziet alleen de vloer |
| 25 | Mars, winches, aambeeld en zetel verplaatst; `Lock chain` toont een ketting; voor (furrow) aan/uit | 4/4 → fase 2, gezien op de spelerclient |
| 26 | 11 cultobjecten met lore (F2, F4-F12 nieuw; F1 en F3 herplaatst), 2 schaduwwolven, War Cry-ring alleen voor de GM | ring zichtbaar bij GM, niet bij speler |
| 27 | Dorp: mensen van de daken gehaald, Hild toegevoegd, 6 speren aan/uit, oude boogschutters van sessie 2 verborgen | render vóór en na |
| 28 | Dorp: 6 lore-objecten, 2 haarden met licht en rook | idem; lore-klik komt aan bij speler |
| 29 | Paneel: 3 portals (dorp, Gaard, Rode Hal), speren, voor, reset; rode gloed ook in de hal | alle knoppen gebruikt met GM + speler |
| 30 | Avondboek: scène 0b (voorstel), Rode Hal, twee saves | HTML opnieuw gemaakt |

`cmpgn_diff` (basis → v2): alleen de bedoelde tokens en muren. `cmpgn_inspect --check`: zie commit.

**Fout gevonden:** de dorpskaart ligt in MapTool 180° gedraaid. `cmpgn_render.py` negeert `facing`, dus oude posities klopten op
de render maar niet in MapTool. Posities in het dorp altijd aflezen uit een MapTool-render.

**Niet getest:** vier spelers tegelijk; met de hand tegen de muren van de hal lopen; geluid; Chris' eigen scherm.

**Opnieuw bouwen:** `hall/make_hall_art.py ART ICONS` → `hall/stage0.py SAFE.cmpgn stage0.cmpgn` → `hall/build_v2.py ART ops.json` →
in de QA-sandbox (`qa/run.sh`) `ops ops.json` en `save`. Bewerken gebeurt zo in MapTools eigen model, niet in de XML.

**Beeld:** pictogrammen van game-icons.net (Lorc, Delapouite, Willdabeast, CC BY 3.0), bewerkt. Hal: bewerking van een
Dice Grimorium-kaart (Patreon): niet in git.

## Ronde 31-33 (na een tweede paar ogen)

- **31 Ploegschaar verklapte het verborgen pad** (gouden rand + "it casts a shadow"). Nu op de GM-laag; knop `Onthul: ploegschaar (F9)`.
- **32 Thusnelda en bevrijde Janus** naar de hal met één klik; portals nemen een token `Brian` mee als het bestaat.
- **33 Bewijs erbij:** lore-popups geopend op de spelerclient (V1 en F8: juiste tekst; laag 2 pas na vrijgave). Add-on vergeleken met
  de oude save: alleen `look`, `ract` en `ritual` gewijzigd.
