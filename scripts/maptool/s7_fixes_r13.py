#!/usr/bin/env python3
"""Round 13 fixes (boot test, 13 dec 2026). See gm_tools/s7_ronde13_opstarttest.md.

Idempotent string edits (a second run changes nothing). Runs standalone on a save, and as the last build step of
build_s7_finale.py (step 12, after s7_fixes_r8 = step 11), so a `--fresh` rebuild reproduces it.

  python3 scripts/maptool/s7_fixes_r13.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

  R13-1  BloodOmenss hidden from players at the start (zone isVisible false): before, a player could pick it in
         Select Map and see room K before the portal. Portal 2 already calls setMapVisible; "Show players room"
         now does too (s7_ritual.py, add-on library re-embedded here).
  R13-2  Golem Slam said "Multiattack 2. Multiattack 2.": once.
  R13-3  Mars War Cry and Vercingetorix Fear Aura roll their recharge (d6, 5-6) in GM-only chat, like the golem Slow.
         The player line is a constant mood line (it no longer asks for a save when the ability is not charged).
  R13-4  I1 pillar lore is Iris-only (s7_kamers_audio.json: iris_only) but had the generic tier-2 button (players
         all see tier 2): same fix as R8-5 on K2/K5.
  R13-5  Tokens with GM remarks in their name showed those remarks in player chat via /me: name is now clean, the
         remark moved to gmName (GM-only); the Onthul GM-panel buttons use the new names.
  R13-6  Player-visible Notes with GM info (attack stats, tactics, stage directions) moved to GM Notes.
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

RENAMES = {  # old name (BloodOmenss) -> (clean name, gmName)
    "Glabrezu (bargain only)": ("Glabrezu", "bargain only"),
    "Yochlol (optional)": ("Yochlol", "optional"),
    "Janus (Threshold Vision)": ("Janus", "Threshold Vision"),
    "Thusnelda (if with the party)": ("Thusnelda", "if with the party"),
}

SLAM_DUP = "Multiattack 2. Multiattack 2. AC 17"
SLAM_ONE = "Multiattack 2. AC 17"

WARCRY_OLD = ('<command>/me roars two hundred years of unfinished war! Everyone within 30 ft: make a Wisdom saving throw!'
              '[h: broadcast("&lt;b&gt;" + getName() + ": War Cry&lt;/b&gt;&lt;br&gt;DC 18 Wis, each creature within 30 ft that can hear him: '
              'frightened 1 minute, repeat save at the end of each turn. Recharge 5-6.", "gm")]</command>')
WARCRY_NEW = ('<command>/me [h: r = 1d6][h: broadcast("&lt;b&gt;" + getName() + ": War Cry (recharge 5-6)&lt;/b&gt;&lt;br&gt;Recharge roll " + r + '
              'if(r &gt;= 5, ": &lt;b&gt;READY&lt;/b&gt;.", ": not ready.") + " Also charged: once per round after a failed ritual roll (not if sabotage B is done); '
              'at the start if Thusnelda died.&lt;br&gt;If he uses it, say: &lt;i&gt;He roars two hundred years of unfinished war! Everyone within 30 ft: '
              'Wisdom saving throw.&lt;/i&gt; DC 18 Wis, each creature within 30 ft that can hear him: frightened 1 minute, repeat save at the end of each turn. '
              'Immune: Ursula in rage, the bearer of Myling&apos;s Rest.", "gm")]draws a breath that makes the chains shiver.</command>')
FEAR_OLD = ('<command>/me becomes unbearable to look at. Everyone within 30 ft: make a Wisdom saving throw!'
            '[h: broadcast("&lt;b&gt;" + getName() + ": Fear Aura&lt;/b&gt;&lt;br&gt;DC 15 Wis, every creature within 30 ft that can see him: '
            'frightened 1 minute, repeat save at the end of each turn. Recharge 5-6.", "gm")]</command>')
FEAR_NEW = ('<command>/me [h: r = 1d6][h: broadcast("&lt;b&gt;" + getName() + ": Fear Aura (recharge 5-6)&lt;/b&gt;&lt;br&gt;Recharge roll " + r + '
            'if(r &gt;= 5, ": &lt;b&gt;READY&lt;/b&gt;.", ": not ready.") + " Full fight only, never in the duel; his first Fear Aura of the fight is always charged.&lt;br&gt;If he uses it, say: '
            '&lt;i&gt;He becomes unbearable to look at. Everyone within 30 ft: Wisdom saving throw.&lt;/i&gt; DC 15 Wis, every creature within 30 ft '
            'that can see him: frightened 1 minute, repeat save at the end of each turn.", "gm")]turns his dead gaze across the hall.</command>')

# R13-6: (map, notes start) -> (new notes, text moved to GM notes)
NOTES = {
    "Village headman. 50s, one hand, ex-auxiliary (25 years, no citizenship). Leads the spears when the village turns hostile. Spear +4, 1d8+2.":
        ("Village headman. 50s, one hand, ex-auxiliary (25 years, no citizenship).",
         "Leads the spears when the village turns hostile. Spear +4, 1d8+2."),
    "Young spearman, 19. Brother taken by the Roman levy. Calls holmgang on the biggest PC. Spear +4, 1d8+2.":
        ("Young spearman, 19. Brother taken by the Roman levy.",
         "Calls holmgang on the biggest PC. Spear +4, 1d8+2."),
    "Roman auxiliary archer from Syria/Judea. Composite bow: 150/600ft range, ignores half + 3/4 cover on targets within 150ft. "
    "Rapid Fire: 2 shots per action at -2 to hit. Roman army diversity — assign to druid suppression and ogre.":
        ("Roman auxiliary archer from Syria/Judea, with a composite bow.",
         "Composite bow: 150/600ft range, ignores half + 3/4 cover on targets within 150ft. Rapid Fire: 2 shots per action "
         "at -2 to hit. Roman army diversity — assign to druid suppression and ogre."),
}


def _xml(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;").replace('"', "&quot;")


def zone_visible(s, name, value):
    pat = re.compile(r"(<name>" + re.escape(name) + r"</name>\s*<isVisible>)(true|false)(</isVisible>)")
    m = list(pat.finditer(s))
    if len(m) != 1:
        raise SystemExit(f"zone {name}: {len(m)} matches")
    n = 0 if m[0].group(2) == value else 1
    return pat.sub(lambda x: x.group(1) + value + x.group(3), s), n


def token_blocks(s, name):
    out, k = [], 0
    while True:
        k = s.find("<name>" + name + "</name>", k)
        if k < 0:
            return out
        a = s.rfind("<net.rptools.maptool.model.Token>", 0, k)
        b = s.find("</net.rptools.maptool.model.Token>", k)
        out.append((a, b))
        k = b


def patch(s, log, B):
    import hashlib
    import json
    # R13-1
    s, n = zone_visible(s, "BloodOmenss", "false")
    log.append(f"R13-1 BloodOmenss hidden from players: {n}")
    lib, data = B.lore_mtlib()
    md5 = hashlib.md5(data).hexdigest()
    if f"libraries/assets/{md5}" not in getattr(B, "_r13_have", set()):
        B.extra_files["libraries/libraries.json"] = json.dumps({"libraries": [{"details": lib, "md5Hash": md5}]}, indent=1).encode()
        B.extra_files[f"libraries/assets/{md5}"] = data
    log.append(f"R13-1 add-on library (look reveals BloodOmenss): md5 {md5}")
    # R13-2
    n = s.count(SLAM_DUP)
    s = s.replace(SLAM_DUP, SLAM_ONE)
    log.append(f"R13-2 golem Slam duplicate removed: {n}")
    # R13-3
    n1, n2 = s.count(WARCRY_OLD), s.count(FEAR_OLD)
    s = s.replace(WARCRY_OLD, WARCRY_NEW).replace(FEAR_OLD, FEAR_NEW)
    log.append(f"R13-3 recharge roll: War Cry {n1}, Fear Aura {n2} (already new: {s.count(WARCRY_NEW)}/{s.count(FEAR_NEW)})")
    # R13-4 (same replacement as R8-5)
    import s7_fixes_r8 as R8
    n = 0
    for a, b in token_blocks(s, "S7_Obj_I1_Pillar"):
        block = s[a:b]
        if R8.TIER2_OLD in block:
            s = s[:a] + block.replace(R8.TIER2_OLD, R8.TIER2_NEW) + s[b:]
            n += 1
    log.append(f"R13-4 I1 Iris-only button: {n}")
    # R13-5
    n = m = 0
    for old, (new, gm) in RENAMES.items():
        for a, b in token_blocks(s, old):
            block = s[a:b].replace("<name>" + old + "</name>", "<name>" + new + "</name><gmName>" + _xml(gm) + "</gmName>", 1)
            s = s[:a] + block + s[b:]
            n += 1
        q_old, q_new = '"' + old + '"', '"' + new + '"'   # macro commands keep literal double quotes in the XML
        m += s.count('foreach(n, ' + q_old + ')') + s.count('findToken(' + q_old)
        s = s.replace('foreach(n, ' + q_old + ')', 'foreach(n, ' + q_new + ')').replace('findToken(' + q_old, 'findToken(' + q_new)
    log.append(f"R13-5 tokens renamed: {n}; Onthul macro references updated: {m}")
    # R13-6
    n = 0
    for old, (new, moved) in NOTES.items():
        k = 0
        while True:
            k = s.find("<notes>" + _xml(old), k)
            if k < 0:
                break
            b = s.find("</net.rptools.maptool.model.Token>", k)
            e = s.find("</notes>", k)
            s = s[:k] + "<notes>" + _xml(new) + s[e:]
            g = s.find("<gmNotes>", k, b)
            if g >= 0:
                s = s[:g + 9] + _xml(moved) + "\n\n" + s[g + 9:]
            else:
                s = s[:k] + "<gmNotes>" + _xml(moved) + "</gmNotes>" + s[k:]
            n += 1
            k += 1
    log.append(f"R13-6 player Notes cleaned (GM text moved to GM Notes): {n}")
    return s


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    z = zipfile.ZipFile(src)
    B._r13_have = set(z.namelist())
    s = z.read("content.xml").decode("utf-8")
    n0, bad0 = B.ref_check(s)
    log = []
    s2 = patch(s, log, B)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad or n != n0:
        print(f"REFERENCE CHECK FAILED: before {n0}/{len(bad0)} after {n}/{len(bad)}; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r13tmp")
    B.write_cmpgn(src, tmp, s2)
    ok, tail = B.inspect_check(tmp)
    print(f"references: {n} (broken {len(bad)}); --check: {'PASS' if ok else 'FAIL'}")
    print(tail)
    if not ok:
        tmp.unlink()
        sys.exit(1)
    tmp.replace(dst)   # atomic: a sync job never sees a half-written save


if __name__ == "__main__":
    main()
