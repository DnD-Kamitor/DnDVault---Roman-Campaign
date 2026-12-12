---
title: "S7 controleronde 13: opstarttest en reparaties"
lang: nl
---

# Ronde 13: opstarttest (zondag nagespeeld) en zes reparaties

> Nacht 12 op 13 dec 2026. MapTool 1.18.8 op deze laptop, eigen Xvfb-schermen, GM met een **kopie** van jouw echte
> profiel. Screenshots staan alleen in de privé-repo (`DnDVault-Roman-Private/screenshots/r13_*.png`).

## VERDICT

**Speelbaar.** De save laadt zonder foutvenster in 12,8 s. Strict token ownership staat vanzelf aan. Vijf spelers
(Julia, Tanit, Rivia, Ursula, Iris) verbinden en scène 1 t/m 3 lopen door zonder foutvenster.

Er is één voorwaarde: **laat spelers één voor één verbinden.** Verbonden er twee binnen een paar seconden, dan kreeg
de laatste een foutvenster (*An unexpected error has occurred*, `NullPointerException ... "zone" is null`). Dat
gebeurde twee keer van de twee pogingen. **Ronde 13 heeft dit niet veroorzaakt.** Dezelfde test op de save van vóór deze ronde (md5 9b2ed7cb) gaf
dezelfde fout bij speler 4. Het is een MapTool-race bij gelijktijdig verbinden. Eén speler alleen gaf geen fout (4,0 s). Dit staat nu bovenaan het avondboek.

**Eindsave md5: `8d7b29efdb068a7723958726551feb4f`**. Die staat in `Maptool/campaigns/5e/s7_finale.cmpgn` en in
`DnDVault-Roman-Private/saves/s7_finale.cmpgn`. Op chris-mainmachine staat hij **nog niet**, want die was de hele
nacht offline (zie onder).

## NIET GEVERIFIEERD

- **chris-mainmachine**: offline (Tailscale: "offline, last seen 2h ago"). Ssh gaf een time-out bij 4 pogingen tussen 02:50 en 03:27. Save, prefs
  en strict-vinkje zijn daar niet gezet en niet getest. De drie stappen staan hieronder.
- De launcher `/opt/maptool/bin/MapTool` crasht op deze laptop nog steeds met een segfault (bekend sinds 10 dec,
  `MAPTOOL-HANDBOEK.md`). De test liep daarom via Java 21 met dezelfde jars en dezelfde `MapTool.cfg`-opties. Speel je
  zondag op deze laptop, dan is dat de noodroute. Het KDE-menu heb ik niet getest.
- De verbindfout bij tegelijk verbinden heb ik niet opgelost. Een client krijgt een tokenbericht voor een kaart die hij
  nog niet heeft geladen. Die fout zat al in de oude save. De omweg (één voor één verbinden) is wel getest.
- Dat de GM de toevoeging uit *GM Name* in beeld ziet, heb ik niet met een screenshot gecontroleerd. Wel gezien: spelers
  zien hem niet in `/me`.
- Na **Close** op het foutvenster werkte Ursula's venster verder (titel `[s7_finale]-Fort Vindula`). Of alles
  daarna goed ging, heb ik voor die client niet apart nagelopen.
- Scène 4 en verder zijn in deze ronde niet doorgespeeld (wel de losse knoppen hieronder).

## Wat er gerepareerd is (deel A)

Alles staat in `scripts/maptool/s7_fixes_r13.py`. Dat script wijzigt alleen tekst in de save en doet bij een tweede
keer niets meer (getest: twee keer na elkaar geeft dezelfde md5).

