#!/usr/bin/env python3
"""build_v3.py ART_DIR DUMP.json OPS.json : ops for s7_finale_v3 = v2 + swarm fixes (13 Dec 2026). Run by make_v3.sh, never by hand on a save.

DUMP.json = qa/s7_dump_save.py of the v2 state the ops are applied to. Every text fix is checked against it: a missing `old` text stops the build.
Changes: threshold seal blocks again, PC hit points show and heal right, Mars/Tension/clock texts follow the evening book, 17 lore text fixes
(v3_text_fixes.json), popup titles without room codes, S7 Tonight panel + pictures, S7 Sound button, cut GM buttons removed."""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import s7_ritual as R  # noqa: E402

ART, DUMP, OUT = Path(sys.argv[1]).resolve(), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
NS, HALL, FORT, LIB = R.NS, R.MAP, R.FORT, "0.0 Simple 5e Library"
REFRESH = f'[h, macro("refresh@lib:{NS}"): ""]'
TOK = DUMP["tokens"]
ops = []


def one(name, mp):
    t = [t for t in TOK if t["name"] == name and t["map"] == mp]
    assert len(t) == 1, (name, mp, len(t))
    return t[0]


def setop(name, mp, **kw):
    one(name, mp)
    ops.append({"op": "set", "map": mp, "name": name, **kw})


def msub(tok, label, find, put):
    """macrosub entry, checked against the dump."""
    hit = [m for m in tok["macros"] if m["label"].startswith(label) and find in m["command"]]
    assert hit, (tok["name"], label, find[:60])
    return {"label": label, "find": find, "put": put}


def append(tok, label):
    """macrosub entry that adds the panel refresh at the end of one macro."""
    m = [m for m in tok["macros"] if m["label"] == label]
    assert len(m) == 1, (tok["name"], label)
    tail = m[0]["command"][-60:]
    assert m[0]["command"].count(tail) == 1
    return {"label": label, "find": tail, "put": tail + REFRESH}


# 1. Threshold seal: its wall was stored in map coordinates, so it stood far away and blocked nothing. Token is at (1400, 1900), 100 x 100.
#    Movement only: the players must be able to see Janus in the doorway (scene 6) before they can pass him.
setop("Threshold Seal (J-F)", HALL, tokenwall=[0, -26, 201, 192], walltypes="MBL", gmNotes="Invisible wall across the opening J to the threshold. Players can look through (they must see Janus), not walk through. "
      "Remove it with the button 'Open the threshold (removes seal)' on Janus, or delete this token.")

# 2. PC sheets: MaxHP/HP were right, but old computed values were stored on top (Julia showed 38, healing and Long Rest stopped there). Back to the formulas.
for mp in (FORT, LIB):
    for pc in ("Julia Jana", "Tanit bint Abdmelqart", "Rivia Calida Mendera", "Ursula Günther"):
        setop(pc, mp, resetprops=["eHP", "eMaxHP", "DisplayHP"], props={"TempHP": "0", "TempMaxHP": "0"})

# 3. Mars
mars = one("Mars", HALL)
KNOT = '[h: kn = if(getLibProperty("SabKnot", "Lib:ShadowOfMars") == 1, 1, 2)]'
la = [msub(mars, "Divine Pilum", "/me ", "/me " + KNOT), msub(mars, "Divine Pilum", "if(f==3,1,2)", "if(f==3,1,if(f==1,kn,2))"),
      msub(mars, "Legendary: Pilum Strike", "/me ", "/me " + KNOT), msub(mars, "Legendary: Pilum Strike", "if(f==3,1,2)", "if(f==3,1,if(f==1,kn,2))"),
      msub(mars, "Mars phase 1", "[h: setProperty(\"MarsFase\", 1)]", KNOT + "[h: setProperty(\"MarsFase\", 1)]"),
      msub(mars, "Mars phase 1", "), 2 legendary actions.<br>", "), \" + kn + \" legendary action(s)\" + if(kn == 1, \" (the vein-knot is cut)\", \"\") + \".<br>"),
      msub(mars, "War Cry", "/me [h: r = 1d6][h: broadcast(", "[h: r = 1d6] [h: broadcast("),
      msub(mars, "War Cry", ', "gm")]draws a breath that makes the chains shiver.', ', "gm")][h, if(r >= 5): broadcast("<i>Mars draws a breath that makes the chains shiver.</i>")]')]
