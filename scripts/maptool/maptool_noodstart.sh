#!/usr/bin/env bash
# Noodstart MapTool op de laptop (ronde 15, 12 dec 2026).
# Gebruik als /opt/maptool/bin/MapTool crasht (segfault, bekend sinds 10 dec).
# Start dezelfde MapTool 1.18.8 (rpm-jars in /opt/maptool/lib/app) met Java 21, met je ECHTE profiel
# (~/.maptool-rptools en ~/.java), dus je eigen instellingen: strict aan, geen update-vraag.
# Optioneel: geef een save mee, dan opent MapTool die meteen:
#   bash scripts/maptool/maptool_noodstart.sh ~/Nextcloud/Github/DnDVault---Roman-Campaign/Maptool/campaigns/5e/s7_finale.cmpgn
set -euo pipefail
APPDIR=${MAPTOOL_APPDIR:-/opt/maptool/lib/app}; CFG=$APPDIR/MapTool.cfg
JAVA=${JAVA:-}
if [ -z "$JAVA" ]; then
  for j in /usr/lib/jvm/temurin-21-jdk/bin/java /usr/lib/jvm/java-21-temurin-jdk/bin/java /usr/lib/jvm/java-21-openjdk/bin/java; do
    [ -x "$j" ] && { JAVA=$j; break; }
  done
fi
[ -x "${JAVA:-}" ] || { echo "Geen Java 21 gevonden (sudo dnf install temurin-21-jdk)" >&2; exit 2; }
CP="$(grep '^app.classpath=' "$CFG" | sed "s|^app.classpath=\$APPDIR|$APPDIR|" | paste -sd:)"
mapfile -t JOPTS < <(grep '^java-options=' "$CFG" | sed 's/^java-options=//' | grep -v -e jpackage)
VERSION_ARG="$(grep '^arguments=' "$CFG" | sed 's/^arguments=//' | head -1)"
FILEARG=(); [ $# -ge 1 ] && FILEARG=(--file "$1")
exec "$JAVA" "${JOPTS[@]}" -cp "$CP" net.rptools.maptool.client.LaunchInstructions $VERSION_ARG "${FILEARG[@]}"
