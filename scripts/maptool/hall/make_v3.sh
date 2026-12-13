#!/usr/bin/env bash
# make_v3.sh WORKDIR OUT.cmpgn [N] : build s7_finale_v3 from the read-only SAFE save, in one go.
#   SAFE save -> stage0.py (lore add-on) -> build_v2.py ops (= v2) -> build_v3.py ops -> save -> checks.
# Needs: MapTool 1.18.8 in /opt/maptool, Xvfb, JDK 21. Art is NOT in git (maps/pictures stay local); paths can be overridden:
#   SAFE=...  V2ART=dir with the v2 hall/icon art  ART=dir with the v3 pictures. N = sandbox number (displays 80+2N, port 51400+N).
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; M="$(dirname "$H")"; REPO="$(dirname "$(dirname "$M")")"
W="$(realpath -m "$1")"; OUT="$(realpath -m "$2")"; N="${3:-4}"
SAFE="${SAFE:-$REPO/Maptool/campaigns/5e/s7_finale_SAFE_r23_20261213.cmpgn}"
V2ART="${V2ART:-$HOME/.local/share/s7swarm/base_art}"; ART="${ART:-$HOME/.local/share/s7swarm/art}"
mkdir -p "$W"; cd "$W"
python3 "$H/stage0.py" "$SAFE" stage0.cmpgn
python3 "$H/build_v2.py" "$V2ART" ops_v2.json
bash "$M/qa/mk_sandbox.sh" "$W/sbuild" "$N"
cd sbuild; . ./env.sh; trap 'cd "$W/sbuild"; bash down.sh' EXIT
setsid bash up.sh ../stage0.cmpgn </dev/null 2>&1 | tail -1
set +eu; . ./hx.sh
qg "ops $W/ops_v2.json"; wg; qg "save $W/v2state.cmpgn"; wg
set -e
python3 "$M/qa/s7_dump_save.py" "$W/v2state.cmpgn" "$W/v2state.json" >/dev/null
python3 "$H/build_v3.py" "$ART" "$W/v2state.json" "$W/ops_v3.json"
qg "ops $W/ops_v3.json"; wg; qg "save $W/v3.cmpgn"; wg
lg 6
cd "$W"; grep "^QA ops" sbuild/sb_gm/stdout.log; [ "$(grep -c "^QA ops ok" sbuild/sb_gm/stdout.log)" = 2 ] || { echo "ops failed"; exit 1; }
python3 "$M/cmpgn_inspect.py" --check v3.cmpgn > check.txt || { tail -20 check.txt; exit 1; }
grep "MISSING" check.txt; grep -q "0 MISSING, 0 BROKEN" check.txt || { echo "assets broken"; exit 1; }
[ "$(stat -c %s v3.cmpgn)" -lt 130000000 ] || { echo "too big"; exit 1; }
cp v3.cmpgn "$OUT"; md5sum "$OUT"; ls -l "$OUT"
