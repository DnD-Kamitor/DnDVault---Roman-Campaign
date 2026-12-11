# Spike: speler klikt op een object en hoort een geluid (MapTool 1.18.8)

Datum: 11 dec 2026. Getest op een **kopie** van `3nov.cmpgn` in een sandbox (eigen `user.home`,
niets in Chris' profiel). Geen audio, geen `.cmpgn` en geen screenshots in git.

## Kort antwoord

| Wens | Lukt het? | Hoe |
|---|---|---|
| Popup alleen voor de speler die klikt | **Ja, getest** (GM + 1 speler; geen 2e speler getest) | `[dialog5(...)]` draait op de computer van wie klikt |
| Tekst in de popup | **Ja, getest** | token-**Notes** (ingebouwd veld) |
| Plaatje uit de save | **Ja, getest** | **Portrait** (of tokenplaatje) via `asset://` |
| Knop "Listen / Read to me" | **Ja, getest**, alleen de klikker hoort het | ingebouwde `playStream()` |
| Geluid **in** de save (zonder hosting) | **Nee** | kan niet in 1.18.8, zie hieronder |
| Kennis-tier 2 pas na vrijgeven | **Ja, getest** (state uit: verborgen, state aan: zichtbaar) | **GM Notes** + een **token state** |
| Lore op monsters zonder stats | **Ja, getest** | popup toont alleen naam, Notes, tier-tekst, plaatje |

Het belangrijkste: **het geluidsbestand kan niet in de campagne zitten.** Het moet als bestand op de
computer van elke speler staan (`file://`) of op internet (`https://`).

## 1. Geluid in de campagne: kan niet (getest en in de broncode gecontroleerd)

| Route | Resultaat |
|---|---|
| `playStream("lib://net.shadowofmars.lore/audio/test.wav")` (add-on library) | geeft `0`, geen geluid |
| `playClip("lib://...")` | `0` |
| `playStream("asset://<md5>")` | `0` |
| HTML5 `<audio src="lib://...">` in `dialog5` | fout: *Unsupported protocol "lib"* |
| HTML5 `<audio src="asset://...">` | fout: *Unsupported protocol "asset"* |
| HTML5 `<audio src="file://...">` | *NotSupportedError* |
| Web Audio API in de HTML5-popup | bestaat niet (`AudioContext` = undefined) |
| `playStream("file:///.../test.wav")` | **werkt**, geluid gemeten |

Waarom: `playStream`/`playClip` kennen alleen `http(s)://` en lokale bestanden
([SoundFunctions.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/client/functions/SoundFunctions.java):
`convertToURI` en `uriExists`). Alles anders wordt `FILE:/...` en bestaat dan niet.

**Grootte van de save met N clips:** de clips gaan niet in de save, dus de save groeit niet.
(Ter info: WAV mono 22 kHz is ongeveer 44 kB per seconde; 20 clips van 15 s zijn ongeveer 13 MB.)

## 2. MP3 werkt niet op Chris' Linux (Fedora 44)

- `playStream` met de MP3 gaf `r=1`, maar daarna de fout *MediaException: Could not create player!*
  (een venster dat MapTool blokkeert, ook de HTML5-popups).
- Oorzaak: MapTool gebruikt JavaFX 22. Dat speelt MP3 op Linux af via ffmpeg (libavcodec). Fedora 44 heeft
  ffmpeg 8.1 (libavcodec 62). Die versie kan JavaFX 22 niet laden.
- **WAV werkt wel** (geen ffmpeg nodig). Advies: lever clips als **WAV** (mono, 22 kHz is genoeg voor spraak).
  `ffmpeg -i clip.mp3 -ac 1 -ar 22050 -sample_fmt s16 clip.wav`
- MP3 op Windows/macOS van de spelers: **niet getest**.
- Let op: `r=1` betekent alleen "bestand gevonden", niet "speelt af". Bestaat het bestand niet, dan geeft
  `playStream` stil `0`. Het sjabloon meldt dat aan de speler ("Audio not found").

## 3. Wat ik precies getest heb (bewijs)

Opzet: 2 MapTool-programma's op deze computer. Een **GM-server** (poort 51299) en een **speler-client**
("SpikePlayer", rol Player). Server starten en verbinden ging met een klein Java-startprogramma dat
dezelfde functies aanroept als *File > Start Server* en *Connect to Server* (xdotool mocht de muis niet
besturen; KDE vroeg daar toestemming voor en die heb ik niet gegeven).

Stappen op de speler-computer (3 keer gedraaid, 2 keer met volledige meting):

1. De speler krijgt de add-on library van de server (`library.getInfo` werkt bij de speler).
2. De speler opent de lore-popup van **Brennus** (een monster-token). Log:
   `lore shown name=Brennus player=SpikePlayer gm=0 unlocked=1 clip=test_s.wav img=asset://f50d... stats_in_page=0`
3. In de popup: plaatje geladen (`img_complete=true w=200`), Listen-link aanwezig.
4. De Listen-link wordt aangeklikt (met JavaScript `.click()` in de popup: dezelfde afhandeling als een
   muisklik). Log: `listen clip=test_s.wav r=1 player=SpikePlayer gm=0`.
5. **Geluid gemeten per programma.** Elk MapTool kreeg een eigen naam in PipeWire (`MT-GM`, `MT-PLAYER`).
   - `MT-PLAYER`: geluidsstroom opgenomen (23 s). Vergelijking met Chris' clip: correlatie **0,97** en **0,96**
     (twee runs); `volumedetect` max -12,3 dB. Het is dus echt de clip.
   - `MT-GM`: **geen enkele geluidsstroom** in 300 s. De GM hoort niets.
6. Tier 2 stond in de GM Notes. Met de state **aan** zag de speler de tier-2-zin (`unlocked=1`).
   Extra run met de state **uit**: `unlocked=0 tier2_in_page=0`, tekst korter (130 i.p.v. 187 tekens),
   plaatje en Listen werkten nog (`listen r=1`, geluid bij MT-PLAYER). De GM-only tekst ("HP 99 AC 17 secret plan") stond **niet** in de popup (`stats_in_page=0`).

Controle van de test-save met `scripts/maptool/cmpgn_inspect.py --check`: geen fouten (exit 0).

**Niet gelukt:** een screenshot van de popup. Spectacle gaf vanaf 18:20 een helemaal wit scherm terug.
Het bewijs is dus het log plus de geluidsopname, geen plaatje.

**Niet getest:**
- Een echte muisklik door een mens (wel dezelfde link-afhandeling, zie stap 4).
- Spelers op een andere computer (Windows/macOS), en MP3 daar.
- De macroknop op een object-token als start (zie recept, stap 4). Getest is de start via een macro-link.
- De ingebouwde marker-hover (§4) en de ActionPads-geluiden: alleen in de broncode bekeken.

## 4. Per wens: welk ingebouwd onderdeel (eerst MapTool zelf)

| Wens | Ingebouwd in MapTool / Simple 5e | Genoeg? |
|---|---|---|
| Tekst bij een object | **Notes** van een token. Staat het token op de **Object**-laag, dan is het een *marker*: een speler klikt erop en ziet Naam + Notes + Portrait in een hover, alleen op zijn eigen scherm. GM Notes ziet hij niet. ([PointerTool.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/client/tool/PointerTool.java) `createHoverNote`, [Token.java](https://github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/model/Token.java) `isMarker`) | Ja, voor objecten zonder geluid. Geen macro nodig. Alleen broncode, niet getest. |
| Plaatje | **Portrait** (in de marker-hover en in onze popup). **Handout** toont MapTool alleen aan eigenaars van het token. MonsterMaker heeft al "Share Image". | Ja |
| Link in Notes | Een link in de marker-hover opent de **webbrowser** (`Desktop.browse`), geen macro. Een `macroLink` in Notes werkt daar dus niet. | Nee, voor audio |
| Geluid | `playStream` (ingebouwd). **Lib:ActionPads** (zit al in de campagne) speelt geluid bij klikken op pads (`APplayAudio`, alleen voor de klikker), maar vraagt in zijn invoerscherm een **URL** ("http://site.com/sound.mp3"). | Werkt met hosting. Zonder hosting is een kleine eigen macro nodig. |
| Kennis-tier | **GM Notes** (alleen GM) voor tier 2, en een **token state** als "vrijgegeven"-schakelaar. Zonder macro kan de GM ook gewoon tier-2-tekst naar de Notes kopiëren. | Ja |
| Monsters | Notes/Portrait werken ook op monsters. Stats blijven in de eigenschappen en komen niet in de popup. | Ja |

**Waarom toch een kleine macro:** alleen voor (a) de knop die geluid afspeelt en (b) tekst + plaatje + knop
samen in één popup, ook voor monsters op de Token-laag (die zijn geen marker).

**Let op (bestaand probleem in de campagne):** bijna alle monsters (Brennus, Stone_Golem, Wolf, ...) hebben
eigenaar **ALL**. Spelers mogen die tokens dus bewegen, hun macro's draaien en eigenschappen zien die
"owner only" zijn. De lore-popup hangt daar niet van af, maar het is goed om dit na te kijken.

## 5. Recept

### Wat er nodig is

1. Een **add-on library** (`.mtlib`) met 2 macro's: `lore` en `listen`. In de test: namespace
   `net.shadowofmars.lore`. Installeren: *File > Add-On Libraries > Add* (wordt in de save bewaard en gaat
   automatisch naar de spelers). Add-on-macro's mogen GM Notes lezen; dat is getest bij een speler.
2. Instellingen op het bestaande lege token **Lib:ShadowOfMars** (eigenschappen):
   - `audioBase` = map met de clips, bijvoorbeeld `file:///home/speler/ShadowOfMars/audio/` of later `https://.../`
   - `tierState` = naam van de state voor tier 2, bijvoorbeeld `Lore2`
     (aanmaken in *Campaign Properties > States*; in de test gebruikte ik de bestaande state `Marked`).
3. Per object of monster, alleen velden invullen (geen code):
   - **Notes**: tier-1-tekst (Engels, kort). Basiskennis zonder worp (zie `knowledge.qmd`).
   - **Portrait**: het plaatje (anders gebruikt de popup het tokenplaatje).
   - **GM Notes**: `<!--tier2-->Tekst voor tier 2<!--/tier2-->` en `<!--audio:brennus.wav-->`.
     De rest van de GM Notes ziet de speler nooit.
   - Tier 2 vrijgeven: zet de state `Lore2` aan op dat token.
4. Starten (per object 1 regel):
   - als macroknop op het object (spelers zien de knop als ze eigenaar zijn):
     `[macro("lore@lib:net.shadowofmars.lore"): json.set("{}", "id", currentToken())]`
   - of de GM zet een link in de chat (getest via dezelfde link-afhandeling):
     `[r: macroLink("Lore: Brennus", "lore@lib:net.shadowofmars.lore", "none", json.set("{}", "id", findToken("Brennus")))]`
     Elke speler die erop klikt, krijgt de popup op zijn eigen scherm.

### `library/mtscript/public/lore.mts` (getest, zonder testregels)

```
[h: id = json.get(macro.args, "id")]
[h: tierState = getLibProperty("tierState", "Lib:ShadowOfMars")]
[h, if(tierState == ""): tierState = "Lore2"]
[h: nm = getName(id)]
[h: t1 = getNotes(id)]
[h: gmn = getGMNotes(id)]
[h: s2 = indexOf(gmn, "<!--tier2-->")]
[h: e2 = indexOf(gmn, "<!--/tier2-->")]
[h: t2 = if(s2 >= 0 && e2 > s2, substring(gmn, s2 + 12, e2), "")]
[h: unlocked = if(listFind(getTokenStates(), tierState) >= 0, getState(tierState, id), 0)]
[h: sa = indexOf(gmn, "<!--audio:")]
[h: clip = if(sa >= 0, substring(gmn, sa + 10, indexOf(gmn, "-->", sa)), "")]
[h: img = getTokenPortrait("", id)]
[h, if(img == ""): img = getTokenImage("", id)]
[h: listen = if(clip == "", "", "<p><a id='listen' href='" + macroLinkText("listen@lib:net.shadowofmars.lore", "none", clip) + "'>&#9654; Listen / Read to me</a></p>")]
[h: more = if(unlocked && t2 != "", "<hr><p><i>" + t2 + "</i></p>", "")]
[h: page = "<html><head><title>" + nm + "</title></head><body style='background:#241c15;color:#eadbc0;font-family:serif;padding:8px'><h2>" + nm + "</h2><img id='pic' src='" + img + "' style='max-width:200px;float:right;margin-left:8px'><div>" + t1 + "</div>" + more + listen + "</body></html>"]
[dialog5("Lore: " + nm, "width=520; height=440; temporary=1"): {[r: page]}]
```

### `library/mtscript/public/listen.mts` (getest)

```
[h: clip = macro.args]
[h: base = getLibProperty("audioBase", "Lib:ShadowOfMars")]
[h: r = playStream(base + clip, 1, 1.0)]
[h, if(r != 1): broadcast("Audio not found: " + clip, getPlayerName())]
```

### `library.json`

```json
{"name": "Lore", "version": "0.1.0", "namespace": "net.shadowofmars.lore",
 "description": "Lore popups with optional audio", "shortDescription": "Lore",
 "allowsUriAccess": true, "authors": ["GM"], "license": "private"}
```

Plus een `mts_properties.json` met `{"properties": []}`. Zip deze bestanden samen tot `lore.mtlib`.

Valkuilen die ik tegenkwam:
- `html.dialog5()` wil in 1.18 een **URL** (`lib://...`), geen HTML-tekst. Voor eigen HTML: de roll-optie
  `[dialog5("naam", "opties"): {...}]`.
- Met `input=1` sluit de popup zodra er een formulier verstuurd wordt. Niet gebruiken.
- Plaatjes werken in de popup met `asset://<md5>` en met `lib://<namespace>/...` (beide getest).

## 6. Beperkingen

- **Wie hoort het?** Alleen de speler die klikt (getest: GM-programma maakte geen geluid). Wil de GM dat
  iedereen het hoort, dan moet dat apart (bijvoorbeeld `execLink(..., 1, "all")`), niet getest.
- **Zonder hosting (`file://`)**: elke speler moet de clips **zelf** op zijn computer zetten, in een vaste map.
  Het pad verschilt per computer (`C:/Users/...`, `/home/...`). Met één `audioBase` moeten alle spelers dus
  hetzelfde pad gebruiken. Een instelling per speler (op naam) kan, maar heb ik niet gebouwd of getest.
- **Met hosting (`https://`)**: werkt voor iedereen zonder bestanden uitdelen. Ook Lib:ActionPads verwacht dit.
  Niet getest, want ik zet niets online. Een openbare link naar Chris' stem is een keuze voor Chris.
- **Formaat**: WAV is getest. MP3 werkt niet op Chris' Fedora (ffmpeg 8).
- De popup is "temporary": weg na opnieuw laden van de campagne.
- **Tier 2 geldt per token, niet per speler.** Zet de GM de state aan, dan ziet **elke** speler die
  klikt tier 2. De DC 13/15/17-tiers in `knowledge.qmd` zijn per personage; dat kan dit sjabloon nog niet.
  (Kan later: bijvoorbeeld een lijst met spelernamen in een token-eigenschap. Niet gebouwd.)
- **Macroknop op het object en "spelers mogen bewerken":** als spelers een macroknop mogen bewerken, is die
  knop niet "trusted". Dat maakt hier weinig uit: de knop roept alleen `lore@lib:...` aan, en die add-on-macro
  draait trusted (getest: hij las GM Notes bij een speler). Wel kan een speler zo'n knop aanpassen om een
  ander token-id mee te geven. Advies: zet "Allow players to edit macro" **uit**. Alleen in de broncode
  bekeken, niet getest.

## 7. Advies

1. Voor **objecten zonder geluid**: gebruik eerst het ingebouwde marker-systeem (token op Object-laag met
   Notes + Portrait). Geen code. (Wel eerst even in MapTool met de hand proberen; ik heb dit alleen in de
   broncode gecontroleerd.)
2. Voor **lore met stem en tiers** (ook monsters): de kleine add-on library hierboven. De tekst blijft in de
   ingebouwde velden (Notes, GM Notes, Portrait, state); per object alleen velden invullen.
3. Kies voor de audio tussen **zip met WAV-bestanden voor de spelers** (geen hosting, wel uitdelen en een
   vast pad) en **hosting** (makkelijkst voor spelers). Dat is een keuze voor Chris.
4. Volgende stap als Chris dit wil: echte klik door een mens met een tweede computer, en één speler op
   Windows met MP3 en WAV.