| # | Probleem | Reparatie | Bewijs in MapTool |
|---|---|---|---|
| 1 | Spelers konden BloodOmenss (kamer K) vanaf het begin kiezen in *Select Map* | Kaart staat voor spelers verborgen. Het portal `skull hill → K` maakte hem al zichtbaar. `Show players room` doet dat nu ook (`s7_ritual.py`, bibliotheek opnieuw ingebouwd). Noodroute in avondboek E: menu **Map**, vinkje **Player Visible** | Speler-dropdown zonder BloodOmenss (`r13_speler_kaartkeuze_voor_portal.png`). Na het portal staan alle 5 spelers op BloodOmenss en zien ze K (`r13_speler_na_portal_K.png`). Kaart weer verborgen, daarna `Show players room J`: speler gaat mee naar J (`r13_speler_na_show_room_J.png`) |
| 2a | Golem Slam: "Multiattack 2. Multiattack 2." | Eén keer (6 golems) | GM-chat: `Multiattack 2. AC 17, HP 178 (SRD).` |
| 2b | War Cry en Fear Aura vroegen spelers altijd om een save, ook als ze niet opgeladen waren | Recharge-worp (d6, 5-6) alleen in de GM-chat, met READY/not ready. Bij War Cry staan de avondboek-regels erbij, bij Fear Aura "eerste keer altijd opgeladen". Spelers zien één vaste sfeerregel | 6× War Cry + 4× Fear Aura: GM zag worpen 1,1,2,2,3,3,3,3,6,6 (2× READY). Spelers zagen 10× alleen *"Mars draws a breath that makes the chains shiver."* / *"... turns his dead gaze across the hall."* |
| 3 | Avondboek: "geen lore-token" bij I1, T2 en de winches. Klopt niet, en I1 lekte | I1 (`pump_01`, alleen Iris) had de knop die tier 2 voor iedereen opent, net als K2/K5 in ronde 8. Nu staat er `Lore: Iris-only text (GM)`. Avondboek-regels I1, T2 en winches herschreven, HTML opnieuw gemaakt met de pandoc-regel van ronde 9 (eerst getest: oude .md gaf een byte-gelijke HTML) | GM-chat: "ALLEEN IRIS ..." + de tekst. Spelerchat leeg |
| 4 | `/me` toonde GM-namen: "Glabrezu (bargain only)", "Yochlol (optional)", "Janus (Threshold Vision)", "Thusnelda (if with the party)" | Naam schoon (Glabrezu, Yochlol, Janus, Thusnelda). De toevoeging staat nu in het veld *GM Name* van het token. Alle verwijzingen in de save gezocht: 4 in de Onthul-knoppen, ook de glabrezu-verberging in de Mars-knop. QA-scripts en avondboek bijgewerkt | Alle 8 Onthul-knoppen: "Onthuld op ...", geen "niets". Na `Onthul: Mars` staat de glabrezu weer verborgen. Spelerchat: *"Glabrezu lunges ..."*, *"Janus Janus speaks ..."*, *"Thusnelda: ..."*, *"Yochlol lashes out ..."* |
| 5 | Reparaties ronde 8 en 13 zaten niet in het bouwscript | `build_s7_finale.py` stap 11 (`s7_fixes_r8`) en 12 (`s7_fixes_r13`) zitten nu in de standaardstappen. Nieuw: `--dst` voor een bouw in een kladmap | Bouw vanaf `3nov.cmpgn` via de echte CLI is gelijk aan de eindsave: 805 tokens, 0 verschillen in naam, laag, zichtbaarheid, Notes, GM Notes, eigenschappen, macro's, kaart-zichtbaarheid, bibliotheek en assets. `cmpgn_diff` vindt alleen 107 tokens die bij elke bouw een nieuwe GUID krijgen, op dezelfde plek |
| 6 | Hover-Notes met GM-info op zichtbare tokens | Eburwin, Folkmar (aanval, holmgang) en 13× Syrian Archer (tactiek) zijn naar GM Notes verplaatst. Scan opnieuw met een gerepareerd filter (in mijn eerste scan telde "zichtbaar" niet mee) | 263 zichtbare tokens met Notes. Over: 3 handouts met het woord "secret", en dat is verhaal dat de groep al kent |

