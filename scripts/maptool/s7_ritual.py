"""S7 finale extras for the lore add-on (net.shadowofmars.lore): heartbeat overlay, red light from F,
portal, GM ritual panel, room view, optional night switch. MTScript sources only; build_s7_finale.py
(step 8) puts them in the save.

Own work. The add-on layout (events.json with onInit, mtscript/ for event macros, a transparent page
background for an overlay) follows the structure of Tdue21/MapTool-Notebook (MIT) and
icarean/Time_tracker (CC0). No code was copied from them.
"""

NS = "net.shadowofmars.lore"
LIB = "Lib:ShadowOfMars"
MAP = "BloodOmenss"
FORT = "Fort Vindula"
PCS = ["Julia Jana", "Tanit bint Abdmelqart", "Rivia Calida Mendera", "Ursula Günther", "Brian"]   # Brian: only if he plays; a missing token is skipped
# landing cells (MapTool grid cells), one per PC
SKULL_HILL = [(240, 103), (241, 103), (242, 103), (240, 104), (241, 104)]   # foot of the bone bridge path
ROOM_K = [(8, 17), (8, 18), (8, 19), (8, 20), (7, 20)]                      # K, east of the wraiths (7,17)+(7,19) and the objects
ROOMS = {"K": (6, 18), "J": (13, 17), "F": (55, 23), "I": (27, 18), "H": (24, 23), "M": (14, 12),
         "N": (19, 5), "B": (14, 36), "Vestibule": (16, 24)}
# v2 (13 Dec): the ritual is in the Red Hall, a 26-square arena beside the dungeon on the same MapTool map (hall
# origin = cell 40,8). Old room F is now only the vestibule between J, G and the south rooms.
HALL_IN = [(54, 12), (55, 12), (53, 13), (56, 13), (54, 14)]                # inside the bronze doors, north side
VILLAGE_IN = [(249, 33), (250, 33), (249, 34), (250, 34), (251, 34)]        # the lane from the North Grove
SOUTH_GROVE_IN = [(238, 57), (239, 57), (238, 58), (239, 58), (240, 58)]    # north edge of the stone ring
HALL_VIEW = (54, 23, 0.28)   # players' view of the Red Hall (cell, cell, zoom): doors and iron seat both fit in a 1900 x 1060 window with the chat open
SPEARS = ["Village spear %d" % i for i in range(1, 7)]
CHAINS = ["Chain of oath " + c for c in ("NW", "NE", "SW", "SE")]
SABOTAGE = [("K", "K bones: no Summon the Fallen"), ("I", "I pump stilled (Rivia) or pillar burned: -1 Tension"),
            ("Knot", "Vein knot cut: Mars 1 legendary action (phase 1)"), ("H", "H reservoir: -1 Tension"),
            ("M", "M oath chain: -1 Tension"), ("B", "B clock reset: War Cry no recharge on a failed step")]
STEPS = ["not started", "1 Chains (lock the 4 winches)", "2 Blood (the bloodline)", "3 Doorkeeper's post, then anvil or plough"]
GIFTS = [("Key", "Julia Jana"), ("Nail", "Rivia"), ("Crust of bread", "Tanit"), ("Link", "Ursula")]
LIGHTS = [("S7 Red 1", 10.0), ("S7 Red 2", 25.0), ("S7 Red 3", 45.0)]   # aura radius in feet per heartbeat stage


def _q(s):
    return '"' + s.replace('"', "'") + '"'


# cells for "move the party + show" (v3): the floor next to the room's own centre in ROOMS, walls checked on the map. T = in J, in front of the threshold.
# K = the portal's own landing cells; J = the west side of the hall, clear of the slab and of Vercingetorix.
GOROOM = {"K": ROOM_K, "J": [(11, 17), (11, 18), (12, 18), (10, 18), (12, 17)], "I": [(26, 18), (26, 19), (27, 19), (25, 18), (25, 19)], "H": [(23, 23), (23, 24), (24, 24), (22, 23), (22, 24)],
          "M": [(14, 12), (15, 12), (14, 13), (15, 13), (16, 12)], "N": [(19, 5), (20, 5), (19, 6), (20, 6), (19, 4)],
          "B": [(14, 36), (15, 36), (15, 37), (14, 37), (16, 36)], "T": [(14, 18), (15, 18), (14, 17), (15, 17), (16, 18)]}
ROOM_LABEL = {"T": "J, at the threshold", "B": "B (only after F)"}
# where the party must be for each portal (map|x0|y0|x1|y1): one wrong click must not pull everybody out of another scene.
# "village -> South Grove" also takes them from the North Grove, because scene 0b is optional.
SOURCE = {("vportal", "V"): (FORT, 236, -5, 264, 32, "in the North Grove"), ("vportal", "S"): (FORT, 236, -5, 264, 52, "in the North Grove or the village"),
          ("portal", "1"): (FORT, 222, 52, 264, 82, "in the South Grove"), ("portal", "2"): (FORT, 222, 82, 264, 130, "on the bone road"),
          ("vportal", "H"): (MAP, 0, 0, 39, 60, "in the temple, outside the Red Hall")}


def link(label, action, value=""):
    """MTScript expression: an <a> that runs ract@lib with {a, v}."""
    return ("\"<a href='\" + macroLinkText(\"ract@lib:" + NS + "\", \"none\", json.set(\"{}\", \"a\", " + _q(action)
            + ", \"v\", " + _q(str(value)) + ")) + \"'>" + label + "</a>\"")


# heartbeat overlay: runs on every client that receives it (execLink "all"); the GM is skipped unless gm=1
HB_MTS = r"""[h: a = macro.args]
[h, if(json.type(a) == "ARRAY"): a = json.get(a, 0)]
[h, if(json.type(a) == "UNKNOWN"): a = json.fromStrProp(a)]
[h: s = number(json.get(a, "s"))]
[h: t = number(json.get(a, "t"))]
[h: g = json.get(a, "gm")]
[h: show = 1]
[h, if(isGM() && g != 1): show = 0]
[h, if(s < 0): show = 0]
[h: per = "20s"]
[h, if(s == 1): per = "3s"]
[h, if(s == 2): per = "1.4s"]
[h: anim = "beat " + per + " infinite ease-out"]
[h, if(s == 2): anim = "dbl " + per + " infinite ease-out"]
[h, if(s == 3): anim = "none"]
[h: al = 0.6 + 0.05 * t]
[h, if(al > 0.9): al = 0.9]
[h: op = "1"]
[h, if(s == 3): op = "0.55"]
[h: css = "html,body{background:transparent;margin:0;padding:0;height:100%;overflow:hidden;--pointermap:pass;} #v{position:fixed;top:0;left:0;right:0;bottom:0;--pointermap:pass;pointer-events:none;opacity:" + op + ";background:radial-gradient(ellipse at center, rgba(0,0,0,0) 35%, rgba(170,0,0," + al + ") 100%);animation:" + anim + ";} @keyframes beat{0%{opacity:.45}7%{opacity:1}28%{opacity:.6}100%{opacity:.45}} @keyframes dbl{0%{opacity:.45}8%{opacity:1}18%{opacity:.6}26%{opacity:.95}45%{opacity:.5}100%{opacity:.45}}"]
[h: page = "<html><head><style>" + css + "</style></head><body><div id='v' data-stage='" + s + "' data-tension='" + t + "'></div></body></html>"]
[h, if(show), code: {[overlay("S7 Heartbeat", "zorder=5"): {[r: page]}]};{[h, if(isOverlayRegistered("S7 Heartbeat")): closeOverlay("S7 Heartbeat")]}]
"""

# on every client at load (also a player who joins late): restore the heartbeat from the stored stage
# QA 11 dec: at campaign load the Lib: token may not be indexed yet -> guard, or MapTool shows an error dialog
ONINIT_MTS = r"""[h: lt = json.get(getInfo("client"), "library tokens")]
[h: ok = 0]
[h, if(json.type(lt) == "OBJECT" || json.type(lt) == "ARRAY"): ok = json.contains(lower(lt), "lib:shadowofmars")]
[h: s = -1]
[h: t = 0]
[h, if(ok), code: {
  [h: s = getLibProperty("HBStage", "Lib:ShadowOfMars")]
  [h: t = getLibProperty("HBTension", "Lib:ShadowOfMars")]
};{}]
[h, if(s == ""): s = -1]
[h, if(t == ""): t = 0]
[h: go = 0]
[h, if(number(s) >= 0): go = 1]
[h: args = json.set("{}", "s", s, "t", t)]
[h, if(go), code: {[h, macro("hb@lib:net.shadowofmars.lore"): args]};{}]
"""

# player camera: switch to the map and centre on a cell (runs trusted on each client via execLink)
LOOK_MTS = r"""[h: a = macro.args]
[h, if(json.type(a) == "ARRAY"): a = json.get(a, 0)]
[h, if(json.type(a) == "UNKNOWN"): a = json.fromStrProp(a)]
[h: setCurrentMap(json.get(a, "map"))]
[h: z = json.get(a, "z")]
[h, if(z != ""): setZoom(number(z))]
[h: goto(number(json.get(a, "x")), number(json.get(a, "y")))]
"""


def _state_lines():
    return [
        '[h: L = "' + LIB + '"]',
        '[h: tid = findToken("S7 Tension", "' + MAP + '")]',
        '[h: t = number(getProperty("Tension", tid, "' + MAP + '"))]',
        '[h: mid = findToken("Mars", "' + MAP + '")]',
        '[h: mf = getProperty("MarsFase", mid, "' + MAP + '")]',
        '[h, if(mf == ""): mf = 1]',
        '[h: wn = 0]',
        '[h, foreach(w, "Chain Winch NW,Chain Winch NE,Chain Winch SW,Chain Winch SE"): wn = wn + getState("Restrained", findToken(w, "' + MAP + '"), "' + MAP + '")]',
        '[h: hb = getLibProperty("HBStage", L)]',
        '[h, if(hb == ""): hb = -1]',
        '[h: st = getLibProperty("RitStep", L)]',
        '[h, if(st == ""): st = 0]',
        '[h: sp = getProperty("SunPath", tid, "' + MAP + '")]',
        '[h: ngt = getLibProperty("NightPrep", L)]',
        '[h, if(ngt == ""): ngt = 0]',
    ]


