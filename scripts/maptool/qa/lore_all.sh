#!/usr/bin/env bash
cd "${QA_DIR:-/tmp/mtqa}"; . ./hx.sh
OUT=lore_results.txt; : > $OUT
OBJS=$(python3 -c "
import json
d=json.load(open('s7n.json'))
for z in d['zones']:
  if z['name']=='BloodOmenss':
    for t in z['tokens']:
      if t['name'].startswith('S7_Obj_'): print(t['name'])
")
one(){ qp closedialogs clearchat; wp; qg "runmacros BloodOmenss|$1|^(?!Lore: link to players\$).*"; sleep 3.5; qp "links Click to read"; wp; sleep 0.5
  xy=$(lp 1 | grep -o '@[0-9]*,[0-9]*}' | tail -1 | tr -d '@}' | tr ',' ' '); [ -z "$xy" ] && { echo "$1 [$2] NOLINK" >> $OUT; return; }
  DISPLAY=:78 xdotool mousemove $xy click 1; sleep 3.5; qp "text5 "; wp; sleep 0.5
  echo "$1 [$2] $(lp 1 | grep -o 'PANE@[0-9]*,[0-9]* [^|]*' | grep -v 'PANE@294,72' | head -1)" >> $OUT; }
for o in $OBJS; do
  one $o tier1
  qg "runmacros BloodOmenss|$o|^(?!Lore: tier 2 on/off\$).*"; sleep 2.5
  if lg 3 | grep -q "RM ok $o :: Lore: tier 2"; then one $o tier2; qg "runmacros BloodOmenss|$o|^(?!Lore: tier 2 on/off\$).*"; sleep 2.5; else echo "$o [tier2] NO TIER2 MACRO" >> $OUT; fi
done
echo DONE >> $OUT
