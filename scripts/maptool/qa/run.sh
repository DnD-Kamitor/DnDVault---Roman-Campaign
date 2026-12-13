#!/usr/bin/env bash
# run.sh NAME DISPLAY [campaign|-] : sandboxed MapTool 1.18.8 with QA harness on Xvfb display, software rendering
NAME=$1; DISP=$2; SRC=${3:--}
APPDIR=/opt/maptool/lib/app; CFG=$APPDIR/MapTool.cfg; JAVA=/usr/lib/jvm/temurin-21-jdk/bin/java
CP="$(grep '^app.classpath=' "$CFG" | sed "s|^app.classpath=\$APPDIR|$APPDIR|" | paste -sd:)"
mapfile -t JOPTS < <(grep '^java-options=' "$CFG" | sed 's/^java-options=//' | grep -v -e MAPTOOL_DATADIR -e jpackage)
Q=${QA_DIR:-/tmp/mtqa}; SB="$Q/sb_$NAME"; rm -rf "$SB"; mkdir -p "$SB/home/.java/.userPrefs/MapTool/prefs" "$SB/out"
printf '%s\n' '<?xml version="1.0" encoding="UTF-8" standalone="no"?>' '<!DOCTYPE map SYSTEM "http://java.sun.com/dtd/preferences.dtd">' '<map MAP_XML_VERSION="1.0"><entry key="skipAutoUpdate" value="true"/></map>' > "$SB/home/.java/.userPrefs/MapTool/prefs/prefs.xml"
FILEARG=(); [ "$SRC" != "-" ] && { cp "$SRC" "$SB/campaign.cmpgn"; FILEARG=(--file "$SB/campaign.cmpgn"); }
DISPLAY=$DISP LIBGL_ALWAYS_SOFTWARE=1 "$JAVA" "${JOPTS[@]}" -Dsun.java2d.opengl=false -Dsun.java2d.xrender=false -Dprism.order=sw -Duser.home="$SB/home" -DMAPTOOL_DATADIR=.maptool-rptools -Dqa.port=${QA_PORT:-51320} -Dqa.out="$SB/out" -cp "$Q/h:$CP" QA -v=1.18.8 "${FILEARG[@]}" --width ${W:-1900} --height ${H:-1060} --xpos 0 --ypos 0 >"$SB/stdout.log" 2>&1 &
echo $! > "$SB/pid"; echo $!