def ritual_mts():
    """The GM panel (frame5). Every link calls ract@lib, which acts and redraws this panel."""
    L = ['[h: assert(isGM(), "S7 ritual panel: GM only.", 0)]'] + _state_lines()
    L.append('[h: steps = "' + ",".join(STEPS) + '"]')
    L.append('[h: p = "<html><head><title>S7 Ritual</title><style>a{color:#ffcc66;}</style></head><body style=\'background:#1d1512;color:#eadbc0;font-family:sans-serif;font-size:11px;padding:4px\'><i>No reaction? Click again: the first click after another window only selects this one. Close this panel after use.</i><br>"]')
    # heartbeat
    L.append('[h: p = p + "<b>Heartbeat</b> (overlay + red light from F): now " + if(hb < 0, "OFF", "phase " + hb) + "<br>"]')
    hbl = " + \" \" + ".join(link(lbl, "hb", v) for lbl, v in (("off", -1), ("0 slow", 0), ("1 fast", 1), ("2 double", 2), ("3 silence", 3)))
    L.append('[h: p = p + ' + hbl + ' + " | " + ' + link("preview on my screen", "hbgm", "") + ' + " " + ' + link("close preview", "hbgmoff", "") + ' + "<hr>"]')
    # tension
    L.append('[h: p = p + "<b>Tension " + t + " / 6</b> " + ' + link("+1", "tension", 1) + ' + " " + ' + link("-1", "tension", -1) + ' + " " + ' + link("reset", "tension", 0) + ' + "<br>"]')
    # sabotage
    L.append('[h: sh = 0][h: sm = 0][h: si = 0][h: sn = 0]')
    L.append('[h: p = p + "<b>Sabotage</b> (max 3 effects; I+H+M together max -2 Tension):<br>"]')
    for code, txt in SABOTAGE:
        L.append('[h: v = getLibProperty("Sab' + code + '", L)][h, if(v == ""): v = 0][h: sn = sn + v]')
        if code in ("H", "M", "I"):
            L.append('[h: s' + code.lower() + ' = v]')
        L.append('[h: p = p + if(v == 1, "&#9745; ", "&#9744; ") + ' + link(txt, "sab", code) + ' + "<br>"]')
    L.append('[h: red = sh + sm + si][h, if(red > 2): red = 2]')
    L.append('[h: p = p + "Done: " + sn + if(sn > 3, " (more than 3: the players choose 3)", "") + ". At ritual start: -" + red + " Tension " + if(getLibProperty("SabApplied", L) == 1, "<i>(applied; Tension reset clears this)</i>", ' + link("apply now", "sabapply", "") + ') + "<hr>"]')
    # ritual steps, winches, Mars
    L.append('[h: p = p + "<b>Ritual step</b>: " + listGet(steps, number(st)) + " " + ' + link("next", "step", 1) + ' + " " + ' + link("back", "step", -1) + ' + "<br>"]')
    L.append('[h: p = p + "Winches locked: " + wn + "/4 | Mars phase: " + mf + " | Sun-Path: " + if(sp == "", "-", sp) + " " + ' + link("reset Sun-Path", "sunreset", "") + ' + "<hr>"]')
    # gifts
    L.append('[h: p = p + "<b>Gifts</b> (one reroll each): "]')
    for g, who in GIFTS:
        key = "Gift" + g.replace(" ", "")
        L.append('[h: u = getProperty("' + key + '", tid, "' + MAP + '")]')
        L.append('[h: p = p + if(u == 1, "<s>" + "' + g + '" + "</s>", ' + link(g + " (" + who + ")", "gift", g) + ') + " "]')
    L.append('[h: p = p + " " + ' + link("reset gifts", "giftreset", "") + ' + "<br><i>Each reset undoes only its own part. To replay the finale: close without saving, open the save again.</i><hr>"]')
    # portal and room view
    L.append('[h: p = p + "<b>Players see black?</b> " + ' + link("players to the party", "toparty", "") + ' + "<br>"]')
    L.append('[h: p = p + "<b>Portal</b> (moves the PC tokens, HP stays): " + ' + link("South Grove &rarr; skull hill", "portal", 1)
             + ' + " | " + ' + link("skull hill &rarr; K", "portal", 2) + ' + "<br>"]')
    L.append('[h: p = p + ' + link("North Grove &rarr; village", "vportal", "V") + ' + " | " + ' + link("village &rarr; South Grove", "vportal", "S")
             + ' + "<br><b>" + ' + link("Janus doors &rarr; the RED HALL", "vportal", "H") + ' + "</b><br>"]')
    L.append('[h: fv = getLibProperty("FurrowOn", L)][h: sv = getLibProperty("SpearsOn", L)]')   # set by ract; getVisible only works on the current map
    L.append('[h: p = p + "<b>Village</b>: " + ' + link("spears block the lane", "spears", 1) + ' + " " + ' + link("spears step aside", "spears", 0) + ' + " <i>(now " + if(sv == 1, "blocking", "away") + ")</i><br>"]')
    L.append('[h: p = p + "<b>Red Hall</b>: " + ' + link("show furrow", "furrow", 1) + ' + " " + ' + link("hide furrow", "furrow", 0) + ' + " <i>(now " + if(fv == 1, "VISIBLE", "hidden") + ")</i>"'
             + ' + " | bring " + ' + link("Thusnelda", "bring", "Thusnelda") + ' + " " + ' + link("Janus (freed)", "bring", "Janus") + ' + " | " + ' + link("reset winches + Mars phase", "winchreset", "") + ' + "<br>"]')
    rl = " + \" \" + ".join(link(r, "look", r) for r in ROOMS)
    gl = " + \" \" + ".join(link(ROOM_LABEL.get(r, r), "goroom", r) for r in GOROOM)
    L.append('[h: p = p + "<b>Show players room</b> (view only; black if no PC is there): " + ' + rl + ' + "<br><b>Move the party there + show</b>: " + ' + gl + ' + "<br><i>Fog: reveal rooms by hand (Fog tools). Templates: Draw tools (Line for Lightning Bolt).</i><hr>"]')
    # optional night switch (OFF by default)
    L.append('[h: p = p + "<b>Optional, OFF by default: night mode</b> (Chris decides): now " + if(ngt == 1, "ON", "OFF") + " " + '
             + link("on", "night", 1) + ' + " " + ' + link("off", "night", 0)
             + ' + "<br><i>On: PCs get a torch and sight Normal. Map > Vision > Night must also be set by hand.</i>"]')
    L.append('[h: p = p + "</body></html>"]')
    L.append('[frame5("S7 Ritual", "width=380; height=640; temporary=0"): {[r: p]}]')
    return "\n".join(L) + "\n"


