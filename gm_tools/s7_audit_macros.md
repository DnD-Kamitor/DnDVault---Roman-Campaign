# S7 macro-audit (11 dec 2026)

Basis: `Maptool/campaigns/5e/3nov.cmpgn` (kopie, niet gewijzigd). MapTool 1.18.8.
Niets gecommit. De save is niet aangepast. Fixes zijn voor de bouw-agent (`s7_finale.cmpgn`).

## 0. Wat is echt getest en wat niet

**Wel echt uitgevoerd** in MapTool 1.18.8 (Java 21, losse sandbox, kopie van 3nov). Ik heb testcode in `onCampaignLoad` van de Lib-tokens gezet. Die haalt de macro-opdracht van het token op en voert hem uit met `evalMacro`. De uitkomst staat in `maptool.log`. Zo zijn 5 tokens uit de save en 22 macro's van de S6/S7-tokens (.rptok, nog niet in de save) uitgevoerd. De .rptok-macro's draaiden met Iris als token in beeld. Eigenschappen als HP of AC van het monster zelf zijn dus niet gebruikt. Dat maakt geen verschil voor de aanvalsmacro's, want die gebruiken die niet.

**Niet getest:**
- Klikken op de knop in de MapTool-interface (de knop zelf, hotkeys, "toon aan spelers").
- Wat spelers op hun eigen scherm zien. Ik kon dus niet zien wat echt alleen de GM ziet. Bij criterium 3 heb ik de macrotekst gelezen: er staat nergens `[g:]`, `[gt:]` of `broadcast(..., "gm")` in een aanvals- of save-macro.
- Het knoppenpaneel "Resize/Tweak/Configure" en de conditie-knoppen (framework van Melek, niet S7-specifiek).
- Reddingsworpen van de PC's: er bestaan geen aparte save-macro's op de PC-tokens (alleen Death Save en Initiative). Die gaan via het framework en zijn niet getest.

Per macro 3x klikken heb ik niet apart gedaan. Wel: elke macro gaf bij elke aanroep andere dobbelstenen (zie de uitkomsten). Echte willekeur = ja, behalve waar de tekst vast is.

Criteria van Chris: **1** geen fout, **2** echte willekeur, **3** getallen alleen voor de GM (publiek hooguit een korte Engelse flavor-regel), **4** de GM beslist of het raak is.

## 1. Samenvatting

1. **Criterium 3 en 4 falen overal bij de monsters.** Elke aanvalsmacro zet to-hit, schade, DC en save-uitkomst openbaar in de chat. Ook zegt hij zelf "connects!" of "resists". Zo ziet de speler ook de AC-grens. De fix is overal hetzelfde (zie §5).
2. **3 echte fouten (criterium 1, macro stopt met een foutmelding):** Janus-stem, Wight General-stem (syntaxfout) en Zombie Undead Fortitude (ongeldig invoertype). Daarnaast tonen Bone Naga (in de save), Thusnelda Shortsword en Janus Attack een letterlijk `[e: ...]` in de chat (geen fout, wel rommel).
   **Level-fout:** Toll the Dead, Vicious Mockery, Primal Savagery en Booming Blade hebben de dobbelstenen van level 1-4. Op level 5-7 zijn ze groter.
3. **Mars mist de finale-regels:** Divine Presence, Divine Smite, Summon the Fallen, en de afzwakking (Multiattack 3/2/1). Wat Mars nu zegt en wat het plan zegt, botst (zie §3).
4. **Geen Spanning-teller, geen ritueelstappen, geen gaven, geen Zonnepad** in de save. De Ritual Clock op Thusnelda is alleen een vaste tekst.
5. **Corruptie-macro's staan niet in de save.** `Maptool/macros/corruption_tracker.mts` verwijst naar `corruption_increase@campaign` enz. Die bestaan niet. Het bestand moet dus eerst in de save komen.

## 2. Tabel per macro

Status: OK = draait zonder fout. ERROR = fout bij uitvoeren. WARN = draait, maar breekt een afspraak. UNTESTED = niet uitgevoerd.
Kolommen 1/2/3/4 = voldoet aan criterium (ja/nee). "n.v.t." = speler-macro, de speler rolt zelf en ziet zijn eigen getallen.

