# Sessie 7 (FINALE): audit van gevechten, ritueel, scènes en timing

> Opgesteld 11 dec 2026 voor zondag 13 dec. Gelezen: `CLAUDE.md`, `CAMPAIGN_LOG.md` (wint), `gm_tools/s7_finale_plan.md`,
> `gm_tools/s7_blood_omens_rooms_PROPOSAL.md`, `gm_tools/final_statblocks.html`, `cheat_card_ch4/ch5.html`,
> `chapter04_print.html`, `chapter05_print.html`, `chapter5.qmd`, `s6_grove_visions.html`, `players/*.json`.
> Open vragen uit §7 van het plan: **standaardkeuzes aangenomen** (Thusnelda alleen naar de stenen, klok 2; Rite of Rest
> gedaan, dus iedereen corruptie 0 en één PC heeft Myling's Rest; geen Grannus-wapen; Wight-generaal niet gespaard;
> Mars afgezwakt; runenslot weg; zetel mag bij 6 Spanning iemand nemen).
> Dit is een audit en aanvulling. Er is niets in andere bestanden veranderd.
> Uitgesproken tekst in het **Engels**, regels in het **Nederlands**.

---

## 0. In één oogopslag

| Ontmoeting | Statblok compleet? | Moeilijkheid (DMG 2014) | Rondes / minuten | Oordeel | Belangrijkste fix |
|---|---|---|---|---|---|
| Zuidelijke Gaard, golemklok | Golems alleen samenvatting | 2 golems = ruim 2× Deadly (TPK als ze vechten) | 3 RP-rondes, 30-40 min | **Gat:** "rennen" heeft geen regels | Ontsnappen als één vaardigheidsronde (§2.1) |
| Botbrug | Ja (naga, niet nodig) | Geen gevecht; Lightning Bolt ≈ 19 per PC in een rij | 1 ronde, 10-15 min | **Goed** | Korte rust bij K, anders komen ze beschadigd bij Vercingetorix |
| K, hoofdmannen | Ja (wraith) | 2 wraiths = Hard, alleen als ze aanvallen | 15-25 min | **Bijna goed** | Box geeft nadeel op Persuasion; verkeerde nis zonder skeletten |
| I, Bloedgroei (optioneel) | Ja | Pilaar valt in 1-2 rondes; yochlol ≈ 29 schade/ronde op wie dichtbij staat | 3 rondes, 10 min | **Te riskant als straf** | Yochlol in de finale alleen als ze er bewust langs liepen, en dan afgeslankt |
| J, duel Vercingetorix | Ja | Duel: Ursula ≈ 2-3 rondes, ≈ 32 schade (p90 50) | 10-15 min duel, 35 min scène | **Goed met Ursula, dodelijk met iemand anders** | Duelplafond: 3 treffers of 3 rondes; Ursula's bijl zit in de box |
| J, volledig gevecht (alleen als ze niet praten) | Ja | CR 11 label = Hard tot Deadly; werkelijk ≈ Hard | 3-4 rondes, 30-40 min | **Kan, maar duur** | Knielen blijft aangeboden |
| Janus + glabrezu | Glabrezu ja, maar onnodig | Geen gevecht | 10-15 min | **Bijna goed** | Wat als ze de glabrezu aanvallen; wat krijgt wie aanneemt |
| Ritueel tegen Mars | Alleen origineel; afgestemde versie staat niet als blok | Afgesteld ≈ Hard; origineel = TPK-gebied | 3-5 rondes, 40-55 min | **Werkt; met de box nog dicht valt de graad vaak op "Bijna mislukt"** | Volledig Mars-blok (§2.7), vangnetten (§3.6), keuze in ijking (§3.7) |

**De drie dingen die zondag het meest uitmaken:**
1. **Level-up naar 7 is huiswerk.** Aan tafel kost het 20+ minuten die er niet zijn. Stuur de spelers vrijdag een bericht.
2. **Het ritueel heeft een vangnet nodig dat niet van dobbelstenen afhangt** (klok om 3:15, iedereen neer, niemand zit). Uitgeschreven in §3.6.
3. **Ursula heeft geen bijl in het duel**: die zit met de speer in de box. Standaard in §2.5.

---

## 1. Aannames en methode

**Moeilijkheid:** DMG **2014**-drempels, omdat alle statblokken in 2014-MM-vorm staan. Voor 5 PC's op level 7:
Easy 1.750 · Medium 3.750 · **Hard 5.500** · **Deadly 8.500** aangepaste XP. Waar ik een "effectieve CR" noem, is dat
mijn eigen schatting uit de DMG-2014-tabel (schade per ronde en AC/HP per CR), geen officiële waarde.

**PC's op level 7: mijn schatting, niet de echte sheets.** De JSON-sheets in `players/` staan op level 4 (Tanit 5). Ik heb
doorgerekend met gemiddelde HP per level en prof +3:

| PC | Klasse | HP | AC | Wis-save | Relevant voor het ritueel |
|---|---|---|---|---|---|
| Ursula | Barbarian (Berserker) 7 | ≈ 79 | 17 | +0, maar **immuun voor frightened tijdens rage** (Mindless Rage, lvl 6) | Athletics +6 met voordeel (rage) |
| Rivia | Artificer (Armorer) 7 | ≈ 52 | 21 | +0 | Smith's tools ≈ +10 (Tool Expertise), voordeel met de spijker |
| Iris | Druid (Stars) 7 | ≈ 49 | 17 | +6 | Athletics −1; Myling's Rest aangenomen (immuun frightened) |
| Tanit | Bard 6 / Hexblade 1 | ≈ 45 | 15 | +2 | Performance ≈ +9 (expertise) |
| Julia Jana | Cleric (Twilight) 7 | ≈ 52 | 21 | +6 | Religion ≈ +5; **Twilight Sanctuary** (1d6+7 temp HP per ronde voor iedereen binnen 30 ft) |

*AC verbeterd op 12 dec volgens bladen en tokens (was 15/19/15/16/18). De Monte Carlo hieronder rekende met de oude, lagere AC's en schat Mars' schade dus iets te hoog. Zie `s7_audit_spreuken_statblokken.md` §4.*

**Simulatie:** de repo heeft geen gevechtsengine (`scripts/scenario_engine.py` is voor NPC-gesprekken). Ik heb een eenvoudige
Monte Carlo geschreven (20.000 runs per variant, scripts in de scratchpad, niet in de repo). Beperkingen: geen beweging,
geen Help-acties, Bless of andere slimme spelerszetten, alleen Healing Word als genezing. **Echte rondes aan tafel zijn
daardoor 1-2 hoger dan de simulatie zegt.** Getallen zijn richting, geen belofte.

---

## 2. Per ontmoeting: oordeel, getallen, fixes

### 2.1 Zuidelijke Gaard (Thusnelda, de golemklok)

- **Statblok:** Thusnelda compleet (CR 1). Stone Golem alleen als samenvatting op de cheat card (AC 17, HP 178, Slam ×2 +10
  3d8+6, Slow). Genoeg, want ze vechten niet.
- **Getallen:** 2 Stone Golems = 2 × 5.900 × 1,5 = **17.700 aangepaste XP, ruim 2× Deadly.** Twee slams per golem ≈ 50
  schade per ronde. Tanit (25 ft, ≈ 45 HP) haalt sleurend met Thusnelda de rand niet: dat is een dode PC.
- **Gat:** "rennen, niet vechten" heeft geen procedure. Hoe ver is de rand? Wat kost slepen? Wat doen de golems in de
  eerste ronde?
- **Gat:** wat is een "ronde" van de klok in een RP-scène? Niet gedefinieerd.

**Fix, regels (NL):**
- **Kloksronde** = iedere speler doet of zegt precies één ding (een argument, een worp, een handeling). Geen initiatief.
  Thusnelda zegt aan het eind van elke ronde zijn ritueelregel (cheat card ch4, "The rite"). Na de laatste regel: de klok
  is af.
