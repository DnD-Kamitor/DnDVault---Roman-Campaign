Q=${QA_DIR:-/tmp/mtqa}
qg(){ for c in "$@"; do echo "$c" >> $Q/sb_gm/out/cmd.txt; done; }
qp(){ for c in "$@"; do echo "$c" >> $Q/sb_pl/out/cmd.txt; done; }
wg(){ local n=$(wc -l < $Q/sb_gm/out/cmd.txt); local k; for k in $(seq 1 60); do [ "$(cat $Q/sb_gm/out/ack 2>/dev/null)" -ge "$n" ] 2>/dev/null && return; sleep 0.5; done; }
wp(){ local n=$(wc -l < $Q/sb_pl/out/cmd.txt); local k; for k in $(seq 1 60); do [ "$(cat $Q/sb_pl/out/ack 2>/dev/null)" -ge "$n" ] 2>/dev/null && return; sleep 0.5; done; }
sg(){ DISPLAY=:77 import -window root $Q/shots/$1.png; }
sp(){ DISPLAY=:78 import -window root $Q/shots/$1.png; }
# crop: cr IN OUT x y w h [scale]
cr(){ python3 -c "
from PIL import Image; import sys
im=Image.open('$Q/shots/$1.png').convert('RGB'); x,y,w,h=$3,$4,$5,$6; s=float('${7:-1}')
c=im.crop((x,y,x+w,y+h)); c=c.resize((int(w*s),int(h*s))) if s!=1 else c; c.save('$Q/shots/$2.jpg',quality=88)"; }
lg(){ grep '^QA' $Q/sb_gm/stdout.log | tail -${1:-5}; }
lp(){ grep '^QA' $Q/sb_pl/stdout.log | tail -${1:-5}; }
pc(){ local D=:77; DISPLAY=$D xdotool mousemove 970 225 click 1; sleep 0.6; DISPLAY=$D xdotool mousemove $1 $2 click 1; sleep ${3:-3}; }
gchat(){ qg "chat g.html"; wg; python3 -c "
import re,html
t=open('$Q/sb_gm/out/g.html').read(); t=re.sub(r'<br ?/?>',' / ',t); t=re.sub(r'<[^>]+>',' ',t); print('GM:', re.sub(r'\s+',' ',html.unescape(t))[-${1:-400}:])"; }
pchat(){ qp "chat p.html"; wp; python3 -c "
import re,html
t=open('$Q/sb_pl/out/p.html').read(); t=re.sub(r'<br ?/?>',' / ',t); t=re.sub(r'<[^>]+>',' ',t); print('PL:', re.sub(r'\s+',' ',html.unescape(t))[-${1:-400}:])"; }
# drag token on player display: dr CX CY S c1 r1 c2 r2
dr(){ local cx=$1 cy=$2 s=$3; local x1=$(python3 -c "print(int(1106+($4*100+50-$cx)*$s))") y1=$(python3 -c "print(int(460+($5*100+50-$cy)*$s))") x2=$(python3 -c "print(int(1106+($6*100+50-$cx)*$s))") y2=$(python3 -c "print(int(460+($7*100+50-$cy)*$s))");
 DISPLAY=:78 xdotool mousemove $x1 $y1 click 1; sleep 0.5; DISPLAY=:78 xdotool mousedown 1; sleep 0.3;
 for f in 0.25 0.5 0.75 1; do DISPLAY=:78 xdotool mousemove $(python3 -c "print(int($x1+($x2-$x1)*$f), int($y1+($y2-$y1)*$f))"); sleep 0.3; done; DISPLAY=:78 xdotool mouseup 1; sleep 2; }
# click a link in the S7 Ritual panel by its label (re-queries positions each time): pl5 "LABEL" [index] [sleep]
pl5(){ qg "links5 Heartbeat"; wg; sleep 0.5; DISPLAY=:77 xdotool mousemove 900 228 click 1; sleep 0.4; local xy=$(lg 1 | python3 -c "
import sys,json,re
t=sys.stdin.read(); m=re.search(r'PANE@(\d+),(\d+) (\[.*?\]\]) ',t)
ox,oy=int(m.group(1)),int(m.group(2)); L=json.loads(m.group(3))
hits=[l for l in L if l[0]==sys.argv[1]]; h=hits[int(sys.argv[2])]
print(ox+h[1], oy+h[2])" "$1" "${2:-0}"); DISPLAY=:77 xdotool mousemove $xy click 1; sleep ${3:-2.5}; }
