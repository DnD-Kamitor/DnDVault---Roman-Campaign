#!/usr/bin/env bash
# mk_sandbox.sh DIR N : make an isolated QA set (own files, own X displays :80+2N and :81+2N, own server port 51400+N) and compile it.
# Then:  cd DIR; . ./env.sh; bash up.sh SAVE.cmpgn; . ./hx.sh; qg "map NAME"; wg ...   and   bash player.sh  for a player client.
set -e
D=$1; N=$2; SRC=$(cd "$(dirname "$0")" && pwd); G=$((80+2*N)); P=$((81+2*N)); mkdir -p "$D/h" "$D/shots"
cp "$SRC"/*.java "$SRC"/*.sh "$D/"; cd "$D"; sed -i "s/:77/:$G/g; s/:78/:$P/g" hx.sh up.sh shot.sh
CP=$(ls /opt/maptool/lib/app/*.jar | paste -sd:); /usr/lib/jvm/temurin-21-jdk/bin/javac -nowarn -cp "$CP" -d h QA.java Ops.java 2>&1 | grep -v '^Note' || true
cat > env.sh <<X
export QA_DIR=$PWD QA_PORT=$((51400+N))
[ -e /tmp/.X11-unix/X$G ] || setsid sh -c 'echo \$\$ > $PWD/xG.pid; exec Xvfb :$G -screen 0 1920x1080x24' >/dev/null 2>&1 &
[ -e /tmp/.X11-unix/X$P ] || setsid sh -c 'echo \$\$ > $PWD/xP.pid; exec Xvfb :$P -screen 0 1920x1080x24' >/dev/null 2>&1 &
sleep 1
X
cat > player.sh <<X
# start the server on the GM client and connect one player client (strict ownership), wait until loaded
. ./hx.sh; [ -f sb_pl/pid ] && kill \$(cat sb_pl/pid) 2>/dev/null; qg "server strict"; wg; sleep 8
bash run.sh pl :$P - >/dev/null; touch sb_pl/out/cmd.txt; sleep 25; qp "closedialogs" "connect \${1:-Player1}"; wp; sleep 40; lp 2
X
cat > down.sh <<X
for f in sb_gm/pid sb_pl/pid xG.pid xP.pid; do [ -f \$f ] && kill \$(cat \$f) 2>/dev/null; done; true   # only our own processes
X
echo "sandbox $D displays :$G :$P port $((51400+N))"