for lab in ("the armoured god", "the armoured giant", "the burning giant"):
    la.append(msub(mars, "Look: " + lab, f'[r: "Mars now shows: {lab}."]', f'[h: broadcast("Mars now shows: {lab}.", "gm")]'))
la += [append(mars, x) for x in ("Mars phase 1: chains loose", "Mars phase 2: chains locked")]   # phase 3: section 11
setop("Mars", HALL, macrosub=la)

# 4. Tension: grade per path as in the book
ten = one("S7 Tension", HALL)
OLD = '<b>" + if(t <= 1, "Clean", if(t <= 3, "Costly", "Nearly failed")) + "</b>"'
NEW = 'on the anvil path <b>" + if(t <= 3, "Costly", "Nearly failed") + "</b>, on the plough path <b>" + if(t <= 3, "Clean", "Costly") + "</b>"'
sub = []
for lab in ("Tension +1", "Tension -1", "Tension reset (0)"):
    sub += [msub(ten, lab, OLD, NEW), append(ten, lab)]
setop("S7 Tension", HALL, macrosub=sub + [append(ten, "Sun-Path reset")],
      gmNotes="Tension 0-6 (evening book, scene 7). Anvil path: 0-3 Costly, 4+ Nearly failed. Plough path: 0-3 Clean, 4+ Costly. At 6 the seat closes on whoever touched the spear last. "
              "The number is in the label (everyone sees it); the grade only goes to you. Buttons: Tension +1 / -1 / reset, the five gifts, Sun-Path reset.")

# 5. winches and fire-bowls refresh the open panels
for c in ("NW", "NE", "SW", "SE"):
    t = one("Chain Winch " + c, HALL)
    setop(t["name"], HALL, macrosub=[append(t, "Unlock chain")])   # Lock chain: section 11
for c in ("east", "south", "west", "north"):
    t = one(f"Fire-bowl, {c} (J4)", HALL)
    setop(t["name"], HALL, macrosub=[append(t, "Light the bowl")])

# 6. Thusnelda's clock: no golems any more, the result of the book instead; the copy in K has no clock
th = one("Thusnelda 1", FORT)
setop("Thusnelda 1", FORT, macrosub=[
    msub(th, "Ritual clock: next round", "<b>0: Thusnelda dies, the bone-ward wakes: the Stone Golems tear loose.</b>",
         "<b>0: his blood reaches the stone.</b> Read 'The blood finds the last groove'. He dies, or lives at 0 HP if someone catches him. The ritual starts with +1 Tension and War Cry charged. No golems."),
    msub(th, "Ritual clock: next round", "falls silent. The stones of the ring begin to move.", "falls silent. The blood runs into the stone.")])
setop("Thusnelda", HALL, macrodelete=r"<b>Ritual Clock \(Round 1-3\)</b>|Ritual clock: start.*")

# 7. lore text fixes, popup titles without the codes of the map key
fx = json.loads((HERE / "v3_text_fixes.json").read_text(encoding="utf-8"))
todo = {}
for f in fx:
    mp = [t["map"] for t in TOK if t["name"] == f["name"] and t["map"] in (HALL, FORT)]
    assert len(mp) == 1, f["name"]
    fld = "gmNotes" if f["field"] == "tier2" else f["field"]
    cur = todo.setdefault((f["name"], mp[0]), {})
    txt = cur.get(fld, one(f["name"], mp[0])[fld])
    assert txt.count(f["old"]) == 1, (f["name"], txt.count(f["old"]), f["old"][:60])
    cur[fld] = txt.replace(f["old"], f["new"])
