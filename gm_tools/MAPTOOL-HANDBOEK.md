# MapTool-handboek (The Shadow of Mars)

Voor Chris en voor Claude. MapTool 1.18.8 (RPTools). Kort en praktisch.
Regel voor Claude: **zeg nooit "het werkt in MapTool" zonder de drie tests onderaan.**

## 1. Wat is een campagnebestand (.cmpgn)?

Een `.cmpgn` is een zip-bestand. Erin zit:

| Bestand | Wat |
|---|---|
| `content.xml` | De hele campagne: kaarten, tokens, macro's. Java-objecten als XML (XStream). |
| `properties.xml` | Met welke MapTool-versie het is opgeslagen. |
| `assets/<md5>` | Een klein XML-kaartje per plaatje (naam, extensie). |
| `assets/<md5>.<ext>` | Het plaatje zelf. De naam is de MD5 van de inhoud. |
| `<assetMap>` in `content.xml` | Lijst van alle plaatjes die MapTool bij het openen laadt. Een nieuw plaatje moet hier ook bij, anders rode X. |
| `libraries/`, `data/` | Add-on-bibliotheken en game-data (bij ons leeg). |

De miniatuur in het "Open campaign"-venster zit **niet** in de zip. MapTool zet die in
`<datamap>/campaignthumbs/`.

Let op bij XStream: een object dat twee keer voorkomt, staat er één keer echt in. De tweede keer is het
een verwijzing zoals `reference="../../entry[3]/..."`. Schuif je in een script items in een lijst,
dan wijzen die verwijzingen naar het verkeerde item. Voeg daarom alleen achteraan toe.

Bronnen: [PersistenceUtil.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/util/PersistenceUtil.java),
[PackedFile.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/lib/io/PackedFile.java).

## 2. Kaarten, lagen en het raster

- Een **kaart** heet in de code een *Zone*. Elke kaart heeft een eigen raster: type (vierkant/hex),
  `size` = pixels per vakje, en `offsetX/offsetY`. Eén vakje = `unitsPerCell` = 5 ft.
- **Lagen** (van boven naar onder): **Token** (spelers en monsters), **GM** (oude naam *Hidden*: alleen
  de GM ziet dit), **Object** (deuren, meubels, klikbaar), **Background** (de kaartafbeelding).
  Bron: [Zone.java, enum Layer](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/Zone.java).
- **Bij ons is de kaartafbeelding een token op de Background-laag**, niet het "Map"-plaatje uit
  Map Properties (`mapAsset` is overal leeg). Eén MapTool-kaart kan dus veel afbeeldingen bevatten:
  *Fort Vindula* heeft er 35.
- "Zichtbaar voor spelers" bestaat twee keer: per **kaart** (`isVisible` van de kaart) en per **token**.
- **VBL** (blokkeert zicht) en **MBL** (blokkeert beweging) zijn vormen op de kaart. Tokens kunnen ook
  eigen VBL hebben (bij ons: de *Door ActionPad*-deuren).

### De pixel-vakje-regel (hier gaat het vaak mis)

- Positie in vakjes: `kolom = floor((x - offsetX) / size)`, `rij = floor((y - offsetY) / size)`.
  `x, y` is de linkerbovenhoek van een token in pixels. Zo rekent MapTool zelf
  ([SquareGrid.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/SquareGrid.java)).
- Een kaartafbeelding beslaat `breedte_px × scaleX / size` vakjes.
- Onze campagnekaarten hebben **100 px per vakje** (Tombe: 98 px, offset -472,-110).
  Onze eigen SVG-kaarten zijn getekend met **40 px** (overzicht) of **60 px** (gevecht) per vakje.
  Een SVG van 40 px per vakje moet je dus **×2,5** schalen (of het raster van die kaart op 40 zetten).
  Anders is één getekend vakje geen MapTool-vakje.
- Schaal breedte en hoogte **gelijk**. Voorbeeld uit 3nov: `vault_s1_overview` op *Tombe* is 30,0 vakjes
  breed (goed) maar 62,17 hoog in plaats van 62,5. Onderaan schuift het getekende raster dus een derde
  vakje weg.
- Voorbeeld *BloodOmenss*: het Blood Cult-plaatje is 4060×6020 px, dus 29×43 getekende vakjes van
  140 px zonder rand. In MapTool is het 2876×4270 px groot. Eén getekend vakje is dan 99,2 px, maar
  het MapTool-vakje is 100 px. Het plaatje begint ook niet op een rasterlijn: het staat op (291, 288).
  Onderaan wijkt het getekende raster daardoor ongeveer 0,3 vakje af.
- Tokengrootte komt uit de "footprint": Medium = 1 vakje, Large = 2×2, Huge = 3×3.

## 3. Tokens, macro's en bibliotheken