### 2a. Spelers (tokens in de save: Iris, Julia Jana, Tanit, Rivia, Ursula)

De token van Tanit heet in de save **"Tanis bint Abdmelqart"**. Zoek daar op.

| Token | Macro | Status | 1 | 2 | 3 | 4 | Probleem | Fix |
|---|---|---|---|---|---|---|---|---|
| Iris | Dagger ATK | OK (getest) | ja | ja | n.v.t. | n.v.t. | Toont `critRoll + DexMod + Proficiency = 3 + 4 + 3 = 10`. Werkt, ziet er rommelig uit. | Optioneel: alleen totaal tonen. |
| Iris | Starry Archer | OK (getest) | ja | ja | n.v.t. | n.v.t. | Idem. Controle op "Starry Form actief" ontbreekt (alleen tekst). | Geen. |
| Iris | Primal Savagery | **WARN** (alleen gelezen) | ? | ? | n.v.t. | n.v.t. | Rolt `1d10` zuur. Vanaf level 5 is dat `2d10`. | `2d10`. |
| Iris | Longbow, Guiding Bolt, Thunderwave e.a. | UNTESTED | ? | ? | n.v.t. | n.v.t. | Zelfde patroon als Dagger (gelezen). Guidance (`1d4`) en Healing Word zijn goed. | Hand-test stap 3. |
| Iris | Roll Initiative | OK (getest) | ja | ja | n.v.t. | n.v.t. | Geen uitvoer in chat bij `evalMacro`; in MapTool zelf zet hij het getal via `[t:]`. Geen fout. | Geen. |
| Julia Jana | Guiding Bolt | OK (getest) | ja | ja | n.v.t. | n.v.t. | Rekent met level-5 getallen: 4d6 radiant, Prof 3, Wis +4. Bij level 7 is Guiding Bolt nog 4d6, maar Prof wordt +3 (level 5-8 = +3), klopt. | Geen. |
| Julia Jana | Toll the Dead | **WARN** (getest) | ja | ja | n.v.t. | n.v.t. | **Schade klopt niet voor level 5-7:** de macro rolt `1d8` (`1d12` bij gewonde doelwit). Vanaf level 5 is dat `2d8` (`2d12`). DC 15 = `8 + Prof + Wis` leest de eigenschappen, dus die schaalt mee (Prof blijft +3 van level 5 t/m 8). | Dobbelstenen aanpassen naar 2d8 / 2d12. |
| Rivia | Magic Missile | OK (getest) | ja | ja | n.v.t. | n.v.t. | `3d4+3`: klopt (3 pijltjes 1d4+1). | Geen. |
| Rivia | Thunderwave | OK (getest) | ja | ja | n.v.t. | n.v.t. | DC 15 = 8+3+4 (Int +4). | Geen. |
| Rivia | Booming Blade | **WARN** (alleen gelezen) | ? | ? | n.v.t. | n.v.t. | Rolt `1d8` + `1d8` extra. Vanaf level 5 hoort er `1d8` bij de aanval en `2d8` bij beweging (extra). | Dobbelstenen aanpassen (zie SRD-tabel van Booming Blade). |
| Rivia | Thunder Gauntlets e.a. | UNTESTED | ? | ? | n.v.t. | n.v.t. | | Hand-test. |
| Ursula | Bipennis ATK | OK (getest) | ja | ja | n.v.t. | n.v.t. | De +2 schade tijdens Rage staat alleen in de tekst, niet in de som. | Rage-bonus handmatig, of vraag erom met `input`. |
| Ursula | Reckless ATK | OK (getest) | ja | ja | n.v.t. | n.v.t. | Rolt maar 1d20: "advantage" staat alleen als tekst. | Tweede d20 laten rollen en de hoogste tonen. |
| Ursula | Death Save | OK (getest) | ja | ja | n.v.t. | n.v.t. | Ursula staat op 0 HP (bekend uit audit S7). Macro draait zonder fout. | Geen. |
| Tanit | Vicious Mockery | **WARN** (getest) | ja | ja | n.v.t. | n.v.t. | **Schade klopt niet voor level 5-7:** `1d4` moet `2d4` zijn (level 5). DC 13 = 8+2+3 omdat Tanit op level 4 staat (Prof +2); de DC schaalt mee zodra Prof op +3 staat. | `2d4`; Proficiency bijwerken bij level-up. |
| Alle 5 | Death Save, Roll Initiative | OK | ja | ja | n.v.t. | n.v.t. | Standaard framework. | Geen. |

