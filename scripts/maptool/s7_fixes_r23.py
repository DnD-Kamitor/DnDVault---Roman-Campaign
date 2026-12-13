#!/usr/bin/env python3
"""Round 23: move the 11 door patches from round 20 onto the doors (GM, 13 Dec: 'STILL doors!').

  python3 scripts/maptool/s7_fixes_r23.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

Round 20 placed the patches at render coordinates; MapTool draws the BloodOmenss map image shifted by the map token's
anchor (75, 39), so every patch sat beside its door. This moves each patch by that anchor, only if it is still at the
old position (idempotent). s7_fixes_r20.py now applies the anchor itself, so fresh builds do not need this round.
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s7_fixes_r20 as R20  # noqa: E402


def patch(s, log, B):
    z = B.Zone(s, "BloodOmenss")
    bg = [t for t in B.tokens_in(z.x) if t[2].startswith(R20.MAP_TOKEN)][0]
    t = z.x[bg[0]:bg[1]]
    ax = int(float(re.search(r"<anchorX>([^<]*)</anchorX>", t).group(1)))
    ay = int(float(re.search(r"<anchorY>([^<]*)</anchorY>", t).group(1)))
    moved = 0
    for i, (x, y, w, h) in enumerate(R20.DOORS):
        ox, oy = x - R20.M, y - R20.M
        st, en, _, _ = z.tok(f"Door patch {i + 1}")
        tx = z.x[st:en]
        if f"<x>{ox}</x>" not in tx or f"<y>{oy}</y>" not in tx:
            continue
        tx = tx.replace(f"<x>{ox}</x>", f"<x>{ox + ax}</x>", 1).replace(f"<y>{oy}</y>", f"<y>{oy + ay}</y>", 1)
        z.x = z.x[:st] + tx + z.x[en:]
        moved += 1
    log.append(f"R23 door patches moved by map anchor ({ax}, {ay}): {moved}")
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
    tmp = dst.with_name(dst.name + ".r23tmp")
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
