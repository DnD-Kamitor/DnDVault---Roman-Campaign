# Sessie 7: de kamers van de tempel (ontwerp per kamer)

> **Status:** ontwerp voor Chris, 11 dec 2026, bijgewerkt op 12 dec 2026 naar het nieuwe canon van
> `gm_tools/s7_avondboek.md` (GM-wijzigingsbrief van 12 dec). Bouwt voort op `gm_tools/s7_finale_plan.md` en
> `gm_tools/s7_blood_omens_rooms_PROPOSAL.md`. Per kamer staat er nu een regel **Type / Beloning / Straf** die gelijk
> loopt met het avondboek (het avondboek wint bij verschil). Iris is zondag afwezig: wat alleen voor haar was, staat als
> **vervallen zondag** gemarkeerd.
> Read-alouds en speler-Notes in het Engels, de rest in het Nederlands. Alles wat niet uit `CAMPAIGN_LOG.md`, de
> hoofdstukken of de bestaande prep komt, staat gemarkeerd als **[voorstel, check met GM]**.

## De regels van Chris (zo is alles hieronder gebouwd)

- **De kerker is grotendeels leeg.** Geen gevechten in zijruimtes. Alleen J en F hebben hun geplande scènes.
- **Elke interactie = één speler, hooguit twee, één worp, 1-2 minuten.** Spelers lopen parallel rond terwijl
  anderen iets anders doen. Geen raadsels van meerdere rondes, geen groepsworpen (behalve de botbrug uit het plan).
- **Geen deuren in MapTool:** de deuren zijn openingen in de muur. Wat spelers tegenhoudt is zacht: een kost, een
  worp, een gevoel, of een figuur (Janus). Nooit een slot zonder sleutel.
- **De tempel is een MACHINE** die de oorlogsgod voedt. Elke kamer is een onderdeel. Elk volk dat hier ooit voor
  dezelfde god bloedde, bouwde er een stuk aan. De Romeinen zien hem als Mars; de Germanen kerfden er TIWAZ over
  (`chapter4.qmd`: "not quite Roman Mars, not quite Germanic Tiwaz"); de Arverni van Vercingetorix noemden hem met
  hun eigen naam (`CAMPAIGN_LOG.md`, naam niet bekend: niet invullen).
- **Geschrapt op 12 dec (GM-besluit):** Stone Golems, Bone Nagas, de yochlol, de glabrezu, Dretch en de Shadow Demon
  komen niet meer voor, nergens in de tempel. Het **rooster** is: skeletten (alleen bij een volledig gevecht in J), twee
  wraiths (de hoofdmannen, statblok MM Wraith), Vercingetorix, en de oorlogsgod met twee schaduwwolven (die zijn deel van
  zijn statblok, geen eigen monster). Een **straf** is altijd schade, Spanning, corruptie, een conditie of max HP: nooit
  een extra gevecht.
- **Het spoor van het verleden:** wie K → J → F loopt, ziet de lagen van oud naar nieuw. Elk spoor is een object met
  een **Notes**-tekst voor spelers (EN, wat ze zien of lezen) en **GM Notes** (NL, betekenis, DC, link met de finale).
  Die twee velden passen in de MapTool-velden *Notes* en *GM Notes* van een token (allebei HTML).

## Overzicht van alle ruimtes

| Kamer | Naam (EN) | Rol in de machine | Spelen / vertellen / dicht | Tijd | Laag |
|---|---|---|---|---|---|
| (voor K) | Het pelgrimspad: de botbrug | De rite van de pelgrims. | Spelen (vaardigheidsmoment) | 15 min (plan) | 1 |
| **K** | The Mouth (Ossuary) | Inlaat en sorteerder. | Spelen (plan-beat) | 20 min (plan); objecten 1-2 min per speler | 1 + 4 |
| (K naar J) | De Galerij van Kampioenen | De schatkamer van de god. | Vertellen, spelers kiezen | 10 min (plan) | alle lagen |
| **J** | The Hall of the Stone | Regelaar. | Spelen (plan-scène) | 35 min (plan); objecten 1-2 min | 2 |
| (J naar T) | Caesars alkoof | De laatste bezitter van de speer. | Rollenspel | 5 min (plan) | 3 |
| **T** | The Threshold (the valve) | Klep. | Spelen (plan-beat) | 10 min (plan); kerfstokken 1-2 min | 4 |
| **F** | The Altar of Mars (the heart) | Hart en aambeeld (het altaar is nu een aambeeld).  | Spelen (finale, plan) | 45 min (plan) | 3 + 5 |
| **G** | The Keepers' Store | Gereedschapskamer van de rem. | Spelen tijdens de finale (pak-en-ren) | 1 actie per greep | 2 (bewakers) + 4 |
| **I** | The Blood-Growth (the pump) | Pomp. | Optioneel, 1 speler | 1-2 min (één actie) | 4 |
| **H** | The Brood-Room (the reservoir) | Reservoir. | Optioneel, 1-2 spelers | 1-2 min | 4 |
| **M** | The Testing-Room | Bereiding van de brandstof. | Vertellen + 1 object | 1-2 min | 4 |
| **L** | The Cells | Wachtkamer van de brandstof. | Vertellen (1 zin) of 1 object | 1 min | 4 |
| **N** | The Chieftains' Room | Kantoor. | Optioneel, 1 speler | 1-2 min | 4 (+ Romeins zilver) |
| **A** | The Old Hall of Pillars | De oude inlaat | Na de finale of 1 zin vertellen | 1-2 min | 1 |
| **B** | The Room of Seasons (the old clock) | De klok. | Na/tijdens de finale, 1 speler | 1-2 min | 1 |
| **C** | The Dry Conduit | Oude leiding | Doorgang | 1 min | 1 |
| **D** | The Trophy Store | Buitkamer. | Na de finale of 1 zin vertellen | 1-2 min | 3 |
| **E** | The Armoury of the God | Wapenkamer. | Na/tijdens de finale, 1 speler | 1-2 min | 1-3 |
| gangen | noordgang, oostgang, F→E, zigzag | leidingen | vertellen | 1 zin | - |

**Route:** botbrug (pelgrimspad) → **K** → Galerij van Kampioenen → **J** → Caesars alkoof → **Drempel (T)** → **F**. Zijpaden voor de finale: M, L, N (noord), I, H (oost). Tijdens de finale: G. Erna of dicht: A, B, C, D, E.

## Hoe het complex in elkaar zit (kaart: 29×43 vakken, kol 0-28, rij 0-42)

**Coördinaten** zijn (kolom, rij) zoals in de deurlijst van Chris, nagemeten op de kaart met een rasteroverlay.

**Openingen** (waren deuren D1-D11 in de lijst van Chris; hier O1-O11 genoemd zodat ze niet botsen met de objecten D1/D2 in kamer D; staan in MapTool als gat in de muur):

| Nr | Plek (kol,rij) | Verbindt | Wat het nu is |
|---|---|---|---|
| O1 (= D1) | 18.5, 1.5 | N ↔ noordgang | Opening, geen deur. Bij N ligt een klein valletje in de kist, niet in de opening. |
| O2 (= D2) | 17.5, 10.5 | noordgang ↔ L | Open. |
| O3 (= D3) | 14.5, 11.4 | M ↔ L | Open. |
| O4 (= D4) | 13.5, 12.5 | M ↔ J | Open. Vercingetorix ziet wie erdoor gaat. |
| O5 (= D5) | 6.5, 15.5 | K ↔ J | **Botgordijn** (zachte grendel van K, zie K). |
| O6 (= D6) | 14.5, 15.4 | J ↔ oostgang (naar I, H en de kloof naar F) | Open. |
| O7 (= D7) | 11.5, 16.5 | J ↔ inham van F | **Drempel van Janus** (zachte grendel naar F). |
| O8 (= D8) | 10.9, 21.3 | G ↔ F | Open; de dienstingang van het ritueel (bevestigd door Chris). |
| O9 (= D9) | 16.5, 29.7 | D ↔ E | Open. |
| O10 (= D10) | 11.5, 31.0 | gang C ↔ B | Open. |
| O11 (= D11) | 16.5, 33.9 | zigzaggang ↔ A | Open. |
| (O12) | ca. 14, 35 (schuin) | B ↔ A | **Opening** (opdracht 11 dec: bruine balken in de paden zijn deuren, en de deuren zijn weg). Controleren in MapTool of de muur hier open is. Speelt pas na de finale. |
| (O13) | 15-16, 42 | A ↔ buiten | De oude buitenpoort, onder het puin van de heuvel. Gaat niet open. |
| kloof | 14, 16-18 | oostgang ↔ bovenkant F | Smalle doorgang **zonder deur** (Chris). Op de kaart donker en zonder vloertegels: ruwe rots. |

**Wat je wanneer kunt bereiken** (gevolg van de kaart, niet van een keuze):

- **Voor de finale:** K → J, en vanuit J de noordvleugel (M, L, N via O4) en de oostvleugel (oostgang, I, H via O6).
- **Alleen via F:** G (via O8), en de hele zuidhelft (A, B, C, D, E). C begint in de zuidwesthoek van F (open, kol 10,
  rij 25), E via een korte gang uit de zuidoosthoek van F (kol 16-17, rij 24). De buitenpoort van A is ingestort. De
  zuidhelft is dus het **oude, stilgelegde deel van de machine**: dicht (fog of war) tot na de finale, of 1 zin vertellen.
- **H heeft geen opening naar F** (nagemeten: de muur op kol 18 is dicht). H bereik je via de kleine gang op kol 19,
  rij 16-18, vanuit de oostgang. Controleren in MapTool.

## De machine (wat de tempel doet)

Mars is uitgehongerd (`CAMPAIGN_LOG.md`: twee eeuwen Romeinse vrede, "Only one thing starves him: destruction").
Deze heuvel is een van de laatste plekken waar hij nog gevoerd wordt. De tempel is gebouwd om bloed, botten en
geloften op te vangen, te tellen en naar het altaar te sturen. In F staat het hart: een reusachtig aambeeld (het oude altaar is sinds 12 dec een aambeeld, uit het midden geschoven) en de geketende god zelf.
**[voorstel, check met GM]** voor het beeld "machine"; de onderdelen zelf staan allemaal al op de kaart (rode aders, rode groei, altaar,
pilaren, runentegels).

```
  offers ──► K  MOND (inlaat + sorteerder) ──► aders ─────────────────────────┐
                 │                                                            │
                 ▼                                                            ▼
             J  REGELAAR (Vercingetorix: de oorlog die nooit stopt)      F  HART / AAMBEELD
                 │                                                       (altaar, kristalster,
                 ▼                                                        4 pilaren = ankers,
            O7 KLEP (Drempel van Janus) ──────────────────────────────►   Romeinse winches = rem)
                                                                              ▲
  M  bereiding (beproeving) ─► L  wachtkamer (cellen) ─► aders ───────────────┤
  N  kantoor (zilver in, zonen uit)                                           │
  I  POMP (de pilaar van vlees; Rivia zet de klep dicht) ◄─► H  RESERVOIR (broedzakken) ─┘
  G  gereedschapskamer (van de bewakers: om de rem te bedienen)
  A-E  het OUDE deel: oude inlaat (A), oude klok (B), droge leiding (C), buit (D), wapens (E); stilgelegd
```

**Wie bouwde wat** (de lagen van het spoor, van oud naar nieuw):

| Laag | Bouwers | Wat zij aan de machine toevoegden | Waar je het ziet | Bron |
|---|---|---|---|---|
| 1 | **De stammen van het woud**: Germaanse stammen die hier oorlog voerden en offerden, en vóór de Suebi de Helvetii (Kelten die in Griekse letters schreven) | De schedelmond, de oude zuilenhal, de klok van de seizoenen, de runennissen | K1, K3, A, B | `cheat_card_ch4.html` (Helvetii, Griekse letters, TIWAZ over zonnetekens); `chapter4.qmd` r. 115 (runen) |
| 2 | **Gallië, Alesia**: het pact van Vercingetorix, en de bewakers die de speer verzegelden (OTHALAN) | De regelaar: een koning die niet kan sterven houdt het wiel draaiend. Het OTHALAN-zegel. | J1-J3, de baar | `CAMPAIGN_LOG.md` (origin, "Vercingetorix is bound") |
| 3 | **Rome en Caesar** | De rem: vier winches van Caesars ingenieurs, "to bind a god". Romeinse buit en munten. | F2, D, E | `chapter05_print.html` (laatste woorden Vercingetorix, winches) |
| 4 | **De twee hoofdmannen** (vorig jaar) | Het brandstofsysteem: beproeving (M), cellen (L), reservoir (H), pomp (I), de aders, het sorteren in K. Betaald met Romeins zilver (N). | T1, M, L, N, H, I | `CAMPAIGN_LOG.md` (de hoofdmannen, Brutus), ch4-print (tally sticks, biecht) |
| 5 | **De Mars-cultus** (nieuwste laag: Romeinse letters bovenop alles) | De Latijnse rand van het altaar; de Romeinse naam over de oude namen | F1 | `CAMPAIGN_LOG.md` ("serve Mars directly") |

