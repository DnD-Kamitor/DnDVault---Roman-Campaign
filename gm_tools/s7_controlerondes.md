# S7 finale: 15 controlerondes (nacht 11 op 12 dec 2026)

Opdracht Chris (11 dec, 23:30): minimaal 15 rondes controle, streng. Doel: morgen in de auto alles begrijpen, MapTool opstarten en spelen zonder fouten.

Regel per ronde: een checker die het werk NIET zelf gebouwd heeft. Alleen PASS met bewijs (screenshot die bekeken is, chat-uitvoer, berekening, of regelnummer). Wat niet gezien is: NIET GEVERIFIEERD. Elke fout: gerepareerd (voor/na gelogd) of naar "Vragen voor Chris".

| Ronde | Focus | Status | Uitslag | Rapport |
|---|---|---|---|---|
| 1 | MapTool visueel, alle knoppen/macro's/popups (GM + speler), ronde 1-4 | klaar | 11 fouten gerepareerd en gezien; foutvenster bij nieuwe spelernaam -> ronde 7 | s7_visuele_qa.md |
| 2 | Scènes en puzzels doorgespeeld per personage | klaar | geen harde lock; 1 doodlopend pad (niemand doodt Vercingetorix) naar Chris; ~20 fixes | s7_walkthrough_scenes_puzzels.md |
| 3 | Geschiedenis-tijdlijn + lore-teksten | klaar | tijdlijn compleet, 52 lore-teksten getoetst, 6 nieuwe sporen voorgesteld | s7_geschiedenis.md |
| 4 | Rollenspel: NPC's en persoonlijke bogen | klaar | iedereen een moment; Ursula kwetsbaar bij inkorten; 12 vragen | s7_walkthrough_rollenspel.md |
| 5 | Spreuken, statblokken, macro-dobbelstenen, moeilijkheid gevechten | klaar | Mars te makkelijk -> tuning standaard aan; 28 MapTool-wijzigingen; GM-lek oude Thusnelda-token | s7_audit_spreuken_statblokken.md |
| 6 | Boek online: tegenstrijdigheden, finale-hoofdstuk, live check | klaar | hoofdstuk 4/5 en intro gecorrigeerd; nieuwe pagina's campaign_so_far + finale; live gecontroleerd | s7_boek_consistentie.md |
| 7 | Wijzigingen uit rondes 2-6 in MapTool verwerkt en met screenshot bewezen | bezig | | |
| 8 | Onafhankelijke MapTool-hertest vanaf nul (andere checker) | klaar (13 dec) | alle avondboek-knoppen + monsters ≥3× gezien; 7 fouten gerepareerd (audio-paden in spelerchat, strict ownership uit, Iris-lore voor iedereen, update-melding, 3 macroteksten); save md5 9b2ed7cb; mainmachine offline | [s7_ronde08_10_hertest.md](s7_ronde08_10_hertest.md) |
| 9 | Volledige sessie gesimuleerd van begin tot eind met tijdmeting | klaar | A (snel) af ≈ 3:15 OK; B (kletsen) ≈ 3:50, 'Enough' kost een graad, OK; C (chaos) ≈ 3:50 alleen als Chris 'hij zet zichzelf in het goud' goedkeurt (NEEDS CHRIS); 13 gaten gedicht in het avondboek (o.a. glippende pal, schrappen op tijd, hoofdmannen/Janus aanvallen) | s7_ronde09_simulatie.md |
| 10 | Spelersclient: wat ziet een speler, lekt er GM-info | klaar (13 dec) | 6 namen zonder foutvenster; met strict geen NPC-statsheet, geen slepen/menu; lore alleen bij klikker; meta-tokennamen in /me niet gerepareerd | [s7_ronde08_10_hertest.md](s7_ronde08_10_hertest.md) |
| 11 | Kruiscontrole alle documenten onderling (namen, DC's, kamers, getallen) | klaar | script scripts/maptool/qa/s7_crosscheck.py; 43 -> 22 verschillen (rest bewust/MapTool/vraag); kamers.html 12 blokken bijgewerkt, avondboek knopnamen letterlijk + pump_01 op I1, chapter06-tijden gelijk; 13 punten voor MapTool-agent (o.a. 4 clips zonder token, yochlol 40 HP, oude Notes); 4 vragen | s7_ronde11_kruiscontrole.md |
| 12 | Avondboek als GM gelezen: kan Chris het zonder twijfel volgen | klaar | spiekbrief bovenaan (tijdplan + knoppen, momenten, DC's, Spanning, als-dan-index, 19 ankers gecontroleerd); tijdketen zonder overlap; Mars fase 1 = 4 Pilum (T2 in save) + T1-knop; C6/C21/E gecorrigeerd; fragmenten als deel F; HTML liep achter, opnieuw gebouwd en in Firefox bekeken. START_HIER: 62 ontdubbelde punten (ca. 76 losse vragen) | s7_avondboek.md, s7_START_HIER.md |
| 13 | Opstarttest op chris-mainmachine-kopie: save openen, geen fouten, alle plaatjes | klaar (13 dec), mainmachine NIET (offline) | speelbaar: kopie van eigen profiel, open 12,8 s zonder foutvenster, strict aangevinkt gezien, 5 spelers, scène 1-3 zonder foutvenster; voorwaarde: spelers één voor één verbinden (tegelijk = NPE-venster, 2/2, zat ook al in de save van vóór ronde 13); 6 reparaties (BloodOmenss verborgen tot portal, recharge GM-only, I1 Iris-only, schone tokennamen, GM-tekst uit Notes, r8+r13 in bouwscript, verse bouw = eindsave); save md5 8d7b29ef | [s7_ronde13_opstarttest.md](s7_ronde13_opstarttest.md) |
| 14 | Rode-team ronde: probeer de sessie kapot te spelen | klaar (12 dec) | [s7_ronde14_rodeteam.md](s7_ronde14_rodeteam.md): top 10 risico's; 16 fixes in het avondboek (onthullen per NPC, Mars waits, ontbrekende speler, A7 snelkaart, zetel-randgevallen, epiloog zetel-PC); 7 vragen, 7 MapTool-punten | e5afa99, 925dfe4, d551ee4 |
| 15 | Eindcontrole: alle open punten, alles gepusht, live boek klopt | gepland | | |

Overzichtspagina voor de auto: `gm_tools/s7_START_HIER.md` (deel 6 "Laatste rondes" vult de coördinator aan het eind in).
