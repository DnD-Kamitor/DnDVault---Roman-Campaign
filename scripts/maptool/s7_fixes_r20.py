#!/usr/bin/env python3
"""Round 20: the brown doors painted into the BloodOmenss map image are covered (GM, 12 Dec: 'the doors are still there').

  python3 scripts/maptool/s7_fixes_r20.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

The doors are part of the third-party map image, so they cannot be deleted. Each of the 11 door leaves gets a small
patch token on the Object layer (visible, not snapping): a crop of the same map image taken from the floor right next to
the door (chosen automatically as the side with the least wall and door colour), so the opening reads as an open passage.
The patches are cut at build time from the map asset inside the save (no map pixels are stored in this repo); positions
are in DOORS below (render px, 5 px margin); tokens are placed shifted by the map token's anchor
(75, 39), because MapTool draws the map image shifted by its anchor and cmpgn_render.py does not. Append-only, so XStream links stay valid. Idempotent (skips if present).
"""
import io
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

MAP_TOKEN = "Blood-Cult-Dungeon"
# door leaf rectangles in MapTool px (x, y, w, h), found by colour on a render and checked by eye (12 Dec)
DOORS = [(1986, 1322, 82, 21), (1720, 1387, 21, 80), (1588, 1523, 82, 21), (1718, 1790, 19, 82), (1389, 1920, 82, 21),
         (1372, 2381, 20, 82), (1919, 3179, 19, 81), (1878, 3649, 98, 27), (2117, 393, 23, 87), (1390, 3358, 78, 21),
         (925, 1780, 22, 88)]
M = 5


def _score(p):
    a = np.asarray(p.convert("RGB")).astype(int)
    lum = a.mean(2)
    red = (a[..., 0] - a[..., 2] > 40) & (a[..., 0] > 110) & (a[..., 1] < 80)
    return (lum > 140).mean() + 2 * red.mean()


def patches(bg, ox, oy, sx, sy):
    out = []
    for i, (x, y, w, h) in enumerate(DOORS):
        mx, my, mw, mh = x - M, y - M, w + 2 * M, h + 2 * M
        ix, iy, iw, ih = (mx - ox) / sx, (my - oy) / sy, mw / sx, mh / sy
        box = tuple(int(round(v)) for v in (ix, iy, ix + iw, iy + ih))
        vert = h > w
        best = None
        for sgn in (-1, 1):
            for extra in (4, 12, 24):
                d = int(round((iw if vert else ih) + extra))
                sb = (box[0] + sgn * d, box[1], box[2] + sgn * d, box[3]) if vert else (box[0], box[1] + sgn * d, box[2], box[3] + sgn * d)
                p = bg.crop(sb)
                sc = _score(p)
                if best is None or sc < best[0]:
                    best = (sc, p)
        img = best[1].convert("RGB").resize((mw, mh), Image.LANCZOS)
        b = io.BytesIO()
        img.save(b, "PNG")
        out.append((i, mx, my, mw, mh, b.getvalue()))
    return out


def patch(s, log, B, src_zip):
    z = B.Zone(s, "BloodOmenss")
    if "<name>Door patch 1</name>" in z.x:
        log.append("R20 door patches already present")
        return s
    bgt = [t for t in B.tokens_in(z.x) if t[2].startswith(MAP_TOKEN)]
    t = z.x[bgt[0][0]:bgt[0][1]]
    md5 = re.search(r"<imageAssetMap>.*?<id>(\w+)</id>", t, re.S).group(1)
    f = lambda k: float(re.search(rf"<{k}>([^<]*)</{k}>", t).group(1))
    zf = zipfile.ZipFile(src_zip)
    name = [n for n in zf.namelist() if n.startswith(f"assets/{md5}.")][0]
    bg = Image.open(io.BytesIO(zf.read(name)))
    entries = []
    ax, ay = int(f("anchorX")), int(f("anchorY"))  # MapTool draws the map image shifted by its anchor
    for i, mx, my, mw, mh, png in patches(bg, f("x"), f("y"), f("scaleX"), f("scaleY")):
        e = B.plain_token(f"Door patch {i + 1}", png, f"s7_door_patch_{i + 1}", mx + ax, my + ay, "OBJECT", True, "",
                          "Covers a door painted into the map image (GM removed the doors, 12 Dec). Do not delete.", size=mw)
        e = re.sub(r"<height>\d+</height>", f"<height>{mh}</height>", e, count=1)
        e = re.sub(r"<isoHeight>\d+</isoHeight>", f"<isoHeight>{mh}</isoHeight>", e, count=1)
        entries.append(e)
    B.append_tokens(z, entries)
    log.append(f"R20 door patches added on the Object layer: {len(entries)}")
    return z.put(s)


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    log = []
    s2 = patch(s, log, B, src)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad:
        print(f"REFERENCE CHECK FAILED: {len(bad)} broken; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r20tmp")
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