for t in TOK:
    ti = t["props"].get("LoreTitle") or ""
    new = re.sub(r" \([FV]\d+\)$", "", ti)
    if new != ti and t["map"] in (HALL, FORT):
        todo.setdefault((t["name"], t["map"]), {})["props"] = {"LoreTitle": new}
for (n, mp), kw in todo.items():
    setop(n, mp, **kw)

# 8. pictures: Hild [proposal, check with GM], the two wolves; holders for the panel
setop("Hild", FORT, img=str(ART / "09_hild_token.png"), portrait=str(ART / "09_hild.jpg"))
for n, f in (("Shadow wolf 1", "10_wolf_a_token.png"), ("Shadow wolf 2", "11_wolf_b_token.png")):
    setop(n, HALL, img=str(ART / f))
n = 0
for code, c in json.loads((HERE.parent / "tonight_map.json").read_text(encoding="utf-8")).items():
    for tok, cap, key in (c.get("pic", []) if isinstance(c, dict) else []):
        f = ART / (key + ".jpg")
        assert f.is_file(), f
        ops.append({"op": "add", "map": HALL, "name": tok, "img": str(f), "x": 100 * (2 + n), "y": 4600, "layer": "GM", "visible": False, "snap": True,
                    "gmNotes": f"Picture holder for the S7 Tonight panel (scene {code}). Keep it on the GM layer, hidden. To change the picture: change this token's image."})
        n += 1

# 9. GM buttons
ops.append({"op": "gmmacrodelete", "match": r"\(GESCHRAPT\).*"})
share = [m for m in DUMP["campaign_macros"]["gmMacroButtonProperties"] if m["label"] == "Onthul: ploegschaar (F9)"]
assert len(share) == 1
ops.append({"op": "gmmacro", "label": share[0]["label"], "group": share[0]["group"], "command": share[0]["command"]})   # same button, players can no longer edit it
T = lambda js: f'[h, macro("tact@lib:{NS}"): json.set("{{}}", {js})][h: abort(0)]'
for lab, cmd in (("S7 Tonight", f'[h, macro("tonight@lib:{NS}"): ""][h: abort(0)]'), ("S7 Sound", f'[h, macro("sound@lib:{NS}"): ""][h: abort(0)]'),
                 ("Hide picture (all players)", T('"a", "pichide"')), ("Stop sound (all)", T('"a", "ambstop"')), ("Initiative: Red Hall", T('"a", "init"')),
                 ("Show selected token's picture to players",
                  '[h: id = getSelected()][h: assert(listCount(id) == 1, "Select one token first.", 0)][h: im = getTokenImage("", id)][h: im = replace(im, "asset://", "")][h: im = replace(im, "[^0-9a-f].*", "")]'
                  + T('"a", "pic", "v", im, "cap", " "'))):
    ops.append({"op": "gmmacro", "label": lab, "group": "S7", "command": cmd})

# ---- 10. test round 1 (13 Dec, findings of three testers)
def swap(tok, label, put):
    """macrosub entry that replaces the whole command of one button."""
    m = [m for m in tok["macros"] if m["label"] == label]
    assert len(m) == 1, (tok["name"], label, len(m))
    return {"label": label, "find": m[0]["command"], "put": put}


GMONLY = '[h: assert(isGM(), "GM only.", 0)]'
for m in DUMP["campaign_macros"]["gmMacroButtonProperties"]:   # a player who types the name of the button must not be able to reveal anything
    if m["label"].startswith("Onthul:"):
        ops.append({"op": "gmmacro", "label": m["label"], "group": m["group"], "command": GMONLY + m["command"]})