- **Klok af = ontsnappingsronde (één ronde, dan klaar).** De golems besteden hun eerste beurt aan losscheuren; ze slaan
  pas aan het eind van die ronde, en alleen naar wie dan nog binnen de ring staat.
  - Iedere PC één worp: Athletics of Acrobatics **DC 13** om buiten de ring te komen.
  - Wie Thusnelda sleept: **DC 15** (met Help van een tweede PC: voordeel). Thusnelda verzet zich na ronde 1 niet meer
    (statblok).
  - Mislukt = één golemslag (**3d8+6 ≈ 19**, geen aanvalsworp) en je bent er toch uit. Niemand kan hier doodgaan:
    zakt een PC naar 0, dan sleept een ander hem/haar mee en die PC begint de volgende scène stabiel op 1 HP.
  - Niemand sleept Thusnelda, of de sleper faalt en laat los: Thusnelda sterft (zie afloop in het plan).
- **Daarna:** de golems kunnen de ring niet uit (30 ft voorbij de stenen). Scène voorbij.

### 2.2 De botbrug (geen gevecht)

- **Getallen:** Lightning Bolt 8d6 (gem. 28, DC 12 Dex half). Met Dex +2 tot +5 faalt ≈ 35%: verwacht ≈ 19 schade per PC
  in de lijn. In een rij: ≈ 95 schade over de groep. Uitgespreid: ≈ 19 op één PC. Slechtste geval (40 schade + glijden
  3d6) kan Tanit neerleggen: klein, maar niet nul.
- **Oordeel: goed.** Vijf minuten mogelijk, de beloning voor Ursula's visioen werkt.
- **Kleine gaten:**
  - "Spread out" moet gezegd zijn **voor** de worpen. Vraag eerst "How do you cross?", dan pas worpen.
  - Schade loopt door naar Vercingetorix. Het plan heeft geen rust tussen brug en J. **Fix: de pauze om 1:25 is in het
    spel een korte rust in K** (de hoofdmannen waken; niets komt door de schedel). Hit Dice uitgeven tijdens de pauze.
  - Een PC die op 0 HP in de gal valt: niet laten verdrinken. De anderen trekken hem/haar eruit, stabiel op 1 HP.

### 2.3 K: Ossuarium en de twee hoofdmannen

- **Statblok:** Wraith compleet. 2 wraiths = 3.600 × 1,5 = 5.400, **Hard**. Alleen als de groep aanvalt; dan vervagen ze
  na 1 ronde (plan). Geen risico.