- Een `.rptok` is ook een zip met `content.xml` (één Token), de plaatjes en `thumbnail`/`thumbnail_large`.
- Eigenaar: `ownerType` 1 = iedereen, 0 = alleen de namen in `ownerList`
  ([Token.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/Token.java)).
- Macro's staan **in de campagne**: op tokens (`macroPropertiesMap`), in het Campaign-paneel en in het
  GM-paneel. Een macro is MTScript-tekst die MapTool pas uitvoert als iemand op de knop klikt.
- **Lib-tokens**: een token waarvan de naam begint met `Lib:`. Dat is een bibliotheek met macro's en
  eigenschappen voor andere macro's. Elke Lib-naam mag maar één keer voorkomen. Een macro
  `onCampaignLoad` draait bij het laden ([wiki: Library Token](https://wiki.rptools.info/index.php/Library_Token)).
  Bij ons staan er 27 op de kaart *0.0 Simple 5e Library*. Veel zijn leeg (bijvoorbeeld `Lib:wqdq`).
- Sinds 1.11 bestaan er ook **add-on libraries** (`.mtlib`). Die vervangen Lib-tokens op termijn
  ([wiki: Add-On Library](https://wiki.rptools.info/index.php/Add-On_Library)). Wij gebruiken ze niet.

## 4. Starten, server, automatisering

- Campagne direct openen: `--file=pad/naar.cmpgn` (kort `-F`). Venster: `--width --height --xpos --ypos`.
  Gebruik de lange namen, want `-m` betekent twee dingen (monitor én macros).
  Bronnen: [MapTool.java, regels 1564-1595](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/client/MapTool.java),
  [wiki: Command Line Options](https://wiki.rptools.info/index.php/Command_Line_Options).
- Bestaat er nog een **autosave** (na een crash of kill), dan vraagt MapTool eerst om die te herstellen
  en negeert het `--file`.
- Spelers verbinden met een MapTool-server (poort 51234, eventueel WebRTC).
- In 1.18 is er **geen** web-app, **geen** REST-API en **geen** headless modus. De oude "Experimental Web
  App" staat nog alleen als tekst in de vertaalbestanden. Testen van buitenaf kan dus alleen door het
  bestand te lezen of door de echte app te starten.

### Overige onderdelen van een campagne (kort)

- **Initiatief**: per kaart een `initiativeList` met token-ID's. `cmpgn_inspect` toont de namen.
  Bron: [InitiativeList.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/InitiativeList.java).
- **Campagne-eigenschappen** gelden voor de hele campagne: token-eigenschappen per type (`tokenTypeMap`,
  bij ons "Basic"), states, bars, zichttypes, lichtbronnen en tabellen.
  Bron: [CampaignProperties.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/CampaignProperties.java).
- **Tekeningen en labels**: `drawables` per laag en `labels` per kaart. Die tellen alleen mee in de inspectie.
- **Fog of War**: `hasFog` per kaart plus de onthulde gebieden (`exposedArea`). Tokens met zicht
  (`hasSight`) onthullen bij het spelen.
  Bron: [ExposedAreaMetaData.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/ExposedAreaMetaData.java).
- Niet onderzocht: forum.rptools.net. De antwoorden hier komen uit de broncode en de wiki.

## 5. Kaarten en tokens toevoegen (zo doen we het)

1. Eigen kaart: SVG in `Maptool/maps/<naam>.html`, raster volgens CLAUDE.md (40/60 px, één grid-patroon),
   export naar JPG.
2. Mapjes per sessie maken: `bash Maptool/maps/build_campaign_maps.sh` (kopieert kaarten en tokens naar
   `Maptool/maps/campaign/<sessie>/`).
3. Tokens maken: `scripts/generate_npc_tokens.py`, `generate_player_tokens.py`, `generate_prop_tokens.py`.
4. In MapTool: sleep de kaart op de **Background**-laag. Schaal hem tot het getekende raster op het
   MapTool-raster valt. Monsters gaan eerst op de **GM**-laag.
5. Scripts die een campagne aanpassen (`scripts/inject_session_tokens.py`) schrijven **altijd naar een
   kopie** en draaien **alleen als MapTool dicht is**.
6. `.cmpgn`-bestanden en Patreon-kaarten komen **nooit** in git (de repo is publiek). Screenshots en renders
   van die kaarten ook niet.

## 6. Testen voordat je zegt dat het werkt (verplicht voor Claude)

```bash
# 1. INSPECT: wat zit er echt in? Ontbrekende plaatjes, lagen, posities in vakjes
python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/3nov.cmpgn --check
python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss

# 2. DIFF: heeft mijn wijziging alleen gedaan wat ik wilde?
python3 scripts/maptool/cmpgn_diff.py OUD.cmpgn NIEUW.cmpgn

# 3. KIJKEN: render de kaart zonder MapTool (raster geel, VBL cyaan, MBL paars, GM-laag rood)
python3 scripts/maptool/cmpgn_render.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss --out /tmp/blood.png
#    en in de echte app (sandbox: raakt Chris' profiel, prefs en autosave niet; MapTool moet dicht zijn).
#    Exit 0 alleen als de venstertitel de startkaart noemt EN het venster echt getekend is.
bash scripts/maptool/mt_screenshot.sh Maptool/campaigns/5e/3nov.cmpgn /tmp/mt.png 45
```

Klaar is pas klaar als:
- `--check` meldt 0 MISSING en 0 BROKEN;
- de diff alleen jouw bedoelde wijzigingen toont;
- je de render (of screenshot) zelf hebt bekeken: kaart zichtbaar, tokens in het goede vakje,
  het raster valt op de getekende vakjes;
- en Chris het in MapTool kan openen. Lukt de echte app niet, zeg dat dan eerlijk.

Daarna **zelf naar de PNG kijken**. Een exit 0 betekent alleen dat er iets getekend is.
Werkt het script niet (geen Java 21, een ander scherm), test dan met de hand:

1. Start MapTool via het KDE-menu en kies File > Open Campaign > `3nov.cmpgn`.
2. In de titel staat "Fort Vindula", en in de chat staan de regels "Lib:... - Loaded".
3. Kies de kaart *BloodOmenss* (Select Map). Zombies en Janus hebben een plaatje en geen rood kruis.
4. De tokens staan in de getekende kamers en de rasterlijnen vallen op de getekende vakjes.
5. Sluit zonder opslaan, of sla op onder een **nieuwe** naam.

Tests van de tools zelf: `python3 -m pytest tests/test_cmpgn_tools.py`.

## 7. Fouten die we eerder maakten

| Fout | Wat er gebeurde | Nu |
|---|---|---|
| Kapot asset-kaartje | Eén foute `assets/<md5>` liet MapTool stoppen met plaatjes laden (commits f11c447, 5c49578) | `--check` meldt BROKEN |
| Plaatje niet in `assetMap` | 11 dec (S7-bouw): 45 nieuwe plaatjes stonden wel in de zip (`assets/<md5>` + data), maar niet in `<assetMap>` onderaan `content.xml`. MapTool laadt alleen wat daar staat (`PersistenceUtil.loadCampaign`): rode X, log "BackgroundImageLoader.run(broken,...)". Waarschijnlijk ook de oorzaak van "images don't load" (commit 338c08f). | `--check` meldt NOT-IN-ASSETMAP; `build_s7_finale.py` zet nieuwe plaatjes er zelf in |
| Plaatje mist | 15nov: 5 Zombies en Janus op *BloodOmenss* zonder plaatje. MapTool-log: "Referenced asset ... not found". In 3nov opgelost. | `--check` meldt MISSING met tokennaam |
| Welke save is de nieuwste? | `15nov.cmpgn` (18:00) en `3nov.cmpgn` (15 nov 19:38!). 3nov is later en beter. `s7_blood_omens_rooms_PROPOSAL.md` noemt 15nov nog "nieuwste". | `cmpgn_diff.py` 15nov → 3nov |
| Dubbel raster | Textuur van 40 px plus raster van 40 px in een SVG gaf twee rasters die verschoven | CLAUDE.md-regel: één grid-patroon |
| Schaal | 40/60 px-SVG op een 100 px-raster, of breedte en hoogte niet gelijk geschaald | Regel in §2, render bekijken |
| Verkeerde paden | Kaart- of tokennamen in `chapterNN_maptool.qmd` klopten niet (Milestone 81/82) | Namen uit `cmpgn_inspect` overnemen |
| Library-tab | De RPTools Library-tab in 1.18 doet niets | File > Add Resource to Library > Local Directory |
| Launcher crasht | 10 dec: `/opt/maptool/bin/MapTool` crasht direct met SIGSEGV in `setenv` (ook met een lege omgeving). `Maptool/maptool.sh` geeft "Permission denied". Oorzaak nog onbekend | Eerst via het KDE-menu proberen, anders herstarten. Noodroute: Java 21 met de jars, zie `mt_screenshot.sh` |
| VBL/MBL verkeerd gelezen | MBL deelt randen met VBL via XStream-verwijzingen. Zonder die op te lossen leek er MBL over een gang te liggen, en dat klopte niet | `cmpgn_lib` lost verwijzingen op, met een test |
| Data-map standalone | `Maptool/app/.../MapTool.cfg` wijst naar `/home/chris/Documents/NextCloud/...`, en die map bestaat niet | De rpm-versie gebruiken (`~/.maptool-rptools`), of `setup.sh` opnieuw draaien |
