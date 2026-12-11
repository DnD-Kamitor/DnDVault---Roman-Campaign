#!/usr/bin/env bash
cd "${QA_DIR:-/tmp/mtqa}"; . ./hx.sh
pgrep -f "Dqa.out" | while read p; do ps -o comm= -p $p | grep -q java && kill $p; done; sleep 3
./run.sh gm :77 s7_r5.cmpgn >/dev/null; for i in $(seq 1 80); do grep -q "ActionPads - Loaded" sb_gm/stdout.log 2>/dev/null && break; sleep 3; done
for w in $(DISPLAY=:77 xdotool search --name "MapTool" 2>/dev/null); do DISPLAY=:77 xdotool windowsize $w 1900 1060 windowmove $w 0 0; done
qg watch server; wg; sleep 2
for nm in Zephyrine Kord7 Bramwellow Julia Tanit Rivia Ursula Iris; do
  [ -f sb_pl/pid ] && kill $(cat sb_pl/pid) 2>/dev/null; sleep 4
  ./run.sh pl :78 - >/dev/null; for i in $(seq 1 60); do grep -q "QA" sb_pl/stdout.log 2>/dev/null || grep -q "Loaded" sb_pl/stdout.log 2>/dev/null && break; sleep 2; done; sleep 25
  for w in $(DISPLAY=:78 xdotool search --name "MapTool" 2>/dev/null); do DISPLAY=:78 xdotool windowsize $w 1900 1060 windowmove $w 0 0; done
  e0=$(grep -c LibraryNotValid sb_gm/stdout.log)
  qp "connect $nm"; wp; sleep 35
  e1=$(grep -c LibraryNotValid sb_gm/stdout.log); ep=$(grep -c LibraryNotValid sb_pl/stdout.log)
  sg r5_d2_gm_$nm; sp r5_d2_pl_$nm
  qg 'cmd [r: findToken("Lib:'$nm'", "0.0 Simple 5e Library")]'; wg; sleep 1
  echo "$nm gm_err_new=$((e1-e0)) pl_err=$ep lib=$(gchat 80 | grep -o '[0-9A-F]\{32\}' | tail -1) dlg_gm=$(DISPLAY=:77 xdotool search --name '' 2>/dev/null | wc -l)" >> d2_results.txt
  grep "Added message" sb_pl/stdout.log | grep -i "Loaded for\|Created" | tail -2 >> d2_results.txt
done
echo DONE >> d2_results.txt