- **Gaten:**
  - **De box geeft nadeel op kalme Persuasion binnen 30 ft** (CAMPAIGN_LOG). De biecht via Persuasion valt daaronder.
    **Fix:** Religion heeft geen last van de box; Persuasion wel, tenzij de box buiten de kamer blijft (bij de trap = meer
    dan 30 ft). Zeg het hardop als iemand Persuasion kiest: dan kunnen ze kiezen.
  - **Verkeerde nis:** de oude prep laat 2 skeletten opstaan. Dat is een gevecht zonder verhaal. **Fix:** verkeerde nis =
    de gesorteerde botten verschuiven met een geluid als regen, de box zoemt (TIWAZ: luid, "every undead below now knows").
    Geen schade, geen skeletten, opnieuw proberen. Na twee foute pogingen zeggen de hoofdmannen het zelf ("Home. Put the
    home-rune in the wall.").
  - **Biecht mislukt en geen houten paardje:** de hoofdmannen zwijgen, maar niets blokkeert. Het Brutus-bewijs ligt dan in
    N (zilver met Romeinse stempel, gouden ring) als iemand zoekt. Bloedstap-voordeel vervalt.
  - **Wat willen ze:** gehoord worden door iemand die het waar navertelt. Als Tanit belooft: ze noemen de naam (Brutus).

### 2.4 I: Bloedgroei (optioneel)

- **Statblok:** compleet. De pilaar (AC 10, 30 HP, kwetsbaar voor vuur en radiant) valt met één Guiding Bolt (4d6 radiant,
  verdubbeld ≈ 28) plus één vuurspreuk. Meestal 1-2 rondes.
- **Risico:** de yochlol heeft **twee** Slams (+6, 1d6+2 plus 6d6 gif ≈ 26 per treffer). Wie binnen 10 ft komt, eet
  ≈ 29 per ronde. Ursula's rage helpt niet tegen gif. Gebruik hem als gevaar, niet als gevecht (plan).
- **Gat (belangrijk):** het plan zegt "niet gedaan of overgeslagen: hij verschijnt in ritueelronde 2". Mars afgesteld
  (≈ 57) plus een volle yochlol (≈ 29) = ≈ 86 per ronde: dat is weer het oorspronkelijke TPK-niveau.
- **Fix (NL):**
  - **Geschrapt door de GM voor tijd = er gebeurt niets.** De pilaar verdort als de speer breekt. Een tijdkeuze van de
    GM straft de spelers niet.
  - **Alleen als de groep de kamer zag en er bewust langs liep:** de yochlol komt in ritueelronde 2 uit het rode licht met
    **40 HP, één Slam per ronde (+6, 1d6+2 plus 3d6 gif ≈ 16)**, en Mars heeft zolang hij leeft **één legendary action
    minder**. Hij valt aan wie aan een winch staat. Kwetsbaar voor radiant (de zon die hem niet zag geboren worden).
  - Simulatie met deze versie: geen merkbaar hoger risico dan zonder.

### 2.5 J: Vercingetorix (duel, knielen, of volledig gevecht)

- **Statblok:** compleet (CR 11, AC 18, HP 150, Multiattack 3, Fear Aura DC 15, Command the Fallen, Parry, Relentless).
- **Twee tekstfouten in het blok** (niet aangepast, alleen melden):
  - Relentless noemt "de Belatucadrus-heiligdom of het ram's-eye-zwaard uit de Sunken Armory". De Armory is geschrapt.
    **Voeg toe: een zon-geraakt wapen uit het Zonnepad telt ook.**
  - "He cannot leave the Convergence Hall" = vanavond **J, de Hal van de Steen**.
- **Gat: Ursula's bijl zit in de box** (CAMPAIGN_LOG: speer + bijl samen). Het plan laat haar duelleren zonder dat te zeggen.
  **Standaard:** ze vecht met haar francisca of met Julia Jana's gladius (geleend; +6, 1d8+3, +2 rage). Dat is genoeg: het
  duel telt treffers, geen HP. **Als Ursula de bijl nu uit de box haalt:** de box gaat open, speer en bijl komen samen
  vrij, Ursula DC 14 Wis of 1 beurt razernij (de schakel mag herrollen), Vercingetorix: *"Your axe wants my war too. A
  second spear, smaller and just as hungry."* Winst: speer en bijl zijn al gescheiden, dus de **+1 Spanning "box dicht"
  vervalt** in de finale. Prijs: de razernij, en Mars ziet het.
- **Duel, gesimuleerd:**

| Kampioen | Rondes tot 3 treffers (mediaan / gem. / p90) | Schade op de kampioen (gem. / p90) |
|---|---|---|
| Ursula, reckless, 2 aanvallen + frenzy | 2 / 2,3 / 3 | 32 / 50 (van ≈ 79) |
| Ursula, niet reckless | 5 / 5,8 / 9 | 62 / 107: **ze valt** |
| Tanit of Iris, één aanval +7 | 9 / 9,8 / 17 | 143 / 246: **dood** |

- **Fix (NL), duelregels compleet:**
  - Hij doet **één Dread Spatha per ronde**, geen Fear Aura, geen skeletten (plan).
  - **Klaar na 3 eerlijke treffers OF na 3 rondes**, wat eerst komt. Een geparreerde aanval is geen treffer.
  - **Hij verwondt, hij doodt niet:** zakt de kampioen onder de helft van zijn/haar HP, dan laat hij het zwaard zakken.
    *"Enough. You stood. That is all I asked."* Het duel is dan ook klaar.
  - **De laatste slag:** na het duel knielt hij en biedt zijn nek. Die slag moet **zon-geraakt of radiant** zijn. Anders:
    Relentless, *"He should be dead. He isn't."*, en hij wacht geduldig op een zonnewapen.
  - **Zonnepad tijdens het duel:** de anderen mogen de vuurschalen aansteken terwijl Ursula vecht (een actie per schaal,
    O-Z-W-N). Na het vierde vuur: elk wapen dat in een vlam wordt gehouden (object-interactie) is **zon-geraakt tot het
    einde van de sessie**, telt als magisch, en telt voor stap 3 van het ritueel. Verkeerde volgorde: alle vuren doven,
    opnieuw.
  - **Radiant zonder Zonnepad:** Julia Jana's Guiding Bolt of Radiant Soul, Iris' Starry Form (Archer). Dan mag iemand
    anders dan de kampioen de laatste slag geven; hij vindt dat goed.
- **Volledig gevecht** (alleen als ze niet praten): ≈ 38 schade per ronde (3 aanvallen tegen AC ≈ 16,6) plus ≈ 9 van
  skeletten. 7.200 XP solo = Hard (onder Deadly 8.500); met 1d4 skeletten nominaal boven Deadly, maar de skeletten zijn
  papier. **Mijn schatting van zijn werkelijke CR: ≈ 7-8** (DPR ≈ CR 6, AC 18/150 HP ≈ CR 7). 3-4 rondes, 1-2 PC's neer,
  geen TPK. Kost 30-40 minuten: bied na elke ronde het knielen aan zodra er een zonnewapen is.

### 2.6 Janus en de glabrezu

- **Janus:** geen statblok nodig, regels compleet in het plan. Kleine aanvulling: Janus laat **altijd** door. Hij is geen
  slot. Ook niet als niemand antwoordt; dan zegt hij: *"Then you will answer it inside."*
- **Glabrezu:** statblok compleet (157 HP), maar het is alleen een koopje. **Gaten:**
  - **Wat krijgt wie aanneemt?** Niets. Rivia's visioen zegt al dat hij liegt over de voorwaarden. De belofte valt weg zodra
    het rode licht hem pakt.
  - **Wat als ze hem aanvallen?** Hij vecht niet. Hij lacht, zet *darkness* op zichzelf, en Mars stapt naar voren en trekt
    hem het licht in: *"You were bought. I am paid."* Geen initiatief.
  - **Box open door het koopje:** speer en bijl komen nu al vrij (Ursula DC 14 Wis), de speer valt op het altaar, de PC
    die opende krijgt 2 corruptie en het ritueel begint met +1 Spanning (plan). Speer en bijl zijn dan wel gescheiden: geen
    tweede +1 voor "box dicht".

### 2.7 Het ritueel tegen Mars (de climax)

- **Statblok:** het oorspronkelijke blok in `final_statblocks.html` is compleet, maar de **afgestemde versie bestaat alleen
  als tabel in het plan**. Hieronder het volledige blok voor vanavond.
- **Getallen (DMG 2014):** origineel CR 20 = 25.000 XP solo, bijna 3× Deadly. Origineel ≈ 80 schade per ronde (= aanvallend
  CR 12-13 volgens de DPR-tabel). Afgesteld fase 1 ≈ 57 (≈ aanvallend CR 9), fase 2 ≈ 46, fase 3 ≈ 23: **Hard, geen TPK.**
- **Simulatie** (afgestemde Mars, plan-regels; "mix" = Multiattack op wie aan het ritueel werkt, legendary verspreid, zoals
  het plan Mars beschrijft). Aannames: Mars gebruikt War Cry alleen als minstens 2 PC's er nog vatbaar voor zijn, anders
  valt hij aan; Julia Jana zet ronde 1 Twilight Sanctuary op; Iris heeft Myling's Rest; Tanit mag Sleight of Hand (+6) aan
  de winch gebruiken (§3.2).

| Doelkeuze van Mars | Schoon (0-1) | Duur (2-3) | Bijna mislukt (4+) | PC's naar 0 (gem.) |
|---|---|---|---|---|
| **Mix (plan)**, box vooraf geopend | 36% | 40% | 24% | 0,4 |
| **Mix (plan)**, box nog dicht (+1) | 12% | 47% | 41% | 0,3 |
| Mix, 1 ronde twijfel bij de zetel | 11% | 47% | 42% | 0,4 |
| Mix, zonder Twilight Sanctuary | 30% | 37% | 33% | 0,6 |
| Grens: alles op één PC (focus) | 19% | 36% | 45% | 1,3 |
| Grens: willekeurig verspreid | 42% | 40% | 18% | 0 |
| Origineel blok, focus | 5% | 25% | 71% | 2,6 |

- **Wat dit zegt:**
  - De afgestemde Mars is **Hard, geen TPK**: gemiddeld gaat 0,3-1,3 PC naar 0 (afhankelijk van hoe hard je focust).
    Het origineel legt gemiddeld 2-3 PC's neer: gebruik het niet.
  - De graad hangt vooral af van **mislukte worpen van zwakke PC's aan de winches** (Iris −1, Tanit +0 tegen DC 13) en van
    **frightened** (War Cry DC 18 Wis: nadeel op alle ability checks zolang Mars in zicht is; Rivia en Tanit blijven
    vaak hangen).
  - **De box zit bijna altijd nog dicht als het ritueel begint.** Dan is "Bijna mislukt" de meest waarschijnlijke uitkomst.
    Als je wilt dat "Duur" het normale einde is, kies een ijking uit §3.7.
  - Rondes: simulatie 3, aan tafel **3-5** (lopen naar de winches, de box openen, Ursula's razernij). Per ronde met vijf
    spelers plus Mars en legendary actions: **8-10 minuten**. Dus 30-50 minuten.
- **Gevonden gaten** (alle uitgeschreven in §3): War Cry laadt op bij **elke** misser (lus naar nadeel), PC naar 0 kan
  vaker dan één keer tellen (op-en-neer genezen), geen klok-stop, niets als iedereen neer ligt, niets voor de derde
  mislukte death save, wie draagt de speer naar het aambeeld, wat als Mars op 0 HP komt, wat als ze F uit lopen, Summon
  the Fallen stond er nog in.

#### Mars, Uitgehongerde Avatar: blok voor vanavond (afgesteld op 5 PC's level 7)

*Large celestial (god of war), lawful neutral*

- **Armor Class** 22 (divine panoply); **16 zodra alle vier de kettingen vast zitten**
- **Hit Points** 300 (doet er niet toe: hij wordt gebonden, niet gedood)
- **Speed** 40 ft. Kan kamer F niet verlaten.
- STR 28 (+9) · DEX 16 (+3) · CON 24 (+7) · INT 18 (+4) · WIS 20 (+5) · CHA 22 (+6)
- **Saving Throws** Str +16, Con +14, Wis +12, Cha +13 · **Skills** Intimidation +13, Perception +12
- **Damage Resistances** bludgeoning, piercing, slashing van niet-magische aanvallen · **Immunities** fire, poison
- **Condition Immunities** charmed, exhaustion, frightened, paralyzed, poisoned
- **Senses** truesight 120 ft., passive Perception 22 · **Languages** all
- **Legendary Resistance (3/dag).** Weg zodra de kettingen vast zitten.
- **Anchored.** Zolang de speer in F is, kan hij niet verbannen, geteleporteerd of verplaatst worden.
- **Not to Be Killed (vanavond).** Op 0 HP zakt hij op één knie in het rode licht en doet niets meer. Het ritueel moet
  nog steeds af; zijn aanvallen leveren geen Spanning meer op. *"Good. Now finish what you started."*
- **Divine Pilum.** +10, reach 10 ft. of range 60 ft., één doel. Raak: 12 (2d6+5) piercing + 3 (1d6) radiant. Keert terug.
- **Multiattack per fase:**
  - **Fase 1** (vóór de kettingen): 3 Pilum. **2 legendary actions.**
  - **Fase 2** (kettingen vast): 2 Pilum. **2 legendary actions.** AC 16, geen LR, speed 0 (plan).
  - **Fase 3** (bloedlijn door): 1 Pilum. **1 legendary action.** Geen Divine Smite.
- **War Cry (Recharge 5-6).** Iedereen binnen 30 ft die hem hoort: DC 18 Wis of frightened 1 minuut (opnieuw redden aan
  het eind van elke eigen beurt). Frightened = nadeel op aanvallen **en ability checks** zolang hij in zicht is. Ursula in
  rage en de drager van Myling's Rest zijn immuun. Gaven mogen herrollen. Extra opladen: zie §3.4.
- **Legendary actions:** Pilum Strike (1) · Divine Presence (1): één wezen binnen 60 ft DC 18 Wis of frightened tot het
  eind van zijn volgende beurt · Divine Smite (2): volgende Pilum-treffer deze ronde +13 (3d8) radiant, alleen fase 1-2.
  **Summon the Fallen: vanavond niet** (de yochlol-regel in §2.4 vervangt dit).
- **Doelkeuze (GM):** Multiattack op wie het laatst aan het ritueel werkte; legendary actions op een ander. Nooit op
  iemand die neer ligt (hij wil getuigen). Nooit op wie in de zetel zit. Valt niemand het ritueel aan, dan op wie de
  speer het laatst aanraakte.

---

## 3. Ritueelregels, compleet (NL)

### 3.1 Begin
- **Initiatief start** zodra iemand de box aanraakt, een winch aanraakt, of Mars aanvalt. Zijn openingswoorden en het
  gesprek komen daarvóór en kosten geen rondes.
- **De box openen en de speer op het aambeeld leggen:** één actie, binnen 5 ft van het altaar. Speer en bijl komen samen
  vrij: Ursula DC 14 Wis of 1 beurt razernij (valt de dichtstbijzijnde aan, vriend of vijand; de schakel mag herrollen).
  Mars' volgende aanval gaat naar wie de speer aanraakte. Het mag ook vóór initiatief (tijdens Mars' woorden); dan geen
  +1 "box dicht". Geef Rivia bij de drempel één hint: *"The nail in your pocket is warm. Part them."*
- **De bijl:** Ursula's speler kiest. Ze mag de speer ermee breken in stap 3 (automatisch raak, bijl breekt mee; daarna
  DC 14 Wis of 1 ronde razernij), of hem houden.