**Twee persoonlijke sporen, geen bouwers (beide vervallen zondag: Iris is afwezig, haar spoor wordt niet gespeeld; zie het avondboek, A3):**
- **Iris: Carthago (vervallen zondag).** Rome viel Carthago aan; de god at mee van die oorlog. In K hangt bij de tiendhaken een amulet met
  het teken van Tanit (K5). **[voorstel, check met GM]** Past bij haar visioen (Tanit: "What is taken comes back, if you do not feed the thing
  that takes it"). Iris leest ook Lakonisch Grieks (`peoples.qmd`): zij is de enige die K2 helemaal kan lezen.
- **Sparta (K2 vervallen zondag; het verhaal van Sparta's geketende god gaat naar de Galerij en naar Tanit)** **[voorstel, check met GM]**: een Lakonische kras in K (K2): een Griekse huurling die hier ooit tegen Rome vocht, jaloers op
  Romes muren. Alleen een taalspoor, niet "de oudste oorlog".

**Alles is een hoard (12 dec):** de hele tempel is de **schatkamer van de oorlogsgod**: wat hij door de eeuwen nam, in lagen als
aardlagen. Vuursteen en bot, bronzen schilden, Romeinse standaarden, Carthaagse buit, kerfstokken. **Alles is spectraal**
(je hand gaat erdoorheen), **behalve het aambeeld, de ploeg en de speer** (alle drie in F). Dat is zelf een hint.

**Waarom staat hier Grieks?** (canon, `cheat_card_ch4.html`) De Helvetii en de druïden schreven met Griekse letters;
Tacitus noemt graven met Griekse opschriften op de grens van Germania en Raetia, "right here". Wie Grieks leest,
kan de letters uitspreken maar verstaat de woorden niet (het is Keltisch). Op de zuidelijke stenen stond al ΗΛΙΟΣ.

## De hartslag van de tempel (de machine draait)

De machine versnelt als de groep (en vooral **de box met de speer**) dichter bij F komt. Lees de zin als het moment
komt. Elke **sabotage** (zie tabel verderop) laat de slag één keer struikelen: dat is de feedback voor de spelers.

| Fase | Moment | Wat verandert (statisch blijft statisch; dit beweegt) | Read-aloud |
|---|---|---|---|
| 0 `s7_heartbeat_0` | Binnenkomst in K (box bij de mond) | Eén trage slag per minuut. De aders in de muur zijn dof. | *"Far below, something beats once, slow and heavy, like a heart that has gone a long time without food. You wait. It beats again."* |
| 1 `s7_heartbeat_1` | Na K (de box gaat J in) | Slag elke paar tellen. Aders kloppen zichtbaar; de barst in J ademt warme lucht; de Aderloper komt los in I. | *"The red veins in the walls swell with every beat now, and the crack in the floor breathes out air as warm as a forge, smelling of iron."* |
| 2 `s7_heartbeat_2` | Na Vercingetorix (de regelaar stopt) | Het goud van het Zonnepad dooft en rood vult het gat. Rood licht kruipt de inham in. Pilaar in I versnelt. De druk bij de klep zakt. | *"When the gold fades, the red rushes in to fill it. The beat doubles. The walls sweat, and from the south a light the colour of a fresh wound comes creeping up the passage."* |
| 3 `s7_heartbeat_3` | Bij Janus (de klep) | Stilte. De slag stopt halverwege. Janus is zichtbaar. | *"Then nothing. The beat stops between one breath and the next, as if the whole hill were standing at a door, listening."* |
| (4) | Mars stapt uit het licht | Hameren: zie het plan. | (plan, `cheat_card_ch5.html` tab 4) |

**Box in een zijkamer:** wie de box een zijkamer in draagt, laat die kamer sneller draaien. In H en I zwellen de
zakken: de Con-redding in die kamer is DC 14 in plaats van 12. Meer niet.

## De zachte grendel naar F (geen deuren, wel een klep)

Er zijn twee wegen naar F: door **O7** (de inham) en door de **kloof** op kol 14 (geen deur). Beide komen uit bij de
inham boven in F (kol 11-14, rij 17-18). Daar staat de klep.

1. **Vóór Vercingetorix (fase 0-1):** de inham en de kloof zijn gevuld met rode druk, als hitte met een gezicht.
   Wie erin stapt: **DC 15 Wis**. Mislukt: bang tot het einde van je volgende beurt, en je deinst terug naar J (of de
   oostgang). Gelukt: je kunt in de inham staan en F inkijken (het aambeeld, de pilaren, verder niemand), maar
   elke beurt in F zelf kost **2d6 vuur**, en de box gilt. Er valt in F zelf nog niets te halen (G ligt erachter: wie het waagt, mag). Vercingetorix ziet wie naar
   O7 sluipt: *"Not before me."* (geen worp; hij gaat er niet tussen staan, hij zegt het alleen).
2. **Na Vercingetorix (fase 2):** de druk zakt tot warme wind. Je kunt erdoor zonder worp.
3. **Janus (fase 3):** hij hangt, genageld aan de spectrale **Poorten van de Oorlog**, op **kol 13, rij 18**, precies waar de
   inham en de kloof samenkomen: één gezicht naar O7, één naar de kloof. Hij is een **bondgenoot, gevangen**, geen
   vijand (scène 6, zie T). Wie via de kloof komt, staat dus ook voor hem. Zijn ene vraag en de gevolgen: zoals in het plan
   (eerlijk antwoord = voordeel voor Julia Jana; liegen = toch door, zonder voordeel). **Janus houdt niemand tegen.**

## Wat beweegt er (buiten J en F: maximaal drie dingen)

Alles anders in de kerker is **statisch** (Object-laag of de kaart zelf). Deze drie staan op de Token-laag en
wachten op de **Hidden (GM)-laag** tot ze zichtbaar worden.

| Wat | Start | Route | Wanneer zichtbaar | Bij contact |
|---|---|---|---|---|
| **De twee hoofdmannen** (`S6_Wraith` ×2) | K, bij de nissen (kol 4, rij 14 en kol 4, rij 16) | Na de K-scène drijven ze weg: K → J (langs de baar, ze buigen voor Vercingetorix) → O4 → M → noordgang → N. Daar blijven ze bij hun tafel. **TIWAZ in K:** ze blijven gebonden, geen biecht. **OTHALAN:** ze worden vrij en biechten. | In K bij binnenkomst (plan). Daarna 1× in M of de noordgang als iemand daar is, en in N. | **Geen gevecht.** Biecht gelukt in K: ze zeggen niets meer, ze wachten. Biecht mislukt: in N een tweede kans, één speler, Religion of Persuasion DC 14 (voordeel met het dagboek N3). Aangevallen: ze vervagen na 1 ronde (plan). |
| **De Aderloper** (een kluwen bloedrank) **[voorstel, check met GM]** | I, aan de voet van de pilaar (kol 24, rij 16) | Kruipt langs de aders naar de box: fase 1 = I → oostgang; fase 2 = O6 → J; fase 3 = de inham van F. | Fase 1 (je hoort het schuren in de oostgang). | **1 worp:** wie hij raakt, DC 12 Dex of vastgegrepen (ontsnappen: Athletics DC 12, één actie) en 1d6 necrotisch. Weg met elk vuur, radiant, of 5 schade (AC 10). **Pomp in I stilgezet (of pilaar verbrand): hij verschrompelt meteen.** Bereikt hij F: hij lost op in het altaar, de slag versnelt, verder niets. |
| **Thusnelda** (`S7_Thusnelda`), alleen als hij mee is (plan) | Bij de schedelmond of bij de groep | Loopt mee met de traagste speler. Gaat niet langs Janus tot iemand het hem vraagt. | Altijd zichtbaar | Geen worp. Leest de runen in K, L, T1 hardop als iemand het vraagt (telt als geslaagde History-worp voor runen). Meldt zich bij de zetel (plan). |

Vercingetorix (J), Janus (O7), de oorlogsgod (met zijn twee schaduwwolven) en de winches horen bij J en F en volgen het avondboek. Geen glabrezu, geen yochlol.

## Saboteren: wat de spelers de machine kunnen afpakken

Elke sabotage is **één speler (of twee), één worp of één actie, 1-2 minuten**. Het effect telt bij de finale. Alle
effecten zijn **[voorstel, check met GM]**: ze haken in op de regels van het ritueel in `s7_finale_plan.md` (Spanning, legendary actions,
Summon) en maken het ritueel lichter, niet makkelijk.

| Waar | Sabotage | Wie / worp | Effect in de finale |
|---|---|---|---|
| K | De sortering van de botten kapotmaken (de teller van de mond) | 1 speler: Athletics DC 10, of automatisch met 2. **Pas na de biecht**: ervoor worden de hoofdmannen 1 ronde vijandig en vervagen. | Alleen sfeer: Summon the Fallen staat vanavond toch uit (avondboek C6). Telt niet mee voor de 3. |
| I | De pomp stilzetten: Rivia vindt de klep (Investigation DC 14, of tinker's tools); een ander met Nature of Medicine DC 14; Julia's Twilight-licht geeft voordeel. Of: één actie met vuur of radiant op de pilaar (geen worp; rook: DC 13 Con of poisoned binnen 10 ft). | Zie links. De olie uit G ligt achter F. | **−1 Spanning** (telt als sabotage, zelfde plafond). Mislukt: DC 13 Con of poisoned tot de volgende short rest (of +1 corruptie). |
| Aderknoop (westkant I, kol 19-20, rij 15-17) | De knoop doorhakken of verbranden waar alle aders samenkomen | 1 speler: vuur = automatisch; anders slashing + Athletics DC 13 (mislukt: 1d6 gif, opnieuw mag). | Mars heeft in de eerste fase **1 legendary action** in plaats van 2. |
| H | Het reservoir (de grote cluster broedzakken) leegsteken of verbranden | 1 speler met vuur (1 actie), of 2 spelers met wapens: één Athletics DC 13 (de ander helpt). Wie het doet: DC 12 Con of vergiftigd 1 minuut. | **−1 Spanning** aan het begin van het ritueel. |
| M | De eedketting doorknippen (de geloften van de zonen) | 1 speler: Athletics DC 12, of smith's/thieves' tools DC 10. | **−1 Spanning** aan het begin van het ritueel. |
| B (alleen via F, na of tijdens het ritueel) | De oude klok terugzetten van "bloeden" naar "zaaien" | 1 speler: Religion of Investigation DC 13 (2 beurten rennen vanaf F). | War Cry laadt **niet** meer op door een mislukte ritueelworp (de +1 Spanning telt wel). |

**Plafond:** samen hooguit **−2 Spanning** (H, M en de pomp in I), en Spanning gaat nooit onder 0. K en de aderknoop samen laten Mars
in de eerste fase 1 legendary action zonder Summon over: hij doet dan nog Multiattack 3 + 1 (≈ 46 schade per ronde in
plaats van ≈ 57). Het ritueel blijft gevaarlijk.

**Totaal-plafond (voorstel):** hooguit **drie** sabotage-effecten tellen in de finale; heeft de groep er meer gedaan, dan
kiezen de spelers welke drie. Zo blijft Mars altijd een echte tegenstander.

## Het pelgrimspad: de botbrug (voor K)

**Rol in de machine:** **De toegangsweg van de pelgrims.** Wie de god komt eren, loopt hier.

**Type / Beloning / Straf:** vaardigheidsmoment met een rite (geen gevecht). **Beloning:** wie de rite volgt (of goed faket)
loopt er ongedeerd en snel over. **Straf:** wie de rite breekt: **3d6 zuur** en **DC 12 Wis of +1 corruptie**. Geen naga's
(geschrapt, 12 dec), geen bliksem.

**De rite:** één voor één, met afstand tot de volgende, het wapen **getrokken met de punt omlaag**, en bij de eerste schedel
de naam van de god noemen (Tiwaz; Romeinen zeggen Mars, dat werkt ook) en je eigen naam.

**De rite leren (één aanwijzing is genoeg):** de gesneden figuurtjes op elke negende rib (Investigation of Perception DC 12) ·
Thusnelda (*"One at a time. Point down. Say his name at the first skull. He likes to hear it."*) · Religion of History DC 13 ·
Ursula's visioen *"spread out"*. **Nadoen zonder het te geloven:** Performance of Deception DC 13 per speler.

**Read-aloud** (avondboek scène 2):

> The bone road runs out over a lake of green bile, one skull wide, straight into the mouth of the hill. Along both edges, ribs stand up like the stakes of a fence, and every ninth rib is carved: a small figure, walking, spear held point down. The bones under your feet are worn smooth in the middle, the way a temple step is worn. Many people have walked here. They walked it one at a time.

**Gebroken (met z'n tweeën tegelijk, wapen in de schede, gerend, gevlogen, geen naam):** *"The bones under you do not break. They simply stop holding you. The bile is warm, and it knows your name now."* Uit de gal klimmen kost niets extra.

---

## K: The Mouth (Ossuary)

**Rol in de machine:** **Inlaat en sorteerder.** Alles wat de god krijgt, komt hier binnen en wordt geteld.

**Waarom hij bestaat:** De oudste mond van de machine. De stammen van het woud hakten de schedel; de hoofdmannen sorteerden de botten opnieuw, als devotie (ch4-print: "Someone sorted the bones. Someone is still proud of that work"). De trap uit de schedelheuvel komt hier uit.

**Plek:** Ronde kamer, kol 1-6, rij 13-18. Trap omhoog in de schedelmond op kol 4-5, rij 15 (op de kaart getekend). Uitgang O5 naar J (kol 6.5, rij 15.5).

**Spelen:** Spelen (plan-beat) · **Tijd:** 20 min (plan); objecten 1-2 min per speler

**Type / Beloning / Straf:** rollenspel en raadsel met straffende poortwachters (**geen barrière**: wie faalt, mag toch verder). **Beloning:** TIWAZ = doorgelaten; OTHALAN = de hoofdmannen worden vrij en biechten (voordeel op de Bloedstap in F). **Straf:** fout antwoord = **elke wraith (MM Wraith) gebruikt één keer Life Drain op één PC** (+6, 4d8+3 necrotic, DC 14 Con of max HP omlaag met de schade tot een long rest). Geen initiatief, geen gevecht.

**Read-aloud** (Chris live; id `s7_room_K`):

> The stair ends in a round room, and its floor is a second skull, smaller than the hill, teeth picked out in inlaid bone. Around it, bones. Not scattered. Sorted: skulls with skulls, hands with hands, by size and by age, with a care that took someone years. In the far wall, three niches, each cut with one rune. And between you and the niches stand two suits of good Germanic mail with nobody inside them. They turn together. "Pilgrims," says one, in a voice like wind in an empty longhouse. "You carry his spear. Then you know his name. Answer, and pass." "Both sides feed me, and I belong to neither. I end every feast and begin the next. Name me. Put my rune in the wall."

**Objecten:**

- **K1 The teeth (Greek letters)** (kol 3, rij 14-16 (de rij tanden aan de oostkant van de schedel))
  - *Doen:* Lezen: wie Grieks kent, leest de letters zonder worp. History DC 13: begrijpen wie dit schreef.
  - *Notes (spelers, EN):* "A row of teeth picked out in inlaid bone runs along the east side of the skull in the floor, each tooth as long as a hand. Letters are cut into them, so worn by fingers that you feel them more than see them. They are Greek letters, and anyone who reads Greek can sound them out, but the sounds make no Greek words. The bone is cool and faintly greasy, like an old handrail. Someone wrote their own tongue here in a borrowed alphabet, and many hands since have traced it without reading it. You could run your fingers along the line and say the sounds aloud."
  - *GM Notes:* Laag 1. Canon (`cheat_card_ch4.html`): de Helvetii (Kelten, hier vóór de Suebi) en de druïden schreven met Griekse letters. Dit is hun werk: het oudste deel van de mond. Iris (Grieks) en vermoedelijk Julia Jana (senatorsdochter) lezen de klanken. Wie ΗΛΙΟΣ bij de zuidelijke stenen zag: automatisch het verband. Geen finale-effect; het verklaart waarom er Grieks in een Germaans bos staat.
  - *Wie kan het lezen:* Elke PC die Grieks leest · *Token:* `S7_Obj_K1_Teeth`
  - *Extra (clip `s7_trace_helvetii_01`, ca. 32 s, optioneel; na History DC 13 (wie schreef dit)):* "Long before the Romans came, before even the Suebi, this valley belonged to the Helvetii. Their priests had no letters of their own, so they borrowed the Greeks', traded north along the rivers. They cut their own words in that foreign script, and the teeth of this skull still carry them: a Celtic prayer, spelled the Greek way, worn smooth by centuries of fingers that could not read it."
- **K2 A clipped line by the stair** (kol 4, rij 15 (muur naast de trap); vervallen zondag: Iris is afwezig)
  - *Doen:* **Vervallen zondag** (alleen Iris leest Lakonisch). Vinden: Perception DC 12; lezen: alleen Lakonisch Grieks.
  - *Notes (spelers, EN):* "Low on the wall beside the stair, at about knee height, someone scratched a single short line into the stone with the point of a knife. The letters are Greek in shape, small, quick and clipped, and even if you read Greek you cannot quite place the words. At the end stands one letter on its own, cut larger, like an upturned V. The scratches are old, their edges softened by damp, with candle soot caught in them. It looks like something a man did while he waited, and meant someone to find. You could copy it down, letter by letter."
  - *GM Notes:* [voorstel, check met GM] Voor Iris (Lakonisch): *"Rome builds walls. We were the wall."* De Λ is het schildteken van Sparta. Een Griekse huurling die hier ooit voor de stammen tegen Rome vocht, en jaloers keek naar Romes muren. Alleen een taalspoor en een moment voor Iris; geen mechaniek. Mag weg als Chris het niet wil.
  - *Wie kan het lezen:* Alleen Iris (Lakonisch Grieks) · *Token:* `S7_Obj_K2_Laconian`
  - *Extra (clip `s7_trace_sparta_01`, ca. 30 s, optioneel; alleen Iris (Lakonisch Grieks); vervallen zondag):* "Somewhere in the long wars against Rome, a Greek came north to fight for pay. He spoke the clipped speech of Laconia, where boys were raised to be a wall of shields. He stood in this dark and watched the tribes trade blood with a god, and before he left he scratched one line by the stair, for anyone who could still read it."
- **K3 The three niches (FEHU, OTHALAN, TIWAZ)** (FEHU kol 2, rij 14 (oog); OTHALAN kol 3, rij 15 (neus); TIWAZ kol 2, rij 16 (oog))
  - *Doen:* Eén speler zet de rune in één nis (of spreekt hem uit) als antwoord op het raadsel. **TIWAZ** (oorlog; het antwoord van een aanbidder): doorgelaten, onopgemerkt; het botgordijn in O5 gaat open zonder worp; de hoofdmannen blijven gebonden, geen biecht. **OTHALAN** (thuis; het eerlijke antwoord): fout voor de tempel, maar de hoofdmannen worden vrij en biechten; geen Life Drain; botgordijn open zonder worp. **FEHU** (vee, zilver): fout, **elke wraith gebruikt één keer Life Drain** (MM Wraith: +6, 4d8+3 necrotic, DC 14 Con of max HP omlaag tot een long rest); daarna laten ze de groep door, botgordijn DC 12 Wis of +1 corruptie. Een ander antwoord: ook Life Drain, het raadsel één keer opnieuw. Investigation DC 12 bij TIWAZ: de rune is over een ouder teken gekrast.
  - *Notes (spelers, EN):* "Three niches are cut into the far wall where the eyes and nose of a skull would be, each deep enough to take a forearm and black with old candle soot. Each holds one rune, large and plain. In one eye: an upright stroke with two short arms slanting up from it. In the nose: a diamond standing on two splayed legs. In the other eye: a single arrow pointing straight up. The stone inside each niche is cold and smooth, as if many hands have reached in. A rune could be set in any one of them, or spoken into it."
  - *GM Notes:* Laag 1 + 4. Het raadsel: *"Both sides feed me, and I belong to neither. I end every feast and begin the next. Name me. Put my rune in the wall."* De hoofdmannen spreken Tiwaz, nooit Mars. **De biecht (na OTHALAN, of Religion/Persuasion DC 14 na TIWAZ):** een Romein met de brede purperen streep betaalde het zilver; Brutus' naam pas als Tanit belooft het na te vertellen; **wie de biecht hoorde: voordeel op de Bloedstap in F.** Hintladder: de box zoemt bij TIWAZ en wordt koud bij OTHALAN; Tanit of History DC 13; Thusnelda: *"They want the name of the god. They need the name of home."* Na twee foute antwoorden laten ze de groep door (met de straf). Aangevallen (of Turn Undead): elk één Life Drain, dan vervagen ze; geen biecht. Machine: de drie kleppen van de inlaat (rijkdom, oorlog, thuis). **Geen skeletten, geen gevecht.** TIWAZ over een oud zonneteken = canon (hoofdmannen kerfden TIWAZ over de oude tekens). Runen lezen: History DC 13 (`chapter4.qmd`), Thusnelda automatisch.
  - *Wie kan het lezen:* Runen: History DC 13 of Thusnelda · *Token:* `S7_Obj_K3_Niche_FEHU / _OTHALAN / _TIWAZ`
  - *Extra (clip `s7_trace_tiwaz_01`, ca. 30 s, optioneel; na History DC 13 (runen) of Thusnelda):* "The tribes of the forest gave their war god a single sign: an arrow pointing up. They cut it over older marks, over the sun that the people before them had honoured, as if war could simply be written on top of everything else. Three runes guard this skull now: wealth, war, and home. Only one of them was ever meant to close a door."
  - *Beloning voor wie luistert:* Hint: maar één nis sluit een deur (OTHALAN).
- **K4 The sorted bones** (hele vloer; de grootste stapels kol 4-5, rij 16-17)
  - *Doen:* Bekijken: Medicine of History DC 12. **Sabotage:** de sortering omgooien (zie sabotagetabel).
  - *Notes (spelers, EN):* "Heaps of bones cover the floor, sorted with great care: skulls with skulls, hands with hands, long bones stacked like firewood, by size and by age. The sorting does not care who they were. A skull still wears a scrap of a bronze neck-ring, Roman hobnails lie loose among the foot-bones, and one jaw has teeth filed to points. The oldest bones are brown and crumble at a touch; the newest are white and smell faintly sour. The biggest heaps, in the south-east, stand higher than your waist. They are so neat that a careless boot would undo years of work."
  - *GM Notes:* Laag 4 op laag 1. Canon: de hoofdmannen sorteerden deze botten als devotie (ch4-print). Bij DC 12: doden van veel volken en eeuwen, op één hoop: de god eet van elke tafel. Machine: dit is de teller van de inlaat. **Sabotage K:** omgooien = Mars geen Summon the Fallen. Doe het pas na de biecht, anders worden de hoofdmannen 1 ronde vijandig en vervagen ze (geen gesprek meer).
  - *Wie kan het lezen:* Iedereen (DC 12) · *Token:* `(geen token: kaart)`
- **K5 The tithe-hooks** (kol 4-5, rij 13 (bij de kaarsjes, noordwand); Tanit-amulet vervallen zondag, Iris is afwezig)
  - *Doen:* Bekijken: geen worp. **Het Iris-moment (amulet, Carthago-clip) vervalt zondag.** Meenemen: 1 actie.
  - *Notes (spelers, EN):* "A row of iron hooks is driven into the north wall above the little candles, at shoulder height, black with soot. Each hook holds one small thing: a bent bronze brooch, a Roman belt-plate, a boar's tusk, a child's clay bead, and more, one from each of many hands. On the last hook hangs a clay pendant on a cord, marked with a sign: a triangle, a bar across its top, and a disc above it. The candle heat makes the hooks warm to the touch. Nothing here is worth much, and nothing has been taken. The pendant would lift off its hook easily."
  - *GM Notes:* [voorstel, check met GM] De tiendhaken: van elke oorlog één ding. Het laatste is het **teken van Tanit** uit Carthago: Rome nam het in 146 v.Chr., de god nam het van Rome. Iris' spoor (Carthago, niet een oudere oorlog). Past bij haar visioen (Tanit: "What is taken comes back, if you do not feed the thing that takes it"). Als Iris het meeneemt en Mars ziet het: *"Carthage. I remember Carthage. Seventeen days."* [voorstel, check met GM] Geen mechaniek.
  - *Wie kan het lezen:* Iris herkent het teken; iedereen ziet het · *Token:* `S7_Obj_K5_Tithe_Hooks`
  - *Extra (clip `s7_trace_carthage_01`, ca. 60 s, optioneel; alleen Iris (haar visioen); vervallen zondag):* "Far to the south, across the sea, there was once a city called Carthage. For a hundred years it fought Rome for the sea itself, and in the end Rome came to its walls and did not leave. The legions fought through its streets for days, house by house, then burned what was left and sold its people in the markets. Its goddess was shown as a figure with a disc for a head and arms held wide, a mother who gathers. A clay pendant bearing her sign hangs here on a hook in the dark, a long way from home. The war god collects. He does not forget. Neither, it seems, does she. What is taken comes back, if you do not feed the thing that takes it."
  - *Beloning voor wie luistert:* Inzicht in Iris' visioen (Tanit). Wie het hoort en daarna het amulet pakt: **Inspiration** (1×).
- **O5 The bone curtain (opening to J)** (O5, kol 6.5, rij 15.5)
  - *Doen:* Na TIWAZ of OTHALAN gaat het gordijn open zonder worp. Na FEHU: per speler **DC 12 Wis of +1 corruptie**.
  - *Notes (spelers, EN):* "Strings of finger-bones hang across the doorway to the east from lintel to floor, like a bead curtain: hundreds of them, sorted by size and knotted onto gut. When the beat comes from below, the whole curtain shivers and the bones click softly against each other, a dry sound like rain on a roof. Air moves through it from the far side, a little warmer than this room and smelling of old smoke. Beyond the strings you can just make out a long passage lined with alcoves, and a glint of something in the nearest one. The curtain is not tied back."
  - *GM Notes:* Zachte grendel van K (er is geen deur). Haalt de rol over van de oude kaakdeur uit de ch4-prep. Token verwijderen (of naar de GM-laag) zodra het valt.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_O5_Bone_Curtain`

**Statisch:** De schedel, de tanden (K1, K2), de nissen (K3), de botten (K4), de haken (K5), de rode groei onderin (kol 2-3, rij 17), het botgordijn (O5) tot het valt.

**Beweegt / reageert:** De twee hoofdmannen (`S6_Wraith` ×2): plan-beat hier, daarna drijven ze naar N (zie "Wat beweegt er").

**Schat:** Het Tanit-amulet (K5, geen geldwaarde; Iris-moment vervallen zondag). Verder niets: de mond neemt, hij geeft niet.

**Geheimen en de finale:** **Biecht** (plan): voordeel op de Bloedstap voor wie hem hoorde, en Brutus' streep (zonder naam, tenzij Tanit het belooft). **Sabotage K:** Mars geen Summon. OTHALAN-kennis voor het ritueel (+2 met het amberen teken, plan).

**Gevaar:** Life Drain bij een fout antwoord (zie boven). Botgordijn na FEHU: DC 12 Wis of +1 corruptie.

**MapTool:** Token-laag, eerst Hidden: `S6_Wraith` ×2 (statblok MM Wraith) op kol 4, rij 14 en kol 4, rij 16. Object-laag (nog te maken): `S7_Obj_K1_Teeth` (kol 3, rij 15), `S7_Obj_K2_Laconian` (kol 4, rij 15), `S7_Obj_K3_Niche_FEHU` (kol 2, rij 14), `S7_Obj_K3_Niche_OTHALAN` (kol 3, rij 15), `S7_Obj_K3_Niche_TIWAZ` (kol 2, rij 16), `S7_Obj_K5_Tithe_Hooks` (kol 5, rij 13), `S7_Obj_O5_Bone_Curtain` (kol 6, rij 15). Licht: dim, de kaarsjes op kol 4, rij 13.

---

## De Galerij van Kampioenen (de gang van K naar J)

**Rol in de machine:** **De schatkamer van de god.** Alles wat hij door de eeuwen nam, in lagen.

**Type / Beloning / Straf:** verkenning en lore. **Beloning:** aanwijzingen voor het ritueel, het Zonnepad, de Janus-rite en het verborgen ploeg-pad. **Straf:** wie een relikwie onvoorzichtig aanraakt (pakt, meeneemt): **DC 13 Wis of 2d6 necrotic** (of +1 corruptie, keuze van de speler). Groeten, eren of alleen kijken is veilig.

**Plek:** de lange gang achter het botgordijn (O5), van K naar J. Geen kaartwijziging: vertel het **[voorstel, check met GM]** (alternatief: leg de alkoven in M en L). **Spelen:** vertellen, 10 min (plan); schrappen bij uitloop: alleen alkoof 1, 3 en 7. **Alles is spectraal** (je hand gaat erdoorheen), behalve het aambeeld, de ploeg en de speer in F.

**Read-aloud** (begin; avondboek `#galerij`):

> Behind the bone curtain the passage is lined with alcoves, like the tombs along a road outside a city. In each, a thing that should be rusted or rotted shines as if it was taken yesterday, and when you reach for it your hand closes on cold air. Between the alcoves, now and then, someone walks past you the other way: a man in old armour, then a woman with a torch, then nobody. They do not see you. They have walked this way a very long time.

| Alkoof | Wat er ligt | Hint |
|---|---|---|
| 1 Vercingetorix | een gebroken Arverner zwaard en een ketting van zes schakels (Alesia; zes jaar geketend in Rome; gewurgd in 46 v.C.) | *"The chains are older than the man. They were made to hold something that does not die."* |
| 2 Pompeius | een lauwerkrans, een afgehakt touw (Farsalos; vermoord in Egypte) | hij was een slachtoffer, geen drager: de speer maakt ook wie hem tegenkomt kapot |
| 3 De legaat (de Wight uit sessie 1) | een zegelring met een lege plek | na de moord op Caesar stuurden Brutus en Cassius de speer met hem naar het noorden |
| 4 Brutus en Cassius | twee dolken, schoon (Filippi, 42 v.C.) | wie hem draagt zonder hem te gebruiken, blijft zichzelf |
| 5 De twee hoofdmannen | een zak zilver, nog warm | de laatsten die een koopje sloten |
| 6 Sparta's geketende god | een bronzen krijger in boeien (Pausanias 3.15.7, Enyalios) | **kettingen houden hem alleen als er een eed in zit.** Tanit (History DC 12) kent het verhaal: **voordeel op de eerste winch in F** (Iris' moment gaat zondag naar Tanit) |
| 7 Romulus' voor | een lege plek in de vorm van een ploegschaar en een strook aarde die niet rood is (Plutarchus, Romulus 11) | hint voor het **ploeg-pad**: *waar is de ploeg gebleven?* (in F, roestig, tussen de buit) |

---

## J: The Hall of the Stone

**Rol in de machine:** **Regelaar.** Een koning die niet kan sterven houdt het wiel draaiend, ook in vrede.

**Waarom hij bestaat:** Canon: Vercingetorix is gebonden aan de oorlog tegen Rome en kan sinds 46 v.Chr. niet sterven (`CAMPAIGN_LOG.md`). In de machine is hij de regelaar: zolang hij "again, always again" vecht, draait het wiel. **[voorstel, check met GM]** voor het beeld; zijn scène is precies het plan.

**Plek:** Lange hal, kol 7-13, rij 13-15. Openingen: O5 (west, K), O4 (noordoost, kol 13.5, rij 12.5, naar M), O6 (oost, kol 14.5, rij 15.4), O7 (zuid, kol 11.5, rij 16.5, naar F).

**Spelen:** Spelen (plan-scène) · **Tijd:** 35 min (plan); objecten 1-2 min

**Type / Beloning / Straf:** gemengd: een duel (kort, begrensd), een raadsel (het Zonnepad) en rollenspel (de laatste minuut). **Beloning:** Vercingetorix sterft en vertelt hoe het ritueel werkt (voordeel op de Bloedstap); de vuurschalen reinigen Ursula's bijl; F gaat open. **Straf:** een verkeerde volgorde van de schalen = alles dooft en **wie de laatste schaal aanstak, krijgt 2d6 vuur**; elke treffer in het duel kost HP die in F blijven ontbreken.

**Read-aloud** (Chris live; id `s7_room_J`):

> A long hall, its roof low enough to touch. At its centre, a slab of grey stone like a bier, and at each of the four walls an iron fire-bowl, cold, packed with old pitch. He stands at the head of the bier. His armour is Arvernian work two centuries out of fashion, rusted through where a living man would have died ten times over. He is not breathing. He raises his sword, not in threat, but the way a man raises a hand to greet someone he has waited for. "Again," he says, in Latin thick with an accent older than the Empire. "Always again. Tell me this time is the one that ends it."

**Objecten:**

- **J1 The slab (his bier)** (kol 9-11, rij 14 (schuine steen); runenteken in de hoek kol 11, rij 15)
  - *Doen:* Bekijken: geen worp voor het beeld. History DC 10 (Romeinen) / DC 13 (anderen): Alesia. De rune in de hoek: History DC 13 of al bekend (OTHALAN).
  - *Notes (spelers, EN):* "A slab of grey stone the length of a tall man lies at the centre of the hall like a bier, its top tilted a little towards the head. Its side is carved in low relief: a hill ringed by two walls, one inside the other, and between the walls a single rider coming out alone and laying his weapons on the ground. The carving is crisp, cut with great care. In the corner of the lid is a single rune, a diamond standing on two splayed legs. The stone is cold and slightly damp. There is room on it for one man to lie down."
  - *GM Notes:* Laag 2. Alesia, 52 v.Chr.: Caesars dubbele belegeringswal (canon: "walled in by Caesar's siege-works"); de ruiter is Vercingetorix die zijn wapens neerlegt. OTHALAN in de hoek = het zegel van de bewakers (canon: "OTHALAN marks the seal"). Dit is zijn baar: hier ligt hij tussen twee oorlogen (voorstel K).
  - *Wie kan het lezen:* Iedereen ziet het; Romeinen herkennen Alesia makkelijk · *Token:* `S7_Obj_J1_Slab`
  - *Extra (clip `s7_trace_alesia_01`, ca. 52 s, optioneel; na History DC 10 (Romeinen) of DC 13 (anderen)):* "Two hundred years ago a Gaulish king named Vercingetorix gathered the tribes against Julius Caesar, and for one summer it seemed that Gaul might hold. At Alesia, Caesar built two rings of walls around the king's hilltop: one to keep the Gauls in, one to keep their rescuers out. A quarter of a million men came to break the siege, and the walls held. When the food ran out and the children starved between the lines, the king rode out alone, laid his weapons at Caesar's feet, and sat down in the dust. Someone carved that moment here, on the stone where he now lies, so that he would never forget it."
- **J2 Six links on the wall** (kol 10, rij 13 (noordwand boven de baar))
  - *Doen:* Bekijken: Insight of History DC 12.
  - *Notes (spelers, EN):* "Six iron links are nailed in a row to the north wall above the bier, at head height, each taken from a different chain. One is as thick as a wrist and pitted with rust; another is as fine as a bracelet; the rest lie somewhere between. Under the last link hangs a knot of old rope, brown and stiff, tied in a loop. The nails are newer than the iron they hold. Touch the links and they swing and tap the stone one after another, like someone counting. They look kept on purpose, and in order."
  - *GM Notes:* Laag 2. Canon: zes jaar in ketenen, Caesars triomftocht, gewurgd in 46 v.Chr. Het touw is de wurging. Geeft een speler de woorden voor zijn laatste minuut (*"Tell me... do the Arverni still light their fires on Gergovia?"*). Geen mechaniek. **Vercingetorix zegt nooit "Gaul", "Gauls" of "Gallic"** (dat zijn Romeinse woorden): hij was koning van de Arverni en versloeg Caesar bij Gergovia. De vertelling mag die woorden wel gebruiken.
  - *Wie kan het lezen:* Iedereen (DC 12) · *Token:* `S7_Obj_J2_Six_Links`
  - *Extra (clip `s7_trace_alesia_02`, ca. 26 s, optioneel; na Insight of History DC 12):* "Vercingetorix was not killed at Alesia. Rome kept him. For six years he lived in chains, and when Caesar finally celebrated his triumph, the king of the Gauls walked behind the chariot through the streets of Rome. Then they strangled him. Six links on a wall. One knot of rope. Someone here remembered all of it."
- **J3 The gold torc** (kol 9, rij 14 (aan het hoofdeinde van de baar))
  - *Doen:* Pakken vóór zijn dood: hij legt zijn hand erop, *"Not yet."* (geen worp, hij geeft het niet). Na zijn dood ligt het in de as.
  - *Notes (spelers, EN):* "At the head of the slab lies a heavy neck-ring of twisted gold, as thick as a thumb, open at the front. Its two ends are shaped like small heads with wide eyes, worn soft by long years against a throat. It is the only clean, bright thing in the hall, and it catches the light of anything you hold near it. It is cold, and very heavy for its size. There is no dust on it, though there is dust on everything else. It looks as if it is waiting for its owner to put it back on."
  - *GM Notes:* Laag 2. Zijn halsring. Schat na zijn dood (75 gp), maar vooral een herinnering voor Ursula's epiloog (zijn vraag over Gergovia). Geen magie.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_J3_Torc`
- **J4 The four fire-bowls (Sun-Path)** (oost kol 13, rij 14; zuid kol 10, rij 15; west kol 7, rij 14; noord kol 10, rij 13)
  - *Doen:* Plan: aansteken in de loop van de zon (oost, zuid, west, noord), 1 actie per schaal. Fout = alles dooft, opnieuw, en wie de laatste schaal aanstak krijgt 2d6 vuur. Bij het vierde vuur is een wapen in de vlam zon-geraakt tot het einde van de sessie.
  - *Notes (spelers, EN):* "Four iron bowls on short legs stand at the four sides of the hall, each about as wide as a shield, packed to the rim with old black pitch that smells of resin and long-cold smoke. Each has a small sun cut into its rim. On the east bowl the sun is half risen; on the south bowl it stands high; on the west bowl it is half set; the north bowl shows only the line where the sun went down. The pitch is dry and brittle. A torch or a spark would catch it."
  - *GM Notes:* Plan (Zonnepad, ongewijzigd). Het zonnetje op de rand is een vierde aanwijzing naast lied, droom en het heiligdom. **Waarom een zonnepuzzel in een oorlogstempel:** de tempel is gebouwd op een ouder heiligdom van de zon (Grannus, Belatucadrus); de oorlogsrune in K is over een ouder zonneteken gehakt, de vier schalen zijn wat er van dat heiligdom over is (Religion/History DC 13 of Tanit). Vercingetorix is een Arverner: alleen de oude zon kan hem laten gaan. **De bijl reinigen:** zodra de vierde schaal goud brandt mag Ursula's grote bijl uit de box in het gouden vuur (één actie; de box gaat open, Ursula gooit nu haar DC 14): de bijl wordt zon-geraakt, de vloek is eruit, de speer ermee slaan raakt automatisch en de bijl blijft heel. In de machine: zon tegen oorlog, het enige dat de regelaar kan stilzetten. Een fakkel, tinderbox of vuurspreuk volstaat (de olie in G ligt achter F en is er pas in het ritueel). De Notes noemen per schaal welke zon erop staat, zodat de volgorde uit het token zelf te halen is.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_J4_Firebowl_E / _S / _W / _N`
- **J5 The warm crack** (kol 12-13, rij 14 (loopt naar het zuiden))
  - *Doen:* Hand erboven: geen worp. Hier hoor en voel je de hartslag het best.
  - *Notes (spelers, EN):* "A crack as wide as two fingers runs across the floor from near the bier towards the south wall, its edges dark and stained. Warm air breathes out of it, slowly, in time with something far below, and it smells of iron and wet earth. Hold your hand over it and your palm comes away damp. Put your ear close and you hear the beat more clearly here than anywhere else in the hall: a heavy, patient thud, then silence. The crack is too narrow to see down, but it leads south, towards the red light."
  - *GM Notes:* Machine: de as van de regelaar naar het hart (voorstel). Gebruik het om de fasen van de hartslag te tonen. Na Vercingetorix' dood wordt de lucht kouder, dan stil (fase 2-3).
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`

**Statisch:** De baar (J1), de schakels (J2), de torc (J3), de vier schalen (J4, licht uit tot aangestoken), de barst (J5), de rode groei noordoost (kol 12, rij 13).

**Beweegt / reageert:** Vercingetorix (`S7_Vercingetorix_Bound`): **staat stil tot iemand bij de baar komt of hem aanspreekt.** Hij houdt niemand tegen die naar M of de oostgang loopt; hij kijkt. Naar O7: *"Not before me."* De hoofdmannen drijven er één keer doorheen (en buigen).

**Schat:** De gouden torc (J3, 75 gp), pas na zijn dood.

**Geheimen en de finale:** Plan: zijn laatste woorden = voordeel op de Bloedstap; het zonnewapen. Zijn dood zet de regelaar stil: hartslag fase 2, de druk bij de klep zakt.

**Gevaar:** Het duel stopt na 3 treffers, 3 rondes of als hij onder 75 HP zakt; hij gebruikt één Dread Spatha per ronde (+9, 1d8+5 slash + 2d8 necrotic), geen Fear Aura. Zijn laatste vraag: *"Tell me... do the Arverni still light their fires on Gergovia?"* (laat een speler eerlijk antwoorden, dan as; wie het hoorde: voordeel op de Bloedstap).

**MapTool:** Token-laag (Hidden tot binnenkomst): `S7_Vercingetorix_Bound` bij de baar (kol 10, rij 14). Object-laag (nog te maken): `S7_Obj_J1_Slab` (kol 10, rij 14), `S7_Obj_J2_Six_Links` (kol 10, rij 13), `S7_Obj_J3_Torc` (kol 9, rij 14), `S7_Obj_J4_Firebowl_E` (kol 13, rij 14), `_S` (kol 10, rij 15), `_W` (kol 7, rij 14), `_N` (kol 10, rij 13), met lichtbron uit tot aangestoken. `S7_Skeleton` ×1d4 alleen bij volledig gevecht (plan).

---

## Caesars alkoof (de gang van J naar de drempel)

**Rol in de machine:** **De laatste bezitter van de speer.** Zijn trots is besmettelijk.

**Type / Beloning / Straf:** rollenspel. **Beloning:** wie met hem praat en zijn grenzen benoemt, krijgt **voordeel op de biecht bij Janus** (stuk 4 van de uitdaging, T). **Straf:** wie hem gelijk geeft of zijn kroon/lauwer aanraakt: **DC 13 Wis of +1 corruptie**. Geen gevecht.

**Read-aloud** (avondboek `#caesar`):

> The last alcove before the red light is the largest, and it is not empty. A man sits in it on a folding ivory chair, the kind a magistrate carries, in a toga with a purple border, a wreath of gold laurel on thin hair. Twenty-three small wounds in the cloth, none of them bleeding. He looks up as if you are late for an appointment. "You came through my province," says Gaius Julius Caesar. "Everyone does, eventually."

**Wat hij zegt (op zijn verleidelijkst):** over de Rubicon (49 v.C.): *"A stream. A man could step over it. They made it a law so they would never have to."* · over pomerium en dictator voor het leven (44 v.C.): *"Six months, they said. As if Rome could be saved by the calendar."* · over de voortekens (Bibulus, 59 v.C.): *"My colleague watched the sky for a year. I watched the Forum. Guess which of us they remember."* · als hij erop wordt gewezen dat hij Pontifex Maximus was: *"Who better to know which gods can be ignored?"* · de waarschuwing: *"A beaten king warned me once, in chains. I did not listen. Then a soothsayer said the Ides. I did not listen. Listen to the old man at the door. I would not. That is why I am sitting here."* Julia Jana en Tanit kennen de grenzen die hij brak; Cicero's *cedant arma togae* is een goed antwoord. Schrappen bij uitloop: alleen de eerste en de laatste regel.

---

## T: The Threshold (the valve)

**Rol in de machine:** **Klep.** Hier gaat de oorlog de machine in; wat erdoor gaat, wordt geteld.

**Waarom hij bestaat:** Plan: de Drempel van Janus. Janus is niet de eigenaar van de tempel; hij staat alleen in de doorgang. Hier hangen ook de kerfstokken van de strijdschaar: elke verkochte zoon geteld vóór hij het hart in ging (canon ch4-print: OTHALAN over elke naam).

**Janus (avondboek scène 6):** Janus wordt altijd eerst aangeroepen, vóór elke andere god; zijn deuren staan open in oorlog en al tweehonderd jaar open. Hij hangt, met twee gezichten, genageld door beide handpalmen aan de twee spectrale bronzen leden van de **Poorten van de Oorlog**, met kettingen van zwaarden om de polsen. Hij is een **bondgenoot, gevangen**; zijn vraag is raad, geen test (*"A door closes from one side. Who will stand on the far side?"*; een eerlijk antwoord = voordeel voor Julia Jana op één ritueelworp). Komen ze via de kloof, dan zien ze eerst het jonge gezicht, dat de naam fluistert.

| # | Stuk (elk één keer) | Hoe | Worp |
|---|---|---|---|
| 1 | De naam | Noem hem **Clusivius**, de Sluiter (de cultus zegt al tweehonderd jaar alleen **Patulcius**, de Opener) | Religion/History DC 15; Julia Jana DC 13 met voordeel; via de kloof: geen worp |
| 2 | De volgorde | Hij moet eerst worden aangeroepen | DC 15 Wis, anders gaat het eerste woord naar de oorlogsgod (mislukking) |
| 3 | De offerande | Spelt-en-zoutkoek, wijn of wierook op de drempel; Tanit's korst brood telt | Religion DC 14 |
| 4 | De biecht | Romes gebroken grenzen benoemen: Rubicon, pomerium, dictator voor het leven, de genegeerde voortekens | History of Persuasion DC 15; **voordeel na Caesars alkoof** |
| 5 | De spijker | Eén legioenspijker eruit trekken | zon-geraakt of radiant (Ursula's gereinigde bijl, Julia): geen worp; of Str DC 16 met een magisch voorwerp |

Een aanbidder gaat erdoor door een wapen te trekken en een druppel bloed op de drempel te laten vallen (elke PC die zo gaat: +1 Spanning); na Vercingetorix' dood laat Janus ze ook zonder bloed door. **De oorlogsgod doet in F zelf het koopje** (geen demon): zie F.

**Plek:** O7 (kol 11.5, rij 16.5) → inham kol 11-13, rij 17-18 → F. De kloof (kol 14, rij 16-18, geen deur) komt op dezelfde plek uit. Janus staat op kol 13, rij 18.

**Spelen:** Spelen (plan-beat) · **Tijd:** 10 min (plan); kerfstokken 1-2 min

**Type / Beloning / Straf:** vaardigheidsuitdaging (Janus bevrijden: **3 successen vóór 2 mislukkingen**) plus rollenspel. **Beloning (bevrijd):** één arm komt los: één keer in het ritueel houdt hij de deur (één mislukte ritueelworp geeft geen Spanning) en hij kan de post van de deurwachter nemen. **Straf:** elke mislukte poging trekt de binding aan: **2d6 necrotic** voor wie sprak en **+1 Spanning**; bij twee mislukkingen blijft Janus genageld (hij helpt toch, maar kan de post niet nemen).

**Read-aloud** (Chris live; id `s7_room_T`):

> Beyond the opening the passage narrows into a short throat of stone. Along its west wall hang dozens of notched sticks on wooden pegs, clicking against each other in a draught that comes from below. Ahead, the stone turns the colour of a coal, and the air tastes of hot iron.

**Objecten:**

- **T1 The tally sticks** (kol 11, rij 17-18 (westwand van de inham))
  - *Doen:* Lezen: History DC 13 (runen) of Thusnelda. Eén speler kan de namen overschrijven of de stokken meenemen (1 actie).
  - *Notes (spelers, EN):* "Dozens of hazel sticks hang on wooden pegs along the west wall, each about as long as a forearm, pale wood gone grey. Each is notched along one edge and cut with a name in runes. Over every name someone has scratched the same small rune, a diamond standing on two splayed legs, quickly, as if they did it many times in a row. In the draught from below the sticks knock together with a hollow, wooden clicking. The pegs are not fixed tight. A stick lifts off easily, and the names could be read, or copied."
  - *GM Notes:* Laag 4. Canon: de hoofdmannen kerfden OTHALAN over elke naam die ze namen. Dit is de meter van de klep. **Finale:** wie de namen bij het altaar hardop leest, krijgt hetzelfde voordeel op de Bloedstap als de biecht (een terugval als de biecht in K mislukte; voordeel stapelt niet). Epiloog: de stokken naar het dorp brengen (Hild, Gerlind) {VH}.
  - *Wie kan het lezen:* History DC 13 of Thusnelda · *Token:* `S7_Obj_T1_Tally_Sticks`
  - *Extra (clip `s7_trace_chieftains_01`, ca. 30 s, optioneel; na History DC 13 (runen) of Thusnelda):* "Last year, two chieftains of the village made a bargain in this hill. They asked for strength. The price was paid in young men: their own warband, one by one, each name notched on a hazel stick and hung here at the threshold, counted like cattle going to market. Over every name, someone cut the same small rune. Home. None of them came home."
  - *Beloning voor wie luistert:* Clue: de namen hardop lezen bij het altaar werkt als terugval voor de biecht.
- **T2 The cleft (no door)** (kol 14, rij 16-18)
  - *Doen:* Erdoor: zachte grendel (zie boven). Geen andere worp.
  - *Notes (spelers, EN):* "East of the hall a raw split in the rock goes down towards the red light, just wide enough for one person to pass sideways. No one cut this: there are no flagstones and no tool marks, only stone pushed apart from below, its broken faces still sharp. Warm air rises out of it, and the rock is warm under your hand, warmer the further down you reach. A dull red glow comes up from the bottom, and the heat presses on your face like the breath of an open oven. You could climb down it, carefully."
  - *GM Notes:* De kloof heeft geen deur (Chris). Ze komt uit bij Janus' tweede gezicht: niemand slaat hem over. In de machine: een barst die de druk van het hart zelf maakte {VH}.
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`
  - *Extra (clip `s7_trace_cleft_01`, ca. 22 s, optioneel; open: iedereen kan hem aanklikken):* "No hand cut this passage. The rock was pushed apart from below, slowly, over many years, by something that wanted to reach the hall above. There are no flagstones here, no torches, no marks. Only the warm breath of the hill, coming up out of the dark."

**Statisch:** De kerfstokken (T1), de kloof (T2).

**Beweegt / reageert:** Janus (`S7_Janus_(Threshold_Vision)`): Hidden tot fase 3, dan zichtbaar op kol 13, rij 18. De Aderloper kan hier in fase 3 aankomen.

**Schat:** Geen (de stokken hebben geen geldwaarde).

**Geheimen en de finale:** Janus bevrijd: één keer houdt hij de deur en hij kan de post van de deurwachter nemen. Zijn vraag: voordeel voor Julia Jana. T1: terugval-voordeel op de Bloedstap.

**Gevaar:** De zachte grendel vóór Vercingetorix: DC 15 Wis, en 2d6 vuur per beurt in F (zie "De zachte grendel"). Mislukte Janus-poging: 2d6 necrotic en +1 Spanning.

**MapTool:** Token-laag, Hidden tot fase 3: `S7_Janus_(Threshold_Vision)` op kol 13, rij 18 (de save heeft al een Janus-token: één is genoeg). Object-laag (nog te maken): `S7_Obj_T1_Tally_Sticks` (kol 11, rij 17), `S7_Obj_T2_Cleft` (kol 14, rij 17). Licht: rood, sterker per fase.

---

## F: The Altar of Mars (the heart)

**Rol in de machine:** **Hart en aambeeld.** Hier komt alles samen; hier wordt de god gevoed, en hier kan hij gebonden worden.

**Waarom hij bestaat:** Plan: de finale. Elke laag bouwde hier mee: het altaar dat nu een aambeeld is (oud), de vier Romeinse winches van Caesars ingenieurs (de rem, canon ch5), de kristalster van de cultus, en de Latijnse letters bovenop. De zetel is van de bewakers: iemand hield hem al eens dicht (canon: "the unmaking ritual takes what the original binding took").

**Plek:** Kol 11-17, rij 19-25 (+ inham kol 11-13, rij 17-18). Pilaren: kol 12, rij 20 · kol 15, rij 20 · kol 12, rij 23 · kol 15, rij 23. Altaar kol 13-14, rij 21-22. Openingen: inham/kloof (noord), O8 (west, naar G), zuidwesthoek naar gang C (kol 10, rij 25), zuidoosthoek naar E (kol 16-17, rij 24).

**Spelen:** Spelen (finale, plan) · **Tijd:** 45 min (plan)

**Type / Beloning / Straf:** gevecht plus vaardigheidsuitdaging onder vuur (het ritueel). **Beloning:** de speer breekt; de graad hangt af van de Spanning en van het pad (aambeeld of ploeg). **Straf:** elke mislukte ritueelworp **+1 Spanning**, en de oorlogsgod en zijn twee schaduwwolven slaan. Geen extra monsters.

**Read-aloud** (Chris live; id `s7_room_F`):

> The god's room is a hoard. Every wall is stacked with what he has taken, layer on layer like the cut side of a quarry: flint and bone at the bottom, then bronze shields, then the eagles of lost legions, then gold that still smells of Carthage, then cheap tally sticks. All of it shines, and all of it is a little too pale, like breath on a cold window. The floor is alive: a carpet of dark red growth, warm, pulsing slowly. Four great winches stand at the foot of four pillars, their chains running in to the open centre of the room and lying slack on the growth. And off to one side, in a drift of dead grain, stands an anvil the size of an ox, black and solid and very real. On the far side, a chair of black iron with four iron arms, open, waiting. Somewhere under all of it, red light, coming up through the cracks in the floor.

**Objecten:**

- **F1 The rim of names** (de rand van het aambeeld, uit het midden geschoven; kol 13-14, rij 21-22)
  - *Doen:* Lezen: Latijn zonder worp; de lagen eronder: Religion of History DC 13.
  - *Notes (spelers, EN):* "Off to one side of the room, in a drift of dead grain, stands an anvil the size of an ox, black and solid. Unlike almost everything else in this room, your hand does not pass through it: it is cold, heavy and real. Around its rim, words are cut over words. On top, fresh and sharp, the Latin of Rome: TO MARS, A VOW PAID, WILLINGLY AND RIGHTLY. Under the Latin, runes; under the runes, older letters still, Greek in shape. Each layer was cut by a different hand, in a different alphabet. The Latin you can read where you stand."
  - *GM Notes:* Laag 5 bovenop alles: de samenvatting van het spoor. De Latijnse formule (votum solvit libens merito) is gewoon Romeins. Religion DC 13: het is één god met veel namen (canon). Wie hem bij het ritueel met een oudere naam aanspreekt, krijgt een reactie van Mars, geen mechaniek: *"That name. No one has fed that name in a long time."* {VH}
  - *Wie kan het lezen:* Latijn: iedereen; lagen: DC 13 · *Token:* `S7_Obj_F1_Altar_Rim`
  - *Extra (clip `s7_trace_mars_01`, ca. 30 s, optioneel; na Religion of History DC 13):* "Around the altar the names are cut one over another. At the bottom, letters shaped like Greek. Over them, the runes of the forest tribes. On top, fresh and sharp, the Latin of Rome: to Mars, a vow paid, gladly and deservedly. Different peoples, different alphabets, different names for the same hunger. None of them ever met. All of them fed the same fire."
- **F2 The four winches** (bij de vier pilaren (zie plek))
  - *Doen:* Stap 1 (kettingen): 1 actie per winch, **DC 13** Athletics of tools; de kettingen lopen naar **de oorlogsgod zelf** in het midden (hij staat geketend op open grond). Sparta-alkoof gezien: voordeel op de eerste winch. Bekijken: Rivia of smith's tools, geen worp: één pal zit vast door roest, **olie uit G** = voordeel op die winch.
  - *Notes (spelers, EN):* "Four iron winches stand at the foot of the four pillars, each as high as a man's chest, with a heavy crank on one side. They are older than anything else in the room that is made of iron, stiff with rust, but whole. Each is stamped with Roman workshop marks too worn to read, and a small charging bull. From each drum a great chain runs in across the living floor towards the open middle of the room. The iron is cold under your hand, though the floor around it is warm. The cranks look as if they could still be turned, with effort."
  - *GM Notes:* Laag 3. Canon (`chapter05_print.html`): Caesars ingenieurs smeedden ze "to bind a god". De stier is een {VH} (embleem van Caesars legioenen). De rem van de machine. Mechaniek: plan, ongewijzigd; de vastzittende pal is alleen een reden om G te gebruiken. Het is dezelfde winch als Rivia's gebarsten pal (avondboek, fragment R-2).
  - *Wie kan het lezen:* Iedereen; Rivia ziet de pal · *Token:* `S7_Caesar_Chain_Winch ×4 (bestaat)`
  - *Extra (clip `s7_trace_caesar_01`, ca. 29 s, optioneel; open: iedereen kan hem aanklikken):* "When Caesar's engineers came to this hill, they did not come to worship. They came to build a brake. Four iron winches, forged by the same kind of men who walled in Alesia, set beside four pillars, with chains strong enough to hold a god still. The iron is old now, and stiff with rust. But Roman work was made to last."
  - *Beloning voor wie luistert:* Hint voor Rivia: één pal zit vast; olie uit G helpt.
- **F3 The iron seat** (kol 13-14, rij 20 (noordkant van het altaar, tussen de noordelijke pilaren))
  - *Doen:* **De post van de deurwachter** (de ijzeren zetel): wie hem neemt kiest zelf (Janus als hij bevrijd is, Thusnelda, of een PC naar vrije keuze); actie, geen worp; de armen sluiten. Gecharmd, Suggestion, een dier of een Polymorph-gedaante: *"The arms do not close."* Bekijken: geen worp.
  - *Notes (spelers, EN):* "On the far side of the room, between the two northern pillars, stands a chair of black iron with four iron arms, standing open. It faces in towards the open middle of the room, where the chains run. It is plain, with no ornament at all. The arms are worn smooth on their inner edges. Under one of them someone has scratched short marks into the iron, hundreds of them, in neat rows, the way a prisoner counts days. There is room in it for one person, and the open arms look as if they are waiting for someone to sit down."
  - *GM Notes:* Plan (Julia Jana's visioen). De streepjes: iemand hield de deur al eens dicht (canon: de oorspronkelijke binding kostte iemands rust). Wie zat er? Niet invullen. Laat de spelers het zien vóór ze kiezen wie gaat zitten.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_F3_Iron_Seat (nog te maken)`
  - *Extra (clip `s7_trace_keepers_01`, ca. 49 s, optioneel; open: iedereen kan hem aanklikken):* "Before the chieftains, before the cult, there were keepers. They sealed the spear with the house-rune and made sure the war could not wake. But a seal is not enough for a god. Somebody has to hold the door. Someone sat in this iron seat once, with its four arms closed around them, and held it shut while the others worked, for days beyond counting. You can still see the marks, row on row, scratched into the arm with a fingernail. The seat does not hurt. It only holds you, as long as you are willing to stay. Whoever it was, nobody wrote down their name."
  - *Beloning voor wie luistert:* Clue: de zetel houdt zolang iemand blijft zitten, en kost tijd (past bij het plan).
- **F4 The chain-ring** (kol 15, rij 22 (oostkant van het altaar))
  - *Doen:* Bekijken: geen worp.
  - *Notes (spelers, EN):* "An iron ring as thick as a forearm is set into the floor east of the anvil, its base sunk deep in the stone beneath the red growth. A single broken link still hangs from it, bent open as if something pulled until the iron gave. The torn ends of the link are sharp under your thumb, though the rest of the ring is dark with age. The growth has crept up around the base of the ring but not over it. Whatever was held here pulled hard, and pulled towards the middle of the room."
  - *GM Notes:* Op de kaart getekend. Een van de ringen waar de kettingen naartoe lopen (ch5-print). Toont dat de rem al eens gebroken is. Sfeer.
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`

**Statisch:** Altaar met rand (F1), winches (F2), zetel (F3), ring (F4), de pilaren, de rode groei zuid (kol 13-15, rij 25), een kapotte kruk (kol 12, rij 25).

**Beweegt / reageert:** De oorlogsgod (token Mars) met **twee schaduwwolven** (deel van zijn statblok: ze doen zijn legendary actions, Bite met DC 15 Str of prone), Thusnelda als hij mee is, de Wight-generaal alleen als gespaard. Geen glabrezu, geen yochlol: de oorlogsgod doet het koopje zelf.

**Schat:** Geen. (De speer breekt hier.)

**Het hoard (spectraal, behalve aambeeld, ploeg en speer):** dode graankorrels rond het aambeeld (hij was ooit een god van akkers; ploeg-pad) · een smidse (de speerpunt werd elk tijdperk opnieuw gesmeed; de speer kan gestript worden) · halve muren (oorlog bouwt alleen om te breken) · de **ancilia** (twaalf heilige schilden, elf kopieën: alleen aambeeld, ploeg en speer zijn echt) · de wolvin · de specht · **termini**, grensstenen (een grens trekken = ploeg-pad) · een reliëf van het **suovetaurilia** (een kring om de akkers) · **de roestige ploegschaar** tussen de buit (Romulus' bronzen ploegschaar, door Brennus in 390 v.C. meegenomen; Investigation/Perception DC 13, of automatisch na galerij-alkoof 7) · de levende vloer (een jaar bloed uit de pomp; eronder gewone aarde).

**De stappen (één stap per ronde; kettingen altijd eerst):** (1) **Kettingen:** DC 13, bij 4/4 gaat de oorlogsgod naar fase 2. (2) **Bloed:** 1 actie binnen 5 ft van **het aambeeld**, het bindwoord achterstevoren, **DC 16** Religion, Arcana of Performance (was 14); voordeel (stapelt niet) voor wie Vercingetorix' woorden of de biecht hoorde of Janus' voordeel heeft; **+2** met het amberen OTHALAN-teken. (3) **De deur:** iemand neemt de post, en daarna **het aambeeld-pad** (de speer op het aambeeld slaan: AC 10 met een magisch, zon-geraakt of spreuk-wapen, of DC 15 Str; Ursula's gereinigde bijl raakt automatisch en blijft heel) **of het verborgen ploeg-pad** (Rivia strippen tot de obsidiaanpunt, smith's/tinker's DC 14; de punt in Romulus' ploegschaar zetten; iedereen trekt, groepsworp Athletics DC 13; leidt naar het schone einde; niet aansturen). De kettingen houden omdat elke winch-ketting uit een gebroken eed of verdrag is gesmeed.

**Geheimen en de finale:** Hier landen alle sabotage-effecten en voordelen (zie tabellen).

**Gevaar:** Vóór Vercingetorix: 2d6 vuur per beurt (zachte grendel). Daarna: het plan.

**MapTool:** Plan: `S7_Mars` (in de vertelling: de oorlogsgod; de schaduwwolven zijn geen tokens), `S7_Caesar_Chain_Winch` ×4 (kol 12, rij 20 · kol 15, rij 20 · kol 12, rij 23 · kol 15, rij 23), `S7_Thusnelda`, `S7_Wight_General_(Centurion_Cameo)`, `Spear_of_Mars`. Object-laag (nog te maken): `S7_Obj_F1_Altar_Rim` (kol 13, rij 21), `S7_Obj_F3_Iron_Seat` (kol 13, rij 20). Licht: rood op het altaar.

---

# Zijkamers (noord en oost, vóór de finale) en G (tijdens de finale)

## G: The Keepers' Store

**Rol in de machine:** **Gereedschapskamer van de rem.** Wat je nodig hebt om de winches te bedienen; de cultus stapelde er zijn buit bovenop.

**Waarom hij bestaat:** Chris: G grenst direct aan F en is de voorraadkamer van het ritueel; spelers rennen erin en eruit tijdens de finale. **[voorstel, check met GM]**: de bewakers die de speer verzegelden lieten hier hun gereedschap achter (OTHALAN op de kist); de hoofdmannen gebruikten de kamer later als opslag.

**Plek:** Kol 5-10, rij 19-21. Enige opening: O8 (kol 10.9, rij 21.3) naar F. Vanaf de zuidwestelijke pilaar van F is het 2-3 vakken.

**Spelen:** Spelen tijdens de finale (pak-en-ren) · **Tijd:** 1 actie per greep

**Type / Beloning / Straf:** pak-en-ren tijdens de finale. **Beloning:** slinger (voordeel op één winch), olie, zalf. **Straf:** de kist is van de god: wie neemt zonder te groeten, **DC 12 Wis of +1 corruptie**.

**Read-aloud** (Chris live; id `s7_room_G`):

> A long low storeroom, cooler than the hall beside it. Crates have been broken open and left, a table is spread with wax tablets and candle-ends, and against the north wall stands one strong iron-bound chest that nobody broke. It smells of lamp oil, old linen and rust.

**Objecten:**

- **G1 The iron-bound chest** (kol 7, rij 19)
  - *Doen:* Openen: niet op slot (de bewakers wilden dat het gebruikt werd). 1 actie per greep: **slinger** (voordeel op één winch-worp, 1×), **olie** (2 kruiken: de pilaar in I of de aderknoop verbranden, of voordeel op de winch met de vastzittende pal), **linnen en zalf** (2 doses, elk als potion of healing, 2d4+2).
  - *Notes (spelers, EN):* "Against the north wall stands an old chest bound in iron, about as long as a man's arm and knee-high, the one thing in this room that nobody broke. Its lid is cut with a rune, a diamond standing on two splayed legs. It is not locked; the hasp hangs open. Inside, packed in clean straw, lie a spare iron crank handle, two sealed jars of oil, rolls of clean linen and a pot of salve that smells of honey and wine. Everything is laid in neatly, as if packed by someone who expected it to be used. The lid lifts easily."
  - *GM Notes:* [voorstel, check met GM] Het gereedschap van de bewakers. Alles haakt in op het plan: winches (DC 13), de pomp (I), genezing. Geen nieuwe regels, alleen middelen. In de finale: één speler rent erheen (O8), pakt één ding (1 actie), rent terug.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_G1_Keepers_Chest`
  - *Extra (clip `s7_trace_keepers_02`, ca. 34 s, optioneel; open: iedereen kan hem aanklikken):* "The keepers who sealed this place knew that one day someone would have to bind the god again. So they left tools, not treasure: a spare iron crank shaped for the winches next door, sealed jars of oil against the rust, clean linen, honey salve for torn hands. The chest is not locked. It was never meant to be. It was meant to be found by the people who came to finish the work."
  - *Beloning voor wie luistert:* Clue: de slinger past op de winches; olie helpt tegen de vastzittende pal.
- **G2 The broken crates (cult loot)** (kol 9-10, rij 19-20)
  - *Doen:* Doorzoeken: Investigation DC 10, of 1 minuut zonder worp.
  - *Notes (spelers, EN):* "Three or four wooden crates lie broken open near the doorway, their lids split and thrown aside. Straw spills across the floor, damp and grey, smelling of mice and mould. In the mess lie a few things the looters missed: a small leather bag that clinks when you nudge it, and a twisted silver neck-ring half buried in the straw. The splinters are old; whoever broke these did it long ago and in a hurry. A proper search through the straw might turn up whatever else is left."
  - *GM Notes:* De oude buit uit de ch4-prep (stond bij de schedelmond, plan zet hem hier): **32 denarii** en **een zilveren torques (25 gp)**. Geen verhaalwaarde behalve: de cultus plunderde ook zijn eigen dorp.
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`
- **G3 The tablets on the table** (kol 6-7, rij 21)
  - *Doen:* Lezen: Latijn zonder worp.
  - *Notes (spelers, EN):* "A plain wooden table is spread with wax tablets and stubs of tallow candle. The tablets are in plain Latin, a storeman's list in a neat hand: oil, so many jars; chain, so many feet; salt; linen. The wax is soft and still holds every stroke. The last line is different: runes, cut deep and crooked, in a hurry, as if the writer was frightened or angry. The candles have burned down to nothing and left the table smelling of fat. The Latin you can read where you stand."
  - *GM Notes:* Laag 4: de cultus kocht Romeinse spullen (via het zilver uit N). De runenregel (History DC 13): "the iron must not be touched". [voorstel, check met GM] De hoofdmannen wisten dat de winches de rem waren en lieten ze liggen.
  - *Wie kan het lezen:* Latijn: iedereen; runen DC 13 · *Token:* `S7_Obj_G3_Tablets`
  - *Extra (clip `s7_trace_storeman_01`, ca. 21 s, optioneel; na History DC 13 (runen)):* "A storeman's list in plain Latin: oil, so many jars; chain, so many feet; salt; linen. Under it, cut in a hurry in runes, one more line. It says: the iron must not be touched. Even the chieftains were afraid of what the winches were for."
  - *Beloning voor wie luistert:* Vertaalt de runenregel zonder worp.

**Statisch:** Alles: kist, kratten, tafels, de rode groei (kol 10, rij 19).

**Beweegt / reageert:** Niets.

**Schat:** 32 denarii, zilveren torques (25 gp); slinger, 2× olie, linnen + zalf (2 doses).

**Geheimen en de finale:** Slinger = voordeel op één winch. Olie = brandstof voor sabotage (I, aderknoop) of voordeel op de vastzittende winch. Zalf = 2 genezingen.

**Gevaar:** Wie uit de kist neemt zonder te groeten: DC 12 Wis of +1 corruptie.

**MapTool:** Object-laag (nog te maken): `S7_Obj_G1_Keepers_Chest` (kol 7, rij 19), `S7_Obj_G3_Tablets` (kol 6, rij 21). Fog: dicht tot de finale (bereikbaar alleen via F).

---

## I: The Blood-Growth (the pump)

**Rol in de machine:** **Pomp.** De pilaar van vlees duwt het bloed uit het reservoir door de aders naar het hart. Al een jaar pompt de groei het bloed van de geofferde strijdschaar uit de veenput naar F. Een levend ding met één taak: geen yochlol (geschrapt, 12 dec).

**Waarom hij bestaat:** Plan: de Bloedgroei. Gebouwd door de hoofdmannen (laag 4). Iris' visioen (de fakkel op de pilaar) vervalt zondag; haar pomp-moment gaat naar **Rivia**. Regel Chris: geen gevecht.

**Plek:** Kol 19-27, rij 15-17 en kol 21-27, rij 13-14. Pilaar kol 24, rij 15. Aderknoop aan de westkant, kol 19-20, rij 15-17. Bereikbaar via de oostgang (O6).

**Spelen:** Optioneel, 1 speler · **Tijd:** 1-2 min (één actie)

**Type / Beloning / Straf:** vaardigheidsmoment (verkenning en natuur). **Beloning:** de pomp staat stil zonder vuur: **−1 Spanning** (telt als sabotage, zelfde plafond). **Straf (mislukt):** de groei slaat uit: **DC 13 Con of poisoned tot de volgende short rest** (of, naar keuze van de speler, +1 corruptie). Geen gevecht, geen yochlol.

**Read-aloud** (Chris live; id `s7_room_I`):

> The walls stop being stone. Dark red growth, wet-looking and veined, covers them like ivy on a ruin, and swells into clusters of glossy sacs in three corners of the room. In the middle a single pillar rises, smooth and dark, and every few heartbeats the whole room pulls tight, and the veins in the floor run red towards the west. It is not attacking you. It is working.

**Objecten:**

- **I1 The pillar** (kol 24, rij 15)
  - *Doen:* **De pomp stilzetten:** Rivia ziet dat het een machine van vlees is (kleppen, een slag, een terugloop): **Investigation DC 14** (of tinker's tools) vindt de klep en zet hem dicht. Een ander: **Nature of Medicine DC 14** (de groei kalmeren, zoals je een dier kalmeert); Julia's Twilight-licht geeft voordeel. Gelukt: **−1 Spanning**. Mislukt: DC 13 Con of poisoned tot de volgende short rest (of +1 corruptie). **Of met vuur:** één actie met vuur of radiant op de pilaar: hij brandt weg, geen worp, ook −1 Spanning; wie binnen 10 ft staat: DC 13 Con of poisoned (de rook).
  - *Notes (spelers, EN):* "A pillar of dark, smooth flesh as thick as an old oak rises from floor to ceiling in the middle of the room. It is warm to stand near, like standing beside a large animal, and it smells of copper and wet earth. Every few heartbeats it pulls tight, in time with the beat below, and the veins in the floor swell and run red away from it, west. Its surface ripples and folds as it works. It does not turn towards you or notice you at all. It is close enough to touch."
  - *GM Notes:* Plan, versimpeld (regel Chris): **één keuze, één actie.** Het is **Rivia's moment** (Iris' moment, zondag naar Rivia). Stilgezet of verbrand: de Aderloper verschrompelt en de pomp voedt F niet meer; geen gevecht en geen yochlol. Gelukt voorlezen: *"The next beat comes, and the room tries to pull tight, and can't. The veins in the floor go slack and pale. Somewhere to the west, far off, something that was being fed is not being fed anymore."*
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_I1_Pillar`
  - *Extra (clip `s7_trace_pump_01`, ca. 38 s, optioneel; alleen Iris (haar visioen); vervallen zondag):* "The chieftains did not build this pillar of stone. They grew it. Fed on what was taken from the sons in the rooms to the north, it swells and pulls tight in time with the beat below, pushing blood along the veins towards the altar. It is a machine made of flesh: a valve, a beat, a return. Find the valve, and the pump stands still."
  - *Beloning voor wie luistert:* Clue: de pomp heeft een klep (Rivia, Investigation DC 14); het Iris-moment vervalt zondag.
- **I2 The bronze dish** (kol 25, rij 14 (tussen de zakken, noordoost))
  - *Doen:* Pakken: 1 actie, DC 12 Con of 1 minuut vergiftigd (de zakken spuiten).
  - *Notes (spelers, EN):* "Among the sacs in the north-east corner lies a shallow bronze dish with a short handle, about the width of two hands, the kind Romans pour offerings from. It is crusted black inside and out with something that dried long ago and flakes at a touch. Underneath, a maker's name is stamped in Latin, still sharp under the crust. The sacs around it are taut and glistening, pressed close against the dish on every side, and they shift slightly with every beat. It smells of old blood and sour wine. Reaching it means reaching in among the sacs."
  - *GM Notes:* Laag 4/5: een Romeinse offerschaal (patera) waarmee de cultus de pilaar voerde. Schat 10 gp. Bewijs voor de epiloog dat Romeinse spullen hier gebruikt werden.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_I2_Patera`
  - *Extra (clip `s7_trace_patera_01`, ca. 20 s, optioneel; open: iedereen kan hem aanklikken):* "A Roman offering dish, the kind a priest in any town of the empire uses to pour wine for the gods. Someone carried it a long way north to pour something else onto this pillar. The maker's stamp is still sharp under the crust."
- **I3 The vein-knot** (kol 19-20, rij 15-17 (westkant van I, waar de oostgang binnenkomt))
  - *Doen:* **Sabotage:** doorhakken of verbranden (zie tabel). Vuur = automatisch; anders slashing + Athletics DC 13, mislukt = 1d6 gif en opnieuw mag.
  - *Notes (spelers, EN):* "Where the passage opens into this room, every vein on the walls and floor twists together into one thick knot as wide as a man, ropy and dark red, wet to the touch. It pulses hard with every beat, and you feel the floor shiver under your boots. From the knot a single dark cord, as thick as your arm, runs west under the floor towards the hall. The knot is warmer than the room and smells of iron. It looks tough, like old roots, but it is flesh. Everything that flows out of this room flows through this one place."
  - *GM Notes:* [voorstel, check met GM] Op de kaart zie je de aders hier samenkomen. Doorhakken = Mars heeft in de eerste fase van het ritueel 1 legendary action in plaats van 2.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_I3_Vein_Knot`

**Statisch:** Pilaar (I1), schaal (I2), aderknoop (I3), de drie clusters zakken (kol 21-22, rij 13-14 · kol 26-27, rij 13-14 · kol 25-27, rij 16-17).

**Beweegt / reageert:** De Aderloper start hier (kol 24, rij 16) in fase 1. De pomp zelf beweegt niet.

**Schat:** Bronzen offerschaal (10 gp).

**Geheimen en de finale:** Pomp stilgezet of pilaar verbrand: −1 Spanning, geen Aderloper. Aderknoop: Mars 1 legendary action in fase 1.

**Gevaar:** De pomp mislukt (DC 13 Con of poisoned tot short rest) of de rook (DC 13 Con). De zakken: DC 12 Con (DC 14 met de box in de kamer) of vergiftigd 1 minuut bij aanraken.

**MapTool:** Token-laag, Hidden: geen yochlol-token meer; Aderloper (nog te maken; tijdelijk elk klein token, kol 24, rij 16). Object-laag (nog te maken): `S7_Obj_I1_Pillar` (kol 24, rij 15), `S7_Obj_I2_Patera` (kol 25, rij 14), `S7_Obj_I3_Vein_Knot` (kol 19, rij 16). Licht: rood, pulserend.

---

## H: The Brood-Room (the reservoir)

**Rol in de machine:** **Reservoir.** Hier wordt het bloed bewaard in zakken, tot het hart erom vraagt.

**Waarom hij bestaat:** Op de kaart: een kamer vol rode broedzakken en één cocon met een gezicht. Laag 4 (hoofdmannen). Hier hangt wat het bloed van de zonen werd.

**Plek:** Kol 18-23, rij 19-22. Geen opening naar F (muur kol 18 dicht, controleren). Ingang: kleine gang kol 19, rij 16-18, vanuit de oostgang.

**Spelen:** Optioneel, 1-2 spelers · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning met een kleine val. **Beloning:** sabotage H: **−1 Spanning** (vuur, of 2 spelers Athletics DC 13). **Straf:** daarna **DC 12 Con of poisoned tot een short rest**.

**Read-aloud** (Chris live; id `s7_room_H`):

> A low room so crowded with red sacs that you have to turn sideways. They are warm, and they move very slightly, all together, with the beat. Against the west wall one of them has grown around a man: you can see the shape of his face pressed into it from the inside, calm, as if asleep.

**Objecten:**

- **H1 The great cluster** (kol 22-23, rij 19-22 (oostwand))
  - *Doen:* **Sabotage:** verbranden (1 speler met vuur, 1 actie) of leegsteken (2 spelers, één Athletics DC 13). Wie het doet: DC 12 Con of vergiftigd 1 minuut.
  - *Notes (spelers, EN):* "The biggest cluster fills the east end of the room, sac on sac from floor to ceiling, so many that you cannot see the wall behind them. Each sac is as big as a wineskin, taut, and glows faintly red from inside, brighter with every beat. They are warm and give slightly under a fingertip, like a full bladder. The air here is thick and sweet and makes your eyes water. At the bottom a thick vein runs out of the cluster, under the wall, south towards the heart of the hill. The sacs look as if a blade would split them, and as if they would burn like fat."
  - *GM Notes:* [voorstel, check met GM] Het reservoir. Kapot = **−1 Spanning** aan het begin van het ritueel (plafond: samen met M hooguit −2).
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_H1_Reservoir`
  - *Extra (clip `s7_trace_reservoir_01`, ca. 27 s, optioneel; open: iedereen kan hem aanklikken):* "The sacs are full. Each one holds what the hill drew out of a man who was tested in the room to the north and did not come back. Here it is kept warm and waiting, like grain in a barn before winter, until the altar calls for it. Empty the barn, and the winter will be hungry."
  - *Beloning voor wie luistert:* Hint op de sabotage (reservoir leeg = minder Spanning).
- **H2 The man in the sac** (kol 18, rij 22 (westwand))
  - *Doen:* Bekijken: geen worp. Opensnijden: 1 actie, DC 12 Con (gif). Binnenin: hij is dood, al lang; om zijn hals een bronzen plaatje.
  - *Notes (spelers, EN):* "Against the west wall one sac has grown around a man. Through its thin, cloudy skin you can see him clearly: a grown man, long dead, his face pressed calm against the inside as if asleep. He wears the remains of a Roman auxiliary's tunic, faded and stained. Something small and bronze glints at his throat, on a leather thong. The sac is warm, and it moves a little with the beat, as if he were still breathing. The skin looks thin enough to open with a knife."
  - *GM Notes:* [voorstel, check met GM] Een bronzen ontslagdiploma van een hulptroeper: na 25 jaar dienst Romeins burger. Een Germaan uit het dorp die voor Rome diende, thuiskwam en door de cultus werd genomen. Rome tegen de stammen, in één man. Naam: Chris kiest (bijv. een neef van Eburwin, die ook ex-auxiliair is). Epiloog: terugbrengen naar het dorp; of naar Corvinus. Past bij het burgerschap van de PC's.
  - *Wie kan het lezen:* Latijn: iedereen · *Token:* `S7_Obj_H2_Diploma`
  - *Extra (clip `s7_trace_auxiliary_01`, ca. 32 s, optioneel; open: iedereen kan hem aanklikken):* "For two hundred years, men of the tribes have served in Rome's auxiliary cohorts. After twenty-five years they were given a small folded plate of bronze: proof that they were now citizens of Rome, with the right to marry and own land. Some carried it home to the very villages Rome once fought. This one came home and wore it round his neck, and the hill took him anyway."

**Statisch:** De zakken, de cocon (H2), een klein kistje (kol 20, rij 22, leeg), botten (kol 19, rij 20).

**Beweegt / reageert:** Niets (de zakken ademen mee met de hartslag, maar lopen niet).

**Schat:** Het bronzen diploma (H2, verhaal, geen geldwaarde).

**Geheimen en de finale:** Reservoir kapot: −1 Spanning.

**Gevaar:** Gif uit de zakken: DC 12 Con (DC 14 met de box in de kamer) of vergiftigd 1 minuut.

**MapTool:** Object-laag (nog te maken): `S7_Obj_H1_Reservoir` (kol 22, rij 20), `S7_Obj_H2_Diploma` (kol 18, rij 22). Fog: dicht tot ze erin lopen.

---

## M: The Testing-Room

**Rol in de machine:** **Bereiding van de brandstof.** Hier werden de zonen van de strijdschaar "getest" voor ze naar het veen gingen.

**Waarom hij bestaat:** Canon: de hoofdmannen namen hun strijdschaar man voor man de veenput in (biecht, ch4-print); de verdronken mannen in het Farbog waren hun "tests"; verraders en lafaards werden onder een horde in het veen gedrukt (ch4-card). De hoofdmannen verdraaiden die oude rite. Laag 4.

**Plek:** Kol 9-13, rij 5-11. Openingen: O4 (kol 13.5, rij 12.5, naar J), O3 (kol 14.5, rij 11.4, naar L), en een open boog in de oostmuur op kol 14, rij 7 naar de noordgang (op de kaart geen muurstenen tussen twee pilaren; controleren).

**Spelen:** Vertellen + 1 object · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning met een kleine val. **Beloning:** M2 eedketting kapot: **−1 Spanning** (Athletics DC 12 / tools DC 10). **Straf:** de ketting slaat terug: **DC 12 Dex of 2d6**.

**Read-aloud** (Chris live; id `s7_room_M`):

> A big square room full of the wrong kind of furniture: a tilted board studded with spikes, a cart-wheel against the wall, iron cages, a pair of wooden stocks. In the middle, a round stone basin full of black water that smells of the Farbog, with a wicker hurdle lying beside it. On the long table by the south wall an iron chain is laid out like a necklace, and every link holds a ring.

**Objecten:**

- **M1 The basin and the hurdle** (kol 11, rij 8 (bekken); kol 11, rij 9 (horde))
  - *Doen:* Bekijken: geen worp. Religion of History DC 12: de rite herkennen.
  - *Notes (spelers, EN):* "In the middle of the room stands a round stone basin, wide enough for a man to kneel in and waist-deep, full of black water. Up close the water is peat-brown and cold, and it smells of the bog: rot, moss and iron. Beside it on the floor lies a wicker hurdle, a flat woven panel the size of a door, with leather straps at its corners, made to hold someone down. The straps are cracked and dark with water. Nothing floats on the surface, and you cannot see the bottom. The basin is still full, as if it is waiting."
  - *GM Notes:* Laag 4. Canon: verraders en lafaards werden onder een horde in het veen gedrukt; de hoofdmannen maakten daar een test van. Het zwarte water is Farbog-water. Geen mechaniek; het vertelt wat er met de zonen gebeurde.
  - *Wie kan het lezen:* Iedereen (DC 12 voor de rite) · *Token:* `S7_Obj_M1_Basin`
  - *Extra (clip `s7_trace_chieftains_02`, ca. 31 s, optioneel; na Religion of History DC 12):* "The tribes had an old law: a traitor or a coward was pressed down into the bog under a wicker hurdle, so that the shame would sink with him. It was justice, as they understood it. In this room, that law was turned into something else. The basin holds bog water. The hurdle has straps. Here the warband's sons were tested, and the test had only one ending."
- **M2 The oath-chain** (kol 11-12, rij 11 (lange tafel, zuidwand))
  - *Doen:* **Sabotage:** doorknippen of breken (Athletics DC 12, of smith's/thieves' tools DC 10). Bekijken: Insight DC 10.
  - *Notes (spelers, EN):* "An iron chain lies along the length of the table by the south wall, laid out like a necklace. On every link hangs a plain iron ring, no wider than a finger, worn smooth on the inside where it sat against skin. There are dozens of them, more than you want to count, and none of them has been taken off the chain. The chain is cold and heavy and lies in a careful line, as if someone arranged it. The links are old iron, and not thick. They look as if they could be cut, or broken."
  - *GM Notes:* [voorstel, check met GM] Iets als de ijzeren ring die jonge krijgers bij sommige Germaanse stammen droegen tot hun eerste daad (naar Tacitus). Hier: de geloften van de zonen, aan elkaar geketend als brandstof. Doorgeknipt = **−1 Spanning** aan het begin van het ritueel (plafond met H: −2). Iris' "truth, not blood": wie de ringen telt, telt de zonen.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_M2_Oath_Chain`
  - *Extra (clip `s7_trace_chieftains_03`, ca. 31 s, optioneel; open: iedereen kan hem aanklikken):* "Among some of the tribes, a young warrior wore a plain iron ring until he had earned the right to take it off by his first deed in battle. Dozens of such rings hang on this chain. Every one was a promise of a life still to be lived. None of them was ever removed. The god does not want deeds. He wants promises he can keep."
  - *Beloning voor wie luistert:* Hint op de sabotage (de ketting doorknippen).
- **M3 The spiked board** (kol 12-13, rij 6-7)
  - *Doen:* Bekijken: Medicine DC 10.
  - *Notes (spelers, EN):* "A board as tall as a man leans back against the wall, its face studded with iron spikes as long as a finger. Leather straps for wrists and ankles hang at the corners and in the middle. The straps are buckled short, shorter than you would expect. The spike points are dark with rust and the wood around them is stained. It is heavy, and has not been moved in a long time; dust lies thick along its top edge. You could look more closely at the straps without touching the spikes."
  - *GM Notes:* Laag 4. Medicine DC 10: de riemen zijn op jongens ingesteld, niet op mannen. Sfeer; geen mechaniek. Kort houden.
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`

**Statisch:** Alles: bekken (M1), ketting (M2), plank (M3), wiel (kol 9, rij 10), kooien (kol 13, rij 9 en kol 9, rij 11), schandblokken (kol 10, rij 7 en kol 13, rij 8), tafel met kaarsen (kol 9, rij 6-7), rode groei (kol 11-13, rij 5).

**Beweegt / reageert:** De hoofdmannen drijven er één keer doorheen op weg naar N.

**Schat:** Op de tafel bij de westwand (kol 9, rij 6): een offermes (seax) met TIWAZ op het blad (10 gp). Gewoon wapen.

**Geheimen en de finale:** Eedketting doorgeknipt: −1 Spanning.

**Gevaar:** Geen.

**MapTool:** Object-laag (nog te maken): `S7_Obj_M1_Basin` (kol 11, rij 8), `S7_Obj_M2_Oath_Chain` (kol 11, rij 11). Fog: dicht tot binnenkomst.

---

## L: The Cells

**Rol in de machine:** **Wachtkamer van de brandstof.** Hier wachtten de zonen.

**Waarom hij bestaat:** Op de kaart: drie ijzeren kooien. Laag 4. De oude voorstellen zeiden "lege kooien, kinderschoenen".

**Plek:** Kol 15-17, rij 11-13. Openingen: O3 (west, kol 14.5, rij 11.4) en O2 (noord, kol 17.5, rij 10.5).

**Spelen:** Vertellen (1 zin) of 1 object · **Tijd:** 1 min

**Type / Beloning / Straf:** verkenning. **Beloning:** de namen onder de kooien (clip `s7_trace_chieftains_04`, Perception DC 10): voordeel op de biecht in N. **Straf:** een naam hardop lezen: **DC 12 Wis of +1 corruptie**.

**Read-aloud** (Chris live; id `s7_room_L`):

> A small room of iron cages, two of them knocked over. Under the cages the stone floor is covered in scratches.

**Objecten:**

- **L1 Names under the cages** (kol 15-17, rij 12-13 (onder de kooien))
  - *Doen:* Vinden: Perception DC 10. Lezen: History DC 13 (runen) of Thusnelda. Overschrijven: 1 minuut.
  - *Notes (spelers, EN):* "Under the iron cages the stone floor is covered in scratches, and when you look closer they are names, cut in runes. Some are deep and careful, cut with a knife or a buckle; others are barely there, as if the last ones were cut with a fingernail. Beside one name someone has scratched a small sun, a circle with short rays. The floor is cold and gritty; the cages above are rust-red, and two of them lie knocked over. The names run close together, overlapping in places. You would have to kneel to read them."
  - *GM Notes:* Laag 4. Dezelfde namen als op de kerfstokken (T1), maar hier zelf gekrast. De zon: iemand bad tot de oude zonnegod van het woud (canon: Grannus/Belatucadrus in de noordelijke gaard). Epiloog {VH}: de namen naar het dorp brengen (Hild, Gerlind, Eburwin): het vijandige dorp ziet wat de hoofdmannen deden.
  - *Wie kan het lezen:* History DC 13 of Thusnelda · *Token:* `S7_Obj_L1_Names`
  - *Extra (clip `s7_trace_chieftains_04`, ca. 30 s, optioneel; na Perception DC 10):* "They waited here, in the cages, for their turn. Some of them scratched their names into the floor, deep at first, then shallower, the last ones barely there. One of them drew a small sun beside his name, a prayer to the old god of light who had once been honoured in these woods. It was the last thing he still had to give away."

**Statisch:** Kooien (kol 17, rij 11-12 · kol 15, rij 13 · kol 16-17, rij 12-13), botten, de namen (L1).

**Beweegt / reageert:** Niets.

**Schat:** Geen.

**Geheimen en de finale:** Alleen epiloog (de namen).

**Gevaar:** Geen.

**MapTool:** Object-laag (nog te maken): `S7_Obj_L1_Names` (kol 16, rij 12).

---

## N: The Chieftains' Room

**Rol in de machine:** **Kantoor.** Hier kwam het zilver binnen en werden de zonen geboekt.

**Waarom hij bestaat:** Canon: de hoofdmannen waren omgekocht door Brutus (via tussenpersonen); Tanit zag in de gaard een Romeinse hand met de brede purperen streep zilver tellen. Laag 4 met Romeins geld. Naam van Brutus nergens op een voorwerp.

**Plek:** Kol 15-17, rij 1-3. Enige opening: O1 (kol 18.5, rij 1.5) naar de noordgang.

**Spelen:** Optioneel, 1 speler · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning met een kleine val. **Beloning:** N1 brieftablet, N3 dagboek (tweede biecht DC 14, voordeel). **Straf:** N2 de naald in de beurs: **DC 12 Con of 2d6 gif**.

**Read-aloud** (Chris live; id `s7_room_N`):

> A small, almost comfortable room: a bed of furs, a wooden tub, a table crowded with wax tablets and candle-stubs. It smells of tallow and wet fur, and of nothing dead at all, which is somehow worse.

**Objecten:**

- **N1 The letter tablet** (kol 15-16, rij 1 (tafel))
  - *Doen:* Lezen: Latijn, geen worp.
  - *Notes (spelers, EN):* "On the table, among the candle stubs, lies a wax tablet written in neat, practised Latin and never smoothed out. It reads: 'The silver is the second half. The legate at the fort is not ours; do not count on him. Burn this.' It was not burned. The wax is soft and a little greasy from the warmth of the room, and it holds every stroke. There is no name on it and no seal. It is the hand of someone used to writing letters. It would fit easily in a pack."
  - *GM Notes:* Canon-veilig: Brutus' netwerk zonder naam (Tanit: "he sent other hands, and those hands sent others"). "The legate is not ours" = Corvinus was NIET omgekocht (canon: hij wilde de speer vernietigd). Epiloog: Julia Jana kan het naar haar vader brengen; Corvinus wordt erdoor vrijgepleit.
  - *Wie kan het lezen:* Iedereen (Latijn) · *Token:* `S7_Obj_N1_Letter`
  - *Extra (clip `s7_trace_silver_01`, ca. 30 s, optioneel; open: iedereen kan hem aanklikken):* "The chieftains did not sell their sons for nothing. Silver came up the river from the south, new coins with the emperor's face on them, passed from hand to hand until no one could say whose hand had started it. The letters were written in good Latin by men who were careful never to sign them, and who always ended the same way: burn this."
- **N2 The purse in purple-striped wool** (kol 16, rij 3 (in de krat))
  - *Doen:* Openen: Investigation DC 13 ziet de naald in het slot van de krat; mislukt: DC 12 Con of 2d6 gif. Daarna geen worp.
  - *Notes (spelers, EN):* "In an open crate in the corner lies a leather purse, heavy and full, wrapped in a strip of fine wool. Inside are new silver coins, bright and unworn, every one showing the same bearded emperor. The wool is soft and costly, with a broad stripe of deep sea-purple along its edge, the kind of cloth you do not see this far north. It is dry and clean, unlike everything around it. The purse sits on top, as if someone put it down meaning to come back for it. You would have to reach into the crate to take it."
  - *GM Notes:* Tanit's visioen: de brede purperen streep (latus clavus) = een senator. Tanit herkent de kleur uit Carthago Nova zonder worp. **40 denarii** van Marcus Aurelius. Het enige echte valletje op de route (de naald), {VH}.
  - *Wie kan het lezen:* Tanit herkent het purper · *Token:* `S7_Obj_N2_Purse`
- **N3 The journal** (kol 15-16, rij 2 (tussen de vachten))
  - *Doen:* Lezen: History DC 13 (runen) of Thusnelda.
  - *Notes (spelers, EN):* "Tucked between the furs on the bed lies a bundle of birch-bark leaves, tied with gut, about the size of a hand. The leaves are covered in runes in two different hands: one large and careful, the other small and quick. The bark is soft from handling, and the first leaves are dark at the edges with greasy fingerprints. Towards the back the cuts grow shallower and more hurried. It smells of tallow and smoke. The gut tie comes undone easily, and the bundle is light enough to carry."
  - *GM Notes:* Het cultusdagboek uit de ch5-prep ("the chieftains knew exactly what they served"). Bij DC 13: *"We asked for strength against Rome. He asked for the sons. We paid."* Geeft **voordeel** op de tweede biecht-kans in N. Mislukte de biecht en lukt die in N ook niet: het dagboek zelf, hardop gelezen bij het altaar, geeft het voordeel op de Bloedstap.
  - *Wie kan het lezen:* History DC 13 of Thusnelda · *Token:* `S7_Obj_N3_Journal`
  - *Extra (clip `s7_trace_journal_01`, ca. 26 s, optioneel; na History DC 13 (runen) of Thusnelda):* "Two hands wrote in this bark book, and you can watch them change. At first the runes are proud and careful: what the chieftains asked for, strength against Rome, and what they were promised. Later the cuts grow quick and shallow. The last page says only: We asked. It heard us. Why did it hear us?"
  - *Beloning voor wie luistert:* Clue: dezelfde woorden als de biecht van de hoofdmannen; helpt bij een tweede kans in N.

**Statisch:** Tafel (N1), krat (N2), vachten (N3), tobbe (kol 17, rij 1), rode zak (kol 15, rij 3).

**Beweegt / reageert:** De hoofdmannen eindigen hier (zie "Wat beweegt er").

**Schat:** 40 denarii in de gestreepte wol (N2).

**Geheimen en de finale:** Tweede biecht-kans (met N3 voordeel); N3 als terugval voor de Bloedstap. N1 en N2: epiloog (Julia Jana, Tanit, Corvinus).

**Gevaar:** De naald in de krat (N2): DC 12 Con of 2d6 gif.

**MapTool:** Token-laag: de hoofdmannen komen hier aan (zelfde `S6_Wraith` ×2, kol 16, rij 2). Object-laag (nog te maken): `S7_Obj_N1_Letter` (kol 15, rij 1), `S7_Obj_N2_Purse` (kol 16, rij 3), `S7_Obj_N3_Journal` (kol 16, rij 2).

---

# Het oude deel (zuid; alleen via F bereikbaar)

## A: The Old Hall of Pillars

**Rol in de machine:** **De oude inlaat** (stilgelegd). Vroeger kwamen de offers door de buitenpoort; die is ingestort, de hoofdmannen maakten de schedelmond (K).

**Waarom hij bestaat:** Laag 1, het oudste deel. Het voorstel zei al: "De oude, ingestorte weg van de cultus". Bereikbaar alleen via F → E → zigzaggang → O11.

**Plek:** Kol 13-17, rij 34-41. Zes pilaren (kol 14 en 16, rij 36, 38, 40). Offertafel kol 14-16, rij 35. Buitenpoort kol 15-16, rij 42 (onder puin). Openingen: O11 (kol 16.5, rij 33.9); schuine balk naar B (controleren).

**Spelen:** Na de finale of 1 zin vertellen · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning (na de finale). **Beloning:** lore en de Griekse uilenmunt. **Straf:** geen.

**Read-aloud** (Chris live; id `s7_room_A`):

> A long hall of six fat pillars, colder than the rest of the hill, the candles long dead. At the far end the great outer door is choked with fallen earth and roots. Near the north end stands a stone table, and on it, side by side, two old skulls with holes drilled in their crowns.

**Objecten:**

- **A1 The pillars, south to north** (kol 14/16, rij 40 → 38 → 36)
  - *Doen:* Langslopen van zuid (poort) naar noord: geen worp. History of Religion DC 13: de volgorde begrijpen.
  - *Notes (spelers, EN):* "Six fat pillars run in two rows down the hall, from the buried gate to the stone table, and each pair is carved by a different hand. By the buried gate the carving is letters, Greek in shape, worn almost smooth. Further in, the pillars are cut with runes, deeper and rougher. Nearest the table someone has carved a crude bull, and later painted Latin letters over the stone in red that is already flaking off in scales. The pillars are colder than anywhere else under the hill. Walking from the gate to the table, you pass each pair in turn."
  - *GM Notes:* Het hele spoor op één rij: wie van de poort naar binnen loopt, loopt door de tijd. Laag 1 (Griekse letters van de Helvetii) → laag 1 (Germaanse runen) → laag 3/5 (Romeins). Goed voor een speler die na de finale nog wil rondlopen.
  - *Wie kan het lezen:* Iedereen; DC 13 voor de betekenis · *Token:* `S7_Obj_A1_Pillars`
  - *Extra (clip `s7_trace_layers_01`, ca. 32 s, optioneel; na History of Religion DC 13):* "This was the first way in, long before the skull. Walk from the buried gate towards the altar and you walk through time: pillars cut with Greek-shaped letters, then runes, then a crude bull and Latin paint already flaking away. Each people that came to this hill added its own pillars and called the god by a new name. The gate is earth and roots now. The hall still remembers."
- **A2 The two skulls** (kol 15, rij 35 (offertafel))
  - *Doen:* Bekijken: History of Religion DC 12.
  - *Notes (spelers, EN):* "On the stone table at the north end sit two old skulls, side by side, brown with age and smooth as river stones. Each has a round hole drilled clean through the top of the crown, about the width of a finger, its edges worn soft. They face the buried gate, as if someone set them there to watch the way in. The stone under them is stained dark in two rings where they have sat for a very long time. They are light, and would lift easily. Nobody has moved them in living memory."
  - *GM Notes:* [voorstel, check met GM] De Kelten spijkerden hoofden van vijanden aan palen in hun heiligdommen. Het oudste offer van de machine: het hoofd van de vijand. Laag 1.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_A2_Skulls`
  - *Extra (clip `s7_trace_celts_01`, ca. 31 s, optioneel; na History of Religion DC 12):* "The oldest offering was always the simplest: the head of an enemy. The Celts of these valleys nailed the skulls of their foes to the posts of their holy places, believing that the power of a man lived in his head. Two such skulls still sit on this table, drilled through the crown. The god who first ate here was not yet called Mars. He was already hungry."

**Statisch:** Pilaren (A1), schedels (A2), offerkistjes langs de muren (kol 13 en 17, rij 37, 39, 41), de dichte poort.

**Beweegt / reageert:** Niets. Koud, stil: de machine draait hier niet meer.

**Schat:** In een offerkistje (kol 13, rij 37): een versleten Griekse zilvermunt met een uil (5 gp) {VH}.

**Geheimen en de finale:** Geen (het oude deel doet niet meer mee).

**Gevaar:** Geen. De poort gaat niet open.

**MapTool:** Object-laag (nog te maken): `S7_Obj_A1_Pillars` (kol 15, rij 38), `S7_Obj_A2_Skulls` (kol 15, rij 35). Fog: dicht.

---

## B: The Room of Seasons (the old clock)

**Rol in de machine:** **De klok.** Vier tegels, vier seizoenen; het jaar van de machine eindigt altijd in bloed.

**Waarom hij bestaat:** Op de kaart: vier gekleurde runentegels. Oude prep: het Runenslot (blauw, groen, geel, rood = zaaien, groeien, oogsten, bloeden). Laag 1: de stammen hielden zo het jaar van de rooftochten bij. Regel Chris: geen meer-ronde puzzel; nu één speler, één worp.

**Plek:** Kol 9-14, rij 31-35 plus nis kol 9-11, rij 36-37. Tegels: blauw kol 10, rij 32 · groen kol 12, rij 32 · paars-rood kol 10, rij 34 · geel kol 12, rij 34. Opening O10 (kol 11.5, rij 31.0) naar gang C.

**Spelen:** Na/tijdens de finale, 1 speler · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning met een kleine val. **Beloning:** sabotage B: War Cry laadt niet extra op door mislukte worpen (Religion/Investigation DC 13). **Straf:** mislukt: **+1 Spanning**.

**Read-aloud** (Chris live; id `s7_room_B`):

> A square room with four stone tiles set into the floor, each cut with a rune that glows faintly in its own colour: blue, green, yellow, and a red gone almost purple. The red one glows brightest. The floor around it is worn down by many feet.

**Objecten:**

- **B1 The four tiles** (zie plek)
  - *Doen:* Eén speler, één worp: **Religion of Investigation DC 13** (of automatisch met het lijstje "sow, grow, reap, bleed"). Gelukt: de klok staat terug op blauw. **Sabotage** (zie tabel): War Cry laadt niet meer op door mislukte ritueelworpen. Mislukt: +1 Spanning (avondboek), opnieuw mag.
  - *Notes (spelers, EN):* "Four stone tiles are set into the floor in a square, each about a stride across and each cut with a rune that glows faintly in its own colour: blue in the north-west, green in the north-east, yellow in the south-east, and in the south-west a red gone almost purple. The red one glows brightest. It is warm under your hand, and it pulses in time with the beat below. The floor around it is worn down by many feet, as if people stood there a long time. The other three are cool and dim. Nothing stops you stepping onto any of them."
  - *GM Notes:* Oude prep (Runenslot), versimpeld. Machine: de klok die het jaar van de god telt (zaaien, groeien, oogsten, bloeden). Hij staat al jaren op rood. Terugzetten op blauw is de sabotage. Bereikbaar alleen via F en gang C: ca. 2 beurten rennen vanaf het altaar. Nog steeds de moeite voor één speler die in het ritueel niets te doen heeft.
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_B1_Tiles`
  - *Extra (clip `s7_trace_tiwaz_02`, ca. 32 s, optioneel; open: iedereen kan hem aanklikken):* "The tribes counted the year in four steps: sow, grow, reap, and bleed. When the harvest was in, the young men went raiding, and the god took his share. These four tiles kept that year. Blue for the seed, green for the shoot, yellow for the grain. Red for what came after. The red tile has been warm for a very long time. Nobody has turned the year back since."
- **B2 The scratched year** (kol 11, rij 36 (nis, tussen het puin))
  - *Doen:* Vinden: Perception DC 10.
  - *Notes (spelers, EN):* "In the alcove, among the rubble, lies a fallen slab of stone about the size of a door. Four words are scratched into it in runes, one under the other, like a song learned by heart. The first word is cut deepest; the last is barely there. The scratches are old, with dust packed into them, and the slab is cold and damp. It lies face up, half hidden, as if it fell from the wall and nobody ever lifted it. The words are short enough to copy in a moment."
  - *GM Notes:* De oude aanwijzing "sow, grow, reap, bleed" (ch4-prep, het wastablet). History DC 13 of Thusnelda om te lezen; geeft automatisch succes op B1.
  - *Wie kan het lezen:* History DC 13 of Thusnelda · *Token:* `(kaart)`
  - *Extra (clip `s7_trace_song_01`, ca. 25 s, optioneel; na Perception DC 10 en History DC 13 (of Thusnelda)):* "Four words, scratched one under another on a fallen slab, the way children learn a counting song before they understand it: sow, grow, reap, bleed. The first word is cut deepest, the last one barely there. Someone wanted to remember the order. Or wanted someone else to find it, one day, and turn it back."
  - *Beloning voor wie luistert:* Clue: de volgorde van de klok (B1 lukt automatisch).

**Statisch:** Tegels (B1), puin, rode groei (kol 9, rij 36-37).

**Beweegt / reageert:** De rode tegel klopt mee met de hartslag. Verder niets.

**Schat:** Onder de rode tegel, als hij op blauw staat: een zilveren armring (25 gp).

**Geheimen en de finale:** Klok teruggezet: War Cry laadt niet op door mislukte ritueelworpen.

**Gevaar:** Mislukte worp: +1 Spanning.

**MapTool:** Object-laag (nog te maken): `S7_Obj_B1_Tiles` (kol 11, rij 33), `S7_Obj_B2_Scratched_Year` (kol 11, rij 36). Fog: dicht tot iemand erheen rent.

---

## C: The Dry Conduit

**Rol in de machine:** **Oude leiding** (droog). Vroeger liep het bloed van A en B langs hier naar het hart.

**Waarom hij bestaat:** Op de kaart: een kronkelgang van de zuidwesthoek van F naar B. De enige val in het oude deel (oude prep: de TIWAZ-vloerplaat uit hoofdstuk 5).

**Plek:** Kol 9-12, rij 25-30: van F (open, kol 10, rij 25) west, omlaag langs kol 9, oost langs rij 27, omlaag langs kol 11 naar O10 (kol 11.5, rij 31.0).

**Spelen:** Doorgang · **Tijd:** 1 min

**Type / Beloning / Straf:** doorgang met een val. **Beloning:** veilig door (de rune hardop noemen schakelt de plaat uit). **Straf:** C1 pijlplaat: **DC 15 Dex of 3d6**.

**Read-aloud** (Chris live; id `s7_room_C`):

> A narrow passage that doubles back on itself, its floor scored with a shallow channel, dry and stained dark. Halfway along, one flagstone is cut with an arrow pointing up.

**Objecten:**

- **C1 The arrow-plate** (kol 9, rij 27)
  - *Doen:* Zien: Perception DC 14 (of automatisch voor wie naar runen kijkt). Uitschakelen: de rune hardop noemen, Arcana of Religion DC 14. Getriggerd: wie binnen 10 ft staat, DC 15 Dex of 3d6 (half bij succes).
  - *Notes (spelers, EN):* "Halfway along the narrow passage one flagstone is cut with a single rune, an arrow pointing straight up, as long as your forearm. The shallow channel in the floor, dry and stained dark, runs straight into it and stops. The rune is cut clean and deep, older than the dust that lies in it. The air in this part of the passage is still and dry and smells of old rust. There is no way round the stone without passing right beside it. It looks like something that is meant to be read."
  - *GM Notes:* Oude prep (ch5, linkergang), kleiner gemaakt: 10 ft in plaats van 30 ft, want het is één speler die rent. TIWAZ was in K de val, hier is de naam de sleutel (ch5).
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_C1_Arrow_Plate`
  - *Extra (clip `s7_trace_conduit_01`, ca. 24 s, optioneel; na Perception DC 14 (plaat gezien)):* "Once, blood ran along this channel from the old halls to the altar. The channel is dry now and stained black. Halfway along it runs straight into a single flagstone cut with the arrow of war. The tribes knew a simple rule: say a god's name, and he will hear you."
  - *Beloning voor wie luistert:* Hint: de rune noemen schakelt de plaat uit.

**Statisch:** De goot, de plaat (C1), rode gloed vlak voor O10 (kol 11, rij 30).

**Beweegt / reageert:** Niets.

**Schat:** Geen.

**Geheimen en de finale:** Alleen de weg naar B.

**Gevaar:** De pijlplaat (C1): DC 15 Dex of 3d6.

**MapTool:** Object-laag, maar **verborgen tot gezien** (GM-laag): `S7_Obj_C1_Arrow_Plate` (kol 9, rij 27).

---

## D: The Trophy Store

**Rol in de machine:** **Buitkamer.** Wat de stammen in twee eeuwen van Rome afpakten en aan de god gaven.

**Waarom hij bestaat:** Laag 3: Rome tegen de stammen. Canon: Varro's familie draagt de schande van Varus' legioenen, in dit soort bos (`CAMPAIGN_LOG.md`). Bereikbaar via E (O9).

**Plek:** Kol 13-15, rij 27-29. Enige opening: O9 (kol 16.5, rij 29.7) naar E.

**Spelen:** Na de finale of 1 zin vertellen · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning (na de finale). **Beloning:** lore en kleine buit (D2). **Straf:** geen.

**Read-aloud** (Chris live; id `s7_room_D`):

> A cramped store-room stacked with crates and barrels, many of them Roman: you can read the stamps on the staves. On a tilted table lies a little iron-bound box, and the floor is gritty with rust.

**Objecten:**

- **D1 Roman trophies** (kol 13-15, rij 27-28 (kratten))
  - *Doen:* Doorzoeken: Investigation DC 10.
  - *Notes (spelers, EN):* "The crates along the wall hold Roman things gone to rust: helmet cheek-pieces, shield bosses, a bent legionary's javelin, buckles and studs by the handful. Many of the crates are Roman too, with stamps burned into their staves. Into one cheek-piece a soldier punched his own name with a nail, the way soldiers do, the dots still clear under the rust. Everything smells of damp iron, and rust comes off red on your fingers. Some pieces would fall apart if you lifted them; others look only a generation old. There is plenty here to sift through."
  - *GM Notes:* Laag 3. Rome tegen de stammen, door de eeuwen. De naam in het wangstuk: Chris kiest [voorstel, check met GM]. Een ding voor Julia Jana of Corvinus in de epiloog. Varro zou dit herkend hebben.
  - *Wie kan het lezen:* Latijn: iedereen · *Token:* `S7_Obj_D1_Trophies`
- **D2 The little box** (kol 14, rij 28 (op de tafel))
  - *Doen:* Openen: thieves' tools DC 12 of breken (Athletics DC 13). Geen val.
  - *Notes (spelers, EN):* "On the tilted table lies a little iron-bound box, about the size of a loaf of bread, with a small lock on the front. The iron bands are rusted, but the lock still holds. When you tip the box, something inside slides and clinks softly, like a few coins wrapped in cloth. The wood is dark and swollen with damp, but sound. There is no mark on the lid and no name anywhere on it. It could be opened with picks, or forced."
  - *GM Notes:* Laag 3. Echte munt: Caesars olifant-denarius uit de burgeroorlog (49-48 v.Chr.). Caesar de spelers laten zien zonder het te zeggen. **6 oude denarii**, waarvan één de olifant (verhaal; als curiosum 10 gp).
  - *Wie kan het lezen:* Iedereen · *Token:* `S7_Obj_D2_Box`
  - *Extra (clip `s7_trace_caesar_02`, ca. 30 s, optioneel; open: iedereen kan hem aanklikken):* "Two centuries of war between Rome and the tribes ended up in this room: helmets, shield bosses, broken javelins, each taken from a dead soldier and given to the god. Among them lies a silver coin from Caesar's own war chest, an elephant trampling a serpent. Caesar paid his soldiers with coins like it. Now it pays nobody. The god kept the soldier and the coin."

**Statisch:** Alles.

**Beweegt / reageert:** Niets.

**Schat:** 6 oude denarii (één met de olifant van Caesar).

**Geheimen en de finale:** Geen; epiloog-voorwerpen.

**Gevaar:** Geen.

**MapTool:** Object-laag (nog te maken): `S7_Obj_D1_Trophies` (kol 13, rij 28), `S7_Obj_D2_Box` (kol 14, rij 28). Fog: dicht.

---

## E: The Armoury of the God

**Rol in de machine:** **Wapenkamer.** De wapens die de god werden gegeven, "gedood" zodat geen mens ze meer kon gebruiken.

**Waarom hij bestaat:** Laag 1-3. Gebogen zwaarden in heiligdommen: een echte Keltische gewoonte {V}. Oude prep (ch5, Sunken Armory): heldere zwaarden met het ramsoog, Mars' eigen merk.

**Plek:** Kol 17-19, rij 25-31. Twee ronde pilaren (kol 18, rij 26 en kol 18, rij 30). Openingen: gang naar F (kol 16-17, rij 24), O9 naar D, zigzaggang naar O11/A (kol 15-17, rij 32-33).

**Spelen:** Na/tijdens de finale, 1 speler · **Tijd:** 1-2 min

**Type / Beloning / Straf:** verkenning. **Beloning:** E2 de heldere klingen met het ram-oog: een magisch wapen voor de slag. **Straf:** geen.

**Read-aloud** (Chris live; id `s7_room_E`):

> A tall narrow room between two round pillars, lined with racks. Every blade on them has been bent double, swords folded like letters, spearheads twisted, so that no one will ever use them again. Only on the table by the east wall do a few blades lie straight and bright, as if they were put down yesterday.

**Objecten:**

- **E1 The bent weapons** (kol 17, rij 27-29 (rekken westwand))
  - *Doen:* Bekijken: History DC 12.
  - *Notes (spelers, EN):* "Racks along the west wall hold dozens of weapons, every one of them ruined on purpose: long iron swords bent double like folded letters, spearheads twisted round, a shield boss hammered flat. Some are so old and swollen with rust that their shapes are nearly lost; some are plainly Roman; some are newer. The bends are clean and even, done with care, not in anger. The racks creak if you lean on them, and flakes of rust drift down. Nothing here could be used in a fight again. They are laid out to be looked at."
  - *GM Notes:* [voorstel, check met GM] De Kelten "doodden" wapens die ze aan hun god gaven. Laag 1-3 door elkaar. Sfeer, en het idee dat de god wapens neemt.
  - *Wie kan het lezen:* Iedereen · *Token:* `(kaart)`
- **E2 The bright blades** (kol 19, rij 27-28 (tafel oostwand))
  - *Doen:* Investigation DC 13: het ramsoog-merk zien. Eén mag mee.
  - *Notes (spelers, EN):* "On the table by the east wall lie a few short swords, straight and bright, oiled as if someone set them down yesterday. They are the only weapons in the room that have not been bent. The oil still smells fresh. Near the hilt of each, something small has been stamped into the steel, too small to make out at a glance. The edges are keen; a careless thumb would come away cut. They are light and well balanced, and they look ready to be picked up."
  - *GM Notes:* Oude prep (ch5): het merk van Mars zelf. [voorstel, check met GM] **Eén** zwaard telt deze sessie als gewijd wapen voor stap 3 ("elke magische of zon-geraakte treffer"). Telt **niet** als zon-geraakt voor Vercingetorix. Mars ziet het: *"You came to unmake me with my own gift."* (ch5). Alleen bereikbaar via F, dus pas tijdens het ritueel.
  - *Wie kan het lezen:* Iedereen (DC 13) · *Token:* `S7_Obj_E2_Ram_Blades`
  - *Extra (clip `s7_trace_blades_01`, ca. 30 s, optioneel; na Investigation DC 13):* "When the Celts gave a sword to their god, they bent it double first, so that no living hand could ever use it again. Generations of warriors folded their blades here like letters. Only a few short swords on the table lie straight and bright, as if someone set them down yesterday, each stamped with a small mark near the hilt: the eye of a ram."
  - *Beloning voor wie luistert:* Clue: een ramsoog-zwaard telt in stap 3 (voorstel).

**Statisch:** Rekken (E1), tafel (E2), pilaren, vaten en kratten.

**Beweegt / reageert:** Niets.

**Schat:** Eén ramsoog-zwaard (shortsword, alleen deze sessie gewijd).

**Geheimen en de finale:** Een extra manier om de speer in stap 3 te raken.

**Gevaar:** Geen.

**MapTool:** Object-laag (nog te maken): `S7_Obj_E2_Ram_Blades` (kol 19, rij 28). Fog: dicht.

---

## De gangen

### Noordgang (M → N en L)
- **Plek:** Open boog M kol 14, rij 7 → oost langs rij 7 tot kol 19 → noord langs kol 19 tot O1 (N); zuid langs kol 19 en kol 17-18, rij 9-10 tot O2 (L).
- **Rol:** De eigen route van de hoofdmannen tussen hun kamer en de cellen.
- **Read-aloud** (id `s7_corr_north`): *"A narrow passage with candle-niches, its walls webbed with thin red veins that thicken towards the east."*
- **Objecten:** Kaarsjes (kol 19, rij 4 en kol 16, rij 7); rode groei en aders (kol 18-19, rij 7-8). Geen worp, geen schat.
- **Statisch:** Alles. · **Beweegt:** De hoofdmannen op weg naar N. · **Tijd:** 1 zin vertellen

### Oostgang (J → I, H en de kloof)
- **Plek:** O6 (kol 14.5, rij 15.4) → oost langs rij 15 tot I (kol 19). Zijtak kol 19, rij 16-18 naar H. De kloof kol 14, rij 16-18 naar F.
- **Rol:** De hoofdader: hier loopt het bloed van pomp en reservoir naar het hart.
- **Read-aloud** (id `s7_corr_east`): *"A low passage where the veins on the walls run thick and all in one direction: west, towards the hall, and down."*
- **Objecten:** De aderknoop ligt aan het eind (I3). In fase 1 hoor je hier de Aderloper schuren.
- **Statisch:** Aders, kloof. · **Beweegt:** De Aderloper (fase 1-2). · **Tijd:** 1 zin vertellen

### Gang F → E
- **Plek:** Zuidoosthoek F, kol 16-17, rij 24 → E.
- **Rol:** Dienstgang naar de wapenkamer.
- **Read-aloud** (id `s7_corr_f_e`): *"A short passage, cooler with every step away from the altar."*
- **Objecten:** Niets.
- **Statisch:** - · **Beweegt:** - · **Tijd:** 1 zin

### Zigzaggang (E → A)
- **Plek:** Zuidkant E → kol 15-17, rij 32-33 → O11 (kol 16.5, rij 33.9).
- **Rol:** De oude processieweg van de poort naar binnen.
- **Read-aloud** (id `s7_corr_zigzag`): *"A crooked passage with one candle-niche, the stone worn into a dip down the middle by many feet."*
- **Objecten:** Kaarsjes kol 15, rij 32.
- **Statisch:** - · **Beweegt:** - · **Tijd:** 1 zin

### Gang C
- **Plek:** Zie kamer C.
- **Rol:** Oude leiding, met de pijlplaat.
- **Read-aloud:** (zie C)
- **Objecten:** (zie C)
- **Statisch:** - · **Beweegt:** - · **Tijd:** 1 min

## Wat de kamers de finale geven (in één tabel)

| Bron | Effect | Haakt in op (plan) |
|---|---|---|
| Biecht K (of N, met N3) | Voordeel op de Bloedstap | Bloedstap, plan |
| T1 kerfstokken of N3 dagboek hardop bij het altaar | Hetzelfde voordeel (terugval; stapelt niet) | Bloedstap |
| Laatste woorden Vercingetorix | Voordeel op de Bloedstap | plan |
| Janus | Voordeel voor Julia Jana | plan |
| Amberen OTHALAN-teken | +2 op de Bloedstap | plan |
| G1 slinger / olie | Voordeel op één winch | Kettingen (stap 1) |
| G1 zalf | 2× genezing | - |
| E2 ramsoog-zwaard | Telt als gewijde treffer in stap 3 | Lijst (stap 3) |
| Sabotage K | Geen Summon the Fallen | Mars' legendary actions |
| Sabotage aderknoop | 1 legendary action in fase 1 | Mars' afstelling (plan) |
| Sabotage I (pomp stilzetten door Rivia, of vuur) | −1 Spanning | Spanning |
| Galerij alkoof 6 (Sparta) | Voordeel op de eerste winch (Tanit) | Kettingen (stap 1) |
| Caesars alkoof | Voordeel op de biecht bij Janus | Janus (stuk 4) |
| Janus bevrijd | Eén keer geen Spanning; kan de post nemen | Ritueel, stap 3 |
| Sabotage H, M en I | Elk −1 Spanning (samen max −2, nooit onder 0) | Spanning |
| Sabotage B | War Cry laadt niet op door mislukte ritueelworpen | War Cry |

## Schat in één lijst (geen dubbelingen, niets boven level 7)

| Waar | Wat | Waarde / effect |
|---|---|---|
| K5 | Klei-amulet met het teken van Tanit | Verhaal (Iris; vervallen zondag) |
| F | Romulus' roestige ploegschaar (tussen de buit) | Werktuig voor het ploeg-pad (blijft in de tempel) |
| J3 | Gouden torc van Vercingetorix | 75 gp, na zijn dood |
| G1 | Slinger, 2× olie, linnen + zalf (2 doses) | Voordeel op 1 winch; brandstof; 2× 2d4+2 HP |
| G2 | 32 denarii, zilveren torques | 25 gp (de oude buit van de schedelmond) |
| I2 | Bronzen offerschaal | 10 gp |
| H2 | Bronzen ontslagdiploma | Verhaal (epiloog) |
| M | Offermes met TIWAZ | 10 gp, gewoon wapen |
| N2 | 40 nieuwe denarii in purper-gestreepte wol | Bewijs + geld |
| N1, N3 | Brief, dagboek | Bewijs (Brutus zonder naam, Corvinus vrij) |
| A | Griekse uilenmunt | 5 gp |
| B | Zilveren armring | 25 gp |
| D2 | 6 oude denarii, één met Caesars olifant | Verhaal / 10 gp |
| E2 | Eén ramsoog-zwaard | Gewijd voor stap 3, alleen deze sessie |

## Extra's om zelf te verkennen (optionele audioclips)

Chris vertelt de kamers zelf, live (de read-alouds hierboven). De **extra's** zijn iets anders: korte lore-clips bij objecten
op de kaart, die een actieve speler zelf kan aanklikken en beluisteren terwijl de tafel met iets anders bezig is.
Elke extra heeft een vaste id (`s7_trace_*`) en staat ook in `gm_tools/s7_kamers_audio.json` (velden: `id`, `room`, `object`,
`seconds`, `text`, `reward`), zodat de clips automatisch in de gekloonde stem gegenereerd kunnen worden.

**Regel:** niets is verplicht. Alles wat een extra oplevert, kan ook via het object zelf (Notes, worp of de GM), op één
klein bonusje na (Inspiration bij K5). Wie niet luistert, mist niets wezenlijks. Een paar extra's geven een kleine beloning:
een hint of een clue voor de finale. Lengte: ca. 20 tot 60 seconden (geschat op 130 woorden per minuut).

**Ontgrendelen:** een extra vertelt soms wat normaal achter een worp zit. Daarom heeft elke extra een `unlock`:
`open` (iedereen), `after_check` (pas na de genoemde worp) of `iris_only` (haar privévisioen of Lakonisch Grieks; alleen voor
haar speler). In MapTool: `after_check`- en `iris_only`-tokens (of hun clip-link) staan eerst op de GM-laag en gaan pas
naar de Token-laag na de worp; `iris_only` geef je via een privébericht (bijvoorbeeld `/w`) of laat je haar zelf luisteren.

**Ook in de JSON, met `type`:** `read_aloud_live` (`s7_room_*`, `s7_corr_*`: Chris leest ze zelf, niet genereren tenzij hij
dat wil), `heartbeat` (`s7_heartbeat_0` t/m `_3`, ook live) en `extra` (de clips hieronder).

| Kamer | Clip | Object | Duur | Ontgrendelen | Beloning |
|---|---|---|---|---|---|
| K | `s7_trace_helvetii_01` | K1 The teeth (Greek letters) | 32 s | na History DC 13 (wie schreef dit) | - |
| K | `s7_trace_sparta_01` | K2 A clipped line by the stair | 30 s | alleen Iris (Lakonisch Grieks); vervallen zondag | - |
| K | `s7_trace_tiwaz_01` | K3 The three niches (FEHU, OTHALAN, TIWAZ) | 30 s | na History DC 13 (runen) of Thusnelda | Hint: maar één nis sluit een deur (OTHALAN). |
| K | `s7_trace_carthage_01` | K5 The tithe-hooks | 60 s | alleen Iris (haar visioen); vervallen zondag | Inzicht in Iris' visioen (Tanit). Wie het hoort en daarna het amulet pakt: **Inspiration** (1×). |
| J | `s7_trace_alesia_01` | J1 The slab (his bier) | 52 s | na History DC 10 (Romeinen) of DC 13 (anderen) | - |
| J | `s7_trace_alesia_02` | J2 Six links on the wall | 26 s | na Insight of History DC 12 | - |
| T | `s7_trace_chieftains_01` | T1 The tally sticks | 30 s | na History DC 13 (runen) of Thusnelda | Clue: de namen hardop lezen bij het altaar werkt als terugval voor de biecht. |
| T | `s7_trace_cleft_01` | T2 The cleft (no door) | 22 s | open: iedereen kan hem aanklikken | - |
| F | `s7_trace_mars_01` | F1 The rim of names | 30 s | na Religion of History DC 13 | - |
| F | `s7_trace_caesar_01` | F2 The four winches | 29 s | open: iedereen kan hem aanklikken | Hint voor Rivia: één pal zit vast; olie uit G helpt. |
| F | `s7_trace_keepers_01` | F3 The iron seat | 49 s | open: iedereen kan hem aanklikken | Clue: de zetel houdt zolang iemand blijft zitten, en kost tijd (past bij het plan). |
| G | `s7_trace_keepers_02` | G1 The iron-bound chest | 34 s | open: iedereen kan hem aanklikken | Clue: de slinger past op de winches; olie helpt tegen de vastzittende pal. |
| G | `s7_trace_storeman_01` | G3 The tablets on the table | 21 s | na History DC 13 (runen) | Vertaalt de runenregel zonder worp. |
| I | `s7_trace_pump_01` | I1 The pillar | 38 s | alleen Iris (haar visioen); vervallen zondag | Clue: de pomp heeft een klep (Rivia, Investigation DC 14). |
| I | `s7_trace_patera_01` | I2 The bronze dish | 20 s | open: iedereen kan hem aanklikken | - |
| H | `s7_trace_reservoir_01` | H1 The great cluster | 27 s | open: iedereen kan hem aanklikken | Hint op de sabotage (reservoir leeg = minder Spanning). |
| H | `s7_trace_auxiliary_01` | H2 The man in the sac | 32 s | open: iedereen kan hem aanklikken | - |
| M | `s7_trace_chieftains_02` | M1 The basin and the hurdle | 31 s | na Religion of History DC 12 | - |
| M | `s7_trace_chieftains_03` | M2 The oath-chain | 31 s | open: iedereen kan hem aanklikken | Hint op de sabotage (de ketting doorknippen). |
| L | `s7_trace_chieftains_04` | L1 Names under the cages | 30 s | na Perception DC 10 | - |
| N | `s7_trace_silver_01` | N1 The letter tablet | 30 s | open: iedereen kan hem aanklikken | - |
| N | `s7_trace_journal_01` | N3 The journal | 26 s | na History DC 13 (runen) of Thusnelda | Clue: dezelfde woorden als de biecht van de hoofdmannen; helpt bij een tweede kans in N. |
| A | `s7_trace_layers_01` | A1 The pillars, south to north | 32 s | na History of Religion DC 13 | - |
| A | `s7_trace_celts_01` | A2 The two skulls | 31 s | na History of Religion DC 12 | - |
| B | `s7_trace_tiwaz_02` | B1 The four tiles | 32 s | open: iedereen kan hem aanklikken | - |
| B | `s7_trace_song_01` | B2 The scratched year | 25 s | na Perception DC 10 en History DC 13 (of Thusnelda) | Clue: de volgorde van de klok (B1 lukt automatisch). |
| C | `s7_trace_conduit_01` | C1 The arrow-plate | 24 s | na Perception DC 14 (plaat gezien) | Hint: de rune noemen schakelt de plaat uit. |
| D | `s7_trace_caesar_02` | D2 The little box | 30 s | open: iedereen kan hem aanklikken | - |
| E | `s7_trace_blades_01` | E2 The bright blades | 30 s | na Investigation DC 13 | Clue: een ramsoog-zwaard telt in stap 3 (voorstel). |

## Open punten voor Chris

1. **Machine-beeld en sabotage-effecten** (**[voorstel, check met GM]**): akkoord met de effecten en het plafond (−2 Spanning)?
2. **Hoofdmannen:** TIWAZ laat ze gebonden, OTHALAN bevrijdt ze (biecht); blijft hun tweede kans in N?
3. **Iris' spoor:** vervallen zondag (K5, Carthago-clip, pomp-clip). Blijft het in de documenten voor een latere sessie?
4. **Lakonische kras (K2):** vervallen zondag; houden of schrappen?
5. **Zuidhelft:** alleen bereikbaar via F. Dicht laten tot na de finale, of laten rennen tijdens het ritueel (B, E)?
6. **Namen invullen:** de hulptroeper in H2 en de soldaat in het wangstuk (D1).
7. **Kaart controleren in MapTool:** de open boog M ↔ noordgang (kol 14, rij 7), geen opening F ↔ H, de schuine balk B ↔ A.
8. **Object-tokens:** gebouwd (12 dec). Alle 36 `S7_Obj_*`-tokens uit dit document staan in `s7_finale.cmpgn` met
   deze Notes, GM Notes en clip, plus `S7_Obj_T0_Soft_Lock` (controleronde 11, `scripts/maptool/qa/s7_crosscheck.py`).
   De tokennamen in de **MapTool:**-regels hierboven zijn plan-namen; in de save heten ze: `S7_Vercingetorix_Bound` =
   `Vercingetorix, Bound`, `S6_Wraith` ×2 = `Chieftain Wraith 1` / `Chieftain Wraith 2`, `S6_Yochlol`
   (geschrapt, 12 dec), `S7_Janus_(Threshold_Vision)` = `Janus (Threshold Vision)`, `S7_Mars` = `Mars`,
   `S7_Caesar_Chain_Winch` ×4 = `Chain Winch NW` / `NE` / `SW` / `SE`, `S6_Glabrezu` (geschrapt),
   `S7_Thusnelda` = `Thusnelda (if with the party)`. `S7_Wight_General_(Centurion_Cameo)` en `Spear_of_Mars` staan
   niet op de kaart BloodOmenss.
9. **Wijziging 12 dec (avondboek):** de Notes en GM Notes van K3, O5, I1 en de read-alouds van K, J, I en F in dit document
   volgen het nieuwe canon en wijken daardoor af van de huidige tekst in `s7_finale.cmpgn`; de save moet worden herbouwd
   (`scripts/maptool/`, niet door deze wijziging aangeraakt). `S7_Obj_I1_Pillar` is nu Rivia's pomp; `S6_Yochlol` en
   `S6_Glabrezu` vervallen.
10. **Galerij en Caesars alkoof:** geen kaartwijziging en geen tokens (alleen vertellen). Akkoord, of de alkoven in M en L
    leggen?