def ract_mts():
    """Actions behind the panel links. GM only; every action ends by redrawing the panel."""
    M = '"' + MAP + '"'
    # setLabel/moveToken/moveTokenToMap work on the GM's current map: switch to it, switch back at the end
    L = ['[h: assert(isGM(), "GM only.", 0)]', '[h: a = json.get(macro.args, "a")]', '[h: v = json.get(macro.args, "v")]',
         '[h: cm = getCurrentMapName()]', '[h, if(cm != ' + M + '): setCurrentMap(' + M + ')]'] + _state_lines()
    L.append('[h: rid = findToken("S7 Red Glow", ' + M + ')]')
    # source check of the portals. f=1 = the GM clicked "move them anyway".
    L.append('[h: box = ""]')
    for (act, val), (mp, x0, y0, x1, y1, txt) in SOURCE.items():
        L.append(f'[h, if(a == "{act}" && v == "{val}"): box = "{mp}|{x0}|{y0}|{x1}|{y1}|{txt}"]')
    L.append('[h: force = json.get(macro.args, "f")][h: inbox = 1]')
    L.append('[h, if(box != "" && force != 1), code: {[h, macro("pcin@lib:' + NS + '"): box][h: inbox = macro.return]};{}]')
    L.append('[h, if(inbox == 0): broadcast("<b>Portal</b>: nobody stands " + listGet(box, 5, "|") + ", so nothing was moved. If you are sure: " + macroLink("move the party anyway", "ract@lib:' + NS + '", "none", json.set(macro.args, "f", 1)) + ".", "gm")]')
    # round 3: a room button pulls the whole party out of the Red Hall, so it asks first when a PC stands there
    L.append('[h: inhall = 0][h, if(a == "goroom" && force != 1), code: {[h, macro("pcin@lib:' + NS + '"): ' + M + ' + "|40|8|69|37"][h: inhall = macro.return]};{}]')
    L.append('[h, if(inhall > 0): broadcast("<b>Party move</b>: the party is in the Red Hall, so nothing was moved. If you are sure: " + macroLink("move the party anyway", "ract@lib:' + NS + '", "none", json.set(macro.args, "f", 1)) + ".", "gm")]')
    L.append('[h, if(inhall > 0): inbox = 0]')
    # moved = "" at the end means: the action did not happen (no PC moved). Then the scene marker, the clock and an open picture stay as they were.
    L.append('[h: moved = "-"][h, if(inbox == 0): moved = ""][h, if(inbox == 0): a = "none"]')
    # players with a black screen (start of the evening, after a reconnect): show them the first PC token on the map where the party is
    L.append('[h: pm = ""][h: px = 0][h: py = 0]')
    L.append('[h, if(a == "toparty"), code: {[h, foreach(n, "' + ",".join(PCS) + '"), code: {[h: i1 = findToken(n, ' + M + ')][h: i2 = findToken(n, "' + FORT + '")]'
             '[h: hm = if(i1 != "", ' + M + ', "' + FORT + '")][h: hid = if(i1 != "", i1, i2)]'
             '[h, if(pm == "" && hid != ""): px = getTokenX(0, hid, hm)][h, if(pm == "" && hid != ""): py = getTokenY(0, hid, hm)][h, if(hid != "" && pm == ""): pm = hm]}]};{}]')
    L.append('[h: pz = 0.45][h, if(pm == ' + M + ' && px >= 40): pz = ' + str(HALL_VIEW[2]) + '][h, if(pz == ' + str(HALL_VIEW[2]) + '): py = ' + str(HALL_VIEW[1]) + '][h, if(pz == ' + str(HALL_VIEW[2]) + '): px = ' + str(HALL_VIEW[0]) + ']')
    L.append('[h, if(pm != ""), code: {[h: setMapVisible(1, pm)][h: setCurrentMap(pm)][h: exposePCOnlyArea(pm)]'
             '[h: execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", pm, "x", px, "y", py, "z", pz)), 0, "all")][h: cm = pm]'
             '[h: broadcast("<b>View</b>: everyone looks at the party on " + pm + ".", "gm")]};{}]')
    L.append('[h, if(a == "toparty" && pm == ""): broadcast("<b>View</b>: no PC tokens found.", "gm")][h, if(a == "toparty" && pm == ""): moved = ""]')
    # heartbeat + red light
    L.append('[h: rid2 = findToken("S7 Red Glow hall", ' + M + ')][h: rids = if(rid2 == "", rid, rid + "," + rid2)]')
    L.append('[h, if(a == "hb"), code: {'
             '[h: setLibProperty("HBStage", v, L)][h: setLibProperty("HBTension", t, L)]'
             '[h, foreach(rg, rids, ""), code: {[h: setLight("S7", "S7 Red 1", 0, rg, ' + M + ')][h: setLight("S7", "S7 Red 2", 0, rg, ' + M + ')][h: setLight("S7", "S7 Red 3", 0, rg, ' + M + ')]}]'
             '[h: n = number(v) + 1][h, if(n > 3): n = 3]'
             '[h, if(n >= 1), code: {[h, foreach(rg, rids, ""): setLight("S7", "S7 Red " + n, 1, rg, ' + M + ')]};{}]'
             '[h: execLink(macroLinkText("hb@lib:' + NS + '", "none", json.set("{}", "s", v, "t", t)), 0, "all")]'
             '[h: broadcast("<b>Heartbeat</b>: " + if(number(v) < 0, "off", "phase " + v) + ", red light " + if(n >= 1, n, "off") + ".", "gm")]'
             '};{}]')
    L.append('[h: hargs = json.set("{}", "s", hb, "t", t, "gm", 1)]')
    L.append('[h, if(a == "hbgm"), code: {[h, macro("hb@lib:' + NS + '"): hargs]};{}]')
    L.append('[h, if(a == "hbgmoff" && isOverlayRegistered("S7 Heartbeat")): closeOverlay("S7 Heartbeat")]')
    # tension (same text as the S7 Tension token buttons)
    L.append('[h, if(a == "tension"), code: {'
             '[h, if(number(v) == 0): t = 0; t = t + number(v)][h, if(number(v) == 0): setLibProperty("SabApplied", 0, L)][h, if(t < 0): t = 0][h, if(t > 6): t = 6]'
             '[h: setProperty("Tension", t, tid, ' + M + ')][h: setLabel("Tension " + t + "/6", tid)]'
             '[h: broadcast("<b>Tension " + t + "/6</b>: outcome so far " + "on the anvil path <b>" + if(t <= 3, "Costly", "Nearly failed") + "</b>, on the plough path <b>" + if(t <= 3, "Clean", "Costly") + "</b>" + if(t >= 6, " | <b>6: the seat closes on whoever holds the spear.</b>", ""), "gm")]'
             '[h: broadcast("<i>Tension: " + t + " / 6</i>")]'
             '[h: setLibProperty("HBTension", t, L)]'
             '[h, if(number(hb) >= 0): execLink(macroLinkText("hb@lib:' + NS + '", "none", json.set("{}", "s", hb, "t", t)), 0, "all")]'
             '};{}]')
    # sabotage
    L.append('[h, if(a == "sab"), code: {[h: x = getLibProperty("Sab" + v, L)][h, if(x == 1): x = 0; x = 1][h: setLibProperty("Sab" + v, x, L)]'
             '[h: broadcast("<b>Sabotage " + v + "</b>: " + if(x == 1, "done", "undone") + ".", "gm")]};{}]')
    # QA 11 dec: a second click on "apply now" used to subtract again; now it applies once until Tension reset.
    L.append('[h, if(a == "sabapply" && getLibProperty("SabApplied", L) == 1), code: {[h: a = "none"][h: broadcast("<b>Sabotage</b> was already applied. Use Tension reset first to apply again.", "gm")]};{}]')
    L.append('[h, if(a == "sabapply" && t == 0): broadcast("<b>Sabotage</b>: Tension is 0, there is nothing to take off. Set the start Tension first, then click again. Nothing was spent.", "gm")][h, if(t == 0 && a == "sabapply"): a = "none"]')
    L.append('[h: red = 0][h, if(a == "sabapply"): red = if(getLibProperty("SabH", L) == 1, 1, 0) + if(getLibProperty("SabM", L) == 1, 1, 0) + if(getLibProperty("SabI", L) == 1, 1, 0)]')
    L.append('[h, if(a == "sabapply" && red == 0): broadcast("<b>Sabotage</b>: none of H, I or M is ticked (S7 Ritual panel), so there is nothing to take off. Nothing was spent.", "gm")][h, if(a == "sabapply" && red == 0): a = "none"]')
    L.append('[h, if(a == "sabapply"), code: {[h: setLibProperty("SabApplied", 1, L)][h: x = getLibProperty("SabH", L)][h, if(x == ""): x = 0][h: y = getLibProperty("SabM", L)][h, if(y == ""): y = 0][h: z = getLibProperty("SabI", L)][h, if(z == ""): z = 0]'
             '[h: r = number(x) + number(y) + number(z)][h, if(r > 2): r = 2][h, if(r > t): r = t][h: t = t - r]'
             '[h: setProperty("Tension", t, tid, ' + M + ')][h: setLabel("Tension " + t + "/6", tid)][h: setLibProperty("HBTension", t, L)]'
             '[h: broadcast("<b>Sabotage applied</b>: -" + r + " Tension, now " + t + "/6.", "gm")][h: broadcast("<i>Tension: " + t + " / 6</i>")]};{}]')
    # ritual step
    L.append('[h, if(a == "step"), code: {[h: st = number(st) + number(v)][h, if(st < 0): st = 0][h, if(st > 3): st = 3][h: setLibProperty("RitStep", st, L)]'
             '[h: broadcast("<b>Ritual step</b>: " + listGet("' + ",".join(STEPS) + '", st) + if(st >= 2 && wn < 4, " <b>Note: only " + wn + "/4 winches are locked.</b>", ""), "gm")]};{}]')
    L.append('[h, if(a == "sunreset"), code: {[h, macro("bowl@lib:' + NS + '"): "R"]};{}]')
    # gifts
    L.append('[h, if(a == "gift"), code: {[h: k = "Gift" + replace(v, " ", "")][h: u = getProperty(k, tid, ' + M + ')]'
             '[h, if(u == 1): msg = " is already spent."; msg = " spent: one reroll."]'
             '[h, if(u != 1): setProperty(k, 1, tid, ' + M + ')][h: broadcast("<b>" + v + "</b>" + msg, "gm")]'
             '[h, if(u != 1): broadcast("<i>A gift from the spring is used: " + v + ".</i>")]};{}]')
    giftkeys = ",".join("Gift" + g.replace(" ", "") for g, _ in GIFTS)
    L.append('[h, if(a == "giftreset"), code: {[h, foreach(k, "' + giftkeys + '"): setProperty(k, 0, tid, ' + M + ')][h: broadcast("<b>Gifts</b> reset.", "gm")]};{}]')
    # portal
    pcs = ",".join(PCS)
    sk = ";".join(f"{x}:{y}" for x, y in SKULL_HILL)
    kk = ";".join(f"{x}:{y}" for x, y in ROOM_K)
    L.append('[h, if(a == "portal" && v == "1"), code: {'
             '[h: setCurrentMap("' + FORT + '")][h: cm = "' + FORT + '"][h: cells = "' + sk + '"][h: i = 0][h: moved = ""]'
             '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, "' + FORT + '")]'
             '[h: c = listGet(cells, i, ";")][h: i = i + 1]'
             '[h, if(id != ""): moveToken(number(listGet(c, 0, ":")), number(listGet(c, 1, ":")), 0, id)]'
             '[h, if(id != ""): moved = listAppend(moved, n)]}]'
             '[h: x0 = number(listGet(listGet(cells, 0, ";"), 0, ":"))][h: y0 = number(listGet(listGet(cells, 0, ";"), 1, ":"))]'
             # QA 11 dec: tokens moved by macro do not clear fog; players saw black until they clicked a token
             '[h, if(moved != ""): exposePCOnlyArea("' + FORT + '")]'
             '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", "' + FORT + '", "x", x0, "y", y0)), 0, "all")]'
             '[h: broadcast("<b>Portal</b> South Grove to skull hill: " + if(moved == "", "<b>no PC tokens found on ' + FORT + '; nothing moved, views unchanged.</b>", moved), "gm")]};{}]')
    L.append('[h, if(a == "portal" && v == "2"), code: {'
             '[h: setCurrentMap("' + FORT + '")][h: cells = "' + kk + '"][h: i = 0][h: moved = ""]'
             '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, "' + FORT + '")]'
             '[h: c = listGet(cells, i, ";")][h: i = i + 1]'
             '[h, if(id != ""): moveTokenToMap(id, ' + M + ', number(listGet(c, 0, ":")), number(listGet(c, 1, ":")))]'
             '[h, if(id != ""): moved = listAppend(moved, n)]}]'
             '[h: x0 = number(listGet(listGet(cells, 0, ";"), 0, ":"))][h: y0 = number(listGet(listGet(cells, 0, ";"), 1, ":"))]'
             '[h, if(moved != ""): setMapVisible(1, ' + M + ')][h, if(moved != ""): exposePCOnlyArea(' + M + ')]'
             '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + M + ', "x", x0, "y", y0, "z", 0.45)), 0, "all")]'
             '[h: broadcast("<b>Portal</b> skull hill to K: " + if(moved == "", "<b>no PC tokens found on ' + FORT + '; nothing moved, views unchanged.</b>", moved), "gm")][h: cm = ' + M + ']};{}]')
    # v2 portals: village, South Grove, Red Hall. PCs are taken from whichever of the two maps they are on.
    for code, target, cells, zoom, name in (("V", FORT, VILLAGE_IN, 0.4, "North Grove to the village"), ("S", FORT, SOUTH_GROVE_IN, 0.45, "the village to the South Grove"),
                                            ("H", MAP, HALL_IN, HALL_VIEW[2], "through the doors of Janus, into the Red Hall")):
        other = MAP if target == FORT else FORT
        cs = ";".join(f"{x}:{y}" for x, y in cells)
        T, O = '"' + target + '"', '"' + other + '"'
        L.append('[h, if(a == "vportal" && v == "' + code + '"), code: {'
                 '[h: setCurrentMap(' + T + ')][h: cm = ' + T + '][h: cells = "' + cs + '"][h: i = 0][h: moved = ""]'
                 '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, ' + T + ')][h: id2 = ""][h, if(id == ""): id2 = findToken(n, ' + O + ')]'
                 '[h: c = listGet(cells, i, ";")][h: i = i + 1]'
                 '[h, if(id != ""): moveToken(number(listGet(c, 0, ":")), number(listGet(c, 1, ":")), 0, id)]'
                 '[h, if(id2 != ""): setCurrentMap(' + O + ')]'
                 '[h, if(id2 != ""): moveTokenToMap(id2, ' + T + ', number(listGet(c, 0, ":")), number(listGet(c, 1, ":")))]'
                 '[h, if(id2 != ""): setCurrentMap(' + T + ')]'
                 '[h, if(id != "" || id2 != ""): moved = listAppend(moved, n)]}]'
                 '[h: x0 = number(listGet(listGet(cells, 0, ";"), 0, ":"))][h: y0 = number(listGet(listGet(cells, 0, ";"), 1, ":"))' + (f' + {HALL_VIEW[1] - HALL_IN[0][1]}' if code == "H" else ' + 7') + ']'
                 '[h, if(moved != ""): setMapVisible(1, ' + T + ')][h, if(moved != ""): exposePCOnlyArea(' + T + ')]'
                 '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + T + ', "x", x0, "y", y0, "z", ' + str(zoom) + ')), 0, "all")]'
                 '[h: broadcast("<b>Portal</b> ' + name + ': " + if(moved == "", "<b>no PC tokens found; nothing moved.</b>", moved), "gm")]};{}]')
    L.append('[h, if(a == "spears"), code: {[h: setLibProperty("SpearsOn", v, L)][h: setCurrentMap("' + FORT + '")][h: cm = "' + FORT + '"]'
             '[h, foreach(n, "' + ",".join(SPEARS) + '"), code: {[h: id = findToken(n)][h, if(id != ""): setLayer(if(v == "1", "TOKEN", "GM"), id)][h, if(id != ""): setVisible(number(v), id)]}]'
             '[h: broadcast("<b>Village</b>: the spears " + if(v == "1", "block the lane.", "step aside."), "gm")]};{}]')
    L.append('[h, if(a == "verc"), code: {[h: id = findToken("Vercingetorix, Bound")][h, if(id != ""): setLayer(if(v == "1", "TOKEN", "GM"), id)][h, if(id != ""): setVisible(number(v), id)]'
             '[h: broadcast("<b>Vercingetorix</b> " + if(v == "1", "stands in J, visible.", "is hidden. Reveal him in row 5."), "gm")]};{}]')
    L.append('[h, if(a == "furrow"), code: {[h: setLibProperty("FurrowOn", v, L)][h: id = findToken("The furrow")][h, if(id != ""): setVisible(number(v), id)]'
             '[h: broadcast("<b>The furrow</b> " + if(v == "1", "is visible: a ring of clean earth round the god, open at the doors.", "is hidden."), "gm")]};{}]')
    L.append('[h, if(a == "bring"), code: {[h: id = findToken(v, ' + M + ')][h, if(id != ""): setLayer("TOKEN", id)][h, if(id != ""): setVisible(1, id)]'
             '[h, if(id != ""): moveToken(if(v == "Janus", 52, 57), 13, 0, id)]'
             '[h: broadcast("<b>" + v + "</b>" + if(id == "", " not found.", " stands inside the doors of the Red Hall."), "gm")]};{}]')
    L.append('[h, if(a == "winchreset"), code: {[h, foreach(n, "Chain Winch NW,Chain Winch NE,Chain Winch SW,Chain Winch SE"), code: {[h: id = findToken(n)][h, if(id != ""): setState("Restrained", 0, id)][h, if(id != ""): setHalo("None", id)]}]'
             '[h, foreach(n, "' + ",".join(CHAINS) + '"), code: {[h: id = findToken(n)][h, if(id != ""): setVisible(0, id)]}]'
             '[h, foreach(n, "Shadow wolf 1,Shadow wolf 2"), code: {[h: id = findToken(n)][h, if(id != ""): setTokenOpacity(0.9, id)]}]'
             '[h: setProperty("MarsFase", 1, mid)][h: setProperty("AC", 22, mid)][h: setHalo("None", mid)]'
             '[h: broadcast("<b>Winches</b> unlocked, chains slack, Mars back to phase 1 (AC 22). Nothing else is reset: after a rehearsal, close without saving and open the save again.", "gm")]};{}]')
    # room view
    rooms = ";".join(f"{r}:{x}:{y}" for r, (x, y) in ROOMS.items())
    # R13: BloodOmenss starts hidden from players (no spoiler of K before the portal); showing a room reveals the map
    L.append('[h: onmap = 1][h, if(a == "look"), code: {[h, macro("pcin@lib:' + NS + '"): ' + M + ' + "|-999|-999|999|999"][h: onmap = macro.return]};{}]')
    L.append('[h, if(onmap == 0): broadcast("<b>View</b>: no PC is in the temple yet, so the players were not sent there and the map stays hidden. Use the portal first.", "gm")][h, if(onmap == 0): moved = ""][h, if(onmap == 0): a = "none"]')
    L.append('[h, if(a == "look"), code: {[h: setMapVisible(1, ' + M + ')][h: rr = "' + rooms + '"][h: x0 = 0][h: y0 = 0]'
             '[h, foreach(e, rr, "", ";"), code: {[h, if(listGet(e, 0, ":") == v): x0 = number(listGet(e, 1, ":"))][h, if(listGet(e, 0, ":") == v): y0 = number(listGet(e, 2, ":"))]}]'
             '[h: rd = if(v == "F", 15, 4)][h, macro("pcin@lib:' + NS + '"): ' + M + ' + "|" + (x0 - rd) + "|" + (y0 - rd) + "|" + (x0 + rd) + "|" + (y0 + rd)][h: near = macro.return]'
             '[h: args = json.set("{}", "map", ' + M + ', "x", x0, "y", y0, "z", 0.45)][h, if(v == "F"): args = json.set(args, "z", ' + str(HALL_VIEW[2]) + ', "x", ' + str(HALL_VIEW[0]) + ', "y", ' + str(HALL_VIEW[1]) + ')]'
             '[h: execLink(macroLinkText("look@lib:' + NS + '", "none", args), 0, "all")]'
             '[h: broadcast("<b>View</b>: everyone looks at room " + v + "." + if(near == 0, " <b>No PC is near it: players may see black. Use Move the party there.</b>", ""), "gm")]};{}]')
    # v3: a view alone shows black when no PC stands in that room, so these links bring the party along (only tokens that are on this map)
    for code, cells in GOROOM.items():
        cs = ";".join(f"{x}:{y}" for x, y in cells)
        x0, y0 = {"T": (15, 20)}.get(code) or ROOMS[code]
        L.append('[h, if(a == "goroom" && v == "' + code + '"), code: {[h: cells = "' + cs + '"][h: i = 0][h: moved = ""]'
                 '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, ' + M + ')][h: c = listGet(cells, i, ";")][h: i = i + 1]'
                 '[h, if(id != ""): moveToken(number(listGet(c, 0, ":")), number(listGet(c, 1, ":")), 0, id)][h, if(id != ""): moved = listAppend(moved, n)]}]'
                 '[h, if(moved != ""): setMapVisible(1, ' + M + ')][h, if(moved != ""): exposePCOnlyArea(' + M + ')]'
                 '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + M + ', "x", ' + str(x0) + ', "y", ' + str(y0) + ', "z", 0.45)), 0, "all")]'
                 '[h: broadcast("<b>Party to ' + ("the threshold" if code == "T" else "room " + code) + '</b>: " + if(moved == "", "<b>no PC tokens on this map yet (use the portal first); nothing moved.</b>", moved), "gm")]};{}]')
    # optional night switch: torch + sight Normal for the PCs on the map; restore on off
    L.append('[h, if(a == "night"), code: {[h: setLibProperty("NightPrep", v, L)]'
             '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setProperty("S7SightOrig", getSightType(id, ' + M + '), id, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setSightType("Normal", id, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setLight("D20", "Torch - 20", 1, id, ' + M + ')]'
             '[h, if(id != "" && v == "0"): setSightType(getProperty("S7SightOrig", id, ' + M + '), id, ' + M + ')]'
             '[h, if(id != "" && v == "0"): setLight("D20", "Torch - 20", 0, id, ' + M + ')]}]'
             '[h: broadcast("<b>Night mode</b> " + if(v == "1", "ON: torches lit, sight Normal. Now set Map > Vision > Night by hand.", "OFF: sight restored, torches out. Set Map > Vision back to Off by hand."), "gm")]};{}]')
    # the action succeeded: close a picture that would cover the new scene, and mark the scene of the S7 Tonight button (s) as current
    L.append('[h: tp = getLibProperty("TonPic", L)][h: mv = if((a == "portal" || a == "vportal" || a == "goroom") && moved != "", 1, 0)]')
    L.append('[h, if(mv && tp != ""): execLink(macroLinkText("pic@lib:' + NS + '", "none", json.set("{}", "img", "", "cap", "")), 0, "all")][h, if(mv): setLibProperty("TonPic", "", L)]')
    L.append('[h: sc = json.get(macro.args, "s")][h, if(sc != "" && moved != ""): setLibProperty("TonCur", sc, L)]')
    L.append('[h, if(getCurrentMapName() != cm): setCurrentMap(cm)]')
    # S7 Tonight (13 Dec): its buttons pass q=1, so a click there does not pop up the old panel. If the old panel is open, it is redrawn.
    L.append('[h: s7q = json.get(macro.args, "q")][h: s7redraw = 1][h, if(s7q == 1): s7redraw = isFrameVisible("S7 Ritual")]')
    L.append('[h, if(s7redraw), code: {[h, macro("ritual@lib:' + NS + '"): ""]};{}]')
    L.append('[h, if((s7q != 1 || force == 1) && isFrameVisible("S7 Tonight")), code: {[h, macro("tpush@lib:' + NS + '"): ""]};{}]')
    return "\n".join(L) + "\n"