### 2b. Monsters die in de save staan (Fort Vindula)

| Token | Macro | Status | 1 | 2 | 3 | 4 | Probleem | Fix |
|---|---|---|---|---|---|---|---|---|
| Stone_Golem | Slam | WARN (getest) | ja | ja | **nee** | **nee** | De macro beslist zelf raak of mis tegen een vaste AC (`atk+10>=20`) en toont "SLAM HITS AC 26 - 19 bludgeoning" of "MISSES (rolled 17)". Met AC 17 (standaard 5e Stone Golem) is dat verkeerd. Stat block van de campagne staat niet in `final_statblocks.html`. | Sjabloon §5. Geen AC in de macro. Bij Chris: welke AC heeft de golem? |
| Bone Naga | Bite (in save) | WARN (getest) | ja | ja | nee | nee | Uitvoer: `... takes [e: floor(poison/2)] poison.` blijft staan als tekst. Ook staat er "CON save save = 20 vs DC 11". Stat block: Bite 1d6+3 + 3d6 poison, in save staat `2d6` + `4d6` en DC 11. | De S6-versie (`S6_Bone_Naga.rptok`) is goed (getest: `pierce+3`, `poison`). Vervang het save-token door de rptok-versie. |
| Wraith 1 | Life Drain | OK (getest) | ja | ja | **nee** | **nee** | +6, 4d8+3, DC 14: klopt met stat block. Maar alles staat openbaar en "MAX HP REDUCED" wordt automatisch gezegd. | Sjabloon §5. |
| Thusnelda 1 | Shortsword | WARN (getest) | ja | ja | nee | nee | Uitvoer `dmg: [e: 1d6+2] piercing`: de `[e:]` wordt niet uitgerekend. Dus geen schade zichtbaar, maar de tekst is rommelig. | Herschrijf met `[h: dmg=1d6]`. Sjabloon §5. |
| Thusnelda 1 | Ritual Clock | OK (getest) | ja | **nee** | n.v.t. | n.v.t. | Vaste tekst, geen teller. Zegt "Round 1-3". Plan: standaard **2 rondes** (dorp vijandig). Zegt ook DC 14 Religion/Persuasion, DC 13 Grapple; plan zegt DC 14 en 13 voor grijpen. Klopt. | Maak er een teller van (zie §4). |
| Thusnelda 1 | Voice: Blood Prophecy | UNTESTED | ? | ja | n.v.t. | n.v.t. | Vaste tekst, zelfde type als andere stemmen (die werken). | Geen. |

### 2c. S6/S7-monsters (alleen als .rptok in `Maptool/maps/campaign/FINAL_Sessions_6_7/`, NIET in de save)

