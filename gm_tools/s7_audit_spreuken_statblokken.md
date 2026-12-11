# Sessie 7 (FINALE): audit van spreuken, statblokken, moeilijkheid en macro's

> Opgesteld in de nacht van 11 op 12 dec 2026, voor zondag 13 dec. Bronnen: `players/` (bladen en JSON),
> `gm_tools/s7_audit_spelers.md`, `s7_audit_encounters.md`, `s7_audit_macros.md`, `s7_avondboek.md`,
> `s7_finale_plan.md`, `final_statblocks.html`, en de MapTool-save `Maptool/campaigns/5e/s7_finale.cmpgn`
> (alleen gelezen, met `zipfile`; de save is niet aangeraakt).
> Referentie voor regels: SRD 5.1 (2014) en, waar het verschilt, SRD 5.2 (2024). Features uit Tasha's en Monsters of
> the Multiverse (Twilight, Stars, Armorer, Eloquence, Shadar-kai, Aasimar) en monsters buiten de SRD (yochlol,
> shadow demon, bone naga) staan hier alleen met naam en getal, niet met hun regeltekst.
>
> **Leesregel:** OK = klopt. **FOUT** = klopt niet, met de juiste waarde en de som. **NEEDS CHRIS** = een keuze of iets
> wat alleen Chris of de speler weet. Regels in het Nederlands, wat spelers horen in het Engels.

---

## 0. In het kort (voor in de auto)

1. **Regelversie:** alles in de repo is op **2014** gebouwd (standaard in `s7_OPEN_VRAGEN.md`, vraag A1). Deze audit
   rekent met 2014. Waar 2024 anders uitpakt, staat dat erbij.
2. **Vier fouten in de spelersaudit, nu verbeterd:** Iris heeft **3** gratis Guiding Bolts en **3** teleports (niet 2),
   Ursula's +2-bijl doet **1d12+8** in rage (niet +9), en Sleep op Thusnelda werkt op het laagste niveau meestal
   **niet** (hij heeft 27 HP, Sleep op niveau 1 gemiddeld 22). Julia's Radiant Soul is onduidelijk: doc +7, macro +3,
   blad 4 (vraag voor Chris).
3. **De monsters in de save kloppen bijna allemaal** met hun statblok. Echte fouten: de Stone Golem laat bij Slow een
   **Con**-save doen, dat moet **Wis** zijn; Mars en Vercingetorix hebben een paar saves die één punt afwijken; de
   Shadow Demon-token heeft DEX 15 waar het blok 17 zegt (speelt vanavond niet).
4. **Macro's:** alle monstergetallen gaan nu alleen naar de GM, overal echte dobbelstenen, nergens "raak" of "mis"
   automatisch. Nog over: de oude zichtbare token **Thusnelda** (zonder "1") toont getallen aan iedereen; vier
   PC-macro's rekenen verkeerd (Twilight Sanctuary, Defensive Field, Ursula's "Mary", Iris' Guiding Bolt-tekst);
   een paar knoppen hebben een oud label. Alles staat in §6 voor de MapTool-agent.
5. **Moeilijkheid:** de Gaard, de brug, de hoofdmannen en de glabrezu zijn bewust **geen gevecht**. Vercingetorix in een
   volledig gevecht is **GOED, aan de makkelijke kant** zodra Julia Twilight Sanctuary en Spirit Guardians gebruikt.
   Mars is **GOED als ritueel** (de spanning zit in de worpen en de Spanning-teller), maar **te makkelijk als lichamelijke
   dreiging**: gemiddeld valt er nog geen één PC. Drie kleine knoppen om dat te verhelpen staan in §4, als keuze voor Chris.
6. **Belangrijk voor de save:** op de S7-kaart (BloodOmenss) staan **geen PC-tokens**; ze komen via de Portal-knop van
   Fort Vindula. En de PC-tokens zijn nog level 5 (SpellSaveDC 13, Tanit prof +2).

---

## 1. Regelversie: 2014 of 2024

**Basis vanavond: 2014.** Alle statblokken staan in 2014-vorm (Monster Manual 2014 / SRD 5.1), de DC's in het plan zijn
daarop gemaakt, en Twilight, Stars, Armorer en Eloquence bestaan in de 2024-spelersgids niet. Julia's blad is wel het
2024-formulier, maar de inhoud is 2014. Chris beslist (OPEN_VRAGEN A1); de standaard is 2014.

**Waar 2024 anders uitpakt (alleen deze punten doen ertoe):**