def light_sources_xml(guid):
    """Campaign light group 'S7': three red auras (aura = coloured area, reveals no Fog)."""
    out = []
    for name, r in LIGHTS:
        out.append(f"""<entry>
              <net.rptools.maptool.model.GUID>
                <baGUID>{guid()}</baGUID>
              </net.rptools.maptool.model.GUID>
              <net.rptools.maptool.model.LightSource>
                <name>{name}</name>
                <id reference="../../net.rptools.maptool.model.GUID"/>
                <type>AURA</type>
                <scaleWithToken>false</scaleWithToken>
                <ignoresVBL>false</ignoresVBL>
                <lightList>
                  <net.rptools.maptool.model.Light>
                    <shape>CIRCLE</shape>
                    <facingOffset>0.0</facingOffset>
                    <radius>{r}</radius>
                    <width>0.0</width>
                    <arcAngle>90.0</arcAngle>
                    <paint class="net.rptools.maptool.model.drawing.DrawableColorPaint">
                      <color>{_argb(0xB0, 0xFF, 0x30, 0x10)}</color>
                    </paint>
                    <lumens>100</lumens>
                    <isGM>false</isGM>
                    <ownerOnly>false</ownerOnly>
                  </net.rptools.maptool.model.Light>
                </lightList>
                <lumens>-2147483648</lumens>
              </net.rptools.maptool.model.LightSource>
            </entry>""")
    return ("<entry>\n          <string>S7</string>\n          <linked-hash-map>\n            "
            + "\n            ".join(out) + "\n          </linked-hash-map>\n        </entry>")


