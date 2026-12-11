# S7: MapTool-trucs en bestaand werk om te lenen (voor de finale van zondag 13 dec)

> Stand: 11 dec 2026. Onderzoek, niets gebouwd en niets in de save veranderd.
> Doel (Chris): "de ultieme ervaring", eerst bestaand open-source werk en MapTool zelf, dan pas zelf bouwen.
> Basis: MapTool **1.18.8** (de rpm op deze computer), de save `s7_finale.cmpgn`, de ontwerpen in
> `s7_kamers_ontwerp.md`, `s7_audio_spike.md` en `s7_build_log.md`.

**Hoe betrouwbaar is elke regel?** Ik zet erbij waar het vandaan komt:
**[code]** = gelezen in de broncode van tag 1.18.8, **[wiki]** = op wiki.rptools.info gelezen,
**[save]** = in `s7_finale.cmpgn` nagekeken, **[gebouwd en getest]** = in onze eigen tests (build-log, spike),
**[niet getest]** = nog nooit in echte MapTool gedraaid. Niets in dit document is vandaag in MapTool uitgeprobeerd.
Elke "niet getest" staat daarom in de testlijst van onderdeel 4.

---

## 0. Kort

- MapTool heeft alles wat we nodig hebben al ingebouwd: lichtbronnen, duisternis (negatieve lumens), auras,
  overlays (`html.overlay`), een initiatief-paneel met "Hide NPCs", `moveTokenToMap` voor een portal en `playStream` voor geluid.