HIDE = {"layer": "GM", "visible": False}
setop("Banshee", FORT, **HIDE)                                  # stood beside the bone road, not part of tonight
setop("A clipped line by the stair (K2)", HALL, **HIDE)         # these two were for Iris, who is absent [proposal, check with GM]
setop("The tithe-hooks (K5)", HALL, **HIDE)
setop("Tanit bint Abdmelqart", FORT, x=25400, y=500)            # out of the water
setop("Ursula Günther", FORT, x=25400, y=400)
setop("Thusnelda 1", FORT, x=23500, y=6600, props={"KlokRonde": "0"}, macrorename={"Voice: Blood Prophecy": "(NOT TONIGHT) Voice: Blood Prophecy"})
setop("Thusnelda", HALL, macrorename={"Voice: Blood Prophecy": "(NOT TONIGHT) Voice: Blood Prophecy"})
setop("Skadi the Healer", FORT, shape="SQUARE")                 # no longer a tilted square with black corners
for i in range(6):
    setop(f"Village spear {i + 1}", FORT, x=100 * (244 + i), y=4300)   # one row across the lane
for n in ("Niche, cattle rune (K3)", "Niche, house rune (K3)", "Niche, arrow rune (K3)"):   # [proposal, check with GM] the old title gave the three answers away
    setop(n, HALL, props={"LoreTitle": "The three niches"})
CLOCK0 = ("<b>0: his blood reaches the stone.</b> Read 'The blood finds the last groove'. He dies, or lives at 0 HP if someone catches him. "
          "The ritual starts with +1 Tension and War Cry charged. No golems.")
ops[:] = [o for o in ops if not (o.get("name") == "Thusnelda 1" and "macrosub" in o)]       # section 6 patched parts of this button; it is replaced as a whole
setop("Thusnelda 1", FORT, macrosub=[swap(th, "Ritual clock: next round",
    '[h: k = getProperty("KlokRonde")][h, if(k == ""): k = 0][h: k = number(k) - 1]'
    '[h, if(k < 0): broadcast("<b>Thusnelda ritual clock</b>: not running. Click a start button first.", "gm")]'
    '[h, if(k >= 0): setProperty("KlokRonde", k)]'
    f'[h, if(k >= 0): broadcast("<b>Thusnelda ritual clock</b>: " + if(k > 0, k + " round(s) left.", "{CLOCK0}"), "gm")]'
    '[h, if(k >= 0): broadcast(if(k > 0, "<i>Thusnelda sings louder; the blood runs into the stones.</i>", "<i>Thusnelda falls silent. The blood runs into the stone.</i>"))]')])
for i in (1, 2):
    w = one(f"Chieftain Wraith {i}", HALL)
    v = [m for m in w["macros"] if m["label"] == "Voice: Confession"][0]["command"]
    assert v.startswith("/me [r: ") and v.endswith("]")
    setop(w["name"], HALL, macrosub=[msub(w, "Life Drain", "/me surges through the air, reaching for the soul!", '[h: broadcast("<i>A chieftain surges through the air, reaching for the soul!</i>")]'),
                                     swap(w, "Voice: Confession", "[h: broadcast(" + v[len("/me [r: "):-1] + ")]")])
ver = one("Vercingetorix, Bound", HALL)
setop(ver["name"], HALL, macrosub=[msub(ver, "Fear Aura", "/me [h: r = 1d6]", "[h: r = 1d6]"),
                                  msub(ver, "Fear Aura", "turns his dead gaze across the hall.", '[h, if(r >= 5): broadcast("<i>Vercingetorix turns his dead gaze across the hall.</i>")]')])
for c in "ESWN":
    n = {"E": "east", "S": "south", "W": "west", "N": "north"}[c]
    t = one(f"Fire-bowl, {n} (J4)", HALL)
    ops[:] = [o for o in ops if not (o.get("name") == t["name"] and "macrosub" in o)]
    setop(t["name"], HALL, macrosub=[swap(t, "Light the bowl", f'[h, macro("bowl@lib:{NS}"): "{c}"]' + REFRESH)])
old = [o for o in ops if o.get("name") == "S7 Tension" and "macrosub" in o]
assert len(old) == 1
old[0]["macrosub"] = [e for e in old[0]["macrosub"] if e["label"] != "Sun-Path reset"]
setop("S7 Tension", HALL, macrosub=[swap(ten, "Sun-Path reset", f'[h, macro("bowl@lib:{NS}"): "R"]' + REFRESH),
                                    msub(ten, "Tension reset (0)", "[h: t = 0]", f'[h: t = 0][h: setLibProperty("SabApplied", 0, "{R.LIB}")]')])