def _argb(a, r, g, b):
    v = (a << 24) | (r << 16) | (g << 8) | b
    return v - (1 << 32) if v >= (1 << 31) else v


# ============================================================ "S7 Tonight": the second GM panel (13 Dec 2026)
# One row per scene of the evening book. The page is stored in tonight.mts; tact@lib does the work and pushes the new
# state into the open page with runJsFunction (no reload, so the panel never jumps). Own work. The "share image" idea (execLink to all
# clients) comes from Lib:MonsterMaker, which is already in this campaign; no code was copied.
import html as _htm
import json as _json
import urllib.parse as _url
from pathlib import Path as _Path

TON_MAP = _Path(__file__).resolve().with_name("tonight_map.json")
CHECKPOINTS = [   # code, minute, scene, what, what to do when late (book A1)
    ("5", 110, "Scene 5 begins: somebody speaks to Vercingetorix", "Short break (10 min). Gallery: 3 alcoves. Side rooms: one line each. Duel: 2 rounds."),
    ("7", 165, "Initiative in the Red Hall", "Janus: one roll, the name. The bargain: two sentences."),
    ("8", 205, "The spear is broken", "Use \"Enough\" (book A4.1) now. No discussion."),
]


def _L(label, scene, cls="", **kw):
    """A button: link to tact@lib with a fixed json argument. s = scene code, so the panel knows where you are."""
    if scene:
        kw["s"] = scene
    href = "macro://tact@lib:" + NS + "/none/Impersonated?" + _url.quote(_json.dumps(kw, separators=(",", ":")), safe="")
    return f'<a class="b {cls}" href="{href}">{label}</a>'


def _r(label, scene, ra, rv="", cls=""):
    return _L(label, scene, cls, a="r", ra=ra, rv=str(rv))


def _rev(label, scene, button):
    return _L(label, scene, "rv", a="gm", v=button)


def _scenes():
    """(code, start, end, title, opener, [button lines], hint). Openers are the first words of the book's read-aloud text."""
    H = lambda n, lab: (lambda s: _r(lab, s, "hb", n))
    return [
        ("0", 0, 10, "0 Waking", "You eat the bread standing up. Nobody says much.",
         [lambda s: _r("players to the North Grove", s, "toparty", "", "go")], "Hand out 4 gift cards. Click this when all players are in: they start on a black screen."),
        ("0b", 10, 15, "0b The village <i>(optional)</i>", "The path runs through the village. Two fires burn where ten should be.",
         [lambda s: _r("North Grove &rarr; village", s, "vportal", "V", "go"), lambda s: _r("spears block", s, "spears", 1), lambda s: _r("spears step aside", s, "spears", 0)], ""),
        ("1", 15, 40, "1 South Grove", "South of the village the oaks give way to birch and then to nothing.",
         [lambda s: _r("village &rarr; South Grove", s, "vportal", "S", "go"), lambda s: _rev("reveal Thusnelda", s, "Onthul: Thusnelda 1 (Gaard)"),
          lambda s: _L("clock: start 2", s, a="tm", v="Fort Vindula|Thusnelda 1|Ritual clock: start (2 rounds, village hostile)"),
          lambda s: _L("clock: start 3", s, a="tm", v="Fort Vindula|Thusnelda 1|Ritual clock: start (3 rounds)"),
          lambda s: _L("clock: next round", s, a="tm", v="Fort Vindula|Thusnelda 1|Ritual clock: next round")], "Start 3 if the village was won over, else 2."),
        ("2", 40, 55, "2 The bone road", "The bone road runs out over a lake of green bile, one skull wide, straight into the mouth of the hill.",
         [lambda s: _r("South Grove &rarr; skull hill", s, "portal", 1, "go")], ""),
        ("3", 55, 80, "3 K, the gatekeepers", "The stair ends in a round room, and its floor is a second skull, smaller than the hill.",
         [lambda s: _r("skull hill &rarr; K", s, "portal", 2, "go"), H(0, "heartbeat 0 slow"), lambda s: _rev("reveal chieftains", s, "Onthul: hoofdmannen (K)"),
          lambda s: _rev("reveal Thusnelda (if he came)", s, "Onthul: Thusnelda in K (kwam mee)"),
          lambda s: _r("hide Vercingetorix until J (optional)", s, "verc", 0)], "From K the players see a strip of J, with Vercingetorix in it."),
        ("S", None, None, "Side rooms <i>(only if they go)</i>", "", [(lambda c: (lambda s: _r("party to " + c, s, "goroom", c)))(c) for c in ("N", "M", "H")], "B, G, C and E come only after the Red Hall (book); party to B is in the full ritual panel."),
        ("4", 80, 90, "4 I, the pump", "The walls stop being stone.", [lambda s: _r("party to I", s, "goroom", "I", "go"), lambda s: _r("pump stilled: sabotage I", s, "sab", "I", "t-SabI")], ""),
        ("P", 90, 100, "Break", "", [lambda s: _r("party to K", s, "goroom", "K", "go"), lambda s: _L("stop sound", s, a="ambstop")], "Short rest in K."),
        ("G", 100, 110, "Gallery of Champions", "Behind the bone curtain the passage is lined with alcoves, like the tombs along a road outside a city.", [], "Told, no map. 3 alcoves if late."),
        ("5", 110, 145, "5 J, Vercingetorix", "A long hall, its roof low enough to touch.",
         [lambda s: _r("party to J", s, "goroom", "J", "go"), lambda s: _r("reveal Vercingetorix (if hidden)", s, "verc", 1), H(1, "heartbeat 1 fast"), lambda s: _L("go to Vercingetorix", s, a="sel", v="BloodOmenss|Vercingetorix, Bound"),
          lambda s: _r("reset Sun-Path", s, "sunreset"), H(2, "he is dead: heartbeat 2")], "Duel buttons are on his token; bowls: Light the bowl."),
        ("C", 145, 150, "Caesar's alcove", "The last alcove before the red light is the largest, and it is not empty.", [], "Never cut."),
        ("6", 150, 165, "6 Janus, then the hall", "The south door is not a door anymore. || Hall: The god's room is a hoard. || War god: Everyone who comes here brings me something.",
         [H(3, "heartbeat 3 silence"), lambda s: _rev("reveal Janus", s, "Onthul: Janus (drempel)"), lambda s: _r("party to the threshold", s, "goroom", "T", "go"),
          lambda s: _r("doors &rarr; the RED HALL", s, "vportal", "H", "go"), H(2, "heartbeat 2 double"), lambda s: _rev("reveal the war god", s, "Onthul: Mars (de oorlogsgod)")], ""),
        ("7", 165, 205, "7 The ritual", "4th winch locked: The fourth chain snaps taut with a sound like a great bow being strung.",
         [lambda s: _L("initiative: PCs + Mars", s, "go", a="init"), lambda s: _L("next turn", s, a="initnext"), lambda s: _L("clear list", s, a="initclear"), "<br>",
          lambda s: _L("Mars phase 1", s, a="tm", v="BloodOmenss|Mars|Mars phase 1: chains loose"), lambda s: _L("T2 on (4 pilums: only with Brian)", s, a="tm", v="BloodOmenss|Mars|Tuning T2 on (4 pilums)"),
          lambda s: _L("go to Mars", s, a="sel", v="BloodOmenss|Mars"), lambda s: _r("sabotage: apply", s, "sabapply"), "<br>",
          "Tension <b id=\"ten\">?</b>/6 ", lambda s: _r("+1", s, "tension", 1), lambda s: _r("-1", s, "tension", -1), " Step <b id=\"stp\">?</b> ", lambda s: _r("next", s, "step", 1),
          lambda s: _r("back", s, "step", -1), " Winches <b id=\"win\">?</b>/4 Mars phase <b id=\"mph\">?</b><br>",
          *[(lambda c: (lambda s: _L("lock " + c, s, a="tm", v="BloodOmenss|Chain Winch " + c + "|Lock chain")))(c) for c in ("NW", "NE", "SW", "SE")],
          lambda s: _L("Mars phase 3: bloodline severed", s, a="tm", v="BloodOmenss|Mars|Mars phase 3: bloodline severed"), "<br>",
          lambda s: _r("bring Thusnelda", s, "bring", "Thusnelda"), lambda s: _r("bring Janus (freed)", s, "bring", "Janus"),
          "<br><span class=\"hi\">Only after they found it themselves:</span> ", lambda s: _L("share found (F9)", s, "rv", a="share"), lambda s: _r("show furrow", s, "furrow", 1), lambda s: _r("hide furrow", s, "furrow", 0), " Players see the furrow: <b id=\"fur\">?</b>"],
         "Plough path stays hidden until they find it."),
        ("8", 205, 230, "8 The spear breaks, epilogue", "The stair is longer going up. Nobody counts the steps.", [H(-1, "heartbeat off")], "Grade, price, a year later."),
    ]


def _hm(m):
    return f"{m // 60}:{m % 60:02d}"


