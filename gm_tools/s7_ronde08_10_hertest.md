---
title: "S7 controleronde 8 en 10: onafhankelijke MapTool-hertest (GM en spelers)"
lang: nl
---

# Ronde 8 (GM vanaf nul) en ronde 10 (spelersclient)

> Nacht 12 op 13 dec 2026. Onafhankelijke tester; `s7_visuele_qa.md` pas na de eigen ronde gelezen.
> MapTool 1.18.8 in eigen sandboxes (eigen `user.home`, eigen Xvfb-schermen), GM-server plus aparte spelerclients via localhost.
> Screenshots staan **alleen** in de privé-repo (`DnDVault-Roman-Private/screenshots/r8_*.png`, `r10_*.png`).

## VERDICT

**Speelbaar, met één voorwaarde: bij File > Start Server moet "Strict token ownership" aan staan.** Op deze laptop staat
dat vinkje nu standaard aan (ingesteld en gezien in het echte Start Server-venster). Op chris-mainmachine **niet**: die was
offline. Host je vanaf de mainmachine, vink het dan zelf aan.

Laden gaf geen foutvenster, met een schoon profiel en met een kopie van jouw eigen profiel. Alle knoppen uit het
avondboek werken en de dobbelstenen variëren. Spelers zien geen monsterworpen. Zes spelersnamen verbinden zonder
foutvenster. Zeven fouten gevonden en gerepareerd. Vier punten zijn bewust niet gerepareerd (zie onder).

**Wat strict verandert aan tafel (zelf getest, met en zonder strict):** spelers kunnen hun eigen PC nog slepen (Julia
253,5 → 254,6). Spelers kijken alleen nog door de ogen van de PC's, niet meer ook door NPC-tokens zoals in eerdere
sessies. Spelers kunnen NPC's en handout-tokens niet meer selecteren of slepen; handouts laat jij zien. Hover toont bij
handouts en lore-objecten in **beide** standen geen Notes-tekst (zonder strict alleen een nietszeggend statblok bij
handouts), dus daar gaat niets verloren. Terugdraaien: vinkje uit bij Start Server, of de backup terugzetten (zie F5).

Hiermee zijn ook de open punten **D10** (strict) en **D16** (AUDIO-regel) uit `s7_visuele_qa.md` gesloten. Die stonden
daar als keuze voor Chris; deze ronde had als opdracht dat HP/AC en bestandspaden in spelerbeeld fouten zijn, dus ze
zijn nu gerepareerd. Wil je het anders: beide zijn met één stap terug te draaien.

Eindsave: `Maptool/campaigns/5e/s7_finale.cmpgn`, md5 **9b2ed7cbde35a67645ebd0f29cb57f49** (lokaal en privé-repo
`saves/`). `cmpgn_inspect.py --check`: 954 assets, 0 MISSING, 0 BROKEN, 0 NOT-IN-ASSETMAP. Ronde 7 eindigde op md5 9194706258….

## Gevonden en gerepareerd

| # | Fout | Gevolg aan tafel | Reparatie | Bewijs |
|---|---|---|---|---|
| F1 | Tien `Voice:`-knoppen (Mars ×3, Chieftain Wraith 1 en 2, Wraith 9, Banshee 5, Vercingetorix ×2, Glabrezu) zetten `🔊 AUDIO: audio/clips/…mp3` in de chat van **alle spelers** | GM-info en bestandsnamen zichtbaar voor spelers | `s7_fixes_r8.py` R8-1: pad weg, gesproken zin blijft | GM- en spelerchat na de fix: alleen de zin (r10_julia_connect) |
| F2 | Mars `Lair (T1): pawl slips`: spelers zagen letterlijk `Mars: /me 's chains groan` | rare tekst in spelerchat | R8-2: `/me` vooraan, nu "Mars strains at his chains; somewhere a pawl slips." | GM-chat na de fix |
| F3 | Mars `(NOT TONIGHT) Summon the Fallen` vertelde spelers "something steps out of the red light" | één misklik = verkeerd verhaal | R8-3: spelerregel weg, GM-notitie blijft | spelerchat leeg na klik |
| F4 | Mars `Voice: Depart Cold` zegt "the spear returns to its forge", maar de groep vernietigt de speer | tegenstrijdig met het verhaal | R8-4: knop heet nu `(NOT TONIGHT) Voice: Depart Cold` | macrolijst |
| F5 | Server draaide zonder strict token ownership (jouw serverinstellingen hadden het vinkje niet). Speler zag bij hover over Vercingetorix **Level 15, HP 150/150, AC 18**; spelers mochten NPC's selecteren | statblokken van NPC's voor spelers zichtbaar | `strictTokenOwnership=true` in je MapTool-serverinstellingen (laptop; backup eerst); regel in avondboek | r10_hover_verc (vóór), r10_strict_hover_verc2 (na: geen statsheet), r10_strict_drag_before/after (eigen PC slepen werkt), r10_strict_rclick_verc (geen menu), drag geweigerd (token bleef op 14,16), r8_chris_startserver_strict_ticked |
| F6 | "Alleen Iris"-lore (K2 Lakonische regel, K5 tiendhaken): tier 2 is één state per token en `Lore: link to players` gaat naar iedereen. Julia klikte en las Iris' tekst | privé-tekst van Iris bij andere spelers | R8-5: op K2 en K5 is `Lore: tier 2 on/off` vervangen door `Lore: Iris-only text (GM)`: tier 2 blijft dicht, tekst komt in jouw GM-chat (voorlezen of `/w`) | r10_julia_k2_tier2 (vóór: Julia ziet tier 2), r10_k2_after_fix (na: alleen tier 1) |
| F7 | Met jouw eigen profiel opent MapTool bij het starten "A new version of MapTool is available! 1.18.9" | een onverwacht venster bij het opstarten | `skipAutoUpdate=true` in je MapTool-instellingen (backup eerst); niet updaten vóór zondag | r8_chrisprofile_boot (vóór), r8_chrisprofile_boot2 (na: alleen het hoofdvenster) |

