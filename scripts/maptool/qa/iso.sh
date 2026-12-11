#!/usr/bin/env bash
cd "${QA_DIR:-${QA_DIR:-/tmp/mtqa}}"; . ./hx.sh
OUT=iso_results.txt; : > $OUT
grep -E "^(Mars|Vercingetorix, Bound|Thusnelda \(if with the party\)|Skeleton [1-4]|Chieftain Wraith [12]|Yochlol \(optional\)|Glabrezu \(bargain only\)|Shadow Demon|Aderloper|Janus \(Threshold Vision\)|Zombie|Chain Winch [NS][EW]|S7_Obj_J4_Firebowl_[ESWN]|S7 Tension) :: " s7macros.txt | grep -v "^Zombie [2-5] " | while IFS= read -r line; do
  tok="${line%% :: *}"; lab="${line#* :: }"
  qg closedialogs clearchat; qp clearchat; wg; wp
  qg "macro BloodOmenss|$tok|$lab"; wg; sleep 2.5; qg closedialogs; wg; sleep 0.5
  g=$(gchat 600); p=$(pchat 400)
  echo "### $tok :: $lab" >> $OUT; echo "$g" >> $OUT; echo "$p" >> $OUT
done
echo DONE >> $OUT