def tonight_html():
    cfg = _json.loads(TON_MAP.read_text(encoding="utf-8"))
    rows, meta = [], []
    for code, t0, t1, title, opener, btns, hint in _scenes():
        c = cfg.get(code, {})
        line = " ".join(b if isinstance(b, str) else b(code) for b in btns)
        media = [_L("&#9673; " + _htm.escape(cap), "", "pic", a="pic", v=tok, cap=cap) for tok, cap, _key in c.get("pic", [])]
        media += [_L("&#9834; " + _htm.escape(lab), "", "snd", a="amb", v=f) for f, lab in c.get("amb", [])]
        media += [_L("&#9654; " + _htm.escape(lab), "", "snd", a="voice", v=f) for f, lab in c.get("voice", [])]
        slot = f"{_hm(t0)}-{_hm(t1)}" if t0 is not None else "&nbsp;"
        rows.append(f'<div class="row" id="r{code}"><div class="hd"><span class="t">{slot}</span>{_L(title, code, "ti", a="cur")}</div>'
                    + (f'<div class="op">{_htm.escape(opener).replace(" || ", "<br>")}</div>' if opener else "") + (f'<div class="bt">{line}</div>' if line else "")
                    + (f'<div class="bt">{" ".join(media)}</div>' if media else "") + (f'<div class="hi">{_htm.escape(hint)}</div>' if hint else "") + "</div>")
        meta.append([code, t0, t1, _htm.unescape(title.split(" <i>")[0])])
    cps = "".join(f'<div class="cp" id="c{c}"><b>{_hm(m)}</b> {_htm.escape(w)}: <span id="s{c}"></span> {_L("reached", "", "", a="cp", v=c)}<div class="do" id="d{c}">{_htm.escape(do)}</div></div>'
                  for c, m, w, do in CHECKPOINTS)
    return (TONIGHT_PAGE.replace("@@ROWS@@", "\n".join(rows)).replace("@@CPS@@", cps).replace("@@META@@", _json.dumps(meta, ensure_ascii=False))
            .replace("@@CPM@@", _json.dumps([[c, m] for c, m, _, _ in CHECKPOINTS]))
            .replace("@@START@@", _L("start the session clock", "", "go", a="clk", v="start")).replace("@@M5@@", _L("-5", "", "", a="clk", v="-5")).replace("@@P5@@", _L("+5", "", "", a="clk", v="5"))
            .replace("@@ASK@@", _L("reset", "", "", a="clk", v="ask")).replace("@@YES@@", _L("yes, reset clock", "", "warn", a="clk", v="reset")).replace("@@NO@@", _L("no", "", "", a="clk", v="no"))
            .replace("@@HIDE@@", _L("HIDE PICTURE", "", "warn", a="pichide")).replace("@@STOP@@", _L("stop sound", "", "", a="ambstop")).replace("@@SND@@", _L("sound panel", "", "", a="sndpanel")).replace("@@SEE@@", _r("players see black? players to the party", "", "toparty")).replace("@@REF@@", _L("refresh", "", "", a="none"))
            .replace("@@OLD@@", _L("full ritual panel", "", "", a="old")))