**Kaarten voor spelers** (eindsave): Fort Vindula, Tombe, Handouts en attack zijn zichtbaar. *0.0 Simple 5e Library*
blijft ook zichtbaar, want daar staan de Lib-tokens (o.a. DiceOverlay en de spelers-Lib's van ronde 7). Verborgen zijn
Vision Test en BloodOmenss (tot het portal).

## Opstarttest (deel B), zoals zondag

1. **Profiel**: kopie van `~/.maptool-rptools` (1,2 GB) en van je Java-voorkeuren in een kladmap. Er was geen
   autosave over, dus ook geen herstel-vraag bij het starten. Na afloop is je echte profiel bestand voor bestand
   vergeleken (8975 regels md5) en **ongewijzigd**. De kopie is verwijderd, want daar stonden de serverwachtwoorden in.
2. **File > Open Campaign**: het venster opende in jouw `5e`-map. Na `s7_finale.cmpgn` kiezen stond de titel er in
   **12,8 s**. Daarna laadden de bibliotheken (zie chat) en kwam er geen foutvenster (`r13_opstart_geladen.png`).
3. **File > Start Server**: **Strict token ownership staat aangevinkt** (`r13_opstart_server_strict.png`, alleen de opties,
   zonder wachtwoorden). Server op poort 51234.
4. **Vijf spelers** via localhost met het echte spelerwachtwoord: zie de verbindfout bij het verdict. Daarna alle 5
   verbonden.
5. **Scène 1** (Gaard): `Onthul: Thusnelda 1 (Gaard)`, `Ritual clock: start ...` en 2× `next round` (tot "Thusnelda
   dies ... the Stone Golems tear loose"), `Onthul: golems 3+4`, portal `South Grove → skull hill` (5 PC's verplaatst).
6. **Scène 2** (Botbrug): `Onthul: 2 naga's (brug)`, `Lightning Bolt` (GM: 32 lightning, half 16; spelers: Dexterity
   saving throw), portal `skull hill → K`: alle 5 spelers op BloodOmenss.
7. **Scène 3** (K): `Show players room K`, Heartbeat `0 slow` en `1 fast`, `Onthul: hoofdmannen (K)`, `Onthul:
   Thusnelda in K`, `Lore: link to players` op de tanden: alle 5 spelers kregen *Click to read: Lore: The teeth*
   (`r13_opstart_iris_K.png`, `r13_opstart_gm_scene3.png`).
8. **Fouten**: geen foutvenster bij GM en spelers tijdens de scènes. Het GM-log heeft 90 regels `InitiativeList ...
   index = -1` op het moment van het portal. Dat is alleen een logregel, zonder venster.

Kleine les: in het **S7 Ritual**-paneel werd de eerste klik op een link soms gemist als het paneel nog geen focus had.
Klik eerst op de titel van het paneel. Dat staat nu in het avondboek.

## chris-mainmachine (offline): 3 stappen voor Chris

Doe dit met MapTool **dicht** op de mainmachine.

1. **Save erheen.** Vanaf deze laptop, als de mainmachine aan staat:
   `ssh chris@100.79.1.98 'cd ~/dnd/DnDVault---Roman-Campaign/Maptool/campaigns/5e && cp -p s7_finale.cmpgn s7_finale.oud.cmpgn'`
   en daarna
   `scp ~/Nextcloud/Github/DnDVault---Roman-Campaign/Maptool/campaigns/5e/s7_finale.cmpgn chris@100.79.1.98:dnd/DnDVault---Roman-Campaign/Maptool/campaigns/5e/`.
   (Of op de mainmachine zelf: `git pull` en `git lfs pull` in `DnDVault-Roman-Private`, en dan `saves/s7_finale.cmpgn`
   kopiëren.) Controleer met `md5sum`: het moet `8d7b29efdb068a7723958726551feb4f` zijn.
2. **Geen update-vraag bij het starten.** Op de mainmachine:
   `cp ~/.java/.userPrefs/MapTool/prefs/prefs.xml ~/.java/.userPrefs/MapTool/prefs/prefs.xml.bak` en dan
   `grep -q skipAutoUpdate ~/.java/.userPrefs/MapTool/prefs/prefs.xml || sed -i 's|</map>|  <entry key="skipAutoUpdate" value="true"/>\n</map>|' ~/.java/.userPrefs/MapTool/prefs/prefs.xml`.
   Dit is dezelfde instelling als op deze laptop.
3. **Strict aan.** Start MapTool, open de save en kies File > Start Server. Vink **Strict token ownership** aan en klik
   OK. MapTool onthoudt het vinkje voor de volgende keer.

Er draait nog een synchronisatie-lus van een eerdere ronde (`scratchpad/qa/sync_remote.sh`, gestart om 02:35). Die
probeert elke minuut de save over te zetten, met eerst een backup daar. Na 240 pogingen stopt hij, ongeveer om 07:00 op
12 dec. Hij doet alleen stap 1, niet stap 2 en 3. Controleer de md5 dus altijd zelf.

## Commits

Publiek: `865cf01` (r13-script, build-stappen 11/12, avondboek), plus de commits voor Fear Aura/harness,
verbindadvies en dit rapport. Privé: `9586202` (save md5 8d7b29ef + 8 screenshots).
