# up.sh CAMPAIGN : restart the GM sandbox cleanly and wait until it answers
[ -f sb_gm/pid ] && kill $(cat sb_gm/pid) 2>/dev/null; sleep 3
bash run.sh gm :77 "$1" >/dev/null; touch sb_gm/out/cmd.txt
for k in $(seq 1 70); do sleep 2; n=$(DISPLAY=:77 xdotool search --name '\[campaign\]' 2>/dev/null | wc -l); [ "$n" -gt 0 ] && break; done; sleep 6
. ./hx.sh; qg "closedialogs"; wg; echo "up after $((k*2))s ack=$(cat sb_gm/out/ack)"
