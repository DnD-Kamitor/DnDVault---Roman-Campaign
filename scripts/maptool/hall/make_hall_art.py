#!/usr/bin/env python3
"""Art for the Red Hall (S7 finale arena) and its overlays. Writes PNG/JPG to OUTDIR (never into the repo: the hall
background is a recoloured Dice Grimorium map, Patreon art; the overlays are own work, drawn here).

  python3 scripts/maptool/hall/make_hall_art.py OUTDIR ICONS_DIR   # git clone https://github.com/game-icons/icons

hall.jpg        3000x3000 = 30x30 cells of 100 px (Castle Core Room 2160 px, 72 px per cell, scaled 100/72)
chain_*.png     chain from a winch to the god (shown by the winch button Lock chain)
furrow.png      the ploughed ring round the god (plough path)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "Maptool/maps/dicegrimorium/CastleCoreRoom/Castle Core Room Public/CastleCoreRoomPublic.jpg"
N, C = 3000, 1500  # px, centre


def noise(n, cells, rng):
    a = rng.random((cells, cells)).astype("f4")
    return np.asarray(Image.fromarray(a).resize((n, n), Image.BICUBIC))


def fbm(n, rng, octaves=(6, 13, 27, 55, 110), fall=0.55):
    t, w, s = 0, 1.0, 0
    for o in octaves:
        t = t + w * noise(n, o, rng)
        s += w
        w *= fall
    return t / s


def hall(out):
    rng = np.random.default_rng(7)
    im = Image.open(SRC).convert("RGB").resize((N, N), Image.LANCZOS)
    a = np.asarray(im).astype("f4") / 255
    lum = a @ np.array([0.3, 0.55, 0.15], "f4")
    lum = np.clip(lum * 1.45, 0, 1)
    yy, xx = np.mgrid[0:N, 0:N].astype("f4")
    r = np.hypot(xx - C, yy - C) / 100  # cells from the centre
    stone = np.stack([lum * 0.98, lum * 0.80, lum * 1.12], -1)
    # living growth: thick near the god, breaking up towards the walls
    f = fbm(N, rng)
    fine = fbm(N, rng, (60, 130, 260), 0.6)
    cover = np.clip((f - 0.40 - 0.018 * (r - 4)) * 9, 0, 1) * (r < 13.2) * np.clip((13.2 - r) * 1.2, 0, 1)
    cover *= lum > 0.10
    red = np.stack([0.50 + 0.42 * fine, 0.03 + 0.10 * fine, 0.07 + 0.10 * fine], -1) * (0.45 + 1.1 * lum)[..., None]
    veins = np.clip(1 - np.abs(fbm(N, rng, (14, 30, 62)) - 0.5) * 38, 0, 1) * np.clip(1.25 - r / 13, 0, 1) * (lum > 0.08)
    m = (cover * 0.72)[..., None]
    img = stone * (1 - m) + red * m
    img += veins[..., None] * np.array([0.62, 0.05, 0.05], "f4")
    glow = np.exp(-(r / 5.2) ** 2)[..., None]
    img += glow * np.array([0.34, 0.05, 0.03], "f4") * (0.4 + lum[..., None])
    # the crystal in the middle of the source map becomes the crack the red light comes out of
    rw = r + (fbm(N, rng, (30, 70, 150)) - 0.5) * 1.3
    core = np.clip((2.35 - rw) * 2.2, 0, 1)
    hot = np.clip(1.0 - rw / 2.3, 0, 1) + 0.9 * (fine - 0.45) + 0.9 * np.clip(1 - np.abs(fbm(N, rng, (40, 90, 180)) - 0.5) * 22, 0, 1) * np.clip(1.3 - r / 2.3, 0, 1)
    corec = np.stack([np.clip(0.55 + 0.6 * hot, 0, 1), 0.10 + 0.45 * np.clip(hot - .45, 0, 1), 0.06 + 0.2 * np.clip(hot - .7, 0, 1)], -1)
    img = img * (1 - core[..., None]) + corec * core[..., None]
    o = Image.fromarray((np.clip(img, 0, 1) * 255).astype("u1"))
    # square grid, as on the other battle maps of the cult dungeon
    g = Image.new("RGBA", (N, N))
    d = ImageDraw.Draw(g)
    for k in range(0, N, 100):
        d.line([(k, 0), (k, N)], fill=(0, 0, 0, 70), width=2)
        d.line([(0, k), (N, k)], fill=(0, 0, 0, 70), width=2)
    o.paste(g, (0, 0), g)
    o.save(out / "hall.jpg", quality=88)


def chain(out, name, w, h, p0, p1):
    """Iron chain from p0 to p1 on a transparent w x h canvas (4x supersampled)."""
    s = 3
    im = Image.new("RGBA", (w * s, h * s))
    v = np.subtract(p1, p0)
    L = float(np.hypot(*v))
    n = int(L // 26)
    ang = float(np.degrees(np.arctan2(v[1], v[0])))
    for i in range(n + 1):
        c = np.add(p0, v * i / n) * s
        lw, lh = (36, 18) if i % 2 == 0 else (36, 8)
        k = Image.new("RGBA", (60 * s, 60 * s))
        d = ImageDraw.Draw(k)
        bx = [30 * s - lw * s // 2, 30 * s - lh * s // 2, 30 * s + lw * s // 2, 30 * s + lh * s // 2]
        d.rounded_rectangle(bx, lh * s // 2, outline=(18, 12, 12, 255), width=7 * s if lh > 10 else 5 * s)
        d.rounded_rectangle([bx[0] + s, bx[1] + s, bx[2] - s, bx[3] - s], lh * s // 2, outline=(214, 170, 92, 255), width=3 * s)
        k = k.rotate(-ang, resample=Image.BICUBIC)
        im.alpha_composite(k, (max(0, int(c[0] - 30 * s)), max(0, int(c[1] - 30 * s))))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (0, 0), im.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(5 * s))
    sh.alpha_composite(im)
    sh.resize((w, h), Image.LANCZOS).save(out / f"{name}.png")


def furrow(out, cells=12, rad=4.8):
    """Ring of turned earth; open at the north (the door, where Romulus lifted the plough)."""
    n = cells * 100
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:n, 0:n].astype("f4")
    dx, dy = xx - n / 2, yy - n / 2
    r = np.hypot(dx, dy) / 100 + (fbm(n, rng, (9, 22, 50)) - 0.5) * 0.5
    fine = fbm(n, rng, (70, 150, 300), 0.7)
    d = np.abs(r - rad)
    alpha = np.clip((0.62 - d) * 5, 0, 1)
    gap = (np.abs(dx) < 105) & (dy < 0)
    alpha[gap] = 0
    groove = np.clip(1 - d / 0.16, 0, 1)
    base = (0.34 + 0.5 * (fine - 0.5) * 1.6)[..., None] * np.array([1.0, 0.72, 0.46], "f4") * 0.80
    rgb = np.clip(base * (1 - 0.62 * groove[..., None]), 0, 1)
    o = np.dstack([rgb, alpha])
    Image.fromarray((o * 255).astype("u1"), "RGBA").save(out / "furrow.png")


def medallion(out, name, icon, ring="#c9a24a", fg="#f0dfb4", bg="#241512", n=200):
    """Round marker: a game-icons.net icon (CC BY 3.0) in a ring. ICONS = clone of github.com/game-icons/icons."""
    import io
    import re
    import subprocess
    svg = (ICONS / icon).read_text()
    svg = re.sub(r'<path d="M0 0h512v512H0z"[^>]*/>', "", svg).replace('fill="#fff"', f'fill="{fg}"')
    png = subprocess.run(["rsvg-convert", "-w", "400", "-h", "400"], input=svg.encode(), capture_output=True, check=True).stdout
    g = Image.open(io.BytesIO(png)).convert("RGBA").resize((int(n * 2 * .60),) * 2, Image.LANCZOS)
    im = Image.new("RGBA", (n * 2, n * 2))
    d = ImageDraw.Draw(im)
    d.ellipse([6, 6, n * 2 - 6, n * 2 - 6], fill=(10, 6, 6, 255))
    d.ellipse([14, 14, n * 2 - 14, n * 2 - 14], fill=ring)
    d.ellipse([36, 36, n * 2 - 36, n * 2 - 36], fill=bg)
    im.alpha_composite(g, ((n * 2 - g.width) // 2,) * 2)
    im.resize((n, n), Image.LANCZOS).save(out / f"{name}.png")


def hearth(out, n=400):
    """Warm glow with smoke (two fires burn where ten should be)."""
    rng = np.random.default_rng(11)
    yy, xx = np.mgrid[0:n, 0:n].astype("f4")
    r = np.hypot(xx - n / 2, yy - n / 2) / (n / 2)
    f = fbm(n, rng, (5, 11, 23, 47))
    glow = np.clip(1 - r, 0, 1) ** 2
    smoke = np.clip((f - 0.42) * 4, 0, 1) * np.clip(1.05 - r, 0, 1)
    a = np.clip(glow * 0.75 + smoke * 0.45, 0, 0.85)
    w = (glow / (glow + smoke * 0.7 + 1e-3))[..., None]
    rgb = w * np.array([1.0, 0.62, 0.22]) + (1 - w) * np.array([0.72, 0.70, 0.68])
    Image.fromarray((np.dstack([rgb, a]).clip(0, 1) * 255).astype("u1"), "RGBA").save(out / "hearth.png")


MEDALS = {  # name: (icon, ring colour). Gold = solid and real, pale blue = spectral loot, green = village
    "anvil": ("lorc/anvil.svg", "#d9a032"), "ploughshare": ("delapouite/plow.svg", "#d9a032"), "seat": ("lorc/stone-throne.svg", "#d9a032"),
    "grain": ("delapouite/grain-bundle.svg", "#8fb0c9"), "smithy": ("lorc/spear-hook.svg", "#8fb0c9"), "halfwall": ("delapouite/brick-wall.svg", "#8fb0c9"),
    "ancilia": ("willdabeast/round-shield.svg", "#8fb0c9"), "shewolf": ("lorc/wolf-head.svg", "#8fb0c9"), "woodpecker": ("lorc/feather.svg", "#8fb0c9"),
    "termini": ("delapouite/menhir.svg", "#8fb0c9"), "suove": ("lorc/bull.svg", "#8fb0c9"), "floor": ("lorc/bleeding-heart.svg", "#b02a2a"),
    "quern": ("lorc/stone-block.svg", "#7f9a5a"), "post": ("delapouite/viking-longhouse.svg", "#7f9a5a"), "whetstone": ("lorc/sacrificial-dagger.svg", "#7f9a5a"),
    "lots": ("lorc/rune-stone.svg", "#7f9a5a"), "racks": ("lorc/spears.svg", "#7f9a5a"), "bowls": ("lorc/cauldron.svg", "#7f9a5a"), "bear": ("lorc/wolf-head.svg", "#7f9a5a"),
}
ICONS = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/nonexistent")

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    hall(out)
    # winch centres are 4 cells from the god on both axes: canvas 400x400, winch corner -> god corner
    chain(out, "chain_NW", 400, 400, (45, 45), (355, 355))
    chain(out, "chain_SE", 400, 400, (355, 355), (45, 45))
    chain(out, "chain_NE", 400, 400, (355, 45), (45, 355))
    chain(out, "chain_SW", 400, 400, (45, 355), (355, 45))
    furrow(out)
    hearth(out)
    for k, (icon, ring) in MEDALS.items():
        medallion(out, k, icon, ring)
