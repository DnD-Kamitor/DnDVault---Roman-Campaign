#!/usr/bin/env bash
# Visual test: open a COPY of a MapTool campaign in a sandbox, take a screenshot, close MapTool.
#
#   bash scripts/maptool/mt_screenshot.sh Maptool/campaigns/5e/3nov.cmpgn /tmp/shot.png [wait_seconds]
#
# Safe by design:
#  * the campaign is copied to a temp sandbox; the original is never opened by MapTool;
#  * MapTool runs with -Duser.home=<sandbox>, so its data dir (.maptool-rptools, autosave, logs,
#    MRU list) and Java prefs (~/.java) live in the sandbox, not in Chris's real profile.
#    (A killed MapTool leaves an autosave behind; in the real profile that would trigger a
#    "recover autosave?" prompt next time and skip --file. In the sandbox it is thrown away.)
#  * MapTool is killed afterwards and the sandbox deleted (the screenshot is kept).
#
# Uses the jars of the rpm install (/opt/maptool/lib/app, 1.18.8) with a system Java 21, started
# directly (not via /opt/maptool/bin/MapTool: on 2026-12-10 that jpackage launcher crashed with
# SIGSEGV in setenv() when started from a shell). Class path and JVM options are read from
# /opt/maptool/lib/app/MapTool.cfg in its own order. --file loads a campaign at start
# (MapTool.java, option "F"/"file").
# Screenshot: KDE Spectacle full screen, cropped to the MapTool window. If the window content is
# not painted (seen 2026-12-10 with a pending NVIDIA driver/kernel reboot) the crop shows whatever
# is behind the window, so treat the PNG as private. Screenshots of Patreon maps are derivatives:
# keep them out of the repo. Offline alternative that always works: cmpgn_render.py.
# Knobs: KEEP=1 (keep sandbox), SETTLE=secs, WIN_W/WIN_H, EXTRA_JOPTS, JAVA, MAPTOOL_APPDIR.
set -euo pipefail

SRC="${1:?usage: mt_screenshot.sh CAMPAIGN.cmpgn OUT.png [wait_seconds]}"
OUT="${2:?usage: mt_screenshot.sh CAMPAIGN.cmpgn OUT.png [wait_seconds]}"
WAIT="${3:-45}"
APPDIR="${MAPTOOL_APPDIR:-/opt/maptool/lib/app}"
CFG="$APPDIR/MapTool.cfg"
if [ -z "${JAVA:-}" ]; then
  # MapTool 1.18.8 needs Java 21: on Java 25 Swing breaks (NoSuchMethodError BasicSliderUI).
  for j in /usr/lib/jvm/java-21-temurin-jdk/bin/java /usr/lib/jvm/java-21-openjdk/bin/java; do
    [ -x "$j" ] && { JAVA="$j"; break; }
  done
fi

[ -f "$CFG" ] || { echo "MapTool.cfg not found: $CFG" >&2; exit 2; }
[ -x "${JAVA:-}" ] || { echo "No Java 21 found (sudo dnf install temurin-21-jdk, or set JAVA=...)" >&2; exit 2; }
CP="$(grep '^app.classpath=' "$CFG" | sed "s|^app.classpath=\$APPDIR|$APPDIR|" | paste -sd:)"
mapfile -t JOPTS < <(grep '^java-options=' "$CFG" | sed 's/^java-options=//' | grep -v -e MAPTOOL_DATADIR -e jpackage)
VERSION_ARG="$(grep '^arguments=' "$CFG" | sed 's/^arguments=//' | head -1)"
if pgrep -a -x java | grep -q "net.rptools.maptool.client" || pgrep -x MapTool >/dev/null; then
  echo "MapTool is already running. Close it first (this test must not touch a live session)." >&2
  exit 2
fi

SB="$(mktemp -d /tmp/mt-sandbox.XXXXXX)"
mkdir -p "$SB/home/.java/.userPrefs/MapTool/prefs"
# fresh prefs: no update-check dialog (AppPreferences "skipAutoUpdate")
cat > "$SB/home/.java/.userPrefs/MapTool/prefs/prefs.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE map SYSTEM "http://java.sun.com/dtd/preferences.dtd">
<map MAP_XML_VERSION="1.0">
  <entry key="skipAutoUpdate" value="true"/>