### 3.2 De drie stappen, in volgorde
| Stap | Actie | Worp | Klaar wanneer |
|---|---|---|---|
| **1. Kettingen** | 1 actie per winch, bij een pilaar 20 ft van het altaar. Meerdere PC's per ronde. | **DC 13**: Athletics, smith's/thieves'/tinker's tools, of Sleight of Hand (de pal lichten). Rivia: voordeel (spijker). Help = voordeel. | Alle 4 vast. Een vastgezette winch blijft vast. |
| **2. Bloed** | 1 actie, binnen 5 ft van het altaar. Kan pas als stap 1 klaar is. | **DC 14**: Religion, Arcana of Performance. Voordeel: Vercingetorix' woorden gehoord, OF biecht van de hoofdmannen uitgesproken, OF Janus' voordeel (één voordeel, stapelt niet). +2 met het amberen OTHALAN-teken. | Eén geslaagde worp. |
| **3. Lijst** | (a) Iemand gaat in de ijzeren zetel zitten: actie, geen worp, de armen sluiten. (b) Daarna slaat iemand anders de speer op het aambeeld. | (b) aanval tegen **AC 10** met een magisch, zon-geraakt of spreuk-wapen (Rivia's handschoenen tellen), of **DC 15 Str** met iets anders. | De speer breekt. |

- Stappen mogen in dezelfde ronde op elkaar volgen (winch 4 in de beurt van speler 2, bloed in de beurt van speler 3).
- **Stap 2 of 3 te vroeg proberen:** kan niet. Mars lacht: *"Not yet. You have not even held me."* Actie verloren, geen
  Spanning.
- Wie in de zetel zit, doet niet meer mee aan het gevecht en wordt niet aangevallen.

### 3.3 Spanning (één teller, zichtbaar op tafel)
- **+1** per mislukte ritueelworp (winch, bloed, of de DC 15 Str-slag; een gemiste aanval tegen AC 10 ook).
- **+1** de **eerste** keer dat een PC door Mars naar 0 HP gaat (per PC maar één keer; geen op-en-neer-teller).
- **+1** per volle ronde waarin stap 2 klaar is en niemand in de zetel zit.
- **+1** vooraf, per bron: speer op de stenen gelegd; het koopje aangenomen; speer en bijl nog samen in de box bij initiatief.
- **0-1 Schoon · 2-3 Duur · 4+ Bijna mislukt** (plan; zie §3.7 voor de ijking).

### 3.4 War Cry en frightened
- Plan: War Cry laadt op na **elke** mislukte ritueelworp. Dat geeft een lus: misser, War Cry, nadeel, misser. Het loopt
  niet eindeloos door (de teller stopt bij 6), maar het voelt voor Rivia en Tanit als vastzitten.
- **Standaard vanavond (plan):** zo laten, maar **hooguit één keer per ronde** extra opladen.
- **Optie B (oude cheat card):** extra opladen alleen na een mislukte **bloedstap**. Zie §3.7.

### 3.5 Thusnelda in F (als hij meekwam)
- Hij vecht niet en Mars kijkt hem niet aan. Elke ronde zingt hij: **één ritueelworp per ronde krijgt voordeel** (zoals
  Help). Hij mag zich melden voor de zetel: *"I came to the grove to pay a debt with my death. Let me pay it with my life
  instead."* De spelers kiezen.

### 3.6 Vangnetten: de speer breekt altijd
1. **Klok (hard).** Is de speer om **3:15 tafeltijd** nog heel, dan zegt Mars: *"Enough."* Hij laat zijn pilum zakken.
   Alle stappen die nog openstaan lukken meteen. Zit er nog niemand in de zetel, dan **sluit de zetel zich nu**, met de
   keuzeregel van punt 3 (eerst mag iemand vrijwillig gaan zitten, anders wie de speer het laatst aanraakte, anders de PC
   die het dichtst bij de zetel staat). De volgende slag op het aambeeld lukt vanzelf. **De graad gaat één stap
   omlaag** (Schoon wordt Duur, Duur wordt Bijna mislukt).
2. **Iedereen neer.** Valt de laatste staande PC, dan stopt Mars. Read-aloud "All down" (§4). Iedereen staat op met 1 HP,
   Spanning wordt minstens 4, Mars valt niet meer aan. Ze moeten het nog wel afmaken.
3. **Niemand wil zitten (plan, standaard ja).** Bij **6 Spanning** sluit de zetel zich op wie de speer het laatst aanraakte.
   Raakte niemand hem aan: op de PC die het dichtst bij de zetel staat. Vlak daarvóór mag elke speler of Thusnelda nog
   vrijwillig gaan zitten (reactie). Dan is het een vrije keus, maar de graad blijft Bijna mislukt.
4. **Spanning 6 terwijl de kettingen of het bloed nog niet klaar zijn.** De speer helpt zelf mee, hongerig: de resterende
   stappen lukken vanzelf aan het eind van de ronde. Daarna punt 3. Graad: Bijna mislukt.
5. **De derde mislukte death save.** Is de zetel nog leeg, dan mag de speler kiezen: sterven, of de zetel nemen (de armen
   trekken het lichaam het donker in; die PC is de bewaker, wakker). Is de zetel bezet: Myling's Rest of Spare the Dying
   eerst; anders sterft de PC echt. Dat is de enige manier om vanavond te sterven, en het is zeldzaam (Mars slaat niemand
   die neer ligt).
6. **Weglopen uit F met de speer.** Kan niet: de deur in het noorden is Janus' deur. *"A door closes from one side. Not
   this one. Not yet."* Geen worp, geen schade, terug naar de kamer.
7. **Mars op 0 HP.** Zie het blok: hij knielt, het ritueel moet nog af, er komt geen Spanning meer bij uit zijn aanvallen.

### 3.7 IJking van de graad (kies er één; zonder keus geldt A)
Schoon / Duur / Bijna mislukt, mix-model, zelfde aannames als de tabel in §2.7.

| Optie | Wat verandert | Box vooraf geopend | Box nog dicht (+1) |
|---|---|---|---|
| **A, plan** | Niets | 36 / 40 / 24% | 12 / 47 / 41% |
| **B** | War Cry extra opladen alleen na mislukte bloedstap; PC naar 0 telt één keer | 32 / 44 / 24% | 12 / 45 / 43% |
| **C** | Grenzen verschuiven: **0-2 Schoon · 3-4 Duur · 5+ Bijna mislukt**, verder als A | 59 / 28 / 13% | 37 / 39 / 24% |

A en B verschillen nauwelijks; B voelt wel minder als vastzitten. De grote knop is **of de box vooraf open is**: dat is
de aanwijzing uit Rivia's visioen, en die is zwak (zie §7.6). Met A plus de hint bij de drempel (§3.1) is "Duur" het
normale einde. C maakt het milder. Zonder keus: A.

---

## 4. Scène-compleetheid

| Scène | Read-aloud (EN) | DC's | Gelukt | Mislukt | Wat de NPC wil | Uitgang | Tijdvak | Ontbrak, nu geschreven |
|---|---|---|---|---|---|---|---|---|
| Ontwaken | Ja (`s6_grove_visions`) | n.v.t. | n.v.t. | n.v.t. | Grannus: dat ze gaan | Zuiden | 10 | Overgang naar zuid (hieronder) |
| Zuidelijke Gaard | Ja (ch4 cheat card) | Ja | Ja | Klok af: geen regels | Thusnelda: sterven voor het dorp | Brug | 30 | Kloksronde, ontsnapping (§2.1), read-aloud golems |
| Botbrug | Aankomst ja; oversteek zonder gevecht nee | Ja | Ja | Ja | Naga's: de orde bewaken | K | 15 | Oversteek en trap omlaag |
| K | Ja (ch4 print, twee stukken) | Ja | Ja | Deels | Hoofdmannen: gehoord worden | J | 20 | Samengevoegde read-aloud, verkeerde nis, muur open |
| I | Ja (ch4 print) | Ja | Ja | Te zwaar | Yochlol: geboren worden | J | 10 | §2.4 |
| J | Deels (ch5 print, "three passages", klopt niet meer) | Ja | Ja | Duel: geen plafond | Vercingetorix: sterven | Drempel | 35 | Nieuwe aankomst, Zonnepad, duel-einde |
| Laatste minuut | Ja (ch5 print, "Final Death") | n.v.t. | | | | | | Bruikbaar zoals het is |
| Janus | Oud (boog met twee gezichten); plan heeft nieuwe vraag | n.v.t. | Ja | Ja | Een eerlijk antwoord | F | 5 | Nieuwe read-aloud |
| Glabrezu | Ja, maar bij de kristalster (ch4) | Insight 15 | Ja | Aanvallen: nee | De box open | Mars | 5 | Nieuwe read-aloud, regels §2.6 |
| Mars stapt uit het licht | Ja (ch5 "twelve stones", klopt niet met kaart F) | | | | Gevoed worden, onder de indruk raken | Ritueel | 5 | Nieuwe read-aloud |
| Ritueel | Alleen het breken | Ja | Ja | Vangnetten ontbraken | | Epiloog | 45 | Per-stap read-alouds, vangnetten §3.6 |
| Epiloog | Slotzinnen in plan | Groepsworp | Ja | 4d6 kan een PC doden | | Einde | 30 | Naar boven klimmen, Vindolanda, regel hieronder |

### 4.1 Uitgeschreven read-alouds (Engels) en ontbrekende regels (Nederlands)

**Ontwaken → zuiden (overgang)**
> *You eat the bread standing up. Nobody says much. South of the grove the oaks give way to birch, and the birch gives
> way to nothing, and in the nothing, faint as a fly in a closed room, you hear a man singing. It is Thusnelda's voice.
> He has gone ahead without you.*

**Zuidelijke Gaard: de golems scheuren los (klok af)**
> *The grinding stops. For one breath there is no sound at all. Then the two tallest stones split down the middle like
> bread, and what steps out of them has a face carved by the same hand that cut the war-rune. They do not look at the
> spear. They look at the blood on the centre stone, and then, slowly, at you.*
>
> *"Run," says Thusnelda, very calmly. "Run, and leave me. I have earned it."*

Regels: §2.1. Na de ontsnapping, buiten de ring, Thusnelda's regel van de cheat card: *"...Thank you."*

**Botbrug: de oversteek (geen gevecht)**
> *The serpents of spine and skull hang over the bone road, one on each side, green fire running down them like water.
> They do not come onto the road. They watch where you put your feet. The air between them starts to tick, the way a
> roof ticks before a storm.*

Na de worpen, aan de overkant:
> *The last of you steps off the bones onto stone. Behind you, the serpents hiss once, together, and sink back into the
> bile until only the green fire in their eyes shows. They were never guarding the door. They were guarding the order of
> the bones. Inside the skull's mouth a stair turns down into the dark, and from somewhere below comes a slow pulse, like
> a heart that has been starving for a very long time.*

**K: Ossuarium en hoofdmannen (samengevoegd)**
> *The stair ends in a round room, and its floor is a second skull, smaller than the hill, teeth picked out in inlaid
> bone. Around it, bones. Not scattered. Sorted: skulls with skulls, hands with hands, by size and by age, with a care
> that took someone years. In the far wall, three niches, each cut with one rune. And between you and the niches stand
> two suits of good Germanic mail with nobody inside them. They turn together.*
>
> *"We asked," says one, in a voice like wind in an empty longhouse. "It heard us. Why did it hear us?"*

Verkeerde nis (regel §2.3):
> *The bones shift all at once, with a sound like rain on a roof. In Rivia's arms the box hums, loud and pleased.
> Somewhere below, something has heard you knock.*

Juiste nis (OTHALAN):
> *The rune takes the bone like a lock takes a key. The skull's jaw grinds open in the east wall, and cold air comes
> through it smelling of iron and old ash. The two chieftains step aside. "Tell it true," one says. "That is all we have
> left to ask."*

**J: Hal van de Steen (vervangt "where the three passages become one")**
> *A long hall, its roof low enough to touch. At its centre, a slab of grey stone like a bier, and in each corner an iron
> fire-bowl, cold, packed with old pitch. He stands at the head of the bier. His armour is Gallic work two centuries out of
> fashion, rusted through where a living man would have died ten times over. He is not breathing. He raises his sword, not
> in threat, but the way a man raises a hand to greet someone he has waited for.*
>
> *"Again," he says, in Latin thick with an accent older than the Empire. "Always again. Tell me this time is the one
> that ends it."*

Zonnepad, vierde vuur aangestoken in de juiste volgorde:
> *The north bowl catches last, and the fire in it is not red. It is gold. The light runs along the walls like water
> finding its level, and for the first time in two hundred years there is noon under the hill. Vercingetorix lowers his
> sword and closes his eyes, and turns his face toward it.*

Verkeerde volgorde:
> *The flames gutter, all four at once, and the dark comes back thicker than before. Somewhere a sun has been asked to
> rise in the wrong place, and has refused.*

Duel klaar (3 treffers, 3 rondes, of de kampioen onder de helft):
> *He steps back and lets the point of his sword touch the floor. "Enough. You stood. That is all I asked of anyone." He
> kneels beside the bier and bares his neck. "With the sun, warrior. Not with iron. Iron has tried."*

Dan de "Final Death"-tekst uit `chapter05_print.html` (Scene 3), letterlijk bruikbaar. Daarna: *"Tell me... does Gaul
still stand?"* (plan).

**Drempel van Janus (deur J → F)**
> *The south door is not a door anymore. A figure stands in it, too tall for the frame, with a face on each side of his
> head: one, old and tired, turned toward you and the gold light; the other, young, turned toward the red light beyond.
> Both faces open their eyes at the same moment. The old one looks at Julia Jana and almost smiles.*
>
> *"Child of my house. You came the long way." Then, to all of you, both voices a breath apart: "A door closes from one
> side. Who will stand on the far side?"*

**F: aankomst en het koopje**
> *A square chamber, four round pillars, and at its centre an altar that glows red from the inside like iron left in a
> forge. Chains run from rings in the altar to four great winches at the foot of the pillars, every link scored and
> stretched. On the north side of the altar stands a chair of black iron with four iron arms, open, waiting. Something
> large and polite rises from beside the altar: four arms, a dog's head, pincers folded like a clerk's hands. It speaks
> in very good Latin.*
>
> *"Soldiers. Let us not be crude. Every one of you wants something. I can give it. The price is only a lid."*

**Mars stapt uit het rode licht** (na weigeren, of meteen als het koopje geschrapt is)
> *The red light in the altar leans toward you, the way a fire leans toward a draught. The demon stops talking. A hand
> comes out of the light, larger than a man's, in bronze that glows like a forge, and closes on the demon's shoulder,
> and the demon is simply not there anymore. Then he steps out after it. Armoured, crested in red, a bundle of pilum
> across his back. He is thin. Even a god can be thin.*
>
> *"You were bought," says Mars, to the place where the demon stood. "I am paid." Then he looks at the box, and smiles.*

Daarna zijn regels uit het plan en tabblad "4 · Antechamber" van `cheat_card_ch5`. Lees **niet** de oude "MORTALS ...
now choose"-tekst: er is geen keuze meer.

**Ritueel: alle vier de kettingen vast**
> *The fourth chain snaps taut with a sound like a great bow being strung. All four winches groan at once. The bronze on
> Mars cracks along every seam, and for the first time you can see what is under it: not flesh. Heat, and hunger.*

**Ritueel: de bloedlijn doorgesneden**
> *The last word of the binding, spoken backwards, does not echo. It is simply gone, and something goes with it: a thread
> you did not know you could feel, running from the spear in the box to every war you have ever heard of. Mars staggers.
> One of his hands goes slack around its pilum.*

**Ritueel: iemand gaat in de zetel zitten**
> *The iron is warm, the way a chair is warm when someone has only just stood up from it. The four arms close, not
> roughly. Gently. The way you would close a door on a sleeping child.*

**Vangnet "Enough" (3:15)**
> *Mars lowers his pilum. He looks at you the way a teacher looks at a slate full of mistakes, and the right answer
> scratched in at the bottom. "Enough," he says. "Finish it. I am tired of watching you almost."*

**Vangnet "All down"**
> *The last of you hits the stone. The red light dims, as if it is holding its breath. Mars stands over you and does not
> strike. "No," he says. "Not like this. I want witnesses, not corpses." He steps back to the altar. "Get up. Finish it,
> if you can."*

Het breken van de speer en Mars' laatste woorden per graad: plan §5, ongewijzigd.

**Epiloog: naar boven (vóór Thusnelda en Vindolanda)**
> *The stair is longer going up. Nobody counts the steps. Behind you, the red light is gone, and in the dark where it
> was, someone is sitting very still in an iron chair, keeping watch. Then there is grey light ahead, and rain, the
> ordinary northern kind, and the skull's mouth, and outside it, the world.*

**Regel epiloog (NL):** de groepsworp bij Duur (2d6) en Bijna mislukt (4d6) kan **niemand doden**: wie op 0 komt, wordt
naar buiten gedragen en houdt er een litteken aan over (de speler beschrijft het). Bij Bijna mislukt zijn de gaven al op;
geen extra straf nodig.

**Vindolanda (kort, vóór "een jaar later")**
> *Vindolanda smells of woodsmoke and wet wool and bread. Legate Corvinus receives you in the principia with the door
> shut. He reads his own sealed orders in your hands, says nothing for a long time, and then reaches for Lucius's
> letters and his seal. He reads each name aloud as he presses the wax.*

Daarna: lees elke naam (plan §5), en de vraag per speler: *"Where are you a year later?"*

---

## 5. Timing

### 5.1 Plan tegen werkelijkheid

| Beat | Plan (min) | Realistisch (min) | Waarom |
|---|---|---|---|
| Ontwaken | 10 | 10 (30 als level-up nog moet) | **Level-up vooraf**, anders gaat het hier mis |
| Zuidelijke Gaard | 30 | 30-40 | Spelers argumenteren graag; de klok helpt |
| Botbrug | 15 | 10-15 | |
| K | 20 | 20-25 | Biecht + bewijs |
| I (optioneel) | 10 | 10 | Standaard schrappen |
| Pauze = korte rust in K | 15 | 15 | |
| J Vercingetorix | 35 | 30-40 | Duel 10-15, Zonnepad parallel, laatste minuut 5-10 |
| Janus, koopje, Mars | 15 | 10-15 | |
| Ritueel | 45 | 40-55 | 3-5 rondes × 8-10 min |
| Epiloog | 30 | 25-30 | |
| **Totaal** | 225 + 15 buffer | **≈ 215-255** | Zonder I past het alleen als de checkpoints hieronder worden gehandhaafd; met I alleen als je vóór loopt |

### 5.2 Harde checkpoints

| Tafeltijd | Moet | Zo niet |
|---|---|---|
| **0:45** | Uit de Zuidelijke Gaard | De golems ontwaken nu (ontsnappingsronde, 5 min) |
| **1:00** | Op de botbrug | Brug als één worp per speler, 5 min |
| **1:05** | Beslis over I | Ben je niet vóór op schema: I schrappen, niemand straffen (§2.4) |
| **1:25** | Pauze begint (korte rust in K) | Hoofdmannen zeggen OTHALAN zelf; pauze naar 10 min |
| **1:40** | In J (plan) | Geen duel: hij knielt, 10 min |
| **2:20** | Uit J | Laatste minuut naar één vraag plus "does Gaul still stand?" |
| **2:30** | Initiatief in F (plan) | Glabrezu schrappen, Janus één vraag, Mars' openingszin en meteen initiatief |
| **3:15** | **Speer gebroken** | Vangnet "Enough" (§3.6, punt 1) |
| **3:25** | Epiloog begonnen | "Een jaar later" naar één zin per speler; minimaal 15 min epiloog |

### 5.3 Schrapvolgorde (plan, aangevuld)
1. Bloedgroei I. 2. Glabrezu-koopje. 3. Zuidelijke Gaard naar de 10-min-versie. 4. Botbrug naar 5 min. 5. Vercingetorix
knielt zonder duel. 6. Janus naar één zin en de deur gaat open. 7. "Een jaar later" naar één zin per speler.
**Nooit:** de laatste minuut van Vercingetorix (desnoods één vraag), het ritueel, de epiloog.

### 5.4 Garantie dat het einde komt
- **De speer breekt altijd.** De Spanning bepaalt alleen de prijs (plan §5).
- Vangnetten die niet van dobbelstenen afhangen: de **klok om 3:15**, **iedereen neer**, **6 Spanning**, de **zetel die
  zelf iemand neemt**, en **niemand kan F uit** (§3.6).
- Niemand sterft buiten eigen keus: golems, brug en epiloog leggen hooguit neer; in F alleen via drie mislukte death
  saves, met de zetel als alternatief.

---

## 6. Voor zondag

**Vóór de sessie navragen:** wie heeft Myling's Rest (de drager van de jongen)? Wie heeft het lied van Hild geleerd?
Wie hoorde de raadsels van de grove-lights? Dat bepaalt welke aanwijzingen er al zijn (§7).

**Huiswerk spelers (vrijdag sturen):** level 7 op het blad, HP, spreuken (Julia Jana: Twilight Sanctuary paraat; Iris en
Julia Jana: radiant opties), en de vraag aan Ursula: "Your axe is in the box. What do you fight with until then?"

**Op tafel:** Spanning-teller 0-6, de vijf gaven als kaartjes, Handout 10 (`handouts/handout_10_mark_of_mars.html`),
Lucius' brieven, zegelring, OTHALAN-teken, houten paardje, Corvinus' bevel.

**Dit blok uit deze audit printen of open hebben:** "Mars, Uitgehongerde Avatar: blok voor vanavond" (§2.7) en §3.

### 6.1 Verouderd materiaal dat je zondag open kunt hebben (niet gebruiken)
| Bestand / tabblad | Wat verouderd is |
|---|---|
| `cheat_card_ch5.html`, "⚙ Pre-Session" | Noemt `3nov.cmpgn` (gebruik `15nov.cmpgn`), Zombies, Wight, Specters, Shadow Demons |
| `cheat_card_ch5.html`, "0 · Descent" en "2 · 3 Passages" | Kristalster en drie gangen: geschrapt |
| `cheat_card_ch5.html`, "⚖ The Choice" | Drie eindes: er is er nog maar één. Alleen de regels van optie 1 gelden, met de aanpassingen uit het plan en §3 hier |
| `cheat_card_ch5.html`, "4 · Antechamber" | Mars-blok origineel (4 aanvallen, 3 legendary). Openingszin en box-reactie zijn wel bruikbaar |
| `chapter05_print.html`, Scene 0-2, Scene 5 read-aloud ("twelve stones", "now choose"), The Choice | Zie hierboven |
| `chapter05_print.html` en `final_statblocks.html`, Mars "Not to Be Killed" | "The choice still has to be made": vervangen door de regel in §2.7 |
| `final_statblocks.html`, Vercingetorix Relentless / Bound | Sunken Armory en Convergence Hall: zie §2.5 |
| `chapter04_print.html`, Scene 5 (verkeerde nis: 2 skeletten), Scene 8-9 | Skeletten weg (§2.3); Minor Altar en Core Room zijn nu J en F |

---

## 7. Puzzels: oplossing, aanwijzingen, hintladder, tijdvak

Hintladder overal hetzelfde: **stap 1** in de wereld (iets gebeurt of iemand zegt iets), **stap 2** een worp of een
herinnering aan wat ze al hebben, **stap 3** een NPC zegt het. Ga een stap verder als de tafel 2-3 minuten vastzit.

### 7.1 OTHALAN-raadsel (K, drie nissen)
- **Oplossing:** OTHALAN (thuis, erfenis). **Eenduidig: ja.** FEHU (vee) is verleidelijk na Eburwins drie koeien, TIWAZ
  is de bedoelde val. Beide fout-antwoorden hebben nu een gevolg zonder gevecht (§2.3).
- **Aanwijzingen (waar gegeven):** Tanit's visioen in S6 noemt het bijna letterlijk ("the home-rune, the one burned on the
  box") · het OTHALAN-teken in Rivia's box (S4, ingebrand) · Lucius' amberen teken (S4 buit) · het enige woord van de jongen,
  "Home" (S5-S6) · stap 3 van de Rite of Rest was OTHALAN (S6, standaard gedaan) · kerfstokken in de schedelmond (ch4 buit;
  ligt er nog, want het naga-gevecht is geschrapt: leg ze neer).
- **Hintladder:** (1) de OTHALAN in de box gloeit warm als iemand bij die nis staat. (2) Tanit: "You have seen this room
  before" (haar visioen), of Religion/History DC 13 op de kerfstokken. (3) De hoofdmannen: *"Home. Put the home-rune in the
  wall."*
- **Tijdvak:** 5 minuten. Na twee foute pogingen: stap 3.

### 7.2 Het Zonnepad, O-Z-W-N (J, vier vuurschalen)
- **Oplossing:** oost, zuid, west, noord. **Eenduidig: bijna.** Twee problemen:
  - Het voorstel zet de schalen "in de hoeken". De hoeken van een rechthoekige hal zijn NO/ZO/ZW/NW, geen windrichtingen.
    **Fix:** zet de schalen midden tegen elke wand (J is 8×4 vakken: oost en west op de korte wanden, noord en zuid midden
    op de lange; de zuidschaal naast de deur naar F).
  - Onder de grond weet niemand waar oost is. **Fix:** in elke schaal is een zon gegoten, zoals op het heiligdom in S6:
    opkomend (oost), hoog (zuid), ondergaand (west), donker (noord). Dan is het een herkenningspuzzel, geen kompaspuzzel.
- **Aanwijzingen:** de eerste droom in de gaard (S6, aan de hele tafel voorgelezen: vier vuren in die volgorde) · Hild's
  slaapliedje (S6; navragen wie het leerde) · het raadsel van de oude völva "born, tallest, bleeding, asleep" (S6, alleen
  als ze het hoorden) · de zonnesnijwerk op het Belatucadrus-heiligdom (S6) · Grannus: "a fire walks round the sky".
- **Hintladder:** (1) Vercingetorix neuriet de melodie van het slaapliedje tijdens het duel (hij kent het, het is ouder
  dan Rome). (2) Investigation DC 13: het roet is het dikst in de oostschaal en het dunst in de noordschaal; of herinner
  de tafel aan de eerste droom. (3) De gave van Iris (de veer) of de Grannus-stem: *"Born, tallest, bleeding, asleep."*
- **Blokkeert het?** Nee: radiant (Julia Jana, Iris' Starry Form) laat hem ook sterven. Het Zonnepad is de mooie weg.
- **Tijdvak:** loopt parallel aan het duel; als het duel klaar is en de vuren niet branden: stap 3 en klaar.

### 7.3 Thusnelda's valse ontbinding (Zuidelijke Gaard, golemklok)
- **Oplossing:** bewijzen dat de stenen Mars voeden, of hem fysiek wegtrekken. **Eenduidig: ja**, meerdere wegen.
- **Aanwijzingen:** de botten van de jongen onder het noordaltaar (S6; Rite gedaan = ze weten dat hij daar vermoord is) ·
  Iris' visioen: "the stones drink" (S6) · Grannus: "Blood there does not reach me. It runs downhill, to the skull" (S6, als
  ze met hem spraken) · TIWAZ-krassen op de ketel (S6, als bekeken) · het raadsel van de oude völva (S6, als gehoord) ·
  ΗΛΙΟΣ onder de TIWAZ-krassen: **Julia Jana en Tanit lezen Grieks** (sheets), dus dit werkt zonder worp.
- **Let op:** de box binnen 30 ft geeft nadeel op Persuasion; bewijs geeft voordeel. Samen: een gewone worp tegen DC 14.
  Zeg dat de box ook buiten de ring kan blijven.
- **Hintladder:** (1) Thusnelda zelf: *"Those marks were not here when I was six. Someone cut them."* (2) De stenen
  malen; *"That is not the sound I was told. They should be singing."* Plus een herinnering: "Wat zagen jullie bij het
  noordaltaar?" (3) Gerlind's woorden of de Griekse letters worden zichtbaar in het ochtendlicht: dan de 10-min-versie
  (één goede zin is genoeg).
- **Tijdvak:** 2 kloksrondes (§2.1), daarna ontsnappingsronde.

### 7.4 De botbrug
- **Oplossing:** uitspreiden, de randen mijden. **Eenduidig: ja.**
- **Aanwijzingen:** Ursula's visioen (S6, "the line is the danger") · de Warrior-grove-light: "Walk the road apart, not in a
  line" (S6, als gehoord).
- **Hintladder:** (1) de naga rijst op, de lucht knettert blauw langs de weg (ze zien het komen). (2) Arcana/Religion DC 13:
  voordeel op de Dex-save en de bliksem gaat langs de lengte van de weg. (3) Tegen Ursula's speler: *"You have dreamed
  this road."*
- **Tijdvak:** 10-15 minuten, één worp per speler.

### 7.5 Janus' vraag
- **Oplossing:** elk oprecht antwoord ("ik", een naam, of "we weten het nog niet, maar iemand zal het doen"). Alleen
  liegen of weglachen kost het voordeel. **Eenduidig:** ja, als jij "oprecht" ruim leest.
- **Aanwijzingen:** Julia Jana's visioen en Janus' antwoord (S6: "someone must stand on the far side") · Vulcan aan Rivia
  ("someone must stay") · Vercingetorix' laatste woorden ("Someone has to stay").
- **Hintladder:** (1) Janus wacht; het oude gezicht kijkt naar Julia Jana. (2) Het jonge gezicht, alleen tegen haar: *"You
  already know the price. Say who might pay it."* (3) *"Then you will answer it inside."* en de deur gaat open, zonder
  voordeel.
- **Tijdvak:** 3 minuten.

### 7.6 Het Ontbindingsritueel (kettingen, bloed, zetel + slag)
- **Oplossing:** de drie stappen in volgorde (§3.2), plus vooraf speer en bijl scheiden. **Eenduidig: ja**, mits de spelers
  de volgorde kennen; die komt drie keer langs.
- **Aanwijzingen:** Janus aan Julia Jana (S6: "the chains, the blood, the frame") · Vulcan aan Rivia (S6: chain, lock, seat;
  "do not forge, bind") · Julia Jana's visioen (S6: ijzeren troon met vier armen) · alle grove-lights bij vertrek (S6: "four
  iron arms that wait to close") · **Vercingetorix' laatste minuut (S7: winches, binding achterstevoren, aambeeld, iemand
  blijft)**. Die laatste is de belangrijkste: **schrap nooit zijn geheim**, ook niet in de kortste versie.