setop("Mars", HALL, props={"MarsT2": "0"})
for c in ("NW", "NE", "SW", "SE"):
    t = one("Chain Winch " + c, HALL)
    setop(t["name"], HALL, macrosub=[msub(t, "Unlock chain", '(Mars phase is NOT changed back automatically).", "gm")',
          '(Mars phase is NOT changed back automatically). " + if(number(getProperty("MarsFase", findToken("Mars"))) == 2, "Click: " + macroLink("Mars phase 1: chains loose", "tact@lib:' + NS
          + '", "none", json.set("{}", "a", "tm", "v", "BloodOmenss|Mars|Mars phase 1: chains loose")), ""), "gm")')])
# the threshold seal is moved aside, not deleted, so it can be closed again (its wall moves along with the token)
jan = one("Janus", HALL)
SEAL = '[h: s = findToken("Threshold Seal (J-F)")]'
setop("Janus", HALL, macrosub=[swap(jan, "Open the threshold (removes seal)", SEAL + '[h, if(s != ""): moveToken(30, 46, 0, s)][h: broadcast(if(s == "", "Threshold already open.", "<b>Janus steps aside.</b> The way into F is open."), "gm")]')],
      macros=[{"label": "Close the threshold (seal back)", "trusted": True, "group": [m for m in jan["macros"] if m["label"].startswith("Open the threshold")][0]["group"],
               "command": SEAL + f'[h, macro("pcin@lib:{NS}"): "{HALL}|14|19|15|20"][h: in = macro.return][h, if(s != "" && in == 0): moveToken(14, 19, 0, s)]'   # the wall covers these cells: a PC inside would be stuck
               '[h: broadcast(if(s == "", "There is no seal token.", if(in > 0, "<b>Not closed</b>: a PC stands in the opening and would be stuck. Move that token first, then click again.", "<b>The threshold is closed</b> again.")), "gm")]'}])
setop("Threshold Seal (J-F)", HALL, gmNotes="Invisible wall across the opening J to the threshold. Players can look through (they must see Janus), not walk through. "
      "Buttons on Janus: 'Open the threshold (removes seal)' moves this token aside (to 30,46), 'Close the threshold (seal back)' puts it back.")

# ---- 11. test round 2 (13 Dec)
for c in ("NW", "NE", "SW", "SE"):
    t = one("Chain Winch " + c, HALL)
    setop(t["name"], HALL, macrosub=[swap(t, "Lock chain", f'[h, macro("lock@lib:{NS}"): "{c}"]')])
setop("Mars", HALL, macrosub=[swap(mars, "Mars phase 3: bloodline severed", f'[h, macro("mars3@lib:{NS}"): ""]')])
for n in ("Will-o-Wisp", "Will-o-Wisp 1", "Will-o-Wisp 7", "Will-o-Wisp 8", "Will-o-Wisp 9", "Will-o-Wisp 10"):
    setop(n, FORT, **HIDE)                                      # [check with GM] left over from an earlier session, between the North Grove and the village
help_ = one("Lib:Simple5eHelp", LIB)                            # the manual no longer opens by itself; its link is still in the chat
OFF = '[h: "S7: no window at the start"]'
setop("Lib:Simple5eHelp", LIB, macrosub=[msub(help_, "onCampaignLoad", "[macro(vGMMacroLink):\"\"]", OFF), msub(help_, "onCampaignLoad", "[macro(vPlayerFirstMacroLink):\"\"]", OFF + " ")])

# ---- 12. test round 3 (13 Dec)
from PIL import Image, ImageDraw  # noqa: E402


