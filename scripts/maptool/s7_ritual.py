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
    L.append('[h: p = "<html><head><title>S7 Ritual</title><style>a{color:#ffcc66;}</style></head><body style=\'background:#1d1512;color:#eadbc0;font-family:sans-serif;font-size:11px;padding:4px\'>"]')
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
    L.append('[h: p = p + " " + ' + link("reset gifts", "giftreset", "") + ' + "<hr>"]')
    # portal and room view
    L.append('[h: p = p + "<b>Portal</b> (moves the PC tokens, HP stays): " + ' + link("South Grove &rarr; skull hill", "portal", 1)
             + ' + " | " + ' + link("skull hill &rarr; K", "portal", 2) + ' + "<br>"]')
    L.append('[h: p = p + ' + link("North Grove &rarr; village", "vportal", "V") + ' + " | " + ' + link("village &rarr; South Grove", "vportal", "S")
             + ' + "<br><b>" + ' + link("Janus doors &rarr; the RED HALL", "vportal", "H") + ' + "</b><br>"]')
    L.append('[h: p = p + "<b>Village</b>: " + ' + link("spears block the lane", "spears", 1) + ' + " " + ' + link("spears step aside", "spears", 0) + ' + "<br>"]')
    L.append('[h: p = p + "<b>Red Hall</b>: " + ' + link("show furrow", "furrow", 1) + ' + " " + ' + link("hide furrow", "furrow", 0)
             + ' + " | bring " + ' + link("Thusnelda", "bring", "Thusnelda") + ' + " " + ' + link("Janus (freed)", "bring", "Janus") + ' + " | " + ' + link("reset winches + wolves", "winchreset", "") + ' + "<br>"]')
    rl = " + \" \" + ".join(link(r, "look", r) for r in ROOMS)
    L.append('[h: p = p + "<b>Show players room</b>: " + ' + rl + ' + "<br><i>Fog: reveal rooms by hand (Fog tools). Templates: Draw tools (Line for Lightning Bolt).</i><hr>"]')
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
             '[h: broadcast("<b>Tension " + t + "/6</b>: outcome so far <b>" + if(t <= 1, "Clean", if(t <= 3, "Costly", "Nearly failed")) + "</b>" + if(t >= 6, " | <b>6: the seat closes on whoever holds the spear.</b>", ""), "gm")]'
             '[h: broadcast("<i>Tension: " + t + " / 6</i>")]'
             '[h: setLibProperty("HBTension", t, L)]'
             '[h, if(number(hb) >= 0): execLink(macroLinkText("hb@lib:' + NS + '", "none", json.set("{}", "s", hb, "t", t)), 0, "all")]'
             '};{}]')
    # sabotage
    L.append('[h, if(a == "sab"), code: {[h: x = getLibProperty("Sab" + v, L)][h, if(x == 1): x = 0; x = 1][h: setLibProperty("Sab" + v, x, L)]'
             '[h: broadcast("<b>Sabotage " + v + "</b>: " + if(x == 1, "done", "undone") + ".", "gm")]};{}]')
    # QA 11 dec: a second click on "apply now" used to subtract again; now it applies once until Tension reset.
    L.append('[h, if(a == "sabapply" && getLibProperty("SabApplied", L) == 1), code: {[h: a = "none"][h: broadcast("<b>Sabotage</b> was already applied. Use Tension reset first to apply again.", "gm")]};{}]')
    L.append('[h, if(a == "sabapply"), code: {[h: setLibProperty("SabApplied", 1, L)][h: x = getLibProperty("SabH", L)][h, if(x == ""): x = 0][h: y = getLibProperty("SabM", L)][h, if(y == ""): y = 0][h: z = getLibProperty("SabI", L)][h, if(z == ""): z = 0]'
             '[h: r = number(x) + number(y) + number(z)][h, if(r > 2): r = 2][h: t = t - r][h, if(t < 0): t = 0]'
             '[h: setProperty("Tension", t, tid, ' + M + ')][h: setLabel("Tension " + t + "/6", tid)][h: setLibProperty("HBTension", t, L)]'
             '[h: broadcast("<b>Sabotage applied</b>: -" + r + " Tension, now " + t + "/6.", "gm")][h: broadcast("<i>Tension: " + t + " / 6</i>")]};{}]')
    # ritual step
    L.append('[h, if(a == "step"), code: {[h: st = number(st) + number(v)][h, if(st < 0): st = 0][h, if(st > 3): st = 3][h: setLibProperty("RitStep", st, L)]'
             '[h: broadcast("<b>Ritual step</b>: " + listGet("' + ",".join(STEPS) + '", st), "gm")]};{}]')
    L.append('[h, if(a == "sunreset"), code: {[h: setProperty("SunPath", "", tid, ' + M + ')][h: broadcast("<b>Sun-Path</b> reset.", "gm")]};{}]')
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
             '[h: setCurrentMap("' + FORT + '")][h: cells = "' + kk + '"][h: i = 0][h: moved = ""][h: setMapVisible(1, ' + M + ')]'
             '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, "' + FORT + '")]'
             '[h: c = listGet(cells, i, ";")][h: i = i + 1]'
             '[h, if(id != ""): moveTokenToMap(id, ' + M + ', number(listGet(c, 0, ":")), number(listGet(c, 1, ":")))]'
             '[h, if(id != ""): moved = listAppend(moved, n)]}]'
             '[h: x0 = number(listGet(listGet(cells, 0, ";"), 0, ":"))][h: y0 = number(listGet(listGet(cells, 0, ";"), 1, ":"))]'
             '[h, if(moved != ""): exposePCOnlyArea(' + M + ')]'
             '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + M + ', "x", x0, "y", y0)), 0, "all")]'
             '[h: broadcast("<b>Portal</b> skull hill to K: " + if(moved == "", "<b>no PC tokens found on ' + FORT + '; nothing moved, views unchanged.</b>", moved), "gm")][h: cm = ' + M + ']};{}]')
    # v2 portals: village, South Grove, Red Hall. PCs are taken from whichever of the two maps they are on.
    for code, target, cells, zoom, name in (("V", FORT, VILLAGE_IN, 0.4, "North Grove to the village"), ("S", FORT, SOUTH_GROVE_IN, 0.45, "the village to the South Grove"),
                                            ("H", MAP, HALL_IN, 0.36, "through the doors of Janus, into the Red Hall")):
        other = MAP if target == FORT else FORT
        cs = ";".join(f"{x}:{y}" for x, y in cells)
        T, O = '"' + target + '"', '"' + other + '"'
        L.append('[h, if(a == "vportal" && v == "' + code + '"), code: {'
                 '[h: setCurrentMap(' + T + ')][h: cm = ' + T + '][h: cells = "' + cs + '"][h: i = 0][h: moved = ""][h: setMapVisible(1, ' + T + ')]'
                 '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, ' + T + ')][h: id2 = ""][h, if(id == ""): id2 = findToken(n, ' + O + ')]'
                 '[h: c = listGet(cells, i, ";")][h: i = i + 1]'
                 '[h, if(id != ""): moveToken(number(listGet(c, 0, ":")), number(listGet(c, 1, ":")), 0, id)]'
                 '[h, if(id2 != ""): setCurrentMap(' + O + ')]'
                 '[h, if(id2 != ""): moveTokenToMap(id2, ' + T + ', number(listGet(c, 0, ":")), number(listGet(c, 1, ":")))]'
                 '[h, if(id2 != ""): setCurrentMap(' + T + ')]'
                 '[h, if(id != "" || id2 != ""): moved = listAppend(moved, n)]}]'
                 '[h: x0 = number(listGet(listGet(cells, 0, ";"), 0, ":"))][h: y0 = number(listGet(listGet(cells, 0, ";"), 1, ":"))' + (' + 7' if code == "H" else ' + 7') + ']'
                 '[h, if(moved != ""): exposePCOnlyArea(' + T + ')]'
                 '[h, if(moved != ""): execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + T + ', "x", x0, "y", y0, "z", ' + str(zoom) + ')), 0, "all")]'
                 '[h: broadcast("<b>Portal</b> ' + name + ': " + if(moved == "", "<b>no PC tokens found; nothing moved.</b>", moved), "gm")]};{}]')
    L.append('[h, if(a == "spears"), code: {[h: setCurrentMap("' + FORT + '")][h: cm = "' + FORT + '"]'
             '[h, foreach(n, "' + ",".join(SPEARS) + '"), code: {[h: id = findToken(n)][h, if(id != ""): setLayer(if(v == "1", "TOKEN", "GM"), id)][h, if(id != ""): setVisible(number(v), id)]}]'
             '[h: broadcast("<b>Village</b>: the spears " + if(v == "1", "block the lane.", "step aside."), "gm")]};{}]')
    L.append('[h, if(a == "furrow"), code: {[h: id = findToken("The furrow")][h, if(id != ""): setVisible(number(v), id)]'
             '[h: broadcast("<b>The furrow</b> " + if(v == "1", "is visible: a ring of clean earth round the god, open at the doors.", "is hidden."), "gm")]};{}]')
    L.append('[h, if(a == "bring"), code: {[h: id = findToken(v, ' + M + ')][h, if(id != ""): setLayer("TOKEN", id)][h, if(id != ""): setVisible(1, id)]'
             '[h, if(id != ""): moveToken(if(v == "Janus", 52, 57), 13, 0, id)]'
             '[h: broadcast("<b>" + v + "</b>" + if(id == "", " not found.", " stands inside the doors of the Red Hall."), "gm")]};{}]')
    L.append('[h, if(a == "winchreset"), code: {[h, foreach(n, "Chain Winch NW,Chain Winch NE,Chain Winch SW,Chain Winch SE"), code: {[h: id = findToken(n)][h, if(id != ""): setState("Restrained", 0, id)][h, if(id != ""): setHalo("None", id)]}]'
             '[h, foreach(n, "' + ",".join(CHAINS) + '"), code: {[h: id = findToken(n)][h, if(id != ""): setVisible(0, id)]}]'
             '[h, foreach(n, "Shadow wolf 1,Shadow wolf 2"), code: {[h: id = findToken(n)][h, if(id != ""): setTokenOpacity(0.9, id)]}]'
             '[h: setProperty("MarsFase", 1, mid)][h: setProperty("AC", 22, mid)][h: setHalo("None", mid)]'
             '[h: broadcast("<b>Winches</b> unlocked, chains slack, Mars back to phase 1 (AC 22).", "gm")]};{}]')
    # room view
    rooms = ";".join(f"{r}:{x}:{y}" for r, (x, y) in ROOMS.items())
    # R13: BloodOmenss starts hidden from players (no spoiler of K before the portal); showing a room reveals the map
    L.append('[h, if(a == "look"), code: {[h: setMapVisible(1, ' + M + ')][h: rr = "' + rooms + '"][h: x0 = 0][h: y0 = 0]'
             '[h, foreach(e, rr, "", ";"), code: {[h, if(listGet(e, 0, ":") == v): x0 = number(listGet(e, 1, ":"))][h, if(listGet(e, 0, ":") == v): y0 = number(listGet(e, 2, ":"))]}]'
             '[h: execLink(macroLinkText("look@lib:' + NS + '", "none", json.set("{}", "map", ' + M + ', "x", x0, "y", y0)), 0, "all")]'
             '[h: broadcast("<b>View</b>: everyone looks at room " + v + ".", "gm")]};{}]')
    # optional night switch: torch + sight Normal for the PCs on the map; restore on off
    L.append('[h, if(a == "night"), code: {[h: setLibProperty("NightPrep", v, L)]'
             '[h, foreach(n, "' + pcs + '"), code: {[h: id = findToken(n, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setProperty("S7SightOrig", getSightType(id, ' + M + '), id, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setSightType("Normal", id, ' + M + ')]'
             '[h, if(id != "" && v == "1"): setLight("D20", "Torch - 20", 1, id, ' + M + ')]'
             '[h, if(id != "" && v == "0"): setSightType(getProperty("S7SightOrig", id, ' + M + '), id, ' + M + ')]'
             '[h, if(id != "" && v == "0"): setLight("D20", "Torch - 20", 0, id, ' + M + ')]}]'
             '[h: broadcast("<b>Night mode</b> " + if(v == "1", "ON: torches lit, sight Normal. Now set Map > Vision > Night by hand.", "OFF: sight restored, torches out. Set Map > Vision back to Off by hand."), "gm")]};{}]')
    L.append('[h, if(getCurrentMapName() != cm): setCurrentMap(cm)]')
    L.append('[h, macro("ritual@lib:' + NS + '"): ""]')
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
