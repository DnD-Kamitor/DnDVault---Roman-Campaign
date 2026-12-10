#!/usr/bin/env python3
"""Render one map of a MapTool campaign to a PNG WITHOUT MapTool (read-only, offline).

  python3 scripts/maptool/cmpgn_render.py Maptool/campaigns/5e/3nov.cmpgn --map BloodOmenss --out /tmp/blood.png

What you get: the background-layer images where MapTool would draw them, object/token images,
MapTool's grid drawn from the map's own grid size and offset (yellow), cell numbers every 5 cells,
VBL in cyan, MBL in magenta, GM-layer tokens outlined red, tokens hidden from players outlined
orange. If the printed grid inside a battle-map image does not line up with the yellow MapTool
grid, tokens will not sit in the squares the players see.

The PNG contains third-party map art (Dice Grimorium etc.): write it to /tmp, never into the repo.
Rotation/flip of tokens and lighting/fog are not drawn.
"""
import argparse
import io
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cmpgn_lib import Campaign  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
LAYER_ORDER = {"BACKGROUND": 0, "OBJECT": 1, "GM": 2, "TOKEN": 3}


def curve_segments(area_el, xs=None):
    """Edges of a serialized java.awt.geom.Area. Area stores only y-monotone edges
    (sun.awt.geom.Order1/2/3; curves approximated by their chords); horizontal edges are
    implicit, so the shape must be filled by scanline, not drawn as lines."""
    segs = []
    if area_el is None or area_el.find("curves") is None:
        return segs
    for c in area_el.find("curves"):
        if xs is not None:
            c = xs.deref(c)
        if c is None or c.tag.endswith("Order0"):
            continue
        v = {f.tag: float(f.text) for f in c if f.text and re.match(r"^c?[xy]\d+$", f.tag)}
        if "x0" in v and "x1" in v:
            segs.append((v["x0"], v["y0"], v["x1"], v["y1"]))
    return segs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmpgn")
    ap.add_argument("--map", required=True, help="map (zone) name, exact or substring")
    ap.add_argument("--out", required=True)
    ap.add_argument("--cell", type=int, default=24, help="output pixels per grid cell (default 24)")
    ap.add_argument("--bbox", help="col0,row0,col1,row1 in MapTool cells (default: all background images)")
    a = ap.parse_args()

    camp = Campaign(a.cmpgn)
    zones = camp.zones()
    infos = [camp.zone_info(z) for z in zones]
    idx = next((i for i, z in enumerate(infos) if z["name"] == a.map), None)
    if idx is None:
        idx = next((i for i, z in enumerate(infos) if a.map.lower() in z["name"].lower()), None)
    if idx is None:
        sys.exit(f"map {a.map!r} not found; maps: {[z['name'] for z in infos]}")
    z, zel = infos[idx], zones[idx]
    g = z["grid"]
    size, ox, oy = g["size"], g["offset"][0], g["offset"][1]

    def tok_box(t):
        if t["size"] == "free":
            w, h = t["px_wh"]
        else:
            w, h = t["cells_wh"][0] * size, t["cells_wh"][1] * size
        return t["x_px"], t["y_px"], t["x_px"] + w, t["y_px"] + h

    if a.bbox:
        c0, r0, c1, r1 = (int(v) for v in a.bbox.split(","))
        X0, Y0, X1, Y1 = c0 * size + ox, r0 * size + oy, (c1 + 1) * size + ox, (r1 + 1) * size + oy
    else:
        boxes = [tok_box(t) for t in z["backgrounds"]] or [tok_box(t) for t in z["tokens"]]
        if not boxes:
            sys.exit("map has no tokens or images to frame; pass --bbox")
        X0, Y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
        X1, Y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    k = a.cell / size  # output px per MapTool px
    W, H = int((X1 - X0) * k) + 1, int((Y1 - Y0) * k) + 1
    if W * H > 60_000_000:
        sys.exit(f"output would be {W}x{H}; use --bbox or a smaller --cell")
    img = Image.new("RGB", (W, H), (60, 60, 60))
    draw = ImageDraw.Draw(img)

    def P(x, y):
        return (x - X0) * k, (y - Y0) * k

    cache = {}
    for t in sorted(z["tokens"], key=lambda t: LAYER_ORDER.get(t["layer"], 3)):
        x0, y0, x1, y1 = tok_box(t)
        if x1 < X0 or y1 < Y0 or x0 > X1 or y0 > Y1:
            continue
        p0, p1 = P(x0, y0), P(x1, y1)
        tw, th = max(1, int(p1[0] - p0[0])), max(1, int(p1[1] - p0[1]))
        md5 = t["images"][0] if t["images"] else None
        a_ = camp.assets.get(md5) if md5 else None
        pasted = False
        if a_ and a_.get("ok"):
            try:
                if md5 not in cache:
                    cache[md5] = Image.open(io.BytesIO(camp.zip.read(f"assets/{md5}.{a_['extension']}"))).convert("RGBA")
                src = cache[md5].copy()
                src.thumbnail((max(tw, 1) * 2, max(th, 1) * 2))
                im = src.resize((tw, th))
                img.paste(im, (int(p0[0]), int(p0[1])), im)
                pasted = True
            except Exception:  # unreadable image data: draw a placeholder below
                pass
        if not pasted:
            draw.rectangle([p0, p1], outline=(255, 0, 0), width=2)
            draw.line([p0, p1], fill=(255, 0, 0), width=2)
        if t["layer"] == "GM":
            draw.rectangle([p0, p1], outline=(230, 30, 30), width=2)
        elif not t["visible_to_players"] and t["layer"] != "BACKGROUND":
            draw.rectangle([p0, p1], outline=(255, 150, 0), width=2)
        if t["layer"] in ("TOKEN", "GM") and a.cell >= 16:
            draw.text((p0[0] + 1, p1[1] - 10), t["name"][:14], fill=(255, 255, 255))

    # MapTool's own grid, from the zone settings
    c_start = int((X0 - ox) // size)
    r_start = int((Y0 - oy) // size)
    col = c_start
    while col * size + ox <= X1:
        x = P(col * size + ox, 0)[0]
        draw.line([(x, 0), (x, H)], fill=(255, 220, 0) if col % 5 else (255, 120, 0), width=1)
        if col % 5 == 0:
            draw.text((x + 2, 2), str(col), fill=(255, 220, 0))
        col += 1
    row = r_start
    while row * size + oy <= Y1:
        y = P(0, row * size + oy)[1]
        draw.line([(0, y), (W, y)], fill=(255, 220, 0) if row % 5 else (255, 120, 0), width=1)
        if row % 5 == 0:
            draw.text((2, y + 2), str(row), fill=(255, 220, 0))
        row += 1
    # VBL / MBL: even-odd scanline fill of the Area edges, as a translucent overlay
    for field, colour in (("topologyTerrain", (255, 0, 255, 90)), ("topology", (0, 255, 255, 110))):
        edges = [(P(x0, y0), P(x1, y1)) for x0, y0, x1, y1 in curve_segments(zel.find(field), camp.xs)]
        if not edges:
            continue
        over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(over)
        for yy in range(H):
            yc = yy + 0.5
            xs = []
            for (ax, ay), (bx, by) in edges:
                if ay == by:
                    continue
                if (ay <= yc < by) or (by <= yc < ay):
                    xs.append(ax + (yc - ay) * (bx - ax) / (by - ay))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                od.line([(xs[i], yy), (xs[i + 1], yy)], fill=colour)
        img.paste(over, (0, 0), over)
    img.save(a.out)
    print(f"rendered {z['name']!r}: MapTool px [{X0:.0f},{Y0:.0f}]-[{X1:.0f},{Y1:.0f}] "
          f"= cells {int((X0 - ox) // size)},{int((Y0 - oy) // size)} to {int((X1 - ox) // size)},"
          f"{int((Y1 - oy) // size)}; grid {size}px offset ({ox},{oy}); output {W}x{H} -> {a.out}")


if __name__ == "__main__":
    main()