TONIGHT_PAGE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>S7 Tonight</title><style>
html,body{margin:0;padding:0;background:#1d1512;color:#eadbc0;font-family:sans-serif;font-size:12px;line-height:17px}
#top{position:fixed;top:0;left:0;right:0;background:#2a1d17;border-bottom:2px solid #8a1010;padding:5px 14px 5px 7px;z-index:9}
#now{font-size:17px;font-weight:bold;color:#ffcc66}
#list{padding:6px 14px 6px 6px}
.b{display:inline-block;color:#ffdf9e;background:#43291f;border:1px solid #6b4433;border-radius:4px;padding:1px 6px;margin:1px 1px;line-height:17px;text-decoration:none}
.b:hover{background:#6b3325}.go{background:#6e1c14;color:#fff}.rv{border-style:dashed}.pic{background:#27384a;border-color:#48637d}.snd{background:#2c3b2a;border-color:#52704d}.warn{background:#a0241a;color:#fff}
.on{outline:2px solid #ffcc66}
.row{border-left:4px solid #4a352a;padding:3px 6px;margin:0 0 7px 0}.row.cur{border-left-color:#ffcc66;background:#2b1f19}
.ti{background:none;border:none;font-weight:bold;font-size:13px;color:#fff3d6;padding:0}.t{color:#b89f7c;display:inline-block;min-width:66px}
.op{font-style:italic;color:#d9c49c;margin:1px 0}.hi{color:#a89070;font-size:11px}
.cp{margin-top:1px}.do{display:none;color:#ffb39a}.late{color:#ff8f70;font-weight:bold}.ok{color:#a5d69b}
</style></head><body>
<div id="top"><div><span id="now">-</span> <span id="word"></span></div>
<div id="clk0">@@START@@ <span class="hi">Click at the first read-aloud text.</span></div><div id="clk1">started late or early? @@M5@@ @@P5@@ min &nbsp; @@ASK@@</div><div id="clk2">Sure? @@YES@@ @@NO@@</div>
@@CPS@@
<div style="margin-top:3px;border-top:1px solid #5a3a2c;padding-top:2px"><span id="pst"></span> @@HIDE@@</div><div><span id="ast"></span> @@STOP@@ &nbsp; <span id="hst"></span></div><div>@@SEE@@</div><div>@@REF@@ @@OLD@@ @@SND@@ <span class="hi">No reaction? Click again.</span></div></div>
<div id="list">
@@ROWS@@
</div>
<script>
var META=@@META@@, CPM=@@CPM@@, S=null;
function el(i){return document.getElementById(i);}
function hm(m){m=Math.max(0,Math.floor(m));return Math.floor(m/60)+':'+('0'+(m%60)).slice(-2);}
function show(i,b){el(i).style.display=b?'':'none';}
function mins(){return S&&S.start?(Date.now()-Number(S.start))/60000:-1;}
function fit(){el('list').style.marginTop=el('top').offsetHeight+'px';}
function past(c){var a=-1,b=-1,i;for(i=0;i!=META.length;i++){if(META[i][0]==c)a=i;if(S&&META[i][0]==S.cur)b=i;}return b>a;}
function tick(){
  var m=mins(),on=m>=0,w='',i,r,k;
  show('clk0',!on);show('clk1',on&&!(S&&S.ask));show('clk2',on&&!!(S&&S.ask));
  el('now').textContent=on?hm(m):'not started';
  if(on){
    for(i=0;i!=META.length;i++){r=META[i];if(S.cur==r[0]&&r[1]!==null){
      if(m>=r[2]+1)w='<span class="late">'+Math.floor(m-r[2])+' min late</span> in '+r[3];
      else if(r[1]-m>=1)w='<span class="ok">'+Math.floor(r[1]-m)+' min early</span> in '+r[3];
      else w='<span class="ok">on time</span> in '+r[3]+', '+Math.max(0,Math.ceil(r[2]-m))+' min left';}}
    if(!w)for(i=0;i!=META.length;i++){r=META[i];if(r[1]!==null&&m>=r[1]&&r[2]>m)w='by the book: '+r[3];}
  }
  el('word').innerHTML=w;
  for(i=0;i!=CPM.length;i++){k=CPM[i];var d=S&&S.cp?S.cp[k[0]]:undefined,t='',late=false;
    if(d!==undefined&&d!==''){var x=Math.floor(Number(d))-k[1];t='<span class="'+(x>0?'late':'ok')+'">reached at '+hm(d)+(x>0?', '+x+' min late':x!=0?', '+(-x)+' min early':', on time')+'</span>';}
    else if(!on)t='';
    else if(past(k[0]))t='<span class="ok">passed</span>';
    else if(m>=k[1]+1){late=true;t='<span class="late">LATE by '+Math.floor(m-k[1])+' min</span>';}
    else t='<span class="ok">in '+Math.max(0,Math.ceil(k[1]-m))+' min</span>';
    el('s'+k[0]).innerHTML=t;el('d'+k[0]).style.display=late?'block':'none';}
  fit();
}
function upd(s){
  S=s;var i,e;
  for(i=0;i!=META.length;i++){e=el('r'+META[i][0]);e.className='row'+(s.cur==META[i][0]?' cur':'');}
  el('pst').textContent=s.pic?'Players see: '+s.pic:'No picture shown';
  el('ast').textContent=(s.amb?'Sound: '+s.amb.replace('s7_amb_',''):'No sound')+(s.to=='all'?' (everyone)':' (only this computer)');
  el('hst').textContent='Heartbeat: '+(Number(s.hb)>=0?'phase '+s.hb:'off');
  el('ten').textContent=s.t;el('stp').textContent=s.st+'/3';el('win').textContent=s.wn;el('mph').textContent=s.mf;el('fur').textContent=Number(s.fv)==1?'YES':'no';
  e=document.getElementsByClassName('t-SabI');for(i=0;i!=e.length;i++)e.item(i).className='b t-SabI'+(Number(s.sabI)==1?' on':'');
  tick();
}
upd(JSON.parse(decodeURIComponent('__STATE__')));
var c0=el('r'+S.cur);if(c0)window.scrollTo(0,Math.max(0,c0.offsetTop-el('top').offsetHeight-4));
setTimeout(tick,400);setInterval(tick,5000);window.addEventListener('resize',fit);
</script></body></html>
"""

_ARGS = ['[h: ar = macro.args]', '[h, if(json.type(ar) == "ARRAY"): ar = json.get(ar, 0)]', '[h, if(json.type(ar) == "UNKNOWN"): ar = json.fromStrProp(ar)]']


def tstate_mts():
    """Returns the state of the evening as json (macro.return). GM only."""
    L = ['[h: assert(isGM(), "S7 Tonight: GM only.", 0)]'] + _state_lines()
    for k in ("TonStart", "TonCur", "TonCP", "TonAsk", "TonPic", "sndNow", "sndTo", "SabI", "FurrowOn"):
        L.append(f'[h: x{k} = getLibProperty("{k}", L)]')
    L.append('[h, if(json.type(xTonCP) != "OBJECT"): xTonCP = "{}"]')
    L.append('[h: macro.return = json.set("{}", "start", xTonStart, "cur", xTonCur, "cp", xTonCP, "ask", xTonAsk, "pic", xTonPic, "amb", xsndNow, "to", xsndTo, "hb", hb, "t", t, "st", st, "wn", wn, "mf", mf, "fv", xFurrowOn, "sabI", xSabI)]')
    return "\n".join(L) + "\n"


def tpush_mts():
    """Put the current state in the open panel, without a reload."""
    return "\n".join(['[h: assert(isGM(), "S7 Tonight: GM only.", 0)]', '[h, if(isFrameVisible("S7 Tonight")), code: {',
                      f'  [h, macro("tstate@lib:{NS}"): ""]', '  [h: runJsFunction("S7 Tonight", "frame", "upd", "null", json.append("[]", macro.return))]', '};{}]']) + "\n"


def tonight_mts():
    """GM button "S7 Tonight": draw the panel. The page is stored percent-encoded, so its brackets and quotes never meet the macro parser."""
    one, two = (_url.quote(x, safe=" ") .replace(" ", "+") for x in tonight_html().split("__STATE__"))
    return "\n".join(['[h: assert(isGM(), "S7 Tonight: GM only.", 0)]', f'[h, macro("tstate@lib:{NS}"): ""]', '[h: st = replace(encode(macro.return), "\\\\+", "%20")]',
                      f'[h: p = decode("{one}") + st + decode("{two}")]',
                      '[frame5("S7 Tonight", "width=410; height=900; temporary=0"): {[r: p]}]']) + "\n"


def tact_mts():
    """Actions of the S7 Tonight buttons. GM only. a = action, v = value, s = scene code (marks where you are)."""
    ns = NS
    L = ['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + [
        '[h: a = json.get(ar, "a")][h: v = json.get(ar, "v")][h: sc = json.get(ar, "s")][h: L = "' + LIB + '"]',
        '[h, if(sc != "" && a != "r"): setLibProperty("TonCur", sc, L)]',   # a == "r": ract@lib marks the scene, and only when the action happened
        # existing panel actions (ract@lib); q=1: do not pop up the old panel
        f'[h, if(a == "r"), code: {{[h, macro("ract@lib:{ns}"): json.set("{{}}", "a", json.get(ar, "ra"), "v", json.get(ar, "rv"), "q", 1, "s", sc)]}};{{}}]',
        # existing GM buttons ("Onthul: ...")
        '[h, if(a == "gm"), code: {[h, macro(v + "@gm"): ""]};{}]',
        # same steps as the GM button "Onthul: ploegschaar (F9)"; that button may be edited by players, so MapTool does not let another macro run it with GM rights
        '[h, if(a == "share"), code: {[h: cm = getCurrentMapName()][h: setCurrentMap("BloodOmenss")][h: id = findToken("The rusty ploughshare (F9)")]'
        '[h, if(id != ""): setLayer("OBJECT", id)][h, if(id != ""): setVisible(1, id)][h: setCurrentMap(cm)]'
        '[h: broadcast("<b>Onthuld</b>: " + if(id == "", "niets gevonden", "The rusty ploughshare (F9)"), "gm")]};{}]',
        # existing token buttons: map|token|label
        '[h, if(a == "tm" || a == "sel"), code: {[h: mp = listGet(v, 0, "|")][h: id = findToken(listGet(v, 1, "|"), mp)][h: cm = getCurrentMapName()]'
        '[h, if(id == ""): broadcast("<b>S7 Tonight</b>: token " + listGet(v, 1, "|") + " not found on " + mp + ".", "gm")]'
        '[h, if(id != "" && cm != mp): setCurrentMap(mp)]'
        '[h, if(id != "" && a == "sel"), code: {[h: goto(id)][h: selectTokens(id)]};{}]'
'[h, if(id != "" && a == "tm"), code: {[h, macro("ttok@lib:' + ns + '"): json.set("{}", "id", id, "l", listGet(v, 2, "|"))]};{}]'
        '[h, if(a == "tm" && cm != getCurrentMapName()): setCurrentMap(cm)]};{}]',
        # pictures and initiative have their own macro (MTScript allows only two levels of code blocks)
        f'[h, if(a == "pic"), code: {{[h, macro("tpic@lib:{ns}"): ar]}};{{}}]',
        f'[h, if(a == "init" || a == "initnext" || a == "initclear"), code: {{[h, macro("tinit@lib:{ns}"): ar]}};{{}}]',
        f'[h, if(a == "pichide"), code: {{[h: setLibProperty("TonPic", "", L)][h: execLink(macroLinkText("pic@lib:{ns}", "none", json.set("{{}}", "img", "", "cap", "")), 0, "all")]}};{{}}]',
        # sound: the mechanism of the sound part (sndplay@lib, sndBase, sndNow, sndTo), without opening its own panel
        '[h, if(a == "amb" || a == "voice" || a == "ambstop"), code: {[h, macro("tsnd@lib:' + ns + '"): ar]};{}]',
        '[h, if(a == "sndpanel"), code: {[h: hs = indexOf(library.getContents("' + ns + '"), "public/sound.mts")]'
        '[h, if(hs < 0): broadcast("<b>Sound</b>: there is no sound panel in this campaign.", "gm")][h, if(hs >= 0), code: {[h, macro("sound@lib:' + ns + '"): ""]};{}]};{}]',
        # clock
        '[h: nowms = json.get(getInfo("client"), "timeInMs")][h: s0 = getLibProperty("TonStart", L)]',
        '[h, if(a == "clk"), code: {[h: setLibProperty("TonAsk", if(v == "ask", 1, ""), L)]'
        '[h, if(v == "start" && s0 == ""): setLibProperty("TonStart", nowms, L)]'
        '[h, if((v == "5" || v == "-5") && s0 != ""): setLibProperty("TonStart", min(number(nowms), number(s0) - 60000 * number(v)), L)]'
        '[h, if(v == "reset"): setLibProperty("TonStart", "", L)][h, if(v == "reset"): setLibProperty("TonCP", "{}", L)]};{}]',
        '[h, if(a == "cp"), code: {[h: cp = getLibProperty("TonCP", L)][h, if(json.type(cp) != "OBJECT"): cp = "{}"]'
        '[h, if(s0 == ""): broadcast("<b>Clock</b>: start the session clock first.", "gm")]'
        '[h, if(json.contains(cp, v)): cp = json.remove(cp, v); cp = if(s0 == "", cp, json.set(cp, v, round((nowms - s0) / 60000, 1)))][h: setLibProperty("TonCP", cp, L)]};{}]',
        f'[h, if(a == "old"), code: {{[h, macro("ritual@lib:{ns}"): ""]}};{{}}]',
        f'[h, macro("tpush@lib:{ns}"): ""]']
    return "\n".join(L) + "\n"


def ttok_mts():
    """Press an existing button of a token from the panel. What the button says out loud (its /me line) goes to everybody, as with a real click."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + [
        '[h: id = json.get(ar, "id")][h: lab = json.get(ar, "l")][h: switchToken(id)][h: ix = getMacroIndexes(lab)]',
        '[h: cmd = if(ix == "", "", getMacroCommand(listGet(ix, 0)))]',
        '[h, if(cmd == ""): broadcast("<b>S7 Tonight</b>: button " + lab + " not found on " + getName(id) + ".", "gm")]',
        '[h: pub = startsWith(cmd, "/me ")][h, if(pub): cmd = substring(cmd, 4)]',
        '[h: out = if(cmd == "", "", execMacro(cmd))]',
        '[h, if(pub): broadcast("<i>" + replace(getName(id), " [0-9]+", "") + " " + trim(out) + "</i>", "all")]']) + "\n"


def tpic_mts():
    """Show a picture. The GM client looks up the holder token; players only get the finished asset address."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + [
        '[h: v = json.get(ar, "v")][h: cap = json.get(ar, "cap")][h: L = "' + LIB + '"][h: img = ""]',
        '[h, if(matches(v, "[0-9a-f]+") && length(v) == 32): img = "asset://" + v]',
        '[h: maps = if(img == "", getAllMapNames("json"), "[]")]',
        '[h, foreach(mp, maps), code: {[h: id = if(img == "", findToken(v, mp), "")][h, if(id != ""): img = getTokenImage("", id, mp)]}]',
        '[h, if(img == ""): broadcast("<b>Picture</b>: no token or picture called " + v + ". Nothing was shown.", "gm")]',
        f'[h, if(img != ""), code: {{[h: setLibProperty("TonPic", if(trim(cap) == "", "a token picture", cap), L)][h: execLink(macroLinkText("pic@lib:{NS}", "none", json.set("{{}}", "img", img, "cap", cap)), 0, "all")]}};{{}}]']) + "\n"


def tinit_mts():
    """Initiative in the Red Hall: only PCs that stand in the hall, and Mars. No dice for players: their own "Roll Initiative" button does that."""
    M = '"' + MAP + '"'
    x0, y0, x1, y1 = 40, 8, 69, 37
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + [
        '[h: a = json.get(ar, "a")][h: cm = getCurrentMapName()]' + f'[h, if(cm != {M}): setCurrentMap({M})]',
        f'[h: ok = ""][h: names = if(a == "init", "{",".join(PCS)}", "")]',
        '[h, foreach(n, names), code: {[h: id = findToken(n)][h: cx = -1][h: cy = -1][h: ly = ""]'
        '[h, if(id != ""): ly = getLayer(id)][h, if(ly == "TOKEN"): cx = getTokenX(0, id)][h, if(ly == "TOKEN"): cy = getTokenY(0, id)]'
        f'[h: in = if(cx >= {x0} && cx <= {x1} && cy >= {y0} && cy <= {y1}, 1, 0)][h, if(in): addToInitiative(0, "", id)][h, if(in): ok = listAppend(ok, n)]}}]',
        '[h, if(a == "init"), code: {[h: id = findToken("Mars")][h: hid = 0][h, if(id != ""): addToInitiative(0, "", id)]'
        '[h, if(id != ""): hid = if(getLayer(id) == "GM" || !getVisible(id), 1, 0)]'
        '[h, if(getInitiativeRound() < 1): setInitiativeRound(1)]'
        '[h: broadcast("<b>Initiative</b>: " + if(ok == "", "<b>no PCs in the Red Hall yet</b> (use the portal first)", ok) + if(id == "", "", " and Mars")'
        ' + ". Nobody was rolled for: each player presses Roll Initiative on the own token." + if(hid, " <b>Mars is still hidden: click reveal the war god.</b>", ""), "gm")]};{}]',
        '[h, if(a == "initnext" && initiativeSize() > 0): nextInitiative()]',
        '[h, if(a == "initclear"), code: {[h: removeAllFromInitiative()][h: broadcast("<b>Initiative</b> list cleared.", "gm")]};{}]',
        '[h, if(cm != getCurrentMapName()): setCurrentMap(cm)]']) + "\n"


# runs on every client (execLink "all"). img = "" hides. Only the picture itself catches the mouse; hiding removes the whole overlay.
PIC_MTS = "\n".join(_ARGS) + r"""
[h: img = json.get(ar, "img")]
[h: cap = json.get(ar, "cap")]
[h: bx = if(isGM(), "left:12px;bottom:12px;", "left:0;right:0;top:3%;text-align:center;")]
[h: sz = if(isGM(), "max-width:230px;max-height:170px;", "max-width:88vw;max-height:78vh;")]
[h: tip = if(isGM(), "players see this; click to close it here only", "click the picture to close it")]
[h: lk = macroLinkText("pic@lib:net.shadowofmars.lore", "none", json.set("{}", "img", "", "cap", ""))]
[h: css = "html,body{background:transparent;margin:0;padding:0;height:100%;overflow:hidden;--pointermap:pass;} #w{position:fixed;" + bx + "--pointermap:pass;} a{display:inline-block;background:#1d1512;border:3px solid #8a6a3a;padding:6px;text-decoration:none;color:#eadbc0;font-family:serif;font-size:18px;text-align:center;--pointermap:block;} a *{--pointermap:block;} img{display:block;margin:0 auto 4px auto;" + sz + "} small{font-size:12px;color:#b89f7c;}"]
[h: page = "<html><head><style>" + css + "</style></head><body><div id='w'><a id='close' href='" + lk + "'><img id='pic' src='" + img + "'>" + cap + "<br><small>" + tip + "</small></a></div></body></html>"]
[h, if(img != ""), code: {[overlay("S7 Picture", "zorder=40"): {[r: page]}]};{[h, if(isOverlayRegistered("S7 Picture")): closeOverlay("S7 Picture")]}]
"""

def tsnd_mts():
    """Play ambience (loops), a read-aloud clip (once) or stop, through sndplay@lib of the sound part. Never a dialog; problems go to the GM chat."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + [
        '[h: a = json.get(ar, "a")][h: f = json.get(ar, "v")][h: L = "' + LIB + '"]',
        '[h: k = if(a == "voice", "read", if(a == "amb", "amb", "stop"))]',
        f'[h: bad = if(indexOf(library.getContents("{NS}"), "public/sndplay.mts") >= 0, "", "the sound part is not in this campaign")]',
        '[h: bs = if(bad == "", getLibProperty("sndBase", L), "")]',
        '[h: own = getLibProperty("sndBase." + getPlayerName(), L)][h, if(bad == "" && bs == "" && own == ""): bad = "no sound folder is set"]',
        '[h: to = getLibProperty("sndTo", L)][h, if(to == ""): to = "gm"]',
        '[h, if(bad != "" && k != "stop"): broadcast("<b>Sound</b>: " + bad + ". Nothing was played.", "gm")]',
        '[h, if(k == "stop" || (bad == "" && k == "amb")): setLibProperty("sndNow", if(k == "stop", "", f), L)]',
        f'[h, if(bad == ""): execLink(macroLinkText("sndplay@lib:{NS}", "none", json.set("{{}}", "k", k, "f", if(k == "stop", "", f), "to", to)), 0, "all")]']) + "\n"


def refresh_mts():
    """Called at the end of token buttons that change what the panels show. Redraws only panels that are open; does nothing for players."""
    return "\n".join(['[h: gm = isGM()][h: f1 = if(gm, isFrameVisible("S7 Ritual"), 0)][h: f2 = if(gm, isFrameVisible("S7 Tonight"), 0)]',
                      f'[h, if(f1), code: {{[h, macro("ritual@lib:{NS}"): ""]}};{{}}]', f'[h, if(f2), code: {{[h, macro("tpush@lib:{NS}"): ""]}};{{}}]']) + "\n"


def pcin_mts():
    """macro.return = how many PC tokens stand in the box map|x0|y0|x1|y1 (cells)."""
    return "\n".join(['[h: b = macro.args][h: mp = listGet(b, 0, "|")][h: c = 0]',
                      '[h, foreach(n, "' + ",".join(PCS) + '"), code: {[h: id = findToken(n, mp)][h: x = -9999][h: y = -9999][h, if(id != ""): x = getTokenX(0, id, mp)][h, if(id != ""): y = getTokenY(0, id, mp)]'
                      '[h: c = c + if(x >= number(listGet(b, 1, "|")) && y >= number(listGet(b, 2, "|")) && x <= number(listGet(b, 3, "|")) && y <= number(listGet(b, 4, "|")), 1, 0)]}]',
                      '[h: macro.return = c]']) + "\n"


def bowl_mts():
    """Fire-bowls in J. macro.args = E, S, W, N (light that bowl) or R (reset). The halo shows which bowls burn; gold when the path is complete."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)][h: d = macro.args][h: t = findToken("S7 Tension")][h: sp = getProperty("SunPath", t)]',
                      '[h: dup = if(d != "R" && sp != "ESWN" && indexOf(sp, d) >= 0, 1, 0)][h: done = if((sp == "ESWN" && d != "R") || dup, 1, 0)][h: seq = if(d == "R", "", if(done, sp, sp + d))][h: ok = startsWith("ESWN", seq)][h: new = if(ok, seq, "")]',
                      '[h: nm = json.set("{}", "E", "east", "S", "south", "W", "west", "N", "north")]',
                      '[h: setProperty("SunPath", new, t)]',
                      '[h, foreach(k, "E,S,W,N"), code: {[h: id = findToken("Fire-bowl, " + json.get(nm, k) + " (J4)")][h: lit = if(indexOf(new, k) >= 0, 1, 0)]'
                      '[h, if(id != ""): setHalo(if(new == "ESWN", "#FFD700", if(lit, "#FF6A00", "None")), id)]}]',
                      '[h: g = if(d == "R", "reset.", if(dup, "the " + json.get(nm, d) + " bowl already burns, nothing changed (" + sp + " so far).", if(done, "already complete, nothing changed.", if(!ok, "wrong order (" + seq + "): every bowl goes dark, start again.", if(seq == "ESWN", "<b>complete</b> (east, south, west, north).", seq + " so far, correct.")))))]',
                      '[h: broadcast("<b>Sun-Path</b>: " + g, "gm")]',
                      '[h, if(d != "R" && !done): broadcast(if(ok, "<i>The " + json.get(nm, d) + " fire-bowl catches with a low roar.</i>", "<i>The " + json.get(nm, d) + " bowl flares, and every fire in the hall gutters out.</i>"))]']) + "\n"


def lock_mts():
    """Lock one chain winch (macro.args = NW, NE, SW, SE). 4/4 sets Mars to phase 2. A winch that is already locked: one line to the GM, nothing for the players."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)][h: c = macro.args][h: cm = getCurrentMapName()]' + f'[h, if(cm != "{MAP}"): setCurrentMap("{MAP}")]',
                      '[h: id = findToken("Chain Winch " + c)][h: ch = findToken("Chain of oath " + c)][h: m = findToken("Mars")]',
                      '[h: was = getState("Restrained", id)][h, if(was == 0): setState("Restrained", 1, id)]',
                      '[h: n = 0][h, foreach(w, "Chain Winch NW,Chain Winch NE,Chain Winch SW,Chain Winch SE"): n = n + getState("Restrained", findToken(w))]',
                      '[h: go = if(was == 0 && n == 4 && number(getProperty("MarsFase", m)) < 2, 1, 0)][h, if(go): setProperty("MarsFase", 2, m)][h, if(go): setProperty("AC", 16, m)]',
                      '[h, if(was == 0): setHalo("#D4A017", id)][h, if(ch != ""): setVisible(1, ch)]',
                      '[h: broadcast(if(was == 0, "", "Winch " + c + " was already locked, nothing changed. ") + "<b>Winches locked: " + n + "/4</b>" + if(go, " | Mars set to phase 2: AC 16, no Legendary Resistance, speed 0, Multiattack 2, 2 legendary.", ""), "gm")]',
                      '[h, if(was == 0): broadcast("<i>The winch locks: the chain snaps taut.</i>")]',
                      '[h, if(cm != getCurrentMapName()): setCurrentMap(cm)]', f'[h, macro("refresh@lib:{NS}"): ""]']) + "\n"


def mars3_mts():
    """Mars phase 3. Too early (not 4 winches, or ritual step below 2): only the GM hears it, with a link to do it anyway (f = 1)."""
    return "\n".join(['[h: assert(isGM(), "GM only.", 0)]'] + _ARGS + _state_lines() + [
        '[h: f = if(json.type(ar) == "OBJECT", json.get(ar, "f"), "")][h: early = if((wn < 4 || number(st) < 2) && f != 1, 1, 0)][h: again = if(number(mf) == 3, 1, 0)]',
        f'[h, if(early && !again): broadcast("<b>Mars phase 3 was not switched on</b>: " + wn + "/4 winches are locked and the ritual step is " + st + " (it needs 4 and 2). The players saw nothing. If you are sure: " + macroLink("do it anyway", "mars3@lib:{NS}", "none", json.set("{{}}", "f", 1)) + ".", "gm")]',
        '[h, if(again): broadcast("<b>Mars</b> is already in phase 3, nothing changed.", "gm")]',
        '[h, if(!early && !again), code: {' + f'[h: cm = getCurrentMapName()][h, if(cm != "{MAP}"): setCurrentMap("{MAP}")]'
        '[h: setProperty("MarsFase", 3, mid)][h: setProperty("AC", 16, mid)][h: setHalo("#CC0000", mid)]'
        '[h: broadcast("<b>Mars phase 3</b>: AC 16, no LR, Multiattack 1, 1 legendary action, NO Divine Smite.", "gm")]'
        '[h: broadcast("<i>Mars staggers as the old words unbind him.</i>")]'
        '[h, if(cm != getCurrentMapName()): setCurrentMap(cm)]};{}]', f'[h, macro("refresh@lib:{NS}"): ""]']) + "\n"


def extra_files():
    """Files that build_s7_finale.lore_mtlib() must add to the add-on, next to the ones it already writes."""
    pub = "library/mtscript/public/"
    return [(pub + "tonight.mts", tonight_mts()), (pub + "tstate.mts", tstate_mts()), (pub + "tpush.mts", tpush_mts()),
            (pub + "tact.mts", tact_mts()), (pub + "ttok.mts", ttok_mts()), (pub + "tpic.mts", tpic_mts()), (pub + "tinit.mts", tinit_mts()), (pub + "pic.mts", PIC_MTS), (pub + "tsnd.mts", tsnd_mts()), (pub + "pcin.mts", pcin_mts()), (pub + "bowl.mts", bowl_mts()), (pub + "lock.mts", lock_mts()), (pub + "mars3.mts", mars3_mts()), (pub + "refresh.mts", refresh_mts())]
