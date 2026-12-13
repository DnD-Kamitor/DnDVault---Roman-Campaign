# S7 ronde 34: de zwerm van v2 naar v3 (13 dec 2026)

**Oordeel: speel v3.** In v2 hield het drempelzegel niemand tegen, gaven de kamerlinks zwart beeld en klopten de Spanning-graad en
de sabotagebeloning niet. Dat is in v3 hersteld en in MapTool gezien. Testronde 4 vond op exact dit bestand geen blokkerende en geen grote fout,
wel kleine. v2 blijft de reserve. Voor aan tafel: `s7_VANAVOND.md`.

| Bestand | md5 | Nagekeken |
|---|---|---|
| `s7_finale_v3.cmpgn` | `9fdfcb50004f013d5a5eb761281404f6` | gelijk aan het geteste bestand en aan de kopie in de privé-repo |
| `s7_finale_v2.cmpgn` | `2da9bda5b71149fbc0b274b5e43fd7eb` | ongewijzigd |
| `s7_finale.cmpgn` en de SAFE-kopie | `490612962754c272af34b96664d86b83` | ongewijzigd |

Bewijsmap (alleen lokaal, bevat gelicentieerde kaarten): `~/.local/share/s7swarm/`. Plaatjes per scène: `report/index.html`.
Paden hieronder zijn daarbinnen; `story` = `test/story_r4`, `finale` = `test/finale_r4/shots`, `table` = `test/table_r4`.

## Wat de zwerm deed

| Deel | Resultaat |
|---|---|
| Nulmeting v2 | 1 blokkerende fout, 6 grote, 14 kleine |
| Beeld | 8 scèneplaatjes, portret van Hild, 3 ronde tokens (Z-Image Turbo, lokaal) |
| Geluid | 7 voorleesclips, 6 achtergronden, paneel `S7 Sound`; **uit** tot er een map is ingesteld |
| Teksten | 12 verschillende correcties, geschiedenis nagekeken |
| Paneel | `S7 Tonight`: de avond van boven naar beneden, klok, plaatjes, initiatief |
| Integratie | 1 bouwronde en 3 herstelrondes, `hall/make_v3.sh` |
| Testen | 4 rondes × 3 testers: verhaal, finale, tafel met vier spelers |

## Definition of done

| # | Eis | Stand | Bewijs |
|---|---|---|---|
| 1 | Elke scène met GM en speler | **Ja**, verdeeld over de testers, niet als één avond achter elkaar | 0-4 en zijkamers: `story/s0_*` t/m `s4_*`, `side_*`; 5-8: `finale/s5_*` t/m `s8_*`. Galerij en Caesar worden verteld: daar is niets om te klikken |
| 2 | Elke link en elke `Onthul:`-knop ingedrukt | **Deels** | Gebruikt: de knoppen van de avond in `S7 Tonight` en veel van `S7 Ritual`. Niet als complete lijst afgevinkt; zie "Niet getest" |
| 3 | Spelers zien niets te vroeg | **Ja voor S7-geheimen** | `finale/s6_hall_pl.jpg`, `table/cheat1_sheet.jpg`, `table/s7_hover_p2.jpg`. Klein: `Voice: Confession` noemt "WRAITH CHIEFTAIN"; codes als (F6) in de statusbalk; een speler die een interne macro typt, kan zijn eigen beeld naar een andere kaart zetten |
| 4 | Vier spelers, één voor één, alle portals | **Ja** | `table/join_sheet.jpg` en de `*_arrive_sheet.jpg`; uitval en terugkomst: `table/rejoin_3_sheet.jpg`. Zwart bij de start hoort zo |
| 5 | `--check` schoon, diff bedoeld | **Ja** | opnieuw gedraaid: exit 0, 1001 verwijzingen, 0 ontbreken, 0 kapot. Diff: `report/diff_v2_v3.txt` |
| 6 | Opslaan, sluiten, heropenen | **Ja** | 413 regels toestand gelijk; `finale/re_mid2_look.jpg`, `table/re_3_sheet.jpg` (twee van de vier spelers terug) |
| 7 | Blinde lezer vindt klik, tekst en worp | **Ja, op één punt na** | De tekst "On waking" (scène 0) staat niet in het boek maar in `s6_grove_visions.html` |
| 8 | Geen open blokkade | **Ja** | Testronde 4: alleen kleine punten. Twee oude meldingen over plaatjes: zie hieronder |

**Plaatjes nog eens bekeken.** Het paneel-deel wilde twee plaatjes tegenhouden. *The red hall* toont losse kettingen aan de winches; dat mag, want de
voorleestekst noemt ze ook ("lying slack on the growth"). De vastgezette kettingen blijven verborgen tot `Lock chain`. *Outside* toont een
gebarsten, bijna hele schacht met de zwarte punt los ervoor. Op het ploeg-pad blijft die punt in de tempel: sla het plaatje dan over [voorstel, check met GM].

## Open, klein

- `Voice: Confession` op beide harnassen: afzender veranderen of niet klikken.
- `doors → the RED HALL` zet ook wie al in de hal is terug bij de deur.
- Kamer N: twee PC's landen op het dagboek en de beurs.
- `S7 Tonight` ligt op zijn beginplek over de link `move the party anyway` in de chat.
- Oude GM-notities op de hoofdmannen en Vercingetorix; kleine verschillen bij H1 en M2. Het boek wint.
- Ritual step `next` toont de naam van de stap die je net afrondde.
- Boek, rij C18 spreekt scène 3 tegen (scène 3 geldt). Sommige knoppen hebben in het boek een andere naam dan in `S7 Tonight`.
- Laptop van 1366×768: PC's staan bij aankomst in dorp, Gaard en hal boven de rand.
- Vuurschalen: de gouden rand is dun. Bladen tonen level 4/5.

## Niet getest

- Chris' eigen MapTool-venster, vier losse computers, internet, een volle avond.
- Geluid met echte clips in v3; niemand heeft ernaar geluisterd. De licentie van de stem is niet bevestigd.
- Niet als complete lijst ingedrukt in de laatste ronde: de `Onthul:`-knoppen in het GM-paneel (wel de `reveal`-knoppen in `S7 Tonight`), `Show players room`, nachtmodus, Tuning T2 en een deel van Mars' aanvallen.
- De buitenmuur van de oostarm van de hal; kamers A, C, E, G en L te voet.

## Repo en opruimen

Beide repo's waren bij controle gelijk met GitHub. In de commits van deze nacht zit geen save, plaatje of schermafdruk. De twee `.cmpgn`-bestanden die
al sinds mei in de openbare repo staan, zijn Melek's lege 5e-raamwerk, geen S7-save.