- **Zwakke aanwijzing:** "speer en bijl scheiden". In het visioen van Rivia staat het alleen als beeld (ze praten met elkaar,
  de box barst). De uitgesproken zin "Part them before the end" was het *voorgestelde* antwoord op een vraag die Rivia niet
  stelde. **Daarom de hint bij de drempel (§3.1).**
- **"De binding achterstevoren uitspreken":** de spelers hoeven geen woorden te kennen; het is een worp. Laat wie het doet
  één zin zeggen (Tanit's biecht, de naam van de jongen, Vercingetorix' "Tell me does Gaul still stand"): mooi, geen eis.
- **Hintladder per stap:** (1) Mars spot: *"Not yet. You have not even held me."* (stap te vroeg) of de kettingen rammelen
  naar wie er het dichtst bij staat. (2) Religion/Arcana DC 10 (gratis, geen actie): herinner ze aan Janus' drie woorden.
  (3) De stem van Vercingetorix uit de as, of Thusnelda: *"Chains. Blood. Frame. He told you."*
- **Tijdvak:** start uiterlijk 2:30, speer gebroken uiterlijk 3:15 (vangnet §3.6).

---

## 8. Statblokken: final_statblocks.html tegen de MapTool-tokens

Gelezen uit `Maptool/maps/campaign/FINAL_Sessions_6_7/*.rptok` (MaxHP, AC, CR). De aparte MapTool-audit kijkt naar de
save zelf; dit zijn alleen de tokenbestanden.