- De grootste winst voor weinig werk: **Hartslag-overlay** op het scherm van elke speler, **rood licht dat groeit**,
  **portal-macro** (de PC's behouden dan hun HP, geen knip-en-plak), **fakkellicht in het donker**.
- Er is weinig kant-en-klaar werk voor "sfeer". Wat bestaat is voor de rest vooral karaktersheets en frameworks.
  We lenen dus vooral **voorbeeldcode van add-ons** (hoe je een overlay en `onInit` bouwt), niet hun inhoud.
- **Geluid blijft het zwakke punt**: alleen `https://` of `file://`, en MP3 faalt op Chris' Fedora (alleen WAV). Zie item 6.
- **Eén ontwerpvraag voor Chris** (item 1): de kaart staat nu op Vision OFF met handmatige Fog. Fakkellicht werkt alleen
  met Vision **NIGHT**. Dat verandert wie wat ziet. Zie de keuze daar.

### De top 10 in een tabel (gerangschikt op effect per moeite)

| # | Wat | Effect | Moeite | Risico | Basis |
|---|---|---|---|---|---|
| 1 | Hartslag-overlay (rode rand die klopt, sneller per fase) | zeer hoog | laag-middel (±1 uur) | laag | overlay [code], CSS niet getest |
| 2 | Rood licht uit F dat groeit (3 vaste stappen) | hoog | laag (±30 min) | laag-middel (Vision OFF) | aura/licht [wiki][save] |
| 3 | Portal-macro South Grove naar BloodOmenss (K) | hoog (en minder fouten) | laag (±30 min) | laag-middel | `moveTokenToMap` [code] |
| 4 | GM-ritueelpaneel (een venster met alle knoppen) | hoog voor jou | middel (±1 uur) | laag | `frame5` [wiki] |
| 5 | Fakkellicht en echt donker in de kerker | zeer hoog | middel (±1 uur + test) | **middel** (VBL, zichtbaarheid) | Vision NIGHT [wiki] |
| 6 | Omgevingsgeluid (hartslag, wind) met `playStream` | hoog | middel (hosting!) | **middel-hoog** (MP3, hosting) | [code][spike] |
| 7 | Monsternamen verborgen in het initiatief-paneel | middel | laag (5 min) | laag | "Hide NPCs" [code] |
| 8 | Halo's en states als feedback (winch, Mars, Aderloper) | middel | laag (±30 min) | laag | [code] |
| 9 | Lore-popups afmaken en bij de juiste moment in de chat zetten | middel | laag (werk zit in teksten) | laag | al [gebouwd en getest] |
| 10 | Templates (Lightning Bolt op de botbrug), Fog per kamer onthullen, `goto` om de tafel te sturen | middel | laag | laag | ingebouwd |

Volgorde van bouwen als er maar weinig tijd is: **7, 3, 1, 2, 8**, dan 4. Pas daarna 5 en 6, want die kunnen iets kapot maken.

---

## 1. Inventaris: wat MapTool 1.18 kan en wat de sfeer sterk verhoogt

Alle functienamen hieronder staan echt in de broncode van 1.18.8 (ik heb de lijsten gelezen:
[`functions/`](https://github.com/RPTools/maptool/tree/1.18.8/src/main/java/net/rptools/maptool/client/functions)).

### 1.1 Zicht, licht en Fog of War

| Onderdeel | Wat het doet | Hoe in 1.18 | Moeite | Risico |
|---|---|---|---|---|
| **Vision per kaart** (Off / Day / Night) | Off: iedereen ziet alles dat niet in Fog zit. Day: zicht telt, licht niet. **Night: een token ziet alleen wat een lichtbron of persoonlijk licht verlicht.** | Map-menu, per kaart. [wiki: Fog of War](https://wiki.rptools.info/index.php/Fog_of_War). `getMapVision()` leest het, er is **geen** `setMapVision` [code: MapFunctions]. **[save]** BloodOmenss staat op **OFF**, Fort Vindula op NIGHT. | laag | Night + onze grove VBL = licht en zicht lekken (zie build-log "Bevinding") |
| **Lichtbronnen** | Fakkel, lantaarn, rood licht. Cirkel, kegel, straal, vierkant. Kleur en lumens per straal. | Campaign Properties > Light. Syntax: `Naam - waarde: 30 60#cc0000`. Per straal lumens: `r#ff0000+100`, **darkness** met een min: `r#aa0000-50` [PR #3837](https://github.com/RPTools/maptool/pull/3837), [wiki: Light intro](https://wiki.rptools.info/index.php/Introduction_to_Lights_and_Sights). **[save]** heeft al Torch - 20, Lantern, Sunrod, Candle, Lamp, Everburning, Daylight spell, Light spell en Corona. | laag | gering |
| **Aan/uit per macro** | Licht zetten zonder het token aan te raken | `setLight(type, naam, 1/0)`, `setLights`, `clearLights`, `hasLightSource`, `getLights` [code: TokenLightFunctions], [wiki: setLight](https://wiki.rptools.info/index.php/setLight). `id` alleen in een Trusted macro. | laag | gering |
| **Duisternis** | Negatieve lumens trekt zijn gebied van het zicht af. Een sterker licht wint ervan. | Lichtbron met `-` lumens, bv. `S7 Dark - 30: 30#000000-100` [wiki: Light intro](https://wiki.rptools.info/index.php/Introduction_to_Lights_and_Sights). Gewone Darkvision (lumens 100) ziet door -1 tot -99, een -100 houdt het tegen. | laag | gering |
| **Darkvision** | Persoonlijk licht dat alleen de eigenaar ziet | Sight type `Darkvision: circle r60`. **[save]** heeft Blind, Darkvision en meer. Per token één sight type. | laag | De meeste PC's hebben het (zie hieronder) |
| **Auras** | Gekleurd vlak dat **geen Fog onthult**. Kan GM-only of owner-only. | `aura circle 32.5#330033`, opties `GM`, `OWNER`, `scale`, `IGNORES-VBL` [wiki: Aura](https://wiki.rptools.info/index.php/Aura). | laag | gering |
| **Lichtstijl per kaart** | `OVERTOP` (licht ligt erover) of `ENVIRONMENTAL` (licht meng je mooi met de kaart, lijkt echt licht) | Enum `Zone.LightingStyle` [code]; View-menu [PR #3837](https://github.com/RPTools/maptool/pull/3837). **[save]** alle kaarten staan op OVERTOP. | laag | gering, prestaties niet getest |
| **Zicht per speler** | Elke speler ziet alleen wat zijn eigen token onthuld heeft ("Individual FOW") | Start Server-dialoog, "Use Individual Views"; "Auto reveal on movement" [wiki: Fog of War](https://wiki.rptools.info/index.php/Fog_of_War). | laag | **Past niet bij onze opzet** (GM legt kamers bloot). Alleen voor Iris' privé-visioenen overwegen |
| **Verborgen of onzichtbaar** | GM-laag, "Visible to players" uit, "Is Visible over FoW" | Token-opties. [wiki](https://wiki.rptools.info/index.php/Fog_of_War) waarschuwt: bij Vision OFF zie je zo'n token boven harde Fog, ook achter VBL. | laag | gering |
| **Fog per kamer onthullen** | GM maakt een gebied zichtbaar | Fog-tools in het toolbar; `exposeFOW`, `exposeAllOwnedArea`, `exposePCOnlyArea` [code: FogOfWarFunctions]. **[gebouwd en getest]** K start blootgesteld. | laag | gering |

**Darkvision van de PC's** (uit `players/*.json`, niet uit de save): Iris (Shadar-kai), Julia Jana (Aasimar), Rivia (rotsgnoom)
en Ursula (halforc) hebben darkvision, Tanit (halfling) **niet**. Op Vision NIGHT zien dus vier van de vijf PC's 60 ft in het donker
zonder fakkel en blijft alleen Tanit een echte fakkeldrager. Wil je het "alleen wat ze verlichten"-effect, dan moet je bewust
besluiten om voor de finale hun sight type op *Normal* te zetten (ze zien dan alleen licht). Dat wijkt af van de regels. Het is jouw keuze.

### 1.2 Overlays, dialogen en panelen

| Onderdeel | Wat | Hoe | Moeite | Risico |
|---|---|---|---|---|
| **`html.overlay`** | Een HTML-laag over het hele MapTool-venster, bij **elke** speler zelf. Geen sluitknop. | `html.overlay(naam, lib://uri, "zorder=1; locked=1")` [code: MacroDialogFunctions], roll-optie `[overlay(naam, "zorder;locked"): {...}]` [wiki: overlay](https://wiki.rptools.info/index.php/overlay), [wiki: html.overlay](https://wiki.rptools.info/index.php/Html.overlay). Sluiten met `closeOverlay`, aan/uit met `setOverlayVisible`. Klikken gaan door naar de kaart als je `--pointermap: pass` zet; slepen en bewegen gaan altijd door. | middel | De overlay is een webvenster (JavaFX WebView). **CSS-animatie en transparantie niet getest.** |
| **Allemaal tegelijk starten** | Een GM-macro laat het bij alle clients draaien | `execFunction(naam, args, uitstel, "all")` [code: ExecFunction]. Alleen in een Trusted macro. Zo doet de `BeD`-add-on het met `playStream` (zie 2.3). | laag | Of een remote `html.overlay` zo werkt: **niet getest** |
| **Spelers lezen de stand zelf** | De overlay haalt elke paar seconden de Tension uit het token en tekent zich | Overlay-JS roept `MTScript.evalMacro(...)` aan. Geen GM-actie nodig. | middel | **Niet getest** |
| **`frame5` / `dialog5`** | Een vast of zwevend venster met knoppen, een GM-paneel | [wiki: Frame5](https://wiki.rptools.info/index.php/Frame5_(roll_option)) | laag | gering |
| **Campaign- en GM-paneel** | Knoppen van de GM, spelers zien ze niet | Bestaat al; hier staan onze S7-knoppen al op de tokens. | - | - |
| **Token Notes / GM Notes / Portrait / Handout** | Tekst, plaatje, hover op de Object-laag | Ingebouwd. **[gebouwd en getest]** in de lore-popup (spike). | - | - |

### 1.3 Tokens, tekens en kaarten

| Onderdeel | Wat | Hoe | Moeite | Risico |
|---|---|---|---|---|
| **Halo** | Gekleurde rand om een token | `setHalo(kleur)`, `getHalo` [code: TokenHaloFunction] | laag | gering |
| **States en bars** | Plaatje of gekleurde stip op een token, balk met waarde | Campaign Properties; `setState`, `setBar`. **[save]** State `Lore2` bestaat al en `Restrained` gebruiken we voor de winches. | laag | gering |
| **Initiatief-paneel** | Beurtvolgorde, spelers zien hem | Rechtermuisknop op het paneel: **"Hide NPCs"** verbergt alle tokens van het type NPC voor spelers [code: InitiativePanel, InitiativeListModel `isTokenVisible`]. | laag | Alleen zo goed als het token-type NPC is (test) |
| **Templates en tekenen** | Blast, Burst, Cone, Line, Radius, vormen | Drawing-tools in de toolbar. Handig voor Lightning Bolt (8d6, lijn van 100 ft) langs de botbrug. | laag | gering |
| **Kaart verplaatsen / tonen** | PC's naar een andere kaart sturen | `moveTokenToMap(tokens, kaart, x, y ...)` en `moveTokenFromMap` (2 tot 5 parameters) [code: TokenLocationFunctions]. `copyToken` kopieert alleen **naar** de huidige kaart en niet erheen [wiki: CopyToken](https://wiki.rptools.info/index.php/CopyToken). `setMapVisible`, `setCurrentMap` (Trusted) [code: MapFunctions]. | laag | Of spelers meeschakelen: **niet getest** |
| **Beeld sturen** | De camera naar een plek zetten | `goto(token)` of `goto(x,y)` (Trusted) [wiki](https://wiki.rptools.info/index.php/Goto); `setViewArea`, `setZoom` [code: ZoomFunctions]. Werkt alleen voor wie de macro draait (dus de GM), tenzij je `execFunction` gebruikt. | laag | gering |
| **Geluid** | `playStream(uri, loops)`, `playClip`, `stopSound`, `editStream`, `getSoundProperties` | [code: SoundFunctions]. Alleen `http(s)://` en lokale bestanden. **[gebouwd en getest]** `file://` + WAV werkt, `lib://` en `asset://` niet, MP3 faalt op Chris' Linux (audio-spike). | middel | Hosting, MP3 |
| **Add-on libraries** (`.mtlib`) | Zip met `library.json` (naam, namespace, auteurs), `events.json` (bv. `onInit`), `library/mtscript` en `library/public` (HTML, CSS, JS, plaatjes) | [wiki: Add-On Library](https://wiki.rptools.info/index.php/Add-On_Library), [Creation of Add-on libraries](https://wiki.rptools.info/index.php/Creation_of_Add-on_libraries). **[gebouwd en getest]** onze lore-add-on `net.shadowofmars.lore`. Een `onInit` draait bij elke client (zo gebruikt MapTool-Notebook het). | laag (we hebben er al een) | gering |

### 1.4 Wat ik niet aanraad

- **Individual FOW voor iedereen**: botst met "de GM legt kamers bloot".
- **De wiki-regel "Lib-tokens vervangen"**: wij hebben beide; laat het zo.
- **Syrinscape** ([RPTools-blog 2019](https://www.rptools.net/2019/10/playing-sound-in-maptool-via-syrinscape/)): geluid via een betaalde dienst en REST. Meer hosting en een account. Niet voor zondag.
- **Updaten naar 1.19.0-rc.1** (uit op 9 dec) of 1.18.9: de enige fix in 1.18.9 is een balk-increment (Release 1.18.9). Winst nul, risico op afwijkend gedrag. Blijf op **1.18.8**, dan klopt al onze test.

---

## 2. Bestaand werk om te lenen

Regel van Chris: eerst bestaand werk, licentie altijd checken, AGPL / niet-commercieel / onbekend apart melden.
Licenties zijn van de GitHub-pagina (API, 11 dec 2026). **"Geen licentie" betekent alle rechten voorbehouden**: je mag het
bekijken, niet zomaar kopiëren of doorgeven.

### 2.1 Met een bruikbare licentie (code of bestanden mogen we hergebruiken met de voorwaarden)

| Item | Licentie | Wat we lenen voor S7 | Past bij 1.18 en Melek? |
|---|---|---|---|
| [Tdue21/MapTool-Notebook](https://github.com/Tdue21/MapTool-Notebook) | **MIT** | Voorbeeld van een add-on met een **overlay** (`css/overlay.css`, `onInit.mts`, `library.json`, `events.json`) en een build-script voor `.mtlib`. Lenen als sjabloon voor onze **hartslag-overlay**. | Add-on-formaat is 1.14+. Staat los van Melek. Laatste wijziging nov 2023, dus 1.18-gedrag niet geverifieerd. |
| [icarean/Time_tracker](https://github.com/icarean/Time_tracker) | **CC0** (publiek domein) | Een kleine add-on met `library.json`, `events.json`, `onFirstInit.mts`, HTML met JS en CSS en een `makeaddon.sh`. Goed als bouwvoorbeeld; ook een dag/nacht-kalender als we ooit tijd willen tonen. | Gemaakt op 2025-11 (recent), dus 1.17+ waarschijnlijk. Los van Melek. |
| [Daedeross/MapToolDiceWidget](https://github.com/Daedeross/MapToolDiceWidget) | **MIT** | "Configurable overlay widget": een **overlay** met knoppen. Voorbeeld voor onze overlay-opzet. | Niet nagekeken tegen 1.18. |
| [StefanoMarina/mt-mods](https://github.com/StefanoMarina/mt-mods) | **WTFPL** (vrij) | Macro's voor buffs en effecten, `build.pl` voor `.mtlib`. Voor ons marginaal. | Gebouwd voor oudere versies (2023). |
| [perkinslr/MTAthena](https://github.com/perkinslr/MTAthena) | **Zlib** | Bibliotheek voor webachtige interactie. Niet nodig. | Niet nagekeken. |
| [RPTools/maptool](https://github.com/RPTools/maptool) | **AGPL-3.0** | De bron zelf. Wij gebruiken het programma; niets uit de code overnemen in onze repo. | Dit is 1.18. |

### 2.2 AGPL of vergelijkbaar (we mogen kijken en gebruiken, kopiëren in onze publieke repo vraagt voorzichtigheid)

| Item | Licentie | Opmerking |
|---|---|---|
| [rtakehara/5e-Framework](https://github.com/rtakehara/5e-Framework) | **AGPL-3.0** | Complete 5e-framework (60 sterren, laatste wijziging 2022). **Niet nodig**: we draaien Melek. Alleen kijken als je een idee zoekt. Code overnemen in onze publieke repo = ook AGPL. |
| [aleixrocks/mt-react](https://github.com/aleixrocks/mt-react) | **AGPL-3.0** | Voorbeeld van React in een MapTool-venster (vanaf 1.14.3). Te zwaar voor onze behoefte. |
| [eCyclops/Greyhawk](https://github.com/eCyclops/Greyhawk) | **AGPL-3.0** | Greyhawk/AD&D. Niet relevant. |

### 2.3 Licentie onbekend of "geen licentie" (kijken mag, **niets kopiëren**)

| Item | Licentie | Wat erin staat | Opmerking |
|---|---|---|---|
| [melek/Simple5e](https://github.com/melek/Simple5e) | **geen** vermeld | Ons framework. We gebruiken het al (Meleks Simple 5e, in `Maptool/campaigns/5e/`). Onze aanpassingen zijn macro's op zijn knoppen. | Eerder gemeld; blijft zo. Niet doorverkopen of herpubliceren. |
| [melek/lib_elevation](https://github.com/melek/lib_elevation) | **geen** | Hoogteverschillen (verticale kaarten, bv. de kloof). Voor S7 niet nodig, we hebben geen hoogte nodig. | Laatste update dec 2025. |
| [melek/CustomCounters](https://github.com/melek/CustomCounters) | **geen** | Teller-systeem "voor elk MapTool-spel". Wij hebben onze eigen `S7 Tension`. | Alleen ter inspiratie. |
| [Predictabowl/BeD-Maptool-addon](https://github.com/Predictabowl/BeD-Maptool-addon) | **geen** | Add-on met `PlaySoundToPlayers.mts`: `execFunction("playStream", ..., 0, "all")` laat het geluid bij **alle** spelers spelen, uit `lib://`. Dit is het patroon voor item 6. | **Let op:** het gebruikt `lib://...mp3`. Onze spike zegt dat `lib://` in 1.18.8 geen geluid geeft (het gaf `0`). Of die add-on voor een nieuwere versie is geschreven, weet ik niet. |
| [ColdAnkles/PF2e_MT_Framework](https://github.com/ColdAnkles/PF2e_MT_Framework), [Pmofmalasia/Automated-5e](https://github.com/Pmofmalasia/Automated-5e) | **geen** | Frameworks. Automated 5e staat al in onze campagnemap (`Automated.5e.-.SRD.Only.cmpgn`). | Niet voor sfeer. |
| [cwisniew/test-maptool-add-on-lib](https://github.com/cwisniew/test-maptool-add-on-lib) | **geen** | Test-add-on van een MapTool-ontwikkelaar: `events.json`, `functions.json`, `mts_properties.json`. | Alleen om de structuur te zien. Onze eigen add-on werkt al. |
| [RPTools/maptool-resources](https://github.com/RPTools/maptool-resources) | **geen** | Plaatjes en hulpbestanden van RPTools. | Wij hebben de RPTools-artpacks al (zie CLAUDE.md, Milestone 69). Hun voorwaarden staan bij de packs zelf. |
| [Bag of Tricks (Wolph42)](https://github.com/jshank/MapTool/) via de lijst van jshank | **niet gevonden** | "Drop-in" trucs voor elevatie en kwaliteit van leven, volgens een resourcelijst. Ik vond **geen repo en geen licentie**. Waarschijnlijk een forum- of Discord-download. | Niet gebruikt. Mocht Chris het willen, dan moet hij het op het [RPTools-forum](https://forum.rptools.net/) of Discord opzoeken en de voorwaarden lezen. |

**Niet gevonden** (ik zocht op GitHub en de wiki): een kant-en-klare bibliotheek voor "ambient light en sfeer", een
puzzel- of dungeon-campagnebestand met overlay-effecten, of een hartslag-overlay. De wiki-pagina
[Frameworks](https://wiki.rptools.info/index.php/Frameworks) noemt geen licht- of sfeerbibliotheken. De forum-zoekfunctie
(forum.rptools.net) heb ik niet doorzocht (geen toegang via de zoekmachine). Chris kan daar zelf nog zoeken op
"overlay", "ambient" en "teleport".

### 2.4 Wat dit betekent

1. **Lenen** (met naam en licentie in de bouwlog): de *structuur* van een overlay-add-on uit Tdue21 (MIT) en Time_tracker (CC0).
2. **Alleen bekijken**: alles zonder licentie, en AGPL-frameworks.
3. **Zelf bouwen**: de hartslag-overlay (CSS), de fase-macro's en het GM-paneel. Dat zijn kleine stukjes die nergens bestaan
   (ik vond ze niet). Benoemd: **dit is eigen werk**.

---

## 3. Top 10: voorstel voor zondag (met stappen en test)

Alle stappen gaan op een **kopie** (`s7_finale.cmpgn` naar `s7_finale_test.cmpgn`) en alleen als MapTool dicht is,
zoals het handboek zegt. Wat in MapTool zelf gebeurt (lichtbronnen, kaartinstellingen) doe je in het programma en sla je daarna op.

### 1. Hartslag-overlay (impact: zeer hoog)

**Wat:** een rode rand (vignet) aan de randen van elk scherm die klopt. Fase 0: een slag per minuut, fase 1: elke paar tellen,
fase 2: dubbel, fase 3: stop. Past op `s7_heartbeat_0` t/m `_3` uit het ontwerp. De spanning (`Tension 0-6`) kleurt de rand roder.

**Stappen:**
1. Voeg aan onze add-on `net.shadowofmars.lore` een bestand `library/public/heartbeat.html` toe (HTML met CSS `@keyframes`,
   een `radial-gradient` met `rgba(160,0,0,...)`, `pointer-events: none`, `--pointermap: pass`, achtergrond transparant).
2. In dat bestand een korte JS: elke 3 seconden `MTScript.evalMacro("[r: getProperty('MarsFase','S7 Tension')]")` (of het
   token waar Tension staat) en zet de animatieduur: fase 0 = 60 s, 1 = 3 s, 2 = 1,5 s, 3 = animatie uit. Dit sluit aan op
   de bestaande token-properties (`Tension`, `MarsFase`).
3. Starten: in `events.json` een `onInit` die `html.overlay("S7 Heartbeat", "lib://net.shadowofmars.lore/public/heartbeat.html", "zorder=1")`
   aanroept (bij elke client). Als dat bij een speler niet start: een GM-macro met `execFunction("html.overlay", [...], 0, "all")` of een
   `macroLink` in de chat waar spelers op klikken.
4. Zet de overlay aan bij de botbrug, niet vanaf de start (anders went iedereen eraan). `closeOverlay("S7 Heartbeat")` na de finale.
5. Het GM-venster krijgt geen overlay: hij ziet de kaart helder. (Als de GM hem toch ziet, `if(isGM())` in de JS.)

**Test:** zie onderdeel 4 (A). Concreet: pulseert hij zonder de kaart te blokkeren? Werkt klikken, slepen en tokens selecteren door
de overlay heen? Vertraagt MapTool bij 5 spelers? Verandert de snelheid als je Tension of MarsFase wijzigt?

**Risico en plan B:** de overlay is een WebView; als CSS-animatie niet vloeiend is, vervang door een eenvoudige `opacity` die
elke seconde met JS wisselt (`setInterval`). Als `MTScript.evalMacro` niet werkt bij een speler: de GM draait een macro per fase die
`execFunction` naar `all` stuurt met een vast getal.

### 2. Rood licht uit F dat groeit (impact: hoog)

**Wat:** "from the south a light the colour of a fresh wound comes creeping up the passage" (fase 2) en het altaar dat gloeit (F). Een
lichtbron in drie stappen die je met één macro aanzet: klein bij F (fase 0), midden in de inham (fase 1), tot in de gang naar J (fase 2).

**Stappen:**
1. Campaign Properties > Light, groep **Aura** (zichtbaar zonder Vision): drie regels, bijvoorbeeld
   `S7 Red 1: aura circle 12.5#990000`, `S7 Red 2: aura circle 25#aa0000`, `S7 Red 3: aura circle 40#cc0000`.
   Auras onthullen geen Fog, dus ze lekken niets. Of, op een kaart met Vision NIGHT, gewone lichtbronnen.
2. Een klein token `S7 Red Glow` op de Object-laag bij het altaar (kol 13-14, rij 21-22, MapTool +3), mét een bijna
   doorzichtig plaatje. (Een token op de GM-laag toont zijn licht mogelijk niet: eerst testen.)
3. Per fase een knop op `S7 Tension` of in het GM-paneel: `[h: clearLights()][h: setLight("Aura","S7 Red 2",1)]`.
4. `ENVIRONMENTAL` als lichtstijl (View-menu) laat het licht echter lijken. Test of dat bij Vision OFF iets doet.

**Test:** A. GM: knop 1, 2, 3, het gloeiende vlak groeit en niemand ziet iets onthuld. B. Speler: ziet hij de gloed **door
de Fog** heen? Als de speler het licht niet ziet bij Vision OFF, dan hoort deze truc bij item 5 (Vision NIGHT).

### 3. Portal-macro: South Grove naar BloodOmenss (impact: hoog)

**Wat:** een GM-knop die de vijf PC's verplaatst naar kamer K. Geen knip-en-plak meer, **HP, level en conditions blijven** (het is
hetzelfde token, geen kopie). Dit lost ook de bekende fout uit het build-log op ("PC-kopieën lopen uit de pas").

**Stappen:**
1. Maak een GM-macro (in het GM-paneel; die draait Trusted) op `Lib:ShadowOfMars` of `S7 Tension`:
   ```
   [h: ids = json.append("", findToken("Iris","Fort Vindula"), findToken("Julia Jana","Fort Vindula"), ...)]
   [h: setMapVisible(1, "BloodOmenss")]
   [h: moveTokenToMap(ids, "BloodOmenss", 6, 18)]
   ```
   (`moveTokenToMap(tokens, kaart, x, y)`: 2 tot 5 parameters [code]. De namen van PC-tokens en vakjes (K = vak 6,18 volgens het
   build-log) controleer je eerst met `cmpgn_inspect.py --map`.)
2. De spelers moeten daarna **zelf** de kaart kiezen, of je laat dat met `execFunction("setCurrentMap", ["BloodOmenss"], 0, "all")`
   doen. Wat MapTool echt doet, is **niet getest**.
3. Terugweg (na de finale): `moveTokenFromMap` of dezelfde macro andersom.

**Test:** B. Speler-client ziet zijn token op BloodOmenss en Fog dicht behalve K. HP is nog hetzelfde. Een speler die niet
meeverhuist (andere kaart open) kan het goed zien of hij moet de kaartwisselaar gebruiken.

### 4. GM-ritueelpaneel (impact: hoog voor jou)

**Wat:** één venster naast je scherm met knoppen: Heartbeat fase 0-3, Tension +1 en -1, Sabotage-teller (plafond 3), winches
1-4, Sun-Path O-Z-W-N, gaven, Mars-fase, Janus-vraag. De knoppen bestaan al op tokens; het paneel brengt ze samen.

**Stappen:**
1. Een GM-macro `[frame5("S7 Ritual", "width=320; height=520; temporary=0"): {...}]` met `macroLink`-knoppen die dezelfde macro's
   aanroepen als de knoppen op `S7 Tension` (niets dubbel schrijven: roep de bestaande macro's aan).
2. Toon er de huidige Tension, MarsFase, KlokRonde en SunPath in, uit de token-properties.
3. Voeg de hartslag-fasen (item 1), de rode lichtknoppen (item 2) en de portal (item 3) toe zodat je ze in één klik hebt.

**Test:** GM-server + een speler-client. Het paneel moet bij de speler **niet** verschijnen. Elke knop moet in de chat van de speler
alleen de `/me`-zin tonen (zie de regel uit het build-log).

### 5. Fakkellicht en echt donker in de kerker (impact: zeer hoog, met een keuze)

**Het probleem:** nu staat BloodOmenss op Vision **OFF** met handmatige Fog. Dan doen lichtbronnen niets voor het zicht.
Vision **NIGHT** laat spelers alleen zien wat hun eigen licht of persoonlijke licht bereikt.

**Opties (jouw keuze, criteria hetzelfde):**

| Optie | Wat Chris merkt | Wat het kost | Wat nog onbekend is |
|---|---|---|---|
| **A. Zoals nu** (OFF + handmatige Fog) | Jij bepaalt alles. Geen verrassingen. | Geen fakkelgevoel, wel licht via auras (item 2). | - |
| **B. NIGHT, PC's houden Darkvision** | Vier van de vijf zien 60 ft zonder licht. Fakkels doen weinig, behalve voor Tanit. | Geen echt donker. Fog loopt mee met het zicht (of niet, afhankelijk van serverinstellingen). | Hoe Fog zich gedraagt met de huidige VBL (grof getekend, zie build-log). |
| **C. NIGHT, sight type "Normal" voor de finale** | Alleen wat een fakkel of lamp verlicht is zichtbaar. Echt krappe spanning bij de hartslag. | Wijkt af van de 5e-regels voor de vier darkvision-PC's. Meer werk voor jou (fakkels uitdelen, licht toekennen). | Of de VBL-lekken (F/G/C-hoek) zichtbaar worden. |

**Stappen voor B of C** (alleen op de test-kopie):
1. Map-menu > BloodOmenss > **Vision: Night**. View-menu > Lighting style: Environmental (optioneel).
2. De PC's krijgen `setLight("D20","Torch - 20",1)`; voor optie C zet je `setSightType("Normal")` of kies je het in het tokenmenu.
3. Controleer de VBL met de test-render (`cmpgn_render.py`) en loop met een speler door K, J, F en de oostgang. Zoek lekken.
4. Wil je extra donker bij Janus of de klep: `S7 Dark - 30: 30#000000-100` (negatieve lumens, [wiki](https://wiki.rptools.info/index.php/Introduction_to_Lights_and_Sights)).

**Test:** A + B. Speler loopt met een fakkel, ziet alleen wat de fakkel bereikt. Een muur blokkeert licht. Niemand ziet iets in
kamers die jij niet hebt blootgesteld. **Reken op 1 uur testen**; als er lekken zijn, kost de VBL-reparatie nog meer.

### 6. Omgevingsgeluid met `playStream` (impact: hoog, met hosting)

**Wat:** een hartslagloop en wind onder de scène. Spelers horen hem allemaal tegelijk.

**Wat we al weten (spike):** `playStream` speelt alleen `https://` of `file://`. WAV werkt, **MP3 niet op Chris' Fedora**
(JavaFX 22 en ffmpeg 8.1). Clips in de save: **nee**. `lib://`: geeft `0`. Dus we hebben een plek nodig.

**Opties om te hosten:**

| Optie | Voor | Tegen |
|---|---|---|
| Nextcloud-deellink (publieke link, `.../download`) | Chris heeft Nextcloud al; https | **Niet getest** of `playStream` een Nextcloud-link accepteert (redirects, Content-Type). |
| GitHub Pages van een **privé-** of aparte repo | https, gratis | Pages van een privé-repo is publiek. **Nooit in de publieke campagne-repo** (stem van een gekloonde stem, regel in CLAUDE.md). |
| `file://` bij elke speler | werkt aantoonbaar | Elke speler moet de map lokaal hebben (alleen als iedereen aan één tafel op eigen laptop zit). |

**Stappen:**
1. Maak de loop als **WAV** (mono, 22 kHz): `ffmpeg -i loop.mp3 -ac 1 -ar 22050 -sample_fmt s16 loop.wav` (uit de spike).
2. Zet hem op de gekozen plek en test `playStream("https://.../loop.wav", -1)` (negatief aantal herhalingen is **niet getest**, zie
   [code: SoundFunctions](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/client/functions/SoundFunctions.java)).
3. Voor "bij iedereen tegelijk": `execFunction("playStream", json.append("", url, 1), 0, "all")` (patroon van BeD, zie 2.3).
4. Stoppen: `stopSound()`.

**Test:** speler-client op een tweede MapTool; meet of er geluid uit komt (zoals in de spike met PipeWire). Op Windows of macOS
van een speler: **niet getest** en dus onzeker.

**Plan B:** speel de hartslag af via een Bluetooth-speaker of telefoon aan tafel. Geen MapTool, geen risico. Dit is het
veiligste voor zondag.

### 7. Monsternamen verborgen in het initiatief-paneel (impact: middel, 5 minuten)

**Wat:** spelers zien "Mars" niet vóór de onthulling. Nu is het initiatief van monsters openbaar (build-log).

**Stappen:**
1. Initiatief-paneel > rechtermuisknop > **Hide NPCs** [code]. NPC-tokens verdwijnen dan uit de lijst van de spelers.
2. Controleer dat Mars, Vercingetorix, Skeletons en de Wraiths het type **NPC** hebben (rechtsklik > Edit > Type), PC-tokens type PC.
3. Wil je ze wél in de lijst maar met een andere naam: zet de tokennaam op "Unknown figure" en bewaar de echte naam in **GM Name**
   (token-veld). Of dit in de lijst wordt overgenomen: **niet getest**.

**Test:** B. Speler-client zonder "Hide NPCs" ziet "Mars" in de lijst; met de optie niet meer.

### 8. Halo's en states als feedback (impact: middel)

**Wat:** een zichtbaar teken voor wat spelers gedaan hebben. Voorbeelden:
- Winch vergrendeld: state `Restrained` (bestaat), plus `setHalo("gold")` zodat je het van ver ziet.
- Mars fase 3: rode halo rond zijn token (alleen als het token zichtbaar is).
- Aderloper vlakbij: lichte rode halo. Verbrande pilaar I: halo uit.
- Gebonden Vercingetorix: grijze halo.

**Stappen:** `[h: setHalo("red")]` of `setHalo("#cc0000", id)` in de bestaande knop-macro's (naast de `/me`-zin).
`setHalo` uit het token-menu kan ook met de hand.

**Test:** speler-client ziet de halo, niet de GM Notes.

### 9. Lore-popups afmaken (impact: middel; mechaniek klaar)

**Status:** gebouwd en getest (build-log, spike): `lore` en `listen` in `net.shadowofmars.lore`, state `Lore2`, GM-knop "Lore: link to players".
**Wat er nog moet:**
- Tier-2-tekst en clip-namen in de GM Notes van de objecten zetten (nog **geen** object heeft `<!--tier2-->`, zie build-log).
- Audio past alleen als item 6 een plek heeft (`audioBase` is nu leeg, dus de Listen-knop is weg).
- Zet de link bij de juiste scène in de chat: één macro "Lore: K1" ... "Lore: F3", of een GM-lijst in het paneel van item 4.

**Test:** speler klikt de link, popup verschijnt alleen bij hem, tier 2 pas na de state.

### 10. Templates, Fog en beeld sturen (impact: middel, klein werk)

- **Lightning Bolt op de botbrug**: Line-template (100 ft, 5 ft breed) trekken en iedereen in de lijn laten zien. Eén keer oefenen.
- **Fog per kamer**: gebruik de rechthoek-expose; hou K als startpunt. `exposeFOW` kan het ook in een macro.
- **Beeld sturen**: `goto(token)` zet **jouw** camera. Wil je de spelers laten kijken, gebruik `execFunction("goto", [tokenid], 0, "all")`
  (Trusted; **niet getest**). Zonder dat: zeg "kijk naar kamer F".

---

## 4. Testen met een tweede client op localhost

Zo heb je het ook in de macrotest gedaan (build-log): een **GM-server** en een **speler-client** op dezelfde computer. Nu met
de hand, zonder je eigen profiel te raken.

### Stap voor stap

1. **GM**: start MapTool zoals altijd (KDE-menu). Open de **test-kopie** (`s7_finale_test.cmpgn`, niet het origineel).
   *File > Start Server* > poort `51234`, wachtwoorden voor GM en Player invullen.
   Zet "Players can reveal vision" uit (anders onthult een speler zelf Fog).
2. **Speler**: tweede MapTool met een **eigen thuismap**, zodat hij niet met jouw profiel botst. Dat doet `mt_screenshot.sh` al:
   ```bash
   SB=/tmp/mt-player; mkdir -p $SB/home
   java21 -Duser.home=$SB/home -DMAPTOOL_DATADIR=.maptool-rptools \
     -cp "<classpath uit /opt/maptool/lib/app/MapTool.cfg>" \
     net.rptools.maptool.client.LaunchInstructions
   ```
   (Java 21 en classpath zoals in `scripts/maptool/mt_screenshot.sh`, regels 14-40 en 76; `/opt/maptool/bin/MapTool` crasht vanuit
   een shell met SIGSEGV, zie het handboek.)
3. In de speler-client: *File > Connect to Server* > tabblad **Direct**, adres `localhost`, poort `51234`, rol **Player**.
4. Kijk naar twee dingen tegelijk: het venster van de GM en dat van de speler.

### Testlijst (per item, wat A = GM, B = speler checkt)

| # | A (GM) | B (speler) |
|---|---|---|
| 1 | Fase wisselen verandert de kleur en snelheid. | De rand klopt. Klikken, slepen en selecteren gaan nog. Geen vertraging. |
| 2 | Knop 1-3 laat het licht groeien. | Ziet hij het licht door de Fog? Wordt er iets onthuld wat niet mag? |
| 3 | Knop verplaatst 5 tokens, geen foutmelding. | Token staat in K, HP gelijk. Kan hij de kaart zien? Weet hij hoe hij erheen gaat? |
| 4 | Alle knoppen werken. | Paneel is niet te zien. Chat: alleen `/me`-zinnen, geen getallen. |
| 5 | Lopen met fakkel en VBL-check. | Ziet hij door muren? Zie je GM-tokens? |
| 6 | Geluid hoorbaar bij A. | Geluid hoorbaar bij B (zoals in de spike met PipeWire). |
| 7 | Lijst heeft alle namen. | Lijst heeft **geen** NPC's. |
| 8 | Halo's te zetten. | Halo zichtbaar, GM Notes niet. |
| 9 | Link in de chat. | Popup verschijnt alleen bij B; tier 2 pas na de state. |
| 10 | Template en `goto`. | Template zichtbaar; `goto` alleen als het via `execFunction` gaat. |

**Doe dit eerst met één speler-client.** Meer dan één speler en spelers op andere computers zijn nog nooit getest (build-log).
Er bestaat in 1.18 geen headless modus en geen web-app (handboek), dus niets hiervan is vanaf de terminal te meten.

### Bewijs bewaren

Schrijf per test op: wat is gedaan, wat zag de GM, wat zag de speler. Voeg het toe aan `s7_build_log.md` onder "Macrotest" zoals
vorige keren. Zeg pas dat iets "werkt" na de drie tests uit het handboek en na deze lijst.

---

## 5. Eerlijke grenzen

- Dit document is **onderzoek**. Alleen de dingen met **[gebouwd en getest]** zijn in echte MapTool gedraaid. De rest is gelezen.
- Ik kon de forum-zoekfunctie van RPTools niet gebruiken. Er kan dus een bestaande overlay of een puzzelcampagne zijn die ik niet vond.
- De wikipagina's voor `html.overlay` en `dialog5` zijn kort (stubs). Opties als transparantie en de refresh van een overlay staan
  er niet. Dat is de reden dat item 1 een test op CSS-animatie heeft.
- De vraag of `execFunction("html.overlay", ..., "all")` aan de ontvangende kant werkt (Trusted of niet), heb ik niet in de code
  doorgelopen. De opstelling met `onInit` en lezen van de token-property (item 1) vermijdt die vraag.
- Vision NIGHT (item 5) is **de enige verandering die het ontwerp raakt** (wie ziet wat). Daarom is het een keuze voor Chris,
  met de opties naast elkaar.

## Bronnen

- MapTool broncode 1.18.8: [functions/](https://github.com/RPTools/maptool/tree/1.18.8/src/main/java/net/rptools/maptool/client/functions)
  (MacroDialogFunctions, ExecFunction, SoundFunctions, TokenLightFunctions, TokenLocationFunctions, MapFunctions, FogOfWarFunctions),
  [Zone.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/Zone.java),
  [InitiativePanel.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/client/ui/tokenpanel/InitiativePanel.java)
- Wiki: [Fog of War](https://wiki.rptools.info/index.php/Fog_of_War), [Aura](https://wiki.rptools.info/index.php/Aura),
  [Introduction to Lights and Sights](https://wiki.rptools.info/index.php/Introduction_to_Lights_and_Sights),
  [setLight](https://wiki.rptools.info/index.php/setLight), [overlay](https://wiki.rptools.info/index.php/overlay),
  [html.overlay](https://wiki.rptools.info/index.php/Html.overlay), [goto](https://wiki.rptools.info/index.php/Goto),
  [CopyToken](https://wiki.rptools.info/index.php/CopyToken), [Add-On Library](https://wiki.rptools.info/index.php/Add-On_Library),
  [Creation of Add-on libraries](https://wiki.rptools.info/index.php/Creation_of_Add-on_libraries),
  [Frameworks](https://wiki.rptools.info/index.php/Frameworks)
- PR: [Lumens overlay en environmental lights #3837](https://github.com/RPTools/maptool/pull/3837), issue
  [#3755](https://github.com/RPTools/maptool/issues/3755); release [1.18.9](https://github.com/RPTools/maptool/releases/tag/1.18.9)
- Onze eigen documenten: `MAPTOOL-HANDBOEK.md`, `s7_kamers_ontwerp.md`, `s7_audio_spike.md`, `s7_build_log.md`, `s7_finale_plan.md`
