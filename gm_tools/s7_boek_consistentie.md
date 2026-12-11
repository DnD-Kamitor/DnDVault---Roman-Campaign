# S7: het online boek consistent gemaakt (nacht 11 op 12 dec 2026)

> Doel: Chris stapt zondag in de auto, praat met Claude, en Claude begrijpt de hele campagne goed uit het online boek.
> Er mag online niets tegenstrijdigs staan. `CAMPAIGN_LOG.md` wint altijd.
> Dit verslag is geschreven om voorgelezen te worden: korte zinnen, geen tabellen die je moet zien.

## Kort

- Ik heb twee nieuwe pagina's in het boek gezet.
  Eén: **The Campaign So Far**, het verhaal van sessie 1 tot en met 6, waar iedereen nu staat, wat sessie 7 moet afmaken, en per personage de boog.
  Twee: **Session 7: the Finale**, met de besluiten van 10 en 11 december, de avond in één tabel, en links naar alle S7-documenten.
- Alle oude planhoofdstukken (hoofdstuk 1 tot 5, de gidsen, de GM-introductie, de locaties) hebben bovenaan een duidelijke melding: dit is het oude plan, dit is er aan tafel gebeurd, kijk daar.
- De echte feitenfouten heb ik in de bron verbeterd. De lijst staat hieronder, met voor en na.
- Het boek rendert lokaal zonder fouten. Dezelfde zes oude waarschuwingen als vóór mijn werk, geen nieuwe.

## Inventaris: wat staat er online

Het boek (`_quarto.yml`) heeft 45 hoofdstukken in vier delen: de wereld, het kamp, de campagne, en het GM-deel.
Daarnaast staan alle HTML-bestanden in `gm_tools` online (cheat cards, printmodules, NPC-kaarten, het avondboek, de kamers, de visioenen),
plus de NPC-JSON en de AI-persona's.
De Markdown-bestanden in `gm_tools/s7_*`, `players/`, `session_notes/` en de werkdocumenten in de hoofdmap staan niet in het boek,
maar wel openbaar op GitHub. Die heb ik meegenomen voor zover ze feiten bevatten.

## De feitentabel (uit CAMPAIGN_LOG.md)

- Sessie 7, zondag 13 december 2026, is de laatste sessie. Er is geen sessie 8.
- De groep heeft al gekozen: de speer wordt vernietigd. Geen keuze meer tussen vernietigen, Rome en Mars.
- De kerker is de tempel van de oorlogsgod. Rome noemt hem Mars, andere volken dezelfde god met een andere naam. Janus staat alleen op de drempel.
- De tempel is een machine die de god voedt. De kerker is grotendeels leeg. Alleen gevechten in J (Vercingetorix) en F (het ritueel).
- Geen gevecht met de Bone Naga's.
- Corruptie: iedereen op 0.
- De oorlog van Iris is Rome tegen Carthago, niet een oorlog ouder dan Rome.
- Varro is dood (Ursula, sessie 3). Lucius is dood (bos, sessie 3). Corvinus en Cassia leven, in Vindolanda. Brutus komt nooit in beeld. Vercingetorix is een vijand, nooit een bondgenoot. Thusnelda is hij (he/him).
- Sessie 6 eindigde slapend in het Noordelijk Woud, niet in de Core Room.
- Level 7 aan tafel. Spelers: Iris, Julia Jana, Tanit, Rivia, Ursula. Brian speelt niet meer.

## Wat ik vond en verbeterde (voor en na)

1. **Hoofdstuk 4 en de gids van hoofdstuk 4.**
   Voor: "Session 6 runs Village, Grove, Circle, Skull Entrance, Ossuary, ..., Core Room and ends on the crystal cracking."
   Na: sessie 6 speelde het dorp en het Noordelijk Woud en eindigde slapend in het woud. De rest is herbouwd voor sessie 7, met links.