def rune_marker(lines):
    """Own artwork: a round marker with a rune drawn in straight strokes (the player text already describes these shapes)."""
    im = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((8, 8, 247, 247), fill=(40, 28, 20, 255), outline=(214, 170, 80, 255), width=16)
    for ln in lines:
        d.line(ln, fill=(214, 170, 80, 255), width=18, joint="curve")
        for x, y in ln:
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(214, 170, 80, 255))
    return im.resize((128, 128), Image.LANCZOS)


def note(name, mp, *pairs):
    """Replace parts of a GM note. Section 7 must not have touched it, and every old text must be there exactly once."""
    assert not any(o.get("name") == name and o.get("map") == mp and "gmNotes" in o for o in ops), name
    t = one(name, mp)["gmNotes"]
    for a, b in pairs:
        assert t.count(a) == 1, (name, mp, t.count(a), a[:60])
        t = t.replace(a, b)
    setop(name, mp, gmNotes=t)


def rules(name, mp, text):
    """New rules in front of the first player part (tier 2 text and audio line stay as they are)."""
    t = one(name, mp)["gmNotes"]
    note(name, mp, (t.split("\n<!--tier2-->")[0] if "<!--tier2-->" in t else t, text))


# 12a. The GM notes follow the evening book. The niches: three different markers, the old 50 x 50 size (a new image resets the size), names that match the player text.
NICHE = ("Evening book, scene 3. The riddle: 'Both sides feed me, and I belong to neither.' Putting a rune (or a bone) in its niche is the answer; saying it aloud counts too.\n"
         "- TIWAZ (war, arrow) = the RIGHT answer: they pass unnoticed. The bone curtain to J opens, no roll. The chieftains stay bound; no confession (unless Religion/Persuasion DC 14).\n"
         "- OTHALAN (home, diamond on two legs) = wrong for the temple, but the chieftains are freed: no Life Drain, they confess (advantage on the Blood step in the Red Hall). Curtain opens, no roll.\n"
         "- FEHU (cattle, silver) or another answer = wrong: each wraith uses Life Drain once. After FEHU they let the party through; curtain DC 12 Wis or +1 corruption.\n"
         "No fight, no skeletons. Reading the runes: History DC 13, or Thusnelda. Hint: the box hums at TIWAZ and goes cold at OTHALAN. Rivia's amber OTHALAN sign may go in and come out again.")
K3 = (("Niche, cattle rune (K3)", "Niche, one eye", "FEHU, cattle (K3)", [[(100, 60), (100, 200)], [(100, 108), (160, 64)], [(100, 152), (160, 108)]], {}),
      ("Niche, house rune (K3)", "Niche, the nose", "OTHALAN, home (K3)", [[(84, 200), (166, 108), (128, 60), (90, 108), (172, 200)]], {"x": 575, "y": 1775}),   # 25 px aside: it lay over a corner of The teeth (K1)
      ("Niche, arrow rune (K3)", "Niche, the other eye", "TIWAZ, war (K3)", [[(128, 60), (128, 200)], [(84, 104), (128, 60), (172, 104)]], {}))
for old_, name_, gm_, strokes, pos in K3:
    f = OUT.resolve().with_name("niche_" + gm_.split(",")[0].lower() + ".png")
    rune_marker(strokes).save(f)
    rules(old_, HALL, NICHE)
    setop(old_, HALL, img=str(f), w=50, h=50, gmName=gm_, rename=name_, **pos)                # [proposal, check with GM] names without the rune and the room code
rules("The bone curtain (O5)", HALL, "Evening book, scene 3. Soft lock between K and J (there is no door). Opens without a roll after TIWAZ or OTHALAN in the niche, or after the confession. "
      "After FEHU, or if they push through without an answer: per player DC 12 Wis or +1 corruption. Remove the token (or move it to the GM layer) once it opens.")