Reparaties F1-F4 en F6 zitten in `scripts/maptool/s7_fixes_r8.py`. Het script kan veilig opnieuw draaien (tweede run
verandert niets) en controleert verwijzingen en `--check`. **Bij een `--fresh`-herbouw met `build_s7_finale.py` moet dit
script erna draaien.** `cmpgn_diff`: alleen macro's op Mars, S7_Obj_K2_Laconian en S7_Obj_K5_Tithe_Hooks gewijzigd.
F5 en F7 zijn instellingen op deze laptop, niet in de save. Backup van je oude instellingen:
`~/.local/share/maptool-prefs-backup/MapTool-voor-ronde8/` (terugzetten = die map over `~/.java/.userPrefs/MapTool` kopiëren).

## Niet gerepareerd (bewust)

- **Tokennamen met GM-opmerking in de spelerchat.** `/me` toont de tokennaam: spelers lezen "Glabrezu (bargain only)",
  "Yochlol (optional)", "Janus (Threshold Vision) Janus speaks…", "Thusnelda (if with the party)". Hernoemen breekt de
  Onthul-knoppen en `findToken`-aanroepen. Geen getallen, wel meta. Wil je het weg: vóór zondag niet aanraken.
- **BloodOmenss is vanaf de start zichtbaar voor spelers**, en Select Map is niet verborgen (`hideMapSelectUI=false`).
  Een speler die zelf van kaart wisselt, ziet vóór het portal al heel kamer K (fog daar al open; r10_strict_hover_lore). Niet veranderd: het portal maakt de kaart
  toch zichtbaar en een verborgen kaart kan, als het portal wordt overgeslagen, "spelers zien niets" geven.
- Golem `Slam` zegt twee keer "Multiattack 2."; War Cry en Fear Aura rollen hun recharge niet (Golem Slow wel). Alleen tekst.
- Een speler met een **nieuw** MapTool-profiel krijgt bij verbinden het venster "Melek's Simple 5e Manual / Player
  Quickstart". Geen fout; sluiten met het kruisje.

## Ronde 8: GM-wandeling (alles via echte knoppen, chat per stap vastgelegd)

- **Laden:** schoon profiel: geen foutvenster, alle Libs "Loaded". Kopie van jouw profiel: geen foutvenster, GM-paneel
  met Onthul-groep zichtbaar (na F7).
- **Onthul:** Thusnelda 1, golems 3+4, 2 naga's, hoofdmannen, Thusnelda in K, Janus, Glabrezu, Mars. "Mars" laat de
  Glabrezu verborgen.
- **Thusnelda-klok:** start 2 rondes, DC 14/18/13; `next round` telt af tot 0 ("Stone Golems tear loose").
- **Portals:** `South Grove → skull hill` en `skull hill → K` verplaatsen alle vijf PC's (Iris 8,17 in K). Spelerbeeld gaat mee.
- **Paneel:** Spanning +1/+1/−1 (Clean/Costly/Clean), sabotage H en M + `apply now` (−2, naar 0/6), Knot en B, ritueelstap
  next/back (1 Chains, 2 Blood, 3 Seat + strike), Show players room K/I/J/F/M/N/H/B, hartslag 0-3 en off (rood licht
  zichtbaar bij speler), preview/close preview, nachtmodus aan/uit, Sun-Path O-Z-W-N klopt en een vijfde schaal reset,
  gaven (tweede klik: "already spent"), reset.