2. **Hoofdstuk 5 en de gids van hoofdstuk 5.**
   Voor: "The canonical at-table version ... the three endings ... are in chapter05_print.html and cheat_card_ch5.html. Where this guide disagrees, those win."
   Na: dit is het oude plan. De Stair, Sunken Armory, Choking Hall, Three Passages, de Core Room-opening en de Keuze zijn geschrapt. Speel vanaf de finalepagina en het avondboek.
   Dat was de gevaarlijkste fout: de oude melding stuurde je juist naar de bestanden met drie eindes.
3. **Cheat card, printmodule en NPC-kaarten van hoofdstuk 5 (HTML).**
   Voor: drie eindes, zonder waarschuwing.
   Na: een rode balk bovenaan: verouderd, de groep vernietigt de speer, gebruik het avondboek. De statblokken blijven geldig. De balk staat buiten de statblok-markeringen, dus `build_final_statblocks.py` overschrijft hem niet.
4. **MapTool-referentie hoofdstuk 4 en 5.**
   Voor: "Campaign: `3nov.cmpgn`."
   Na: "Campaign for Session 7: `s7_finale.cmpgn` (not 15nov, not 3nov)." Dat volgt het avondboek.
5. **Voorwoord (`index.qmd`) en GM-introductie.**
   Voor: "a 5-session campaign", "5 sessions".
   Na: "five chapters, played over seven sessions". Ook een link naar de twee nieuwe pagina's.
6. **GM-introductie, algemene melding.**
   Toegevoegd: Brutus verschijnt nooit, Varro en Lucius zijn dood, Vercingetorix is een vijand, de drie uitkomsten spelen niet meer, de finale is in de tempel onder de schedelheuvel en niet in een arena boven het fort.
7. **GM-introductie, regel over Iris.**
   Voor: Vercingetorix zegt "You carry an old war in you. Not Roman. Older." zonder uitleg.
   Na: de zin blijft staan, met de uitleg van 11 december: voor Iris is dat Carthago, "ouder" betekent ouder dan het huidige legioen.
8. **Hoofdstuk 1, 2, 3 en hun gidsen.**
   Toegevoegd bovenaan: wat er aan tafel echt gebeurde. Bij hoofdstuk 3 ook: Thusnelda is hij aan tafel.
9. **Locaties.** Melding: geschreven vóór het spel, Thusnelda is hij.
10. **Geluidsbord.** Voor: "Sessions 4 & 5". Na: "Chapters 4 and 5", met de opmerking dat sommige clips (de drie eindes) bij geschrapte scènes horen. De twee links vanuit de MapTool-pagina's heb ik meegenomen.
11. **Karakterbestanden.** Voor: Julia Jana corruptie 2, Ursula corruptie 1. Na: beide 0.
12. **CAMPAIGN_LOG.md zelf.** Het log sprak zichzelf op vier plekken tegen. Ik heb alleen korte notities toegevoegd, niets herschreven:
    - bij "The ending" (de drie keuzes): vervangen door het besluit van 10 december, vernietigen;
    - bij "Party: Level 5-6": nu level 7 voor sessie 7 (of spelers zelf levelen is vraag A2);
    - bij "The campaign ends in two sessions" en het sessie 7-blok met de Keuze: dit is het oude plan;
    - bij "What Sessions 3, 4, and 5 need to reflect": historische ontwerpnotities.
13. **README** verwijst nu naar het boek, het log, de nieuwe briefing en de finale.
14. **Oude werkdocumenten** (`GM_UPGRADE_PLAN.md`, `SIMULATION_BUGS.md`, de vier `AGENT_TASK_*.md`): bovenaan "Verouderd". `GM_UPGRADE_PLAN.md` heeft bijvoorbeeld andere lore (Tencteri, Atavitus).

## Wat ik bewust niet heb veranderd