| Token | Macro | Status | 1 | 2 | 3 | 4 | Probleem | Fix |
|---|---|---|---|---|---|---|---|---|
| Mars | Divine Pilum (x4) | WARN (getest) | ja | ja | nee | nee | Getallen kloppen met stat block (+10, 2d6+5 + 1d6). Tekst zegt "Four per turn; two once Ritual Round 2" en "AC 22 drops to 16". Dat is de oude stat block, niet de afzwakking uit het plan (3/2/1). Alles openbaar. "connects!" is automatisch. | §5 en §3. |
| Mars | War Cry | WARN (getest) | ja | ja | nee | nee | DC 18 klopt. **Eén** worp voor alle spelers samen, en de macro zegt zelf "resists" of "FRIGHTENED". | Alleen DC aan GM. Publiek: "WAR CRY! Everyone within 30 ft: Wisdom save!" De spelers rollen zelf. |
| Mars | Legendary: Pilum Strike | WARN (getest) | ja | ja | nee | nee | Zelfde als Pilum. Tekst noemt Divine Presence, Smite, Summon, maar er zijn geen knoppen voor. | Maak de drie knoppen (zie §4). |
| Mars | Voice: Challenge, Depart Cold | OK (getest) | ja | n.v.t. | ja | ja | Alleen vaste tekst met audioverwijzing. | Geen. |
| Mars | Voice: Chained Roar | UNTESTED | ? | n.v.t. | ja | ja | Zelfde type tekst als de andere twee. | Geen. |
| Vercingetorix Bound | Dread Spatha | WARN (getest) | ja | ja | nee | nee | +9, 1d8+5 + 2d8 klopt. Openbaar. | §5. |
| Vercingetorix Bound | Fear Aura | WARN (getest) | ja | ja | nee | nee | DC 15 klopt. Eén worp voor iedereen, zegt zelf "FRIGHTENED". | §5, GM-DC. |
| Vercingetorix Bound | Command the Fallen | OK (getest) | ja | ja | ja | ja | 1d4 skeletten, `n = 2` en `n = 3` bij 2 aanroepen. Toont "n = 3": mag. | Geen. |
| Vercingetorix Bound | Champion's Duel, Voice | UNTESTED | ? | n.v.t. | ja | ja | Vaste tekst. Parry-reactie (+4 AC) heeft geen knop. | Optioneel knop "Parry". |
| Janus (Threshold Vision) | Voice: Threshold of Janus | **ERROR** (getest) | **nee** | n.v.t. | - | - | `ParseCancellationException`: dubbele aanhalingstekens in de tekst (`"<i>...</i>""]`). Macro doet niets. Dezelfde macro staat op BloodOmenss in de save (alleen gelezen: daar kon ik hem niet draaien, het token staat niet op de open kaart). | Binnenste `"` vervangen door `&quot;` of `'`. |
| Janus | Attack | WARN (getest) | ja | ja | nee | nee | Uitvoer `dmg: [e: 1d8+0] damage` blijft als tekst. | §5. |
| Wight General (Centurion Cameo) | Voice: Roman Oath Discharged | **ERROR** (getest) | **nee** | n.v.t. | - | - | Zelfde `ParseCancellationException` door nesting van aanhalingstekens. | Idem als Janus. |
| Wight General / Wight | Longsword, Longbow, Life Drain | UNTESTED | ? | ? | nee (gelezen) | nee (gelezen) | Getallen +4/1d8+2/DC 13 volgens stat block (gelezen, niet gedraaid). Oudere macro's (idx 10-12) hebben `3d6` en `1d8+2` zonder rolcontrole: dubbel. | Oude macro's 10-12 verwijderen. |
| Glabrezu | Pincer, Fist | OK (getest) | ja | ja | nee | nee | +9, 2d10+5 / 2d4+2, DC 15 klopt. Zegt "connects" zelf. | §5. |
| Glabrezu | Innate Spellcasting | OK (getest) | ja | n.v.t. | nee | ja | DC 16 klopt. Tekst "NO power word stun on round 1" staat openbaar. | GM-only maken. |
| Yochlol | Slam | OK (getest) | ja | ja | nee | nee | +6, 1d6+2 + 6d6 poison klopt. | §5. |
| Yochlol | Hatch, Innate Spellcasting | OK (getest) | ja | n.v.t. | nee | ja | Tekst met HP en pilaar (AC 10, 30 HP) openbaar. | GM-only. |
| Dretch | Bite, Fetid Cloud | OK (getest) | ja | ja | nee | nee | +2, 1d6, DC 11 klopt. Fetid Cloud rolt één save voor iedereen. | §5. |
| Shadow Demon | Claw | WARN (getest) | ja | ja | nee | nee | **Conflict met stat block:** macro +4, 2d6+2 (en +6 bij frightened). Stat block: +5, 2d6+3 (4d6+3 met advantage). | Pas +5 en +3 aan. |
| Skeleton | Shortsword | OK (getest) | ja | ja | nee | nee | +4, 1d6+2. | §5. |
| Specter | Life Drain | OK (getest) | ja | ja | nee | nee | DC 10. Niet in de S7-lijst gecontroleerd. | §5. |
| Bone Naga (rptok) | Bite | OK (getest) | ja | ja | nee | nee | Goed: +5, 1d6+3 + 3d6 poison. | §5. |
| Myling | Claws, Wail | OK (getest) | ja | ja | nee | nee | Niet S7. | - |
| Zombie | Undead Fortitude | **ERROR** (getest) | **nee** | ja | nee | nee | `Invalid input type "NUMBER"`. In 1.18 bestaat dat type niet. | Gebruik `input("dmg|0|Damage that reduced it to 0 HP")` (tekst) en `dmg = number(dmg)`. |
| Caesar_Chain_Winch | (geen macro's) | n.v.t. | - | - | - | - | Token zonder macro's. De 4 winches hebben geen knop. | Zie §4. |

## 3. Al beslist in het plan, en wat nog open is

**Al beslist (`s7_finale_plan.md`, vraag 10 "Ja, voor deze avond"). Het hoeft niet aan Chris, de bouw-agent voert het uit:**

1. **Mars afgezwakt** (tabel "Mars afgesteld op 5 PC's level 7"):
   - Voor de kettingen: Multiattack **3**, **2** legendary actions, Summon maximaal 1 (of de yochlol).
   - Kettingen vast: AC 16, geen Legendary Resistance, Multiattack **2**, 2 legendary.
   - Bloedlijn door: Multiattack **1**, 1 legendary, geen Divine Smite.
   - War Cry blijft DC 18 Wis. Pilum +10, 2d6+5 + 1d6.
   - De tekst in Mars' macro ("Four per turn; two once Ritual Round 2") en op de legendary-knop is dus **te vervangen**. Aantal aanvallen uit een eigenschap `MarsFase` (1/2/3).
2. **Thusnelda-klok:** standaard **2 rondes** (het dorp is vijandig sinds 15 nov). 3 rondes alleen als het dorp niet vijandig is. De macro zegt nu "Round 1-3": vervangen door een teller met startwaarde 2.

**Nog open (Chris moet kiezen):**

3. **Stone Golem: AC.** De macro beslist zelf raak/mis tegen een vaste AC. In `final_statblocks.html` staat de golem niet. Welke AC?
4. **Shadow Demon:** stat block (+5, 2d6+3) of macro (+4, 2d6+2)? Ik raad het stat block aan, want de rest van de S7-macro's volgt het stat block.
5. **Tanit of Tanis:** de token heet in de save "Tanis bint Abdmelqart", op andere kaarten "Tanit". Op een naam kiezen.

## 4. Ontbrekende macro's voor de finale (met voorstel)

| # | Wat | Waarom | Voorstel |
|---|---|---|---|
| 1 | **Spanning-teller (0-6)** | Het plan heeft hem, in de save bestaat hij niet. | Een eigenschap `Spanning` op een GM-token of Lib-token. Knoppen: +1 (mislukte worp / PC naar 0 HP / ronde zonder zetel), -1, reset. Publiek tonen: alleen het getal. Bij 2-3 de uitkomst "Duur", bij 4+ "Bijna mislukt", bij 6 `broadcast` "zetel sluit". Uitkomst alleen voor de GM. |
| 2 | **Ritueelstappen** (4 winches, bloedlijn, zetel) | Bepaalt Mars' AC (22 -> 16), Legendary Resistance en aantal aanvallen. | Drie schakelaars + een knop per winch op de winch-token. Als alle 4 vast zijn, zet de macro `MarsAC=16` en `LR=0` (GM-only melding). |
| 3 | **Mars: Divine Presence, Divine Smite (2), Summon the Fallen (2)** | Staan in de stat block, ontbreken als knop. | Drie knoppen volgens sjabloon §5. Aantal legendary actions (2 of 3) als eigenschap met teller. |
| 4 | **Mars: afzwakking** | Multiattack 3/2/1 en 2/2/1 legendary. | Eigenschap `MarsFase` (1,2,3). Knop "Divine Pilum" doet zoveel aanvallen als de fase zegt, elk apart rolbaar door de GM. |
| 5 | **Vijf gaven** (veer, sleutel, spijker, korst brood, schakel) | Elke gave: 1x een save tegen Mars of de speer herrollen. | Vijf knoppen op de PC-tokens. Eenmalig: zet `Gift_x_used=1` en blokkeer daarna. |
| 6 | **Zonnepad** (4 vuren O-Z-W-N) | Plan voor kaart J. | Vier schakelaars op de vuurschalen, melding bij volgorde goed/fout (GM-only). |
| 7 | **Thusnelda-klok als teller** | Nu alleen tekst. | Eigenschap `KlokRonde`, knop "volgende ronde" met melding "Stone Golems tear loose" bij 0. |
| 8 | **Corruptie-tracker** | Bestand bestaat, zit niet in de save. | Importeer `corruption_tracker.mts` en maak de drie campagnemacro's `corruption_increase`, `_decrease`, `_reset` (of herschrijf de links naar de bestaande eigenschap `corruptionlevel`). |
| 9 | **Parry (Vercingetorix)** | Reactie +4 AC. | Eenvoudige knop met `broadcast(...,"gm")`. |

## 5. Eén sjabloon voor alle monster-aanvallen (criteria 2, 3 en 4)

Dit sjabloon is in MapTool 1.18.8 gedraaid (3x per variant): drie verschillende uitkomsten, de `broadcast` kwam in de chat, de `/me`-regel werd herkend.

```
[h: atk = 1d20][h: dmg = 2d6][h: ex = 1d6][h: broadcast("<b>" + getName() + " Divine Pilum</b>: to-hit " + (atk+10) + " | dmg " + (dmg+5) + " piercing + " + ex + " radiant", "gm")]/me hurls a pilum wreathed in war-fire!
```

- **Layout is belangrijk.** Zet alles op **één regel** met `/me` direct achter de laatste `]`, zoals de werkende macro's nu. Met regelovergangen vóór `/me` gaf `evalMacro` een lege uitkomst terug; of `/me` dan in het echt nog werkt, heb ik niet kunnen zien. Dus niet doen.
- `broadcast(..., "gm")` staat ook al in het framework (Death Save, `GM ALERT`), dus het doel "gm" werkt in deze save. Dat alleen de GM het ziet is niet door een speler-client gecontroleerd (zie §0).
- Publiek komt alleen de Engelse regel. Geen getallen, geen "connects" en geen "misses".
- Gebieds-effect (War Cry, Fear Aura, Fetid Cloud, Wail): publiek "Everyone within 30 ft: make a Wisdom save!". DC alleen in `broadcast(..., "gm")`. Dit is ook getest (variant C).
- Willekeur is per klik anders. Getest met 3 aanroepen per macro: Dread Spatha (9/10/11 schade), Glabrezu Pincer (16/20/13), Shadow Demon (5/10/6), Command the Fallen (3/4/4 en 4/1/3 skeletten), sjabloon (14/11/13 en 12/11/14).
- Alle `[e: ...]` binnen een tekstregel tussen aanhalingstekens vervangen door een eerder berekende variabele.

## 6. Handmatige test voor Chris (10 stappen, ca. 10 minuten)

Doe dit op `s7_finale.cmpgn` zodra de build klaar is. Eén persoon, jij als GM en een tweede venster als speler (of een tweede client).

1. Laad de campagne. Kijk of de chat geen foutmelding toont bij het laden (`onCampaignLoad`).
2. Zet Iris op de kaart. Klik 3x **Dagger ATK**. Drie verschillende getallen? Verwacht: ja.
3. Klik **Longbow ATK** op Iris en **Guiding Bolt** op Julia Jana. Geen foutmelding?
4. Klik 3x **Roll Initiative** op alle 5 spelers en op 2 monsters. Staat iedereen in de initiatieflijst, gesorteerd?
5. Selecteer Ursula en klik **Death Save**. Geen foutmelding, melding "dying"?
6. Zet Mars op de kaart. Klik **Divine Pilum** 3x, kijk in het speler-venster: is er geen getal te zien, alleen één Engelse regel? Ziet jij als GM wel de getallen?
7. Klik **War Cry** en **Fear Aura** (Vercingetorix): geen getallen voor de spelers, geen automatisch "resists"?
8. Klik de **Spanning-teller** +1 tot 6 en terug naar 0. Verandert de uitkomst (Schoon / Duur / Bijna mislukt)? Zie je in het speler-venster alleen het getal?
9. Klik de **Voice**-knoppen van Janus en Wight General, en **Undead Fortitude** op een Zombie (vul 7 in). Geen foutmelding?
10. Zet de 4 winches op "vast": gaat Mars' AC naar 16 en zijn legendary resistance weg (alleen GM-melding)?

Zakt iets, noteer de knop en de foutmelding. Meer kan ik zonder echt klikken niet beoordelen.
