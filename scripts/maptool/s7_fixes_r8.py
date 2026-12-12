#!/usr/bin/env python3
"""Round 8/10 fixes (independent re-test, night 12-13 dec 2026). See gm_tools/s7_ronde08_10_hertest.md.

Idempotent: every edit is a plain string edit that only applies while the old text is still there,
so running it twice changes nothing the second time. Reuses write_cmpgn / ref_check / inspect_check
from build_s7_finale.py. A `--fresh` rebuild must run this script after build_s7_finale.py.

  python3 scripts/maptool/s7_fixes_r8.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

What it changes (all on token macros, nothing else):
  R8-1  Voice macros printed "🔊 AUDIO: audio/clips/<file>.mp3" to every player (GM info, and the clips
        do not exist). The prefix is removed; the spoken line stays. (Mars x3, Chieftain Wraith 1/2,
        Wraith 9, Banshee 5, Vercingetorix x2, Glabrezu.)
  R8-2  Mars "Lair (T1): pawl slips": players saw the literal text "Mars: /me 's chains groan" because
        /me came after the [h: broadcast]. /me now comes first.
  R8-3  Mars "(NOT TONIGHT) Summon the Fallen": one misclick told the players "something steps out of the
        red light". The player line is removed; the GM-only note stays.
  R8-4  Mars "Voice: Depart Cold" says the spear "returns to its forge" (the group destroys it tonight):
        label gets the prefix "(NOT TONIGHT) ", like Summon the Fallen.
  R8-5  "Alleen Iris" lore (K2 Laconian line, K5 tithe hooks): tier 2 is one state per token and
        "Lore: link to players" goes to every player, so switching tier 2 on showed Iris' private text to
        whoever clicked (proved with Julia). On these two tokens the tier-2 button is replaced by
        "Lore: Iris-only text (GM)": it keeps tier 2 closed and prints the text in GM-only chat, to read
        to Iris or send with /w.
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_s7_finale import write_cmpgn, ref_check, inspect_check  # noqa: E402

AUDIO_RE = re.compile(r"&lt;b style=(?:&apos;|')color:#[0-9a-fA-F]{6}(?:&apos;|')&gt;🔊 AUDIO:&lt;/b&gt; "
                      r"&lt;i&gt;audio/clips/[^&<]+?&lt;/i&gt;&lt;br&gt;")
LAIR_OLD_TAIL = "/me 's chains groan; somewhere a pawl slips.</command>"
LAIR_HEAD = "<command>[h: broadcast(\"&lt;b&gt;Lair (TUNING T1"
SUMMON_OLD = "<command>/me raises a hand, and something steps out of the red light.[h: broadcast("
SUMMON_NEW = "<command>[h: broadcast("
TIER2_OLD = ('<command>[h: x = 1 - getState("Lore2")][h: setState("Lore2", x)][h: broadcast("&lt;b&gt;" + getName() + '
             '"&lt;/b&gt;: lore tier 2 " + if(x, "released (players see the extra text in the popup)", "hidden") + ".", "gm")]</command>'
             '<label>Lore: tier 2 on/off</label>')
TIER2_NEW = ('<command>[h: setState("Lore2", 0)][h: gmn = getGMNotes()][h: s2 = indexOf(gmn, "&lt;!--tier2--&gt;")]'
             '[h: e2 = indexOf(gmn, "&lt;!--/tier2--&gt;")][h: t2 = ""][h, if(s2 &gt;= 0 &amp;&amp; e2 &gt; s2): t2 = substring(gmn, s2 + 12, e2)]'
             '[h: broadcast("&lt;b&gt;" + getName() + "&lt;/b&gt;: ALLEEN IRIS. Tier 2 blijft dicht (anders ziet iedere speler dit). '
             'Lees dit voor aan Iris of stuur het met /w:&lt;br&gt;&lt;i&gt;" + t2 + "&lt;/i&gt;", "gm")]</command>'
             '<label>Lore: Iris-only text (GM)</label>')
IRIS_ONLY = ("S7_Obj_K2_Laconian", "S7_Obj_K5_Tithe_Hooks")
DEPART_OLD = "<label>Voice: Depart Cold</label>"
DEPART_NEW = "<label>(NOT TONIGHT) Voice: Depart Cold</label>"


def patch(s, log):
    s, n = AUDIO_RE.subn("", s)
    log.append(f"R8-1 audio prefix removed: {n}")
    n = 0
    i = s.find(LAIR_HEAD)
    if i >= 0:
        j = s.find("</command>", i)
        k = s.rfind("/me 's chains groan; somewhere a pawl slips.", i, j + 10)
        if k >= 0 and s[k:j + 10] == LAIR_OLD_TAIL:
            body = s[i + len("<command>"):k]
            s = s[:i] + "<command>/me strains at his chains; somewhere a pawl slips." + body + "</command>" + s[j + 10:]
            n = 1
    log.append(f"R8-2 Lair /me first: {n}")
    n = s.count(SUMMON_OLD)
    s = s.replace(SUMMON_OLD, SUMMON_NEW)
    log.append(f"R8-3 Summon the Fallen player line removed: {n}")
    n = s.count(DEPART_OLD)
    s = s.replace(DEPART_OLD, DEPART_NEW)
    log.append(f"R8-4 Depart Cold relabelled: {n}")
    n = 0
    for name in IRIS_ONLY:
        k = s.find("<name>" + name + "</name>")
        if k < 0:
            continue
        a = s.rfind("<net.rptools.maptool.model.Token>", 0, k)
        b = s.find("</net.rptools.maptool.model.Token>", k)
        block = s[a:b]
        if TIER2_OLD in block:
            s = s[:a] + block.replace(TIER2_OLD, TIER2_NEW) + s[b:]
            n += 1
    log.append(f"R8-5 Iris-only tier-2 buttons replaced: {n}")
    return s


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    n0, bad0 = ref_check(s)
    log = []
    s2 = patch(s, log)
    n, bad = ref_check(s2)
    for line in log:
        print(line)
    if bad or n != n0:
        print(f"REFERENCE CHECK FAILED: before {n0}/{len(bad0)} after {n}/{len(bad)}; nothing written")
        sys.exit(1)
    write_cmpgn(src, dst, s2)
    ok, tail = inspect_check(dst)
    print(f"references: {n} (broken {len(bad)}); --check: {'PASS' if ok else 'FAIL'}")
    print(tail)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
