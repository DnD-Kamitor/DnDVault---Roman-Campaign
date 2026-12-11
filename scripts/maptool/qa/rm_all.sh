#!/usr/bin/env bash
cd "${QA_DIR:-/tmp/mtqa}"; . ./hx.sh
SK='^(<b>.*|DEX|STR|CON|INT|WIS|CHA|Acrobatics|Athletics|Animal Handling|Arcana|History|Deception|Insight|Intimidation|Investigation|Medicine|Nature|Perception|Performance|Religion|Sleight of Hand|Stealth|Survival|Persuasion|Ready Action|Dash|Disengage|Dodge|Help|Hide|Use Object|Search|Short Rest|Long Rest|d4|d6|d8|d10|d100|d12|d20|2d20|♪|Unarmed ATK|Unarmed DMG|Concentration|Sheet|Lore: .*)$'
run(){ local n0=$(grep -c "RM done" sb_gm/stdout.log); qg "runmacros $1|$2|$SK"; for k in $(seq 1 240); do [ $(grep -c "RM done" sb_gm/stdout.log) -gt $n0 ] && break; sleep 0.5; done; }
qp closedialogs clearchat; qg closedialogs clearchat; wg
B="Mars|Vercingetorix, Bound|Thusnelda (if with the party)|Skeleton 1|Skeleton 2|Skeleton 3|Skeleton 4|Chieftain Wraith 1|Chieftain Wraith 2|Yochlol (optional)|Glabrezu (bargain only)|Shadow Demon|Aderloper|Janus (Threshold Vision)|Zombie|Zombie 1|Zombie 2|Zombie 3|Zombie 4|Zombie 5|Chain Winch NW|Chain Winch NE|Chain Winch SW|Chain Winch SE|S7_Obj_J4_Firebowl_E|S7_Obj_J4_Firebowl_S|S7_Obj_J4_Firebowl_W|S7_Obj_J4_Firebowl_N|S7 Tension|Iris|Julia Jana|Tanit bint Abdmelqart|Rivia Calida Mendera|Ursula Günther"
IFS='|'; for t in $B; do run BloodOmenss "$t"; done
F="Thusnelda 1|Thusnelda|Bone Naga|Bone Naga 1|Bone Naga 2|Stone_Golem 3|Stone_Golem 4|Legionary (Milites)|Berserker|Wolf|Giant Spider|Wraith|Banshee|Will-o-Wisp|Dryad|Myling|Germanic Archer|Worg 1|Guard|Bandit|Ogre|Druid|Priest|Veteran|Genius Loci|Edda the Spear-Mother|Old Gerlind|Folkmar|Thursedur"
for t in $F; do run "Fort Vindula" "$t"; done
unset IFS
qg 'runmacros BloodOmenss|@campaign|^(S7 Ritual panel)$'; sleep 1
for k in $(seq 1 400); do lg 1 | grep -q "RM done @campaign" && break; sleep 0.5; done
qg 'runmacros BloodOmenss|@gm|^(S7 Ritual panel)$'
for k in $(seq 1 400); do lg 1 | grep -q "RM done @gm" && break; sleep 0.5; done
qp "chat p.html"; qg "chat g.html"; wp; wg; echo RMDONE > rm_done.flag
