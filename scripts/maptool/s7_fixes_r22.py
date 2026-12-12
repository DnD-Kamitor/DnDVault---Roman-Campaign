#!/usr/bin/env python3
"""Round 22 (GM, 12 Dec): no creature token without a real picture, and three looks for the war god.

  python3 scripts/maptool/s7_fixes_r22.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

1. Letter markers (GA, SA, GS, HW, OG, JV) are swapped for art from Maptool/tokens/dnd5e-art (all tokens sharing that
   marker image change together). Janus on BloodOmenss gets the Janus statue already used on the Handouts map. The one
   ogre that showed a woman's portrait gets ogre art.
2. Mars (BloodOmenss) gets three buttons, group "Looks": the armoured god (Knight 11), the armoured giant (Fire Giant 10)
   and the burning giant (Fire Giant 1). Three hidden GM-layer holder tokens keep those images in the campaign.
Idempotent.
"""
import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ART = HERE.parents[1] / "Maptool/tokens/dnd5e-art"

SWAP = {  # marker md5 -> art file
    "d59f9963054db9608a16e8be0a6d123c": "Scout/ScoutHumanMaleForest (2).webp",          # Germanic Archer
    "924c0cbec25169c2f40bf513b7667463": "Ogre/Ogre (11).webp",                          # Ogre
    "dac4b337d4afa15969855764bc8b8066": "Veteran/VeteranHumanMaleRanged (3).webp",      # Syrian Archer
    "28470e050a20b0767183f0f0297e72f5": "Tribal Warrior/TribalWarriorHumanMaleForest (10).webp",  # Germanic Spearman
    "0afa2ba91008734f8780a847e0b73903": "Hobgoblin/HobgoblinArmycampMelee (1).webp",    # Hobgoblin Warrior
    "b37e86fdbd9d969513d8b378e448fb77": None,                                           # Goblin Skirmisher: first Goblin
}
JANUS_MARKER, JANUS_STATUE = "df4ad43e3e9d42faef11a242c9bf3f0b", "795c3ae36ad152fa5e8213966fd62b20"
OGRE_WOMAN = "1396300f8a98639b7f9fea1c90f54ec0"
LOOKS = [("Look: the armoured god", "Knight/Knight (11).webp"),
         ("Look: the armoured giant", "Fire Giant/FireGiantMale (10).webp"),
         ("Look: the burning giant", "Fire Giant/FireGiantMale (1).webp")]


def art(B, rel, label):
    if rel is None:
        rel = "Goblin/" + sorted(p.name for p in (ART / "Goblin").glob("*.webp"))[0]
    b = io.BytesIO()
    Image.open(ART / rel).convert("RGBA").save(b, "PNG")
    png = b.getvalue()
    md5 = hashlib.md5(png).hexdigest()
    B.new_assets[md5] = ((f"<net.rptools.maptool.model.Asset>\n  <id>\n    <id>{md5}</id>\n  </id>\n"
                          f"  <name>{label}</name>\n  <extension>png</extension>\n"
                          f"  <type>IMAGE</type>\n</net.rptools.maptool.model.Asset>\n"), "png", png)
    return md5, png


def patch(s, log, B):
    n = 0
    for old, rel in SWAP.items():
        if old not in s:
            continue
        new, _ = art(B, rel, "s7_art_" + old[:6])
        n += s.count(old)
        s = s.replace(old, new)
    if JANUS_MARKER in s:
        n += s.count(JANUS_MARKER)
        s = s.replace(JANUS_MARKER, JANUS_STATUE)
    for zn in B.zone_names(s):
        z = B.Zone(s, zn)
        changed = False
        for st, en, nm, ind in list(B.tokens_in(z.x))[::-1]:
            if re.sub(r"\s*\d+$", "", nm) == "Ogre" and OGRE_WOMAN in z.x[st:en]:
                new, _ = art(B, "Ogre/Ogre (12).webp", "s7_art_ogre2")
                z.x = z.x[:st] + z.x[st:en].replace(OGRE_WOMAN, new) + z.x[en:]
                n += 1
                changed = True
        if changed:
            s = z.put(s)
    log.append(f"R22 marker images swapped for art: {n} references")

    z = B.Zone(s, "BloodOmenss")
    if "<name>Mars look holder 1</name>" in z.x:
        log.append("R22 Mars looks already present")
        return s
    entries, cmds = [], []
    for i, (label, rel) in enumerate(LOOKS, 1):
        md5, png = art(B, rel, f"s7_mars_look_{i}")
        e = B.plain_token(f"Mars look holder {i}", png, f"s7_mars_look_{i}", 100 * i, 100, "GM", False, "",
                          "Keeps this Mars picture in the campaign for the Looks buttons on Mars. Do not delete.", size=50)
        entries.append(e)
        cmds.append((label, f'[h: setTokenImage("asset://{md5}")][r: "Mars now shows: {label[6:]}."]'))
    B.append_tokens(z, entries)
    st, en, _, _ = z.tok("Mars")
    t = z.x[st:en]
    for label, cmd in cmds:
        t = B.add_macro(t, label, cmd, "Looks", color="black")
    z.x = z.x[:st] + t + z.x[en:]
    log.append("R22 Mars: 3 look buttons + 3 hidden holder tokens")
    return z.put(s)


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    log = []
    s2 = patch(s, log, B)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad:
        print(f"REFERENCE CHECK FAILED: {len(bad)} broken; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r22tmp")
    B.write_cmpgn(src, tmp, s2)
    ok, tail = B.inspect_check(tmp)
    print(f"references: {n} (broken {len(bad)}); --check: {'PASS' if ok else 'FAIL'}")
    print(tail)
    if not ok:
        tmp.unlink()
        sys.exit(1)
    tmp.replace(dst)


if __name__ == "__main__":
    main()