- **Winches:** 4× `Lock chain` → "Winches locked 4/4 | Mars set to phase 2: AC 16". Unlock NE → 3/4 (fase niet terug);
  `Mars phase 1` → x4 Pilum; opnieuw lock → fase 2.
- **Mars:** Divine Pilum x4 (fase 1, T2 aan), x3 (T2 uit), x2 (fase 2), x1 (fase 3); worpen 11-30, schade 8-16 piercing
  + 1-6 radiant; nat 20 geeft crit-regel. War Cry DC 18, Pilum Strike, Divine Presence DC 18, Divine Smite 3d8 (18, 17, 11),
  in fase 3 "UNAVAILABLE". Lair T1, tuning T2 uit/aan.
- **Overige monsters (elk ≥3 keer):** Golem Slam 16/15/22/18 (3d8+6), Slow recharge; Naga Lightning Bolt 24/27/35
  (8d6, DC 12), Bite, Hold Person DC 12; Wraith Life Drain 29/22/23; Yochlol Slam 3d6 gif; Vercingetorix Dread Spatha
  +9 (16-26), Fear Aura DC 15, Command the Fallen; Glabrezu Pincer 13/10/17, Fist 8/4/6; Zombie Slam 6/7/5.
- **Undead Fortitude met echte invoer:** het venster "Input Values for Zombie" verschijnt; getypt 7/7/7/12/30 → DC
  12/12/12/17/35 (5 + schade), Con-worp 16/13/15/11/20.
- **Spelerchat:** bij alle aanvallen alleen de sfeerzin, nooit worp, schade of DC.

## Ronde 10: spelersclient

- **Verbinden:** Julia, Tanit, Rivia, Ursula, Iris en de nieuwe naam Quintus7, met strict aan: 0 LibraryNotValid bij GM
  en speler, geen foutvenster (alleen het Melek-handboek bij een nieuw profiel). Twee spelers tegelijk (Julia + Iris)
  ook getest.
- **Hover:** NPC (Vercingetorix) zonder strict: statsheet met HP/AC/Level (F5). Met strict: alleen de naam. Eigen PC:
  statsheet (bedoeld).
- **Misbruik:** NPC slepen geweigerd, rechtsklik op NPC geeft geen menu, Campaign-paneel van de speler is leeg (geen
  GM-macro's).
- **Lore-popup:** alleen bij de speler die klikt (Julia kreeg het venster; Iris en GM niet).
- **Privé-fragmenten:** zie F6.

## NIET GEVERIFIEERD

- **chris-mainmachine:** offline (ssh time-out om 02:xx). Save niet gesynchroniseerd, md5 daar onbekend, strict-vinkje
  en update-melding daar niet ingesteld. Een eerdere sync-job van de vorige tester draaide niet meer.
- Je echte bureaublad: getest met een kopie van je profiel in een sandbox, niet in jouw eigen sessie.
- Twee echte computers via het netwerk (alleen localhost).
- Geluid (de clips bestaan niet; F1 haalde de paden weg).
- Hover op **elk** zichtbaar token op elke kaart: alleen Vercingetorix en de eigen PC getest; de rest leunt op strict
  (dat geldt voor alle NPC's gelijk).
- Of `reset gifts` de doorhalingen in het paneel echt weghaalt (GM-chat bleef leeg).
- GM-laag vanuit spelerszicht (Glabrezu, Shadow Demon) niet apart met screenshot gecontroleerd.
- Emoji (🔮) in de Java-chat op een echte machine.
- Nachtmodus: alleen de chatmelding; Map > Vision zet je met de hand.
- Avondboek r. 574 zegt dat I1 geen lore-token heeft; de save heeft wel `S7_Obj_I1_Pillar`. Niet aangepast.

## Gewijzigde bestanden

- `scripts/maptool/s7_fixes_r8.py` (nieuw), `gm_tools/s7_avondboek.md` + `.html` (strict-regel, K2/K5-knop),
  dit rapport, `gm_tools/s7_controlerondes.md` (rij 8 en 10).
- Niet in git: de save (gitignored), je MapTool-instellingen op deze laptop (backup zie F5/F7).