</map>
XML
cp "$SRC" "$SB/campaign.cmpgn"
SRC_MD5="$(md5sum < "$SRC")"
LOG="$SB/home/.maptool-rptools/logs/maptool.log"

export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export WAYLAND_DISPLAY="${WAYLAND_DISPLAY:-wayland-1}"
export DISPLAY="${DISPLAY:-:0}"
export DBUS_SESSION_BUS_ADDRESS="${DBUS_SESSION_BUS_ADDRESS:-unix:path=$XDG_RUNTIME_DIR/bus}"

echo "sandbox: $SB"
"$JAVA" "${JOPTS[@]}" ${EXTRA_JOPTS:-} -Duser.home="$SB/home" -DMAPTOOL_DATADIR=.maptool-rptools \
  -cp "$CP" net.rptools.maptool.client.LaunchInstructions $VERSION_ARG --file "$SB/campaign.cmpgn" \
  >"$SB/stdout.log" 2>&1 &
PID=$!
cleanup() {
  kill "$PID" 2>/dev/null || true
  sleep 2
  kill -9 "$PID" 2>/dev/null || true
  pkill -9 -f "$SB" 2>/dev/null || true
  [ -n "${KEEP:-}" ] && echo "kept $SB" || rm -rf "$SB"
}
trap cleanup EXIT

# 1. wait until MapTool reports it is loading the campaign (proves --file was picked up)
for _ in $(seq 1 60); do
  grep -q "Loading initial campaign" "$LOG" 2>/dev/null && break
  sleep 1
done
grep -q "Loading initial campaign" "$LOG" 2>/dev/null \
  || { echo "FAIL: no 'Loading initial campaign' in $LOG"; tail -20 "$SB/stdout.log"; exit 1; }
# 2. give it time to unpack assets and render the map
sleep "$WAIT"
# 3. window title of the main frame (MapTool shows the campaign/map name in it)
# every window of the MapTool process: a dialog here (e.g. "Warning") blocks the map from painting
for w in $(xdotool search --pid "$PID" 2>/dev/null); do
  n="$(xdotool getwindowname "$w" 2>/dev/null || true)"
  [ -n "$n" ] && echo "window: $n  [$(xdotool getwindowgeometry "$w" 2>/dev/null | tr '\n' ' ')]"
done
# 4. errors MapTool logged while loading
grep -E "ERROR|not found|Referenced asset" "$LOG" | tail -10 | sed 's/^/log: /' || true
# 5. screenshot of the MapTool window
WID="$(xdotool search --name "^MapTool" 2>/dev/null | head -1 || true)"
if [ -n "$WID" ]; then
  xdotool windowactivate --sync "$WID" 2>/dev/null || true
  # a resize forces Swing to lay out and repaint; on XWayland the first frame can stay white
  xdotool windowsize "$WID" "${WIN_W:-1600}" "${WIN_H:-1000}" 2>/dev/null || true
fi
sleep "${SETTLE:-5}"
# Capture the full screen and crop to the MapTool window. (Spectacle's active-window mode
# returns a transparent buffer for XWayland windows; full-screen mode does show them.)
spectacle -b -n -f -o "$SB/full.png" >/dev/null 2>&1
GEOM="$(xdotool getwindowgeometry --shell "$WID" 2>/dev/null || true)"
python3 - "$SB/full.png" "$OUT" "$GEOM" <<'PY'
import sys
from PIL import Image
full, out, geom = sys.argv[1], sys.argv[2], dict(l.split("=", 1) for l in sys.argv[3].split() if "=" in l)
im = Image.open(full).convert("RGB")
if geom:
    x, y, w, h = (int(geom[k]) for k in ("X", "Y", "WIDTH", "HEIGHT"))
    im = im.crop((max(x, 0), max(y, 0), min(x + w, im.width), min(y + h, im.height)))
im.save(out)
inner = im.crop((im.width // 5, im.height // 5, 4 * im.width // 5, 4 * im.height // 5)).convert("L")
colours = len(inner.getcolors(1 << 20) or [])
print(f"window crop {im.size}, distinct grey levels in centre: {colours}"
      + ("  <-- looks EMPTY" if colours < 8 else ""))
PY
[ -s "$OUT" ] && echo "screenshot: $OUT" || { echo "FAIL: no screenshot"; exit 1; }
[ "$(md5sum < "$SRC")" = "$SRC_MD5" ] && echo "original campaign unchanged: OK"
