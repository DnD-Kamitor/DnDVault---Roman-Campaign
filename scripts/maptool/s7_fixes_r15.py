#!/usr/bin/env python3
"""Round 15 fix (final check, 13 dec 2026). See gm_tools/s7_controlerondes.md row 15 and s7_START_HIER.md.

Problem: when players connect close together (about 0.5-1 s apart), the last one often got
"An unexpected error has occurred ... NullPointerException ... "zone" is null".

Root cause (MapTool 1.18.8 core race, triggered by this save):
  MapToolServer.addRemoteConnection() first adds the new client to the broadcast router
  (installConnection) and only afterwards serialises and sends the campaign (SetCampaignMsg).
  Any token-property update broadcast in that gap reaches a client that still has the empty
  default campaign; ClientMessageHandler (line 413, UpdateTokenPropertyMsg) does not check for
  a missing zone -> NullPointerException window.
  The save fired such updates on every connect: the onCampaignLoad macros of the third-party
  lib tokens (Simple5eHelp, ActionPads, Slide, MonsterMaker, Bootup, DiceOverlay) run on EVERY
  client that loads the campaign and each wrote its settings back with setLibProperty, even
  when nothing changed. Lib:Bootup re-runs Slide and ActionPads a second later (bootLibs).
  Lib:DiceOverlay also told the GM to re-run its own onCampaignLoad for every joining player,
  so the GM wrote two more lib properties per join.

Fix (only inside those onCampaignLoad macros; idempotent, a second run changes nothing):
  R15-1  Simple5eHelp, ActionPads, Slide, MonsterMaker, Bootup: settings write only on the GM
         client (the GM loads before any player joins). Players read the same values.
  R15-2  DiceOverlay: no more "GM, re-run your onCampaignLoad" per joining player; the per-player
         Lib token is only written when it has no LibDiceOverlay property yet (first ever connect
         of a new player name). DOroll recomputes the dice field size at every roll anyway.

  python3 scripts/maptool/s7_fixes_r15.py IN.cmpgn OUT.cmpgn      # MapTool must be closed
Also build step 13 of build_s7_finale.py.
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

GM_ONLY = {  # lib token -> (old line, new line) in its onCampaignLoad macro
    "Lib:Simple5eHelp": ('[h: setLibProperty("libSettings",json.set(vLibJSON,"ThemeBG",vThemeBG,"ThemeFG",vThemeFG))]',
                         '[h, if(isGM()): setLibProperty("libSettings",json.set(vLibJSON,"ThemeBG",vThemeBG,"ThemeFG",vThemeFG))]'),
    "Lib:ActionPads": ('[h: setLibProperty(thisProp,libJSON,this)]', '[h, if(isGM()): setLibProperty(thisProp,libJSON,this)]'),
    "Lib:Slide": ('[h: setLibProperty(thisProp,libJSON,this)]', '[h, if(isGM()): setLibProperty(thisProp,libJSON,this)]'),
    "Lib:MonsterMaker": ('[h: setLibProperty(thisProp,libJSON,this)]', '[h, if(isGM()): setLibProperty(thisProp,libJSON,this)]'),
    "Lib:Bootup": ('[h: setLibProperty(thisProp,libJSON,this)]', '[h, if(isGM()): setLibProperty(thisProp,libJSON,this)]'),
}
DICE = [  # Lib:DiceOverlay onCampaignLoad
    ('[h, if(!hasProperty(thisProp,tokID,tokMap)),CODE:{',
     '[h: hadDOprop = hasProperty(thisProp,tokID,tokMap)]\n[h, if(!hasProperty(thisProp,tokID,tokMap)),CODE:{'),
    ('[h: execLink(deferLink,1,gmToken)]',
     "[h: 'R15: no GM re-run per joining player (its lib writes raced with other connects). Was: execLink(deferLink,1,gmToken)']"),
    ('[h: setLibProperty(thisProp,tokJSON,tokName)]',
     '[h, if(isGM() || !hadDOprop): setLibProperty(thisProp,tokJSON,tokName)]'),
]


def _xml(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;").replace('"', "&quot;")


def _load_macro_spans(s, lib):
    """(start, end) of the <command> text of every onCampaignLoad macro on the lib token(s) named lib."""
    out, k = [], 0
    while True:
        k = s.find("<name>" + lib + "</name>", k)
        if k < 0:
            return out
        a = s.rfind("<net.rptools.maptool.model.Token>", 0, k)
        b = s.find("</net.rptools.maptool.model.Token>", k)
        j = a
        while True:
            j = s.find("<label>onCampaignLoad</label>", j, b)
            if j < 0:
                break
            c0 = s.rfind("<command>", a, j) + len("<command>")
            c1 = s.find("</command>", c0)
            out.append((c0, c1))
            j += 1
        k = b


def _replace_in(s, lib, pairs, log, tag):
    spans = _load_macro_spans(s, lib)
    if len(spans) != 1:
        raise SystemExit(f"{tag} {lib}: {len(spans)} onCampaignLoad macros, expected 1")
    c0, c1 = spans[0]
    cmd = s[c0:c1]
    done = 0
    for old, new in pairs:
        xo, xn = _xml(old), _xml(new)
        if xn in cmd:
            continue  # already patched
        n = cmd.count(xo)
        if n != 1:
            raise SystemExit(f"{tag} {lib}: pattern found {n}x: {old[:60]}")
        cmd = cmd.replace(xo, xn)
        done += 1
    log.append(f"{tag} {lib}: {done} line(s) changed (of {len(pairs)})")
    return s[:c0] + cmd + s[c1:]


def patch(s, log, B=None):
    for lib, pair in GM_ONLY.items():
        s = _replace_in(s, lib, [pair], log, "R15-1")
    s = _replace_in(s, "Lib:DiceOverlay", DICE, log, "R15-2")
    return s


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    n0, bad0 = B.ref_check(s)
    log = []
    s2 = patch(s, log, B)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad or n != n0:
        print(f"REFERENCE CHECK FAILED: before {n0}/{len(bad0)} after {n}/{len(bad)}; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r15tmp")
    B.write_cmpgn(src, tmp, s2)
    ok, tail = B.inspect_check(tmp)
    print(f"references: {n} (broken {len(bad)}); --check: {'PASS' if ok else 'FAIL'}")
    print(tail)
    if not ok:
        tmp.unlink()
        sys.exit(1)
    tmp.replace(dst)   # atomic: temp file then rename


if __name__ == "__main__":
    main()