- **Julia's "close the doors of the temple of Janus".** Dat is de echte Janustempel in Rome, haar eigen doel. Geen fout.
- **"Older than Rome" in hoofdstuk 1** gaat over de oorlogsgod zelf. Klopt.
- **De S7-bestanden** (`gm_tools/s7_*`). Die zijn van de andere agents van vannacht. Ik link er alleen naar.
- **Thusnelda als "she"** in de lopende tekst van hoofdstuk 3, de locaties, de appendix en andere pagina's: ongeveer 150 keer. Een automatische vervanging raakt ook andere vrouwen (Hild, Gerlind, Cassia). Daarom staat er een melding bovenaan, maar de tekst zelf zegt nog "she".
- **Cheat card, printmodule en NPC-kaarten van hoofdstuk 4** hebben nu wel een rode balk bovenaan: sessie 6 eindigde in het Noordelijk Woud, het dorpsdeel blijft geldig, alles vanaf de Zuidelijke Gaard staat in het avondboek. De tabs zelf zijn niet veranderd.
- **Appendix (handouts):** melding bovenaan dat "Session N" daar hoofdstuk N betekent, en dat het avondboek zegt welke handout in de finale wanneer uitgaat.
- **Spelerspagina's** (journal, player_guide, corruption): die noemen "Session 1 tot 5" als hoofdstukken. Daar heb ik niets aan gedaan, omdat het spelerskant is zonder spoilers en er niets onjuists over het verhaal in staat.
- **Levels in de karakterbestanden** (nog level 4). Of spelers zelf levelen is vraag A2.

## Nieuwe pagina's

- `campaign_so_far.qmd`, online als "The Campaign So Far", bovenaan het GM-deel.
- `gm_tools/chapter06_finale.qmd`, online als "Session 7, the Finale", na de handouts van hoofdstuk 5.
- Beide staan in `_quarto.yml`. Links naar HTML-bestanden gaan binnen de site. Links naar Markdown gaan naar GitHub.
- Status van de nachtrapporten bij het schrijven: de walkthrough scènes en puzzels en de audit spreuken en statblokken staan er. De walkthrough rollenspel en de geschiedenis kwamen later binnen en staan nu ook als "Ready".

## Vragen voor Chris

1. **De naam van Julia's vader.** Haar karakterblad zegt "Senator Gaius Janus". In `scripts/maptool/s7_handouts_people.json` staat "Senator Gaius Cornelius Janus". Welke is het? (Haar achtergrond noemt haar moeder Julia Cornelia, dus "Cornelius" kan een vergissing zijn.)
2. **Burgerschap in de epiloog.** Het log zegt: Lucius' brieven maken elke overlevende burger. Het avondboek zegt: keuze per personage. Dit is vraag C3. Wat wordt het?
3. **De Wight-generaal uit sessie 1.** Dood of gespaard? Het log zegt niets. Dit is vraag D2. Hij komt alleen in de epiloog als hij gespaard is.
4. **Thusnelda: hij of zij.** Het log zegt hij. Moet ik de ongeveer 150 keer "she" in de oude hoofdstukken met de hand omzetten, of is de melding bovenaan genoeg?
5. **Derdenmateriaal nog in git.** Buiten mijn opdracht, maar je moet het weten: `modules/*.pdf` (vijf avonturen, bijvoorbeeld "Death Pit of Moloch" en "Wild Sheep Chase") en de uitgepakte kaarten in `modules/maps_extracted/` staan nog openbaar in de repo. Ook twee Meleks `.cmpgn`-bestanden en de PDF's en een docx van spelers in `players/`. De regel in CLAUDE.md zegt: geen uitgevers-PDF's en geen `.cmpgn`. Wil je dat ik die verwijder, ook uit de geschiedenis (met backup eerst)?

## Bewijs

- Lokale render: `quarto render --to html` eindigt met exit 0. Zes waarschuwingen "Div ... unclosed", precies dezelfde zes als vóór mijn werk. Geen ontbrekende bestanden.
- Commits: `aea83ee` (de twee nieuwe pagina's) en `c1dc175` (de verbeteringen), allebei gepusht; `origin/main` was gelijk aan mijn HEAD.
- Publicatie: de runs voor beide commits en voor dit verslag (`45a090f`) zijn geslaagd (Render and Publish, success).
- Live gecontroleerd op de site (met een cache-buster): The Campaign So Far en Session 7 the Finale geven allebei 200. De gids van hoofdstuk 5 toont "Out of date: Session 7 is run from the finale chapter". Het voorwoord toont "five chapters, played at the table over seven sessions". De cheat card van hoofdstuk 5 toont de rode balk. De finalepagina noemt `s7_finale.cmpgn`.
