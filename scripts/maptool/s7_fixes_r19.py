#!/usr/bin/env python3
"""Round 19: GM notes in one language (GM, 12 Dec: 'I see Dutch and English through each other').

  python3 scripts/maptool/s7_fixes_r19.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

Replaces the GM Notes of 72 tokens with the English text in s7_gmnotes_en.json (keyed by map + token name; object
tokens renamed in round 18 are matched by their new name too). Only applies when the token still has the exact Dutch
text ("nl"), so a GM edit made in MapTool is never overwritten. Idempotent.
"""
import html
import json
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def patch(s, log, B):
    import s7_fixes_r18
    data = json.loads((HERE / "s7_gmnotes_en.json").read_text(encoding="utf-8"))
    tr = {}
    for d in data:
        tr[(d["map"], d["name"])] = d
        if d["name"] in s7_fixes_r18.NAMES:
            tr[(d["map"], s7_fixes_r18.NAMES[d["name"]])] = d
    n = skipped = 0
    for zn in B.zone_names(s):
        z = B.Zone(s, zn)
        for st, en, nm, ind in reversed(B.tokens_in(z.x)):
            d = tr.get((zn, nm))
            if not d:
                continue
            t = z.x[st:en]
            m = re.search(r"<gmNotes>(.*?)</gmNotes>", t, re.S)
            if not m:
                continue
            cur = html.unescape(m.group(1))
            if cur == d["en"]:
                continue
            if cur != d["nl"]:
                skipped += 1
                log.append(f"R19 skipped (text changed since export): {zn} / {nm}")
                continue
            t = t[:m.start(1)] + B.xml_esc(d["en"]) + t[m.end(1):]
            z.x = z.x[:st] + t + z.x[en:]
            n += 1
        s = z.put(s)
    log.append(f"R19 GM notes to English: {n} (skipped {skipped})")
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
    tmp = dst.with_name(dst.name + ".r19tmp")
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
