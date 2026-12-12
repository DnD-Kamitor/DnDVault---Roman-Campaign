#!/usr/bin/env python3
"""Round 17 fixes: GM walkthrough in MapTool, 12 Dec 2026 (evening).

  python3 scripts/maptool/s7_fixes_r17.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

  R17-1  Player Notes of every S7_Obj_* token re-synced from gm_tools/s7_kamers_ontwerp.md (*Notes (spelers, EN)*);
         the GM found them too thin, the design doc now has the fuller text.
  R17-2  Iris is absent on Sunday: every token named "Iris" goes to the GM layer and is hidden (undo: Edit token,
         layer Token, Visible). The portal no longer moves her (s7_ritual.PCS).
  R17-3  The lore add-on library (GM ritual panel) is rebuilt from s7_ritual.py: sabotage I = the pump (-1 Tension,
         counted with H+M, max -2), step 3 = doorkeeper's post then anvil or plough, no Iris gift.

Idempotent: a second run changes nothing in content.xml (the library is rebuilt each time, same bytes).
"""
import html
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def patch(s, log, B):
    import s7_objects
    import s7_fixes_r18
    notes = {o["name"]: o["notes"] for o in s7_objects.parse() if o["notes"]}
    notes.update({s7_fixes_r18.NAMES[k]: v for k, v in list(notes.items()) if k in s7_fixes_r18.NAMES})  # renamed (r18)
    n_notes = n_iris = 0
    for zn in B.zone_names(s):
        z = B.Zone(s, zn)
        for st, en, nm, ind in reversed(B.tokens_in(z.x)):
            t0 = z.x[st:en]
            t = t0
            if nm in notes:
                new = B.xml_esc(notes[nm])
                m = re.search(r"<notes>(.*?)</notes>", t, re.S)
                if m and html.unescape(m.group(1)) != notes[nm]:
                    t = t[:m.start(1)] + new + t[m.end(1):]
                    n_notes += 1
            elif nm == "Iris":
                t = re.sub(r"<layer>TOKEN</layer>", "<layer>GM</layer>", t, count=1)
                t = re.sub(r"<isVisible>true</isVisible>", "<isVisible>false</isVisible>", t, count=1)
                if t != t0:
                    n_iris += 1
            if t != t0:
                z.x = z.x[:st] + t + z.x[en:]
        s = z.put(s)
    log.append(f"R17-1 object player notes updated: {n_notes} (of {len(notes)} in the design doc)")
    log.append(f"R17-2 Iris tokens to GM layer, hidden: {n_iris}")
    return s


def library(B, log):
    import hashlib
    import json
    lib, data = B.lore_mtlib()
    md5 = hashlib.md5(data).hexdigest()
    B.extra_files["libraries/libraries.json"] = json.dumps({"libraries": [{"details": lib, "md5Hash": md5}]}, indent=1).encode()
    B.extra_files[f"libraries/assets/{md5}"] = data
    log.append(f"R17-3 lore add-on rebuilt from s7_ritual.py, md5 {md5}")


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    n0, bad0 = B.ref_check(s)
    log = []
    s2 = patch(s, log, B)
    library(B, log)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad or n != n0:
        print(f"REFERENCE CHECK FAILED: before {n0}/{len(bad0)} after {n}/{len(bad)}; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r17tmp")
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
