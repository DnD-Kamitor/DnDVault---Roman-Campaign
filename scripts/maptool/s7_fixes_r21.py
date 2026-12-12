#!/usr/bin/env python3
"""Round 21: the war god's token image in F (GM, 12 Dec: the marble bust 'is not a good figure'; GM picked Knight 11).

  python3 scripts/maptool/s7_fixes_r21.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

Replaces the image (and portrait, if set) of token "Mars" on BloodOmenss with Maptool/tokens/dnd5e-art/Knight/Knight (11).webp
(dark spiked armour). Stats, macros and position stay. Idempotent.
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
ART = HERE.parents[1] / "Maptool/tokens/dnd5e-art/Knight/Knight (11).webp"


def patch(s, log, B):
    b = io.BytesIO()
    Image.open(ART).convert("RGBA").save(b, "PNG")
    png = b.getvalue()
    md5 = hashlib.md5(png).hexdigest()
    z = B.Zone(s, "BloodOmenss")
    st, en, _, ind = z.tok("Mars")
    t = z.x[st:en]
    if md5 in t:
        log.append("R21 Mars image already set")
        return s
    B.new_assets[md5] = ((f"<net.rptools.maptool.model.Asset>\n  <id>\n    <id>{md5}</id>\n  </id>\n"
                          f"  <name>mars_war_god_knight</name>\n  <extension>png</extension>\n"
                          f"  <type>IMAGE</type>\n</net.rptools.maptool.model.Asset>\n"), "png", png)
    t2 = re.sub(r"(<imageAssetMap>.*?<id>)\w+(</id>)", lambda m: m.group(1) + md5 + m.group(2), t, count=1, flags=re.S)
    t2 = re.sub(r"(<portraitImage>\s*<id>)\w+(</id>)", lambda m: m.group(1) + md5 + m.group(2), t2, count=1)
    z.x = z.x[:st] + t2 + z.x[en:]
    log.append(f"R21 Mars image -> Knight (11), asset {md5}")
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
    tmp = dst.with_name(dst.name + ".r21tmp")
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