| Onderwerp | 2014 (basis) | 2024 | Effect vanavond |
|---|---|---|---|
| Channel Divinity (Julia, Cleric 7) | 2 per short rest | 3 per long rest, 1 terug bij short rest | 2024: één Sanctuary of Turn extra |
| Destroy Undead (Cleric 5) | gekeerde ondode tot CR 1/2 vernietigd | vervangen door Sear Undead (radiant d8's, aantal = Wis-mod) | Skeletten in J: 2014 weg, 2024 alleen schade |
| Turn Undead | Wis-save of "turned" (eigen toestand) | Wis-save of **Frightened** + Incapacitated | **Vercingetorix is immuun voor Frightened**: in 2024 werkt Turn Undead op hem niet, in 2014 wel (≈ 40%) |
| Blessed Strikes / Divine Strike (Julia) | Divine Strike pas op Cleric 8 | Blessed Strikes op Cleric 7 | 2024: +1d8 radiant per beurt of sterkere cantrips |
| Countercharm (Tanit) | Bard 6 | Bard 7, als reactie | 2024: Tanit (Bard 6) heeft het niet |
| Frenzy (Ursula) | extra aanval als bonus action, daarna 1 exhaustion | extra schade-dobbelstenen, geen exhaustion | 2024: geen derde aanval |
| Sleep (Julia) | HP-pool (5d8 op niveau 1) | Wis-save, eerst Incapacitated, dan slapend | Thusnelda: 2014 meestal niet, 2024 ≈ 50% |
| Healing Word / Cure Wounds | 1d4 / 1d8 + mod | 2d4 / 2d8 + mod | 2024 meer genezing |
| Great Weapon Master (Ursula) | −5 te raken / +10 schade | geen −5, + prof schade | macro "Great weapon master" is 2014 |
| Moeilijkheid | XP-drempels × multiplier | XP-budget per PC, geen multiplier | zie §4 |

---

## 2. De vijf PC's op level 7: spreuken en kenmerken gecontroleerd

Prof +3 voor iedereen (level 5 tot en met 8). Gecontroleerd tegen bladen (`JuliaUpdated5.pdf`, `Tanit Character sheet -
with Warlock.pdf`), tokens in de save en JSON. **"Doc"** = de waarde in `s7_audit_spelers.md` §1.

### Iris (Druïde 7, Circle of Stars, Shadar-kai), WIS 16, DEX 18

| Wat | Doc | Controle en som | Oordeel |
|---|---|---|---|
| Spell save DC | 14 | 8 + 3 (prof) + 3 (Wis) = 14 | OK |
| Spell attack | +6 | 3 + 3 = +6 | OK |
| Slots level 7 | 4/3/3/1 | volle caster level 7 | OK |
| Wis-save | +6 | 3 + 3 | OK |
| Guiding Bolt gratis (Star Map) | 2×/LR | aantal = **proficiency bonus** = **3×/LR**. De JSON zegt 2 uit de tijd van prof +2. | **FOUT, nu 3×** (aangepast) |
| Guiding Bolt schade | 4d6 radiant | niveau 1: 4d6 | OK |
| Starry Form Archer | 1d8+3 radiant, bonus action | 1d8 + Wis-mod | OK |
| Starry Form Dragon | worp minimaal 10 op Int/Wis en concentratie | klopt (9 of lager telt als 10) | OK |
| Cosmic Omen (L6) | reactie, +1d6 of −1d6, 3×/LR | aantal = prof = 3. **Let op:** per lange rust is het óf de plus-versie óf de min-versie (een d6 na de rust bepaalt welke). | OK, aangevuld |
| Raven Queen's Blessing (teleport 30 ft) | 2×/LR | aantal = **proficiency bonus** = **3×/LR**; weerstand tegen alle schade tot haar volgende beurt (vanaf level 3) | **FOUT, nu 3×** (aangepast) |
| Wild Shape | CR 1/2, niet vliegen | 2014, druïde 4-7 | OK |
| Polymorph (aanname) | Giant Ape, 157 HP | Polymorph is niveau 4, Iris heeft 1 slot van 4; Giant Ape CR 7 ≤ level 7 | OK |
| Daylight, Conjure Animals, Moonbeam | | allemaal op de druïdenlijst, juiste niveaus | OK |
| Macro Primal Savagery | | 2d10 (level 5+) | OK |
| Macro Guiding Bolt | | 4d6 klopt; tekst zegt "Free cast 2/LR" | **FOUT in tekst** (§6) |

### Julia Jana (Cleric 7, Twilight, Aasimar), WIS 18

| Wat | Doc | Controle en som | Oordeel |
|---|---|---|---|
| Spell save DC | 15 | 8 + 3 + 4 = 15 (blad zegt ook 15) | OK |
| Spell attack | +7 | 3 + 4 | OK |
| AC | 21 | blad en token 21 | OK (de encounter-audit had 18, nu verbeterd) |
| Slots | 4/3/3/1 | volle caster 7 | OK |
| Channel Divinity | 2 per short rest | 2014 Cleric 6 | OK (2024: zie §1) |
| Twilight Sanctuary | 1d6+7 temp HP, of Charmed/Frightened beëindigen | 1d6 + clericlevel; **geen concentratie** | OK. De macro is **FOUT** (rekent 1d6 + Wis-mod en zegt "conc"), §6 |
| Steps of Night | vliegen in schemer, 3×/LR | aantal = prof = 3 | OK |
| Destroy Undead | tot CR 1/2 | 2014 Cleric 5 | OK |
| Radiant Soul (Aasimar) | +7 radiant | Oude Aasimar (Volo's): extra schade = **level = +7**. Nieuwe Aasimar (MotM): = **prof = +3**. Het blad zegt "4", de token-macro +3. Welke versie speelt Julia? | **NEEDS CHRIS** (doc niet aangepast) |
| Healing Hands | | nieuwe Aasimar: aantal d4 = prof = **3d4** op level 7; oude Aasimar: HP = level = 7. Macro zegt 2d4 (prof +2, level 5). | **NEEDS CHRIS** (hangt af van versie; §6 #18) |
| Sleep (domeinspreuk) | "hij valt in slaap" | Thusnelda 27 HP. Niveau 1: 5d8, gem. 22,5, ≈ 25% kans. Niveau 2: 7d8, gem. 31,5, ≈ 70%. Niveau 3: 9d8, ≈ 95%. | **FOUT, nu "slot van niveau 2 of hoger"** (aangepast) |
| Aura of Life, Greater Invisibility | domein L7 | Twilight-domeinspreuken niveau 4 | OK |
| Spirit Guardians, Revivify, Remove Curse, Death Ward, Guardian of Faith, Banishment | aanname | allemaal clericlijst, juiste niveaus; maar **één** slot van niveau 4 | OK |
| Silence, Zone of Truth, Sending, Daylight | | clericlijst | OK |
| Divine Intervention | niet op 7 | pas Cleric 10 | OK |
| Macro Toll the Dead | | 2d8 / 2d12 (level 5+) | OK |
| Macro Healing Word | 1d4 + Wis | 2014 | OK |

### Rivia Calida Mendera (Artificer 7, Armorer, Rock Gnome), INT 18

| Wat | Doc | Controle en som | Oordeel |
|---|---|---|---|
| Spell save DC / attack | 15 / +7 | 8 + 3 + 4 / 3 + 4 | OK (token zegt nog 13) |
| Slots | 4/3 | halve caster, artificer 7 | OK |
| Saves | Int +7, Con +5 | 4+3, 2+3 | OK |
| Thunder Gauntlets | 2 aanvallen, 1d8+4 thunder, +7 | Int-mod naar raken en schade; Extra Attack op 5 | OK |
| Defensive Field | 7 temp HP | = artificerlevel (7) | OK. De macro is **FOUT** (geeft prof = 3), §6 |
| Flash of Genius (L7) | +4, 4×/LR | Int-mod, aantal = Int-mod | OK |
| Tool Expertise | "≈ +10" | dubbele prof = +6. Plus Int (+4) = +10, plus Str (+2) = +8, plus Dex (+1) = +7. Welke ability bij de winch? | **NEEDS CHRIS** (standaard: Int, de winch is een mechaniek) |
| Infusies | 3 voorwerpen | level 6-9: 6 bekend, 3 tegelijk | OK |
| Armorer-spreuken | Magic Missile, Thunderwave, Mirror Image, Shatter | klopt | OK |
| HP | ≈ 52 | Fort Vindula-token 38 op L5, library-token **45**. Welke klopt? | **NEEDS CHRIS** |
| Macro Booming Blade | | 1d8+Int, +1d8 thunder, 2d8 bij bewegen (level 5+) | OK |
| Macro Thunderwave | | 2d8, tekst "+1d8 per slot above 2nd" moet "above 1st" zijn | klein (§6) |

### Tanit bint Abdmelqart (Bard 6 / Warlock 1 aanname, Eloquence + Hexblade, Halfling), CHA 17

Nu op het blad: **Bard 4 / Warlock 1 = level 5**, prof al +3, HP 30. De token in de save staat nog op prof +2 en 23 HP.

| Wat | Doc | Controle en som | Oordeel |
|---|---|---|---|
| Spell save DC / attack | 14 / +6 | 8 + 3 + 3 / 3 + 3 (blad: 14 / +6) | OK |
| Persuasion | +9, minimum 19 met Silver Tongue | blad: **+9** (expertise). Silver Tongue: 9 of lager telt als 10, ook bij nadeel op beide dobbelstenen | OK |
| Slots | 4/3/3 + 1 pact slot | multiclass: bardlevel 6 = 4/3/3; pact slot apart | OK |
| Bardic Inspiration | d8, Font of Inspiration | bard 5 | OK |
| Countercharm | 2014 ja | bard 6 (2014), 2024 pas bard 7 | OK met 2014 |
| Unfailing Inspiration, Universal Speech | bard 6 Eloquence | klopt | OK |
| Eldritch Blast | | 2 stralen op characterlevel 5+ (1d10 per straal, met Hex +1d6) | OK. Geen macro op de token (§6, optioneel) |
| Vicious Mockery macro | | 2d4 | OK |
| Hypnotic Pattern, Speak with Dead | aanname, nieuw | beide bard niveau 3 | OK |
| Armor of Agathys, Hex | | warlock niveau 1 | OK (geen macro) |
| HP | ≈ 42 | 30 + 2 × (5 + 1) | OK |

### Ursula Günther (Barbaar 7, Berserker, Half-ork), STR 19

| Wat | Doc | Controle en som | Oordeel |
|---|---|---|---|
| Rage | 4×/LR, +2, weerstand B/P/S | 2014 level 6-11 | OK |
| Saves | Str +7, Con +6 | 4+3, 3+3 | OK |
| AC / speed | 17 / 40 | token 17; Fast Movement | OK (encounter-audit had 15, nu verbeterd) |
| Mindless Rage, Feral Instinct, Relentless Endurance | | klopt | OK |
| Spatha | +7, 1d8+4 (+2 rage) | Str 4 + prof 3 | OK, maar zie hieronder |
| +2-bijl uit de box | "1d12+9 in rage" | 1d12 + 4 (Str) + 2 (magisch) + 2 (rage) = **1d12+8**; te raken 4 + 3 + 2 = **+9** | **FOUT, nu 1d12+8 / +9** (aangepast) |
| Welk wapen zonder de bijl? | spatha | De token heeft geen spatha. Wel **Bipennis** (met +1 te raken en +1 schade in de macro: een +1-wapen?), Francisca, en "Mary" | **NEEDS CHRIS:** is de Bipennis magisch (+1)? Dan is het probleem met weerstand (risico 4 in de spelersaudit) er niet. |
| Macro "Mary" | | rekent **prof bij de schade** op: 1d12 + Str + prof + 2. Prof hoort niet bij schade. Goed: 1d12 + Str + 2 (+2 rage). | **FOUT** (§6) |
| Macro Reckless ATK | | gooit één d20, voordeel alleen als tekst | klein (§6) |

---

## 3. Monsters en NPC's: statblok, token en macro naast elkaar

Herberekend uit de ability scores in de token (mod + prof). "Blok" = `final_statblocks.html` of het avondboek.

| Wezen (token) | AC | HP | Te raken / schade | DC's | Saves en weerstand | Oordeel |
|---|---|---|---|---|---|---|
| **Stone Golem 3 en 4** (SRD) | 17 | 178 | Slam +10 (Str 6 + prof 4), 3d8+6 | Slow DC 17 | | **FOUT in macro:** Slow laat een **Con**-save doen; SRD zegt **Wis**. Ook staat in de Slam-tekst nog "AC still open": AC 17 is beslist (avondboek C1). Spares hebben 120 HP: niet gebruiken. |
| **Bone Naga 1 en 2** | 15 | 58 | Bite +5 (Str 3 + 2), 1d6+3 + 3d6 gif | Hold Person DC 12; Lightning Bolt DC 12 (plan) | | Macro OK. **Mist:** een knop voor **Lightning Bolt** (8d6, DC 12 Dex, half bij succes) voor de brug. De Tactics-tekst zegt "3d6 pierce": moet 1d6+3 zijn. |
| **Thusnelda 1** (GM-laag, nieuw) | 12 | 27 | +4 (Dex 2 + 2), 1d6+2 | | | OK |
| **Thusnelda** (zichtbare token, oud) | 12 | 27 | +4, 1d6+2 | | | **FOUT in macro's:** Shortsword en Shortbow tonen te raken en schade aan iedereen (`[e:]`); Ritual Clock zegt "Round 3" en toont de DC's openbaar. |
| **Chieftain Wraith 1 en 2** (SRD Wraith) | 13 | 67 | Life Drain +6 (Dex 3 + 3), 4d8+3 necrotic | DC 14 Con | weerstand en immuniteit volgens SRD | OK |
| **Yochlol** (optioneel) | 15 | 68 (broeiend) | Slam +6, 1d6+2 + 6d6 gif, ×2 | web/dominate DC 14 | | Token prof +3 maar +6 te raken vraagt Str 2 + **prof 4**. Saves in de token (Str/Con/Wis/Cha) wijken af van het blok (Dex/Int/Wis/Cha). **De finaleversie** (avondboek C5: 40 HP, één Slam, **3d6** gif) heeft geen knop. Klein. |
| **Vercingetorix, Bound** | 18 | 150 | Dread Spatha +9 (Str 5 + 4), 1d8+5 + 2d8 necrotic | Fear Aura DC 15 | blok: Str +9, Con +7, Wis +6 | **Fear Aura DC 15** past op geen formule (Cha: 8+4+4 = 16, Wis: 14): bewust? **Con-save** blok +7, formule +8. Token geeft hem ook een **Cha-save** (+8) die het blok niet heeft, en mist **weerstand necrotic**. Alles klein: NEEDS CHRIS of het bewust is; anders token volgens blok. |
| **Skeleton 1-4** (SRD) | 13 | 13 | +4, 1d6+2 | | kwetsbaar blunt | OK |
| **Glabrezu** (SRD) | 17 | 157 | Pincer +9, 2d10+5; Fist +9, 2d4+2 | spreuken DC 16, grapple DC 15 | saves kloppen | Token mist de SRD-weerstand tegen niet-magisch B/P/S. Speelt niet (geen gevecht). |
| **Mars** (afgesteld) | 22 / 16 | 300 | Divine Pilum **+10**, 2d6+5 + 1d6 radiant | War Cry DC 18, Divine Presence DC 18 | blok: Str +16, Con +14, Wis +12, Cha +13 | Uit de scores (Str 28, prof 6) zou het **+15 en 2d6+9** zijn, War Cry (Cha) **DC 20**. Het plan heeft Mars bewust afgezwakt ("Mars afgesteld", besloten): **OK als bewuste keuze**. Wel: de token geeft hem **alle zes** saves (ook Dex en Int), het blok maar vier; en elke save in de token is **1 lager** dan in het blok (token Wis +11, blok +12). |
| **Shadow Demon** | 13 | 66 | Claw +5, 2d6+3 psychic | | | Macro OK. Token **DEX 15**, het blok rekent met **17** (Dex-save +5): token naar 17. Speelt vanavond niet (Summon uit, C6). |
| **Zombie 1-5 en Zombie** (SRD) | 8 | 22 | +3, 1d6+1 | Undead Fortitude DC 5 + schade | | OK. Staan op de GM-laag van BloodOmenss maar komen in geen enkele scène voor (de kerker is leeg). |
| **Janus** | 20 | 100 | +2, 1d8 | | | OK. Geen wezen om te bevechten; de knop "Attack" niet gebruiken. |
| **Wight-generaal** | | | | | | Volgens OPEN_VRAGEN D2 dood. Niet op de S7-kaart. Speelt niet. |

**Open punten uit de opdracht, nu beantwoord:**
- **Stone Golem AC:** 17 (SRD). HP 178 (SRD). Slow: **Wis** DC 17. Al beslist in het avondboek (C1, C2); alleen de macro moet mee.
- **Shadow Demon +4 of +5:** de macro staat al op **+5, 2d6+3**. Alleen de DEX van de token moet naar 17. Speelt niet.
- **Wight-generaal:** dood (D2 standaard). Niets te doen.

---

## 4. Moeilijkheid per gevecht

**De groep:** 5 PC's op level 7. HP samen ≈ 278 (Ursula 80, Iris 52, Julia 52, Rivia 52, Tanit 42). Gemiddelde AC
≈ 18 (17, 21, 17, 21, 15).

**XP-drempels 2014 (DMG), 5 PC's level 7:** Easy 1.750 · Medium 3.750 · **Hard 5.500** · **Deadly 8.500** (met de
multiplier voor het aantal monsters).
**XP-budget 2024, 5 PC's level 7:** Low ≈ 3.750 · Moderate ≈ 8.500 · High ≈ 13.000, geen multiplier
**(onzeker, controleer DMG 2024: niet in de repo, uit het hoofd)**.

**Schade per ronde van de groep** (verwacht, mijn som: Ursula reckless met 3 aanvallen, Rivia 2 gauntlets, Iris Archer +
Guiding Bolt, Julia Spirit Guardians + Spiritual Weapon, Tanit 2 stralen met Hex):

| Tegen | Ursula met spatha (half door weerstand) | Ursula met magisch wapen | Groep |
|---|---|---|---|
| AC 18 (Vercingetorix) | 12 | 37 | **50** / **75** |
| AC 22 (Mars fase 1) | 8 | 28 | 34 / 53 |
| AC 16 (Mars fase 2-3) | 13 | 40 | 58 / 85 |

**Grootste trucs van de spelers** (die een gevecht kunnen platslaan):
- **Twilight Sanctuary:** elke PC die zijn beurt binnen 30 ft van Julia eindigt, krijgt ≈ 10,5 temp HP **of** stopt
  Frightened. Dat is per ronde tot ≈ 50 temp HP over de groep. Het helpt alleen bij wie geraakt wordt: met hooguit 2
  aanvallen per PC raakt een baas ongeveer 3 PC's, dus het vangt ≈ 30 per ronde op.
- **Spirit Guardians** (13,5 radiant per ronde, half bij een geslaagde save) maalt skeletten weg.
- **Turn Undead** (2014): Vercingetorix faalt in ≈ 40%. Mars is geen ondode.
- **Suggestion** op Vercingetorix (hij is niet immuun voor Charmed, en Suggestion is geen charm).
- **Guidance, Enhance Ability, Flash of Genius, Tool Expertise, Silvery Barbs, Bless:** ritueelworpen DC 13-15 worden
  bijna zeker.

| Ontmoeting | XP 2014 (aangepast) | 2024 (onzeker) | Acties per ronde | Rondes: PC's winnen / monster legt een PC neer | Oordeel | Tuning |
|---|---|---|---|---|---|---|
| **Zuidelijke Gaard** (2 Stone Golems) | 11.800 × 1,5 = 17.700: ruim 2× Deadly | High | 4 slams | n.v.t. | **GEEN GEVECHT (ontwerp).** Eén ontsnapronde (avondboek). | Geen. Niet ombouwen tot gevecht. |
| **Botbrug** (2 Bone Naga's) | 2.200 × 1,5 = 3.300: Easy | Low | 1 Lightning Bolt | 8d6 (gem. 28, half bij DC 12 Dex) ≈ 19 per PC in de lijn | **GEEN GEVECHT (ontwerp).** | Geen. |
| **K: twee hoofdmannen** (2 wraiths) | 3.600 × 1,5 = 5.400: net onder Hard | Low | 2 Life Drain | Groep ≈ 70 per ronde: 2 rondes. Wraiths ≈ 10 per ronde: niemand valt. | **GEEN GEVECHT (ontwerp).** Als gevecht: te makkelijk, maar ze vervagen na 1 ronde. | Geen. |
| **I: Yochlol** (optioneel, broeiend) | 2.300: Easy-Medium | Low | 2 Slams, reach 10 ft | Pilaar (30 HP, kwetsbaar vuur/radiant) in 1 ronde weg. Wie dichtbij komt eet ≈ 26 per treffer. | **GOED als gevaar**, geen gevecht. | Geen. |
| **J: duel** (Vercingetorix tegen Ursula) | n.v.t. | n.v.t. | 1 Dread Spatha per ronde | Ursula reckless: 3 treffers in ≈ 2-3 rondes; zij eet ≈ 32 (p90 50) van 80 | **GOED** (vaste scène met plafond: 3 treffers of 3 rondes). | Geen. |
| **J: volledig gevecht** (alleen als ze niet praten) | 7.200 + 3 skeletten (150) = 7.350 × 2 = 14.700: nominaal boven Deadly; werkelijk ≈ Hard | ≈ Low-Moderate | 3 aanvallen + ≈ 3 skeletten tegen 5 PC's: actie-economie in het voordeel van de spelers | Groep: 150 HP in **2-3 rondes** (+ de laatste klap moet radiant zijn). Hij: ≈ 33 per ronde (+ 6 van skeletten). **Op Tanit (AC 15) gefocust ≈ 42 per ronde: zij kan in 1 ronde vallen.** Met Sanctuary en Guardians valt er meestal niemand. | **GOED, grens TE MAKKELIJK** met Sanctuary + Spirit Guardians. | NEEDS CHRIS, alleen voor het volledige gevecht: **(a)** 1 legendary action per ronde: één Dread Spatha aan het eind van de beurt van een ander (≈ +11 per ronde, totaal ≈ 50). **(b)** Legendary Resistance 1/dag (tegen Turn Undead, Suggestion, Banishment of Hold). Samen: 3-4 rondes, 1 PC neer, geen TPK. Niet doen in het duel. |
| **Glabrezu** (koopje) | 5.000: Medium-Hard | Low | n.v.t. | n.v.t. | **GEEN GEVECHT (ontwerp).** Mars trekt hem na 1 ronde het licht in. | Geen. |
| **F: Mars en het ritueel** | origineel CR 20 = 25.000: 3× Deadly; afgesteld werkt hij als ≈ CR 9-10 | ver boven High | Fase 1: 3 Pilum + 2 legendary = 5 aanvallen, plus War Cry. Fase 2: 4. Fase 3: 2. | Hij wordt gebonden, niet gedood: maat = rondes tot de speer breekt (aan tafel **3-5**), PC's op 0, Spanning. Zijn schade tegen AC 18: **fase 1 ≈ 50, fase 2 ≈ 40, fase 3 ≈ 20 per ronde**. Met Sanctuary komt ≈ 20 per ronde echt aan in fase 1. Over het hele ritueel ≈ 60-80 schade op 278 HP: **gemiddeld 0-1 PC naar 0** (encounter-audit: 0,3-0,4). | **GOED als ritueel** (de spanning zit in de worpen, War Cry en de Spanning-teller; met de box nog dicht is "Bijna mislukt" waarschijnlijk). **TE MAKKELIJK als lichamelijke dreiging.** | NEEDS CHRIS (Mars is al als "afgezwakt" beslist; dit verandert dat niet, het legt druk op het doel). Zie hieronder. |

**Tuning-opties voor Mars (kies er nul, één of twee; de harde klok om 3:15 blijft):**

| Optie | Wat | Effect (mijn som) | Advies |
|---|---|---|---|
| **T1. Lair action "rood getij"** (initiatief 20, alleen fase 1 en 2, één per ronde, GM kiest) | (a) **De pal glipt:** één vastgezette winch springt los, tenzij er een wezen binnen 5 ft van die winch staat. Hooguit één keer per ritueel. (b) **IJzeren stem:** ieder wezen dat concentreert, DC 15 Con of de concentratie breekt. (c) **De god drinkt:** alle temp HP in F verdwijnen. | (a) ≈ +1 ronde in fase 1 = ≈ +20 echte schade en één extra kans op War Cry. (b) en (c) halen Spirit Guardians, Bless en Sanctuary-buffer een ronde weg. Geen extra doden: Mars slaat nog steeds niemand die neer ligt. | **Aanrader:** past bij "druk op het doel", vecht niet tegen een slim plan (je ziet het aankomen en kunt er iemand bij zetten). |
| **T2. Fase 1 Multiattack 4** (zoals het originele blok) | 4 Pilum + 2 legendary | Fase 1 van ≈ 50 naar **≈ 60** per ronde (6 × 0,64 × 15,5) | Mag, als T1 te ingewikkeld voelt. Houd de regel "hooguit 2 aanvallen per PC". |
| **T3. Pilum op de formule** (+15, 2d6+9) | | Fase 1 naar **≈ 88** per ronde: TPK-gebied. | **Niet doen (TE ZWAAR).** |

---

## 5. Macro's: per macro OK of het probleem

Bron: de save van 11 dec 23:25 (`s7_finale.cmpgn`), niet de oude `3nov`-save uit `s7_audit_macros.md`. De meeste fouten
uit die oude audit zijn in de nieuwe save al opgelost: Zombie Undead Fortitude (input TEXT), Janus-stem, Shadow Demon
+5, Mars per fase, Toll the Dead 2d8, Vicious Mockery 2d4, Primal Savagery 2d10, Booming Blade, en alle monstergetallen
via `broadcast(..., "gm")`. Die staan hieronder als OK.

**Criteria:** echte dobbelstenen · getallen alleen voor de GM · spelers zien alleen een Engelse regel · geen automatisch
"raak" of "mis".

### 5a. Monsters en objecten op BloodOmenss (S7-kaart)

| Token | Macro | Oordeel |
|---|---|---|
| Mars | Divine Pilum | OK (aantal per fase 3/2/1, getallen naar GM). **Label** zegt nog "×4 Multiattack, ×2 once bloodline severed". |
| Mars | War Cry, Divine Presence | OK (publiek alleen "Wisdom saving throw", DC naar GM) |
| Mars | Legendary: Pilum Strike, Divine Smite | OK |
| Mars | Legendary: Summon the Fallen | Werkt, maar mag vanavond niet (avondboek C6). Label aanpassen. |
| Mars | Mars phase 1 / 2 / 3 | OK. Fase 1 zegt "Summon max 1": moet "Summon: not tonight" zijn. |
| Mars | Voice: Challenge, Chained Roar, Depart Cold | OK (vaste tekst, bedoeld) |
| Vercingetorix | Dread Spatha, Fear Aura, Command the Fallen, Parry, Champion's Duel | OK |
| Vercingetorix | Voice: Entrance | OK technisch. Tekst zegt "Three hundred years", de read-alouds zeggen "two hundred". NEEDS CHRIS (verhaal). |
| Vercingetorix | Voice: Final Death | OK |
| Chieftain Wraith 1-2 | Life Drain, Create Specter, Voice | OK |
| Yochlol | Slam | OK voor de volle versie; **geen knop voor de finaleversie** (één Slam, 3d6 gif) |
| Yochlol | Hatch, Innate Spellcasting, Tactics | OK (`/self`, alleen de GM ziet het) |
| Glabrezu | Pincer, Fist, Innate, Voice | OK |
| Shadow Demon | Claw, Shadow Stealth, Tactics | OK |
| Skeleton 1-4 | Shortsword, Shortbow, Tactics | OK |
| Zombie (6×) | Slam, Undead Fortitude | OK |
| Janus | Voice, Attack | OK |
| Thusnelda 1 | Shortsword, Shortbow | OK |
| Thusnelda 1 | Ritual clock: start (2) / start (3) / Ritual Clock (Round 1-3) | Werkt (teller). **Label** "Ritual Clock (Round 1-3)" moet "Ritual clock: next round" zijn (zo heet hij in het avondboek). De start-tekst zegt "DC 14 Persuasion": moet "with evidence DC 14 (adv.), words only DC 18" zijn. |
| Chain Winch NW/NE/SW/SE | Lock / Unlock chain | OK (zet Mars bij 4/4 op fase 2, AC 16) |
| Firebowl E/S/W/N | Light the bowl | OK |
| S7 Tension | Tension +1/−1/reset, Gifts, Sun-Path reset, Ritual panel | OK. Spelers zien alleen "Tension t / 6": zo bedoeld (zichtbaar op tafel). |
| Aderloper | Halo | OK |
| Lore-library `ract`/`ritual` (paneel) | | OK: geen dobbelstenen, alleen GM (`assert(isGM())`). |

### 5b. Monsters op Fort Vindula (Gaard en brug)

| Token | Macro | Oordeel |
|---|---|---|
| Stone_Golem 3, 4 (en spares) | Slam | OK, maar tekst "AC of the golem: still open (Chris)" is oud: AC 17. |
| Stone_Golem 3, 4 (en spares) | Slow | **FOUT:** zegt "Constitution saving throw" (publiek) en "DC 17 Con" (GM). Moet **Wisdom**. Ook verraadt de publieke tekst of de recharge lukte ("grinds, and nothing happens"). |
| Bone Naga (3×) | Bite, Hold Person, Ray of Enfeeblement | OK. Tactics-tekst "3d6 pierce" fout. **Lightning Bolt ontbreekt.** |
| Thusnelda (oud, zichtbaar) | Shortsword, Shortbow | **FOUT:** te raken en schade openbaar via `[e:]`. |
| Thusnelda (oud, zichtbaar) | Ritual Clock (Round 1-3) | **FOUT:** vaste tekst, "Round 3" en de DC's openbaar. |

### 5c. PC-tokens (Fort Vindula; spelers rollen zelf, getallen mogen openbaar)

| Token | Macro | Oordeel |
|---|---|---|
| Julia Jana | Twilight Sanctuary | **FOUT:** `1d6` + tekst "this+WisMod" en "(conc)". Moet 1d6 + 7 (clericlevel), geen concentratie. |
| Julia Jana | Radiant Soul | +3: klopt alleen met de nieuwe Aasimar (NEEDS CHRIS) |
| Julia Jana | Healing Hands | 2d4 is level 5. Op level 7: 3d4 (nieuwe Aasimar) of 7 HP (oude). NEEDS CHRIS |
| Julia Jana | Toll the Dead, Guiding Bolt, Moonbeam, Sleep, Healing Word, Gladius e.a. | OK |
| Rivia | Defensive Field | **FOUT:** geeft `Proficiency` (3) temp HP, moet artificerlevel (7) |
| Rivia | Thunder Gauntlets, Booming Blade, Magic Missile, Cure Wounds | OK |
| Rivia | Thunderwave | OK; tekst "per slot above 2nd" moet "above 1st" |
| Iris | Guiding Bolt | OK; tekst "Free cast 2/LR" moet "3/LR" |
| Iris | Starry Archer, Primal Savagery, Thunderwave, Healing Word, Starry Chalice | OK |
| Tanit | Vicious Mockery, Dissonant Whispers, Shatter, Bardic Inspiration, Unsettling Words | OK. DC rekent met de token-prof (nu 2, moet 3). |
| Tanit | (ontbreekt) Eldritch Blast, Hex, Armor of Agathys, Silvery Barbs | optioneel toevoegen |
| Ursula | Mary | **FOUT:** prof bij de schade opgeteld |
| Ursula | Reckless ATK | gooit één d20; voordeel alleen als tekst |
| Ursula | Bipennis, Francisca, Frenzy, GWM | OK (2014). Rage +2 staat alleen in de tekst. |
| Alle | Death Save, Roll Initiative, saves en checks (framework) | OK: `1d20 + mod + prof × vlag`, monsteruitkomst naar GM |
| GM-paneel | Fudge Dice (DiceOverlay) | Framework-knop die een vaste uitkomst kan zetten. Niet gebruiken als de regel "echte worpen" geldt. |

---

## 6. Voor MapTool-agent

Exacte wijzigingen in `s7_finale.cmpgn`. Ik heb de save niet aangeraakt. Volgorde = belang.

| # | Kaart / token | Eigenschap of macro | Nu | Nieuw |
|---|---|---|---|---|
| 1 | Fort Vindula / Stone_Golem 3, 4 (en de 4 spares) | macro `Slow (Recharge 5-6)` | publiek "Constitution saving throw!" / "grinds, and nothing happens."; GM "DC 17 Con" | `/me [h: r = 1d6][h: broadcast("<b>" + getName() + ": Slow (recharge 5-6)</b><br>Recharge roll " + r + if(r>=5, ": READY. Up to 10 creatures within 10 ft that it can see: DC 17 Wis or slowed 1 minute (save at end of each turn).", ": not ready."), "gm")]grinds, and the air around it thickens.` (publiek altijd dezelfde regel; de GM zegt zelf "Wisdom save" als hij klaar is) |
| 2 | Fort Vindula / Stone_Golem (alle) | macro `Slam`, tekst | "AC of the golem: still open (Chris)." | "Multiattack 2. AC 17, HP 178 (SRD)." |
| 3 | Fort Vindula / **Thusnelda** (zichtbare token zonder "1") | macro's `Shortsword`, `Shortbow`, `Ritual Clock (Round 1-3)` | oude versies met `[e:]` en DC's openbaar | Kopieer de drie macro's van **Thusnelda 1** (`Shortsword`, `Shortbow`, `Ritual clock: start (2 rounds...)`, `Ritual clock: start (3 rounds)`, de teller). Of: deze token naar de GM-laag en alleen Thusnelda 1 gebruiken. Kies één Thusnelda; het avondboek noemt "Token Thusnelda". |
| 4 | Fort Vindula / Thusnelda 1 | label `Ritual Clock (Round 1-3)` | zo | `Ritual clock: next round` (zoals het avondboek zegt) |
| 5 | Fort Vindula / Thusnelda 1 | macro `Ritual clock: start (2 rounds, village hostile)`, GM-tekst | "Intervene: DC 14 Persuasion (disadv. if the box is within 30 ft)" | "Intervene: Persuasion DC 14 with evidence (adv.), DC 18 words only, disadv. if the box is within 30 ft; Religion/History DC 14; grapple DC 13." |
| 6 | Fort Vindula / Bone Naga, Bone Naga 1, Bone Naga 2 | nieuwe macro `Lightning Bolt` (groep Combat) | ontbreekt | `/me [h: d = 8d6][h: broadcast("<b>" + getName() + ": Lightning Bolt</b><br>100 ft x 5 ft line: DC 12 Dex, " + d + " lightning, half (" + floor(d/2) + ") on a success.", "gm")]opens its jaw, and green lightning cracks down the bone road. Everyone in the line: Dexterity saving throw!` |
| 7 | Fort Vindula / Bone Naga (3×) | macro `Tactics & Three Clue`, tekst | "Bite (3d6 pierce + 3d6 poison)" | "Bite (1d6+3 piercing + 3d6 poison)" |
| 8 | BloodOmenss / Mars | label macro Divine Pilum | "Divine Pilum (×4 Multiattack, ×2 once bloodline severed)" | "Divine Pilum (phase: 3 / 2 / 1)" |
| 9 | BloodOmenss / Mars | macro `Mars phase 1: chains loose`, GM-tekst | "... Summon max 1." | "... Summon the Fallen: NOT tonight (C6)." |
| 10 | BloodOmenss / Mars | label `Legendary: Summon the Fallen (2)` | zo | "(NOT TONIGHT) Summon the Fallen" of de knop verwijderen |
| 11 | BloodOmenss / Mars | properties `dexsave`, `intsave` | 1, 1 | 0, 0 (het blok heeft geen Dex- en Int-save) |
| 12 | BloodOmenss / Yochlol (optional) | nieuwe macro `Slam (finale: 1×, 3d6)` | ontbreekt | `/me lashes out of the red light![h: atk = 1d20][h: dmg0 = 1d6][h: dmg1 = 3d6][h: broadcast("<b>" + getName() + ": Slam (finale)</b><br>to-hit <b>" + (atk+6) + "</b>" + if(atk==20, " <b>NAT 20</b>", "") + " | dmg " + (dmg0+2) + " bludgeoning + " + dmg1 + " poison<br><i>Finale version: 40 HP, one Slam per round, Mars has one legendary action fewer while it lives.</i>", "gm")]` |
| 13 | BloodOmenss / Yochlol | property `proficiency` | 3 | 4 (dan klopt +6 te raken met Str +2) |
| 14 | BloodOmenss / Vercingetorix, Bound | property `chasave` | 1 | 0 (blok heeft geen Cha-save) |
| 15 | BloodOmenss / Vercingetorix, Bound | property `resistances` | "bludgeoning, piercing, and slashing from nonmagical weapons" | "necrotic; bludgeoning, piercing, and slashing from nonmagical weapons" |
| 16 | BloodOmenss / Shadow Demon | property `dexterity` | 15 | 17 |
| 17 | Fort Vindula + library / Julia Jana | macro `Twilight Sanctuary` | `[e: 1d6]` + "this+WisMod", "(conc)" | `/me uses Channel Divinity: Twilight Sanctuary!<br>Temp HP: [e: 1d6 + 7]<br><i style='color:gray'>(30 ft sphere, 1 minute, no concentration. Each ally ending its turn inside: these temp HP OR end charmed/frightened.)</i>` |
| 18 | idem / Julia Jana | macro `Healing Hands` | `[e: 2d4]` | Alleen na antwoord Chris: `[e: 3d4]` (nieuwe Aasimar) of `7` (oude) |
| 19 | idem / Rivia Calida Mendera | macro `Defensive Field` | `[e: Proficiency]` | `7` (artificerlevel; bij level-up meenemen) |
| 20 | idem / Rivia | macro `Thunderwave`, tekst | "+1d8 per slot above 2nd" | "+1d8 per slot above 1st" |
| 21 | idem / Iris | macro `Guiding Bolt`, tekst | "Free cast 2/LR (Star Map)" | "Free cast 3/LR (Star Map, = prof)" |
| 22 | idem / Ursula Günther | macro `Mary` | DMG `1d12 + StrMod + Proficiency +2` | DMG `1d12 + StrMod + 2` (+2 in rage) |
| 23 | idem / Ursula Günther | macro `Reckless ATK` | één d20 | `[h: a = 1d20][h: b = 1d20][h: critRoll = max(a, b)]` en toon beide |
| 24 | alle PC-tokens | properties `SpellSaveDC`, `Proficiency`, HP | level 5 (DC 13; Tanit prof 2, 23 HP) | Na de level-up (OPEN_VRAGEN A2): Iris 14, Julia 15, Rivia 15, Tanit 14 (prof 3, HP ≈ 42). Alleen als de spelers hun nieuwe waarden geven. |
| 25 | BloodOmenss | PC-tokens | geen PC op de S7-kaart | Zo bedoeld via `Portal` (ract `portal 2`), maar de portal zoekt de PC's op **Fort Vindula**. Testen dat portal 1 en 2 alle vijf vinden (namen: Iris, Julia Jana, Tanit bint Abdmelqart, Rivia Calida Mendera, Ursula Günther). |
| 26 | Optioneel / Tanit | nieuwe macro's | ontbreken | Eldritch Blast (2 stralen, +6, 1d10 force elk), Hex (+1d6 necrotic), Armor of Agathys (10 temp HP, 10 koude terug op niveau 2: 5 per niveau). |
| 27 | Alleen als Chris T1 kiest (§4) / Mars | nieuwe macro `Lair: red tide` | ontbreekt | `[h: broadcast("<b>Lair (init 20, phase 1-2, one per round)</b>: (a) one locked winch slips loose unless a creature is within 5 ft of it (once per ritual); (b) each concentrating creature DC 15 Con or loses concentration; (c) all temp HP in F vanish.", "gm")]/me 's red light surges like a tide.` |
| 28 | Alleen als Chris (a)+(b) kiest voor J / Vercingetorix | nieuwe macro `Legendary: Spatha (1)` | ontbreekt | Kopie van `Dread Spatha` met label "Legendary: Spatha (1), full fight only" |

---

## 7. Wat ik in .md-bestanden heb aangepast (voor en na)

| Bestand | Voor | Na |
|---|---|---|
| `s7_audit_spelers.md`, Iris | "Guiding Bolt gratis 2×/LR" | "Guiding Bolt gratis 3×/LR (= prof)" |
| idem | "bonus action teleport 30 ft, 2×/LR" | "... 3×/LR (= prof)" |
| idem | "Cosmic Omen (L6: reactie, +1d6 of −1d6 ...)" | met: per lange rust óf plus óf min |
| idem, brug | "Twee sprongen = over. Kost beide teleports voor de rest van de avond." | "Twee sprongen = over. Kost 2 van haar 3 teleports." |
| idem, Ursula | "+2 bijl: magisch, 1d12+9 in rage" | "+2 bijl: magisch, +9 te raken, 1d12+8 in rage" |
| idem, Gaard | "Julia: Sleep ... Hij valt in slaap of stopt." | Sleep op niveau 2 of hoger (niveau 1 haalt 27 HP zelden) |
| `s7_audit_encounters.md` §1 | AC Ursula 15, Rivia 19, Iris 15, Tanit 16, Julia 18 | 17, 21, 17, 15, 21 (bladen en tokens), met de notitie dat de oude simulatie Mars' schade daardoor iets te hoog schatte |
| `s7_avondboek.md`, Gaard | **Niet aangepast**: het bestand had openstaande wijzigingen van een andere agent. Voorstel: "de knop `Slam` rolt er twee" wordt "de knop `Slam` rolt er één (to-hit negeren), of gooi met de hand". | |

---

## 8. Voor Chris (NEEDS CHRIS), kort

1. **Regelversie:** 2014 (standaard). Alleen nodig als iemand 2024 speelt; zie §1.
2. **Ursula's wapen zonder de bijl:** de token heeft een **Bipennis** met +1. Is die magisch? Dan halveren Vercingetorix en
   Mars haar schade niet, en vervalt de "zon-geraakt"-noodregel voor haar.
3. **Julia's Aasimar:** oude (Volo's: Radiant Soul +7, Healing Hands 7 HP) of nieuwe (MotM: +3, 3d4)? Het blad zegt "4".
4. **Rivia's HP:** 38 of 45 op level 5? En welke ability bij de winch (Int = +10, Str = +8)?
5. **Tuning:** Mars T1 (lair action) ja of nee? Vercingetorix (a)+(b) voor het volledige gevecht ja of nee?
6. **Vercingetorix:** "three hundred years" in zijn stemclip tegen "two hundred" in de read-alouds. En Fear Aura DC 15
   (formule 16): laten?
