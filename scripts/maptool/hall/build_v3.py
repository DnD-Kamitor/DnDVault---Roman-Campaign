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
la += [append(mars, x) for x in ("Mars phase 1: chains loose", "Mars phase 2: chains locked", "Mars phase 3: bloodline severed")]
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
    setop(t["name"], HALL, macrosub=[append(t, "Lock chain"), append(t, "Unlock chain")])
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

OUT.write_text(json.dumps(ops, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(ops), "ops")