| Wezen | final_statblocks | Token | Klopt? | Opmerking |
|---|---|---|---|---|
| Mars | AC 22/16, HP 300, CR 20 | AC 22, HP 300, CR 20 | Ja | Afstemming en AC 16 na de kettingen moet je **met de hand** bijhouden |
| Vercingetorix, Bound | AC 18, HP 150, CR 11 | 18 / 150 / 11 | Ja | In de save staat ook `Vercingetorix_the_Red` (creature_stats: AC 16, HP 112, CR 5): **niet gebruiken** |
| Wraith (S6 en S7) | 13 / 67 / 5 | 13 / 67 / 5 | Ja | |
| Yochlol, gestating | AC 15, HP 68 (+40), "treat as CR 6" | 15 / 68 / CR 6 | Ja | Voor de finale-versie (40 HP): HP met de hand op 40 zetten |
| Glabrezu | 17 / 157 / 9 | 17 / 157 / 9 | Ja | |
| Thusnelda (S6 en S7) | 12 / 27 / 1 | 12 / 27 / 1 | Ja | |
| Bone Naga | 15 / 58 / 4 | 15 / 58 / 4 | Ja | Alleen decor |
| Skeleton (S6 en S7) | 13 / 13 / 1/4 | 13 / 13 / 1/4 | Ja | |
| Shadow Demon (S6 en S7) | 13 / 66 / 4 | 13 / 66 / 4 | Ja | Vanavond niet nodig |
| **Myling** | AC 11, HP 13, CR 1/2 | **AC 12, HP 22, CR 1** | **Nee** | Token heeft de Specter-waarden (de "omgeslagen" jongen). Rite gedaan = niet nodig |
| **Stone Golem** | Niet in final_statblocks | Geen token in deze map (plan: "staat al in de save") | **Afwijking** | Cheat card ch4: **HP 178** (= Monster Manual); `scripts/creature_stats.json`: **HP 120**. Gebruik 178, of beter: de ontsnappingsronde (§2.1), dan maakt HP niet uit |
| Janus | Geen statblok | AC 20, HP 100, CR 0 | n.v.t. | Vecht nooit |
| Wight-generaal | Geen eigen blok | AC 14, HP 45, CR 3 (Wight) | n.v.t. | Alleen cameo, standaard niet gebruikt |
| Caesar's Chain Winch | n.v.t. | Geen waarden | Goed zo | Object |
| IJzeren zetel, 4 vuurschalen, 3 nissen | n.v.t. | **Bestaan niet** | Ontbreekt | Simpel object-token met label (plan §6) |