rules("The pillar (I1)", HALL, "Evening book, scene 4 (the pump). Nothing lives in it: no yochlol, no fight.\n"
      "- Calm it: Investigation DC 14 or tinker's tools (Rivia's moment), or Nature / Medicine DC 14; Julia Jana's Twilight light gives advantage. Failed: DC 13 Con or poisoned until the next short rest (or +1 corruption if the player prefers).\n"
      "- Burn it: 1 action with fire or radiant, no roll. Everyone within 10 ft: DC 13 Con or poisoned (the smoke).\n"
      "Either way -1 Tension: button 'pump stilled: sabotage I'. The oil from G lies behind the Red Hall.")
pil = [o for o in ops if o.get("name") == "The pillar (I1)" and "gmNotes" in o][-1]               # [proposal, check with GM] two player sentences that announced the dropped yochlol
for a in (" Something curls inside it, waiting for the god to call.", " The thing inside never woke."):
    assert pil["gmNotes"].count(a) == 1, a
    pil["gmNotes"] = pil["gmNotes"].replace(a, "")
note("The iron-bound chest (G1)", HALL, ("winches (DC 13), the yochlol (I), healing.", "winches (DC 13), healing."),
     ("oil (2 jars: burn the pillar in I or the vein knot, or advantage on the winch with the stuck pawl)", "oil (2 jars: advantage on the winch with the cracked pawl)"),
     ("| Who: Everyone", "| The chest belongs to the god: whoever takes something without greeting him, DC 12 Wis or +1 corruption (evening book, side rooms). | Who: Everyone"))
THUS = ("Evening book, scene 1. THUSNELDA, the seer of the village, he/him. AC 12, HP 27, speed 30 ft. He believes his blood on the centre stone breaks the spear; in truth it feeds the war god.\n"
        "Clock: 2 rounds, 3 if Hild talked in the village (scene 0b). One round = every player does or says one thing.\n"
        "- See through it: Religion/History DC 14 (TIWAZ cut over old sun signs), Arcana DC 14, or read the Greek letters under the scratches (no roll).\n"
        "- Convince: Persuasion DC 14 with proof (advantage), DC 18 with words only; box within 30 ft: disadvantage.\n"
        "- Grab: Athletics DC 13 (contest), stops the clock.\n"
        "Clock at 0: his blood reaches the stone. He dies, or lives at 0 HP if someone catches him; the ritual starts with +1 Tension and War Cry charged. No guardians, no golems.\n"
        "Saved and convinced: he comes along. In the Red Hall he sings (advantage on one ritual roll per round) and can take the doorkeeper's post.")
for n_, mp in (("Thusnelda 1", FORT), ("Thusnelda", FORT), ("Thusnelda", HALL)):
    rules(n_, mp, THUS)
note("Mars", HALL, ("Phase 1 chains loose: AC 22, 4 Pilum (T2), 2 legendary, LR 3/day.", "Phase 1 chains loose: AC 22, 3 Pilum tonight (4 only with tuning T2 on, for Brian), 2 legendary (1 if the vein-knot is cut), LR 3/day."),
     ("Phase 1: 4 Pilum (3 without tuning T2), 2 legendary actions", "Phase 1: 3 Pilum (4 only with tuning T2), 2 legendary actions"))
jt = one("Janus", HALL)["gmNotes"]
note("Janus", HALL, (jt, "Evening book, scene 6: he is an ally, nailed into the doorway. Freeing him = 3 successes before 2 failures (a failure: 2d6 necrotic for the speaker and +1 Tension). "
                         "The text below is OLD PREP; where it differs, the book wins.\n\n" + jt))

# 12b. [proposal, check with GM] the hover name gave the monster type away; the GM still sees the old name behind it
for i in (1, 2):
    setop(f"Chieftain Wraith {i}", HALL, gmName=f"Chieftain Wraith {i}", rename=f"Suit of mail {i}")
hb_ = [o for o in ops if o["op"] == "gmmacro" and o["label"] == "Onthul: hoofdmannen (K)"]
assert len(hb_) == 1 and hb_[0]["command"].count("Chieftain Wraith") == 2
hb_[0]["command"] = hb_[0]["command"].replace("Chieftain Wraith", "Suit of mail")

OUT.write_text(json.dumps(ops, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(ops), "ops")