**Tekstfouten in statblokken** (alleen gemeld, niet aangepast): Vercingetorix' Relentless noemt het geschrapte Sunken
Armory-zwaard en "Convergence Hall"; Mars' "Not to Be Killed" zegt "the choice still has to be made". Zie §2.5 en §2.7.

---

## 9. Losse verhaaldraden (beloofd in de log of eerdere prep, komen in S7 niet terug)

| Draad | Waar beloofd | Komt in S7 terug? | Voorstel (één zin, epiloog of onderweg) |
|---|---|---|---|
| Lucius' 4 bewakers, zonder officier in het bos | Log S4 | Nee | Vindolanda: ze kwamen een maand later binnen; Corvinus vroeg wie Lucius' zegelring droeg |
| Sigrun verkocht nieuws aan "Vercingetorix' mensen" | Ch4 (vijandig dorp) | Nee, en die mensen bestaan niet meer na zijn dood | Laten liggen, of in de epiloog: Sigrun's kar staat bij de schedelmond, ze biedt nog steeds 500 voor de lege box |
| Het vijandige dorp: Eburwin, Folkmar, Gerlind, Hild | Log S6 | Alleen "Hild kijkt hen aan" bij Schoon | Per graad één beeld: Eburwin zet een speer bij de huispaal (vrede), Folkmar's dolk komt terug, Gerlind zingt (als Thusnelda zit) |
| Eburwins drie koeien aan de hoofdmannen | Ch4 | Nee | Laat de hoofdmannen in K het noemen in de biecht: "Even the headman paid. Three cows." |
| Senator Brutus (brede purperen streep) | Log, Tanit's vraag S6 | Alleen als epiloog-haakje (Julia Jana's vader) | Goed zo; zorg dat de biecht in K de naam geeft, anders is het bewijs dun |
| Cultusdagboek "uit de linkergang" | Plan §2: wordt bewijs in N/K | De gang is geschrapt | Leg het dagboek in N, of schrap de verwijzing |
| De kristalster (S6 Core Room) | Ch4/ch5 prep, log | Nee (route K-J-F) | Het rode altaar in F ís de ster: zeg het in de F-read-aloud ("a crystal shaped like a broken star burns inside it") |
| Thusnelda's rune-staf (augury 1/dag) | Ch4, "saved, convinced" | Nee | Hij kan hem geven aan wie het hardst argumenteerde; één augury vóór F (Weal: Janus; Woe: de box) |
| Grannus en Sirona | S6, visioenen | Alleen via de gaven | Epiloog Schoon: de bronnen in de gaard zijn warm, het gouden licht is terug |
| Corvinus' "echte arc" en zijn verzegelde bevel | Log | Ja (epiloog) | Goed |
| Varro (gedood door Ursula) | Log | Ja, wijnbekertje in de epiloog | Goed |
| Augur Cassia | Log | Ja, epiloog | Goed |
| Iris' familie en schaduw | S6 visioen + optionele regel | Ja, epiloog | Goed; check of Iris een niet-strijder doodde |
| Wight-generaal uit sessie 1 | Ch5 prep | Alleen als gespaard (standaard nee) | Goed |
| Brian's personage | Log | Nee, speelt niet | Eén zin in Vindolanda als Chris dat wil |
| De 15 aurei, tessera | Log S4 | Nee | Niet nodig |
| Gemaakte beloften tussen PC's en NPC's in S6 (hostiel dorp: "the box goes south and never stays the night") | Ch4, alleen als de eed gezworen is | Nee | Navragen; zo ja, laat Eburwin in de epiloog vragen of ze woord hielden |
