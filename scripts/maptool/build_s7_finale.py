#!/usr/bin/env python3
"""Build Maptool/campaigns/5e/s7_finale.cmpgn (session 7 finale) from 3nov.cmpgn, phase 2a (structure).

  python3 scripts/maptool/build_s7_finale.py                       # all steps
  python3 scripts/maptool/build_s7_finale.py --work /tmp/x --steps 1,2
  python3 scripts/maptool/build_s7_finale.py --fresh --dst /tmp/x/s7.cmpgn --work /tmp/x   # scratch rebuild, real save untouched
  Steps 11, 12 and 13 are s7_fixes_r8.py, s7_fixes_r13.py and s7_fixes_r15.py (QA rounds 8/10, 13 and 15), so --fresh reproduces the played save.

MapTool must be CLOSED for s7_finale.cmpgn (it is rewritten). 3nov.cmpgn / 15nov.cmpgn are only read.
Every step: back up the current s7_finale.cmpgn to <work>/s7_finale.step<N-1>.cmpgn, write the new file,
run cmpgn_inspect --check (0 MISSING / 0 BROKEN) and an XStream reference check (every `reference=`
must still resolve to an element of the same type). If a check fails, the backup is restored and the
build stops (rollback).

What it changes (see gm_tools/s7_build_log.md for the why):
  step 1  BloodOmenss walls: an opening in VBL *and* MBL at every door spot (D1-D11 + outer door A),
          because the GM removed the doors. Done with java.awt.geom.Area.subtract (the same class
          MapTool stores VBL in, serialized with MapTool's own XStream jar): scripts/maptool/java/AreaTool.java.
          Fog of war ON, exposed area = room K only (vision type unchanged: OFF, GM exposes rooms).
  step 2  BloodOmenss tokens: door ActionPads to GM layer + hidden (AP10 loses its token VBL);
          6 zombies parked hidden east of the map; Janus moved to the J->F door, GM layer, hidden;
          new GM-layer tokens appended from Maptool/maps/campaign/FINAL_Sessions_6_7/*.rptok
          (Vercingetorix Bound + 4 skeletons in J, 2 chieftain wraiths in K, yochlol in I,
          Mars Large + glabrezu Large in F) and 4 chain winches on the Object layer at F's pillars.
  step 3  Fort Vindula, South Grove: golems 3 and 4 kept (Large, GM layer, hidden, HP 178),
          golems 0/1/2/5 parked hidden; Thusnelda 1 to the stone ring (GM, hidden); bone nagas Large +
          GM + hidden; Myling stats = final_statblocks (AC 11, HP 13, CR 1/2).
  step 4  PCs: "Tanis bint Abdmelqart" -> "Tanit bint Abdmelqart"; Ursula HP back to MaxHP.
          Level NOT changed (players level up themselves); owner NOT changed (MapTool login names unknown).

Tokens are never deleted or reordered (XStream stores links as positional paths such as
tokenMap/entry[7]; other maps point into this map). New tokens are only appended.
"""
import argparse
import base64
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
sys.path.insert(0, str(HERE))
from cmpgn_lib import XS  # noqa: E402

CAMP = BASE / "Maptool/campaigns/5e"
SRC = CAMP / "3nov.cmpgn"
DST = CAMP / "s7_finale.cmpgn"
RPTOK = BASE / "Maptool/maps/campaign/FINAL_Sessions_6_7"
JAVA = "/usr/lib/jvm/temurin-21-jdk/bin/java"
JAVAC = "/usr/lib/jvm/temurin-21-jdk/bin/javac"
JARS = ["/opt/maptool/lib/app/xstream-1.4.21.jar", "/opt/maptool/lib/app/xmlpull-1.1.3.1.jar",
        "/opt/maptool/lib/app/mxparser-1.2.2.jar"]
LARGE = "fwABAdBlFSoGAAAAKgABAA=="  # MapTool SquareGrid footprint "Large" (2x2)

# Door spots on BloodOmenss: top-left of each Door ActionPad token (111x102 px). D11 has no pad:
# its spot is the drawn door (16.5, 33.9) converted to MapTool px (see s7_audit_maptool.md §1).
DOORS = {"D1": (2147, 425), "D2": (2049, 1323), "D3": (1752, 1417), "D4": (1644, 1519),
         "D6": (1747, 1811), "D7 J-F": (1445, 1919), "D8 G-F": (1403, 2406),
         "D9": (1947, 3201), "D10": (1448, 3352), "D11": (1873, 3603)}
# Not cut: D5 (K-J, ActionPad 7 at 957,1815) is already open in the 3nov MBL; cutting it only joins K to the dark
# space outside the rooms (checked with AreaTool conn, see gm_tools/s7_build_log.md).
# Not opened: the old outer gate of A (ActionPad 11 at 1851,4447) stays shut (design: O13, under rubble).
# Extra opening, not a door: H's only entrance (corridor from I, design col 19 rows 16-18). The drawn walls leave a
# 100 px gap offset half a cell, so both cell centres touch a wall line and MapTool's movement check blocks it.
EXTRA_OPEN = {"H entrance": (2230, 2080, 150, 170),
              # F to E: short corridor from F's SE corner (design col 16-17 row 24); a wall band across it at y 2817.
              "F-E corridor": (1964, 2700, 92, 140),
              # QA 11 dec (player drag test): the corridor from M's east exit north to N has two short hand-drawn
              # stubs across it at y 1011-1030 (x 2244-2265). Cell centres there sit 4 px from the west wall, so
              # MapTool's movement check stopped every token at (22,10): N was unreachable. Cut only inside the corridor.
              "M-N corridor stubs": (2247, 995, 105, 45)}
# Extra walls: drawn on the map but without VBL/MBL in 3nov, so B, A and the zigzag corridor were one open space.
# Design (O12): the diagonal wall between B and A is bricked up. B's east wall separates B from the zigzag corridor.
def _diag(x0, y0, x1, y1, n=14, s=26):
    return [(round(x0 + (x1 - x0) * i / n - s / 2), round(y0 + (y1 - y0) * i / n - s / 2), s, s) for i in range(n + 1)]
EXTRA_WALLS = {"B-A diagonal (O12)": _diag(1790, 3648, 1560, 3880), "B east wall": [(1672, 3330, 12, 330)]}
DOOR_MARGIN = 45            # px around the 111x102 pad: deep enough to pass doubled hand-drawn lines
ROOM_K = (350, 1520, 600, 600)  # exposed at start (MT cells ~3.5-9.5, rows 15.2-21.2)


# ----------------------------------------------------------------------------- helpers
def guid():
    return base64.b64encode(os.urandom(16)).decode()


def java_tool(work):
    cls = Path(work) / "java"
    if not (cls / "AreaTool.class").exists():
        cls.mkdir(parents=True, exist_ok=True)
        subprocess.run([JAVAC, "-cp", JARS[0], "-d", str(cls), str(HERE / "java/AreaTool.java")], check=True)
    return [JAVA, "--add-opens=java.desktop/java.awt.geom=ALL-UNNAMED",
            "--add-opens=java.desktop/sun.awt.geom=ALL-UNNAMED", "--add-opens=java.base/java.util=ALL-UNNAMED",
            "-cp", ":".join([str(cls)] + JARS), "AreaTool"]


def zone_span(s, name):
    m = re.search(r"<boardChanged>[^<]*</boardChanged>\s*<name>" + re.escape(name) + "</name>", s)
    i = m.start()
    zs = s.rindex("<net.rptools.maptool.model.Zone>", 0, i)
    ze = s.index("</net.rptools.maptool.model.Zone>", i) + len("</net.rptools.maptool.model.Zone>")
    return zs, ze


def tokens_in(zone):
    """[(start, end, name, indent)] of every full Token element in a zone's tokenMap."""
    out = []
    a = zone.index("<tokenMap>")
    b = zone.index("</tokenMap>")
    for m in re.finditer(r"<net\.rptools\.maptool\.model\.Token>\n(\s*)<", zone[a:b]):
        st = a + m.start()
        en = zone.index("</net.rptools.maptool.model.Token>", st) + len("</net.rptools.maptool.model.Token>")
        ind = m.group(1)
        nm = re.search(r"\n" + ind + r"<name>([^<]*)</name>", zone[st:en])
        out.append((st, en, nm.group(1) if nm else "", ind))
    return out


class Zone:
    """Edits one zone's XML as a string (keeps every untouched byte identical)."""

    def __init__(self, s, name):
        self.name = name
        self.zs, self.ze = zone_span(s, name)
        self.x = s[self.zs:self.ze]

    def put(self, s):
        return s[:self.zs] + self.x + s[self.ze:]

    def tok(self, name):
        hits = [t for t in tokens_in(self.x) if t[2] == name]
        if len(hits) != 1:
            raise SystemExit(f"{self.name}: expected 1 token '{name}', found {len(hits)}")
        return hits[0]

    def edit_tok(self, name, fn):
        st, en, _, ind = self.tok(name)
        self.x = self.x[:st] + fn(self.x[st:en], ind) + self.x[en:]


def set_field(t, ind, field, value):
    pat = re.compile(r"(\n" + ind + "<" + field + r">)[^<]*(</" + field + ">)")
    if not pat.search(t):
        raise SystemExit(f"field {field} not found")
    return pat.sub(lambda m: m.group(1) + str(value) + m.group(2), t, count=1)


def set_prop(t, key, value):
    pat = re.compile(r"(<string>" + re.escape(key.lower()) + r"</string>\s*<net\.rptools\.CaseInsensitiveHashMap_-KeyValue>"
                     r"\s*<key>[^<]*</key>\s*<value class=\"string\">)[^<]*(</value>)")
    if not pat.search(t):
        raise SystemExit(f"property {key} not found")
    return pat.sub(lambda m: m.group(1) + str(value) + m.group(2), t, count=1)


def set_large(t, ind):
    if re.search(r"\n" + ind + "<sizeMap/>", t):
        return t.replace(ind + "<sizeMap/>", ind + "<sizeMap><entry><string>net.rptools.maptool.model.SquareGrid"
                         "</string><net.rptools.maptool.model.GUID><baGUID>" + LARGE +
                         "</baGUID></net.rptools.maptool.model.GUID></entry></sizeMap>", 1)
    m = re.search(r"(\n" + ind + r"<sizeMap>.*?<baGUID>)[^<]*(</baGUID>)", t, re.S)
    if not m:
        raise SystemExit("sizeMap with a referenced GUID: not handled")
    return t[:m.start()] + m.group(1) + LARGE + m.group(2) + t[m.end():]


def hide_gm(t, ind):
    return set_field(set_field(t, ind, "layer", "GM"), ind, "isVisible", "false")


def move(t, ind, col, row):
    return set_field(set_field(t, ind, "x", col * 100), ind, "y", row * 100)


# ----------------------------------------------------------------------------- new tokens (append only)
new_assets = {}
extra_files = {}   # zip path -> bytes, written/replaced by write_cmpgn (add-on libraries)


def rptok_token(file, display, col, row, layer, visible, large=False):
    z = zipfile.ZipFile(RPTOK / f"{file}.rptok")
    xml = re.sub(r"^<\?xml[^>]*\?>\s*", "", z.read("content.xml").decode("utf-8"))
    for n in z.namelist():
        m = re.match(r"assets/([0-9a-f]{32})\.(\w+)$", n)
        if m:
            md5, ext = m.groups()
            new_assets[md5] = ((f"<net.rptools.maptool.model.Asset>\n  <id>\n    <id>{md5}</id>\n  </id>\n"
                                f"  <name>{file.lower()}</name>\n  <extension>{ext}</extension>\n"
                                f"  <type>IMAGE</type>\n</net.rptools.maptool.model.Asset>\n"), ext, z.read(n))
    xml = re.sub(r"<id>\s*<baGUID>[^<]*</baGUID>\s*</id>", '<id reference="../../net.rptools.maptool.model.GUID"/>', xml, count=1)
    xml = re.sub(r"(<exposedAreaGUID>\s*<baGUID>)[^<]*(</baGUID>)", lambda m: m.group(1) + guid() + m.group(2), xml, count=1)
    for f, v in (("x", col * 100), ("y", row * 100), ("name", display), ("layer", layer),
                 ("isVisible", "true" if visible else "false")):
        xml, n = re.subn(r"<" + f + r">[^<]*</" + f + ">", f"<{f}>{v}</{f}>", xml, count=1)
        assert n == 1, (file, f)
    if large:
        assert "<sizeMap/>" in xml, file
        xml = xml.replace("<sizeMap/>", "<sizeMap><entry><string>net.rptools.maptool.model.SquareGrid</string>"
                          "<net.rptools.maptool.model.GUID><baGUID>" + LARGE +
                          "</baGUID></net.rptools.maptool.model.GUID></entry></sizeMap>", 1)
    return (f"<entry><net.rptools.maptool.model.GUID><baGUID>{guid()}</baGUID></net.rptools.maptool.model.GUID>"
            f"{xml}</entry>")


def count_entries(tm):
    depth, n = 0, 0
    for m in re.finditer(r"<(/?)entry\b[^>]*?(/?)>", tm):
        if m.group(2):
            continue
        if m.group(1):
            depth -= 1
        else:
            if depth == 0:
                n += 1
            depth += 1
    return n


def append_tokens(z, entries):
    a = z.x.index("<tokenMap>") + len("<tokenMap>")
    b = z.x.index("</tokenMap>")
    existing = count_entries(z.x[a:b])
    z.x = z.x[:b] + "".join(entries) + z.x[b:]
    refs = "".join(f'<net.rptools.maptool.model.Token reference="../../tokenMap/entry[{existing + k + 1}]/'
                   f'net.rptools.maptool.model.Token"/>' for k in range(len(entries)))
    if '<tokenOrderedList class="linked-list"/>' in z.x:
        z.x = z.x.replace('<tokenOrderedList class="linked-list"/>',
                          f'<tokenOrderedList class="linked-list">{refs}</tokenOrderedList>', 1)
    else:
        z.x = z.x.replace("</tokenOrderedList>", refs + "</tokenOrderedList>", 1)


# ----------------------------------------------------------------------------- Area (VBL / MBL / fog)
def area_inner(xml):
    return re.sub(r"^\s*<java\.awt\.geom\.Area>\s*|\s*</java\.awt\.geom\.Area>\s*$", "", xml)


def materialize_mbl(topo_xml, terr_xml):
    """MBL curves are XStream references into the VBL curves; write them out in full."""
    blocks, cnt = {}, {}
    for b, o in re.findall(r"(<sun\.awt\.geom\.Order(\d)>.*?</sun\.awt\.geom\.Order\2>)", topo_xml, re.S):
        cnt[o] = cnt.get(o, 0) + 1
        blocks[(o, cnt[o])] = b
    out = re.sub(r'<sun\.awt\.geom\.Order(\d) reference="\.\./\.\./\.\./topology/curves/sun\.awt\.geom\.Order\d(?:\[(\d+)\])?"/>',
                 lambda m: blocks[(m.group(1), int(m.group(2) or 1))], terr_xml)
    if "reference=" in out:
        raise SystemExit("MBL has references I cannot materialize")
    return out


def area_edit(work, area_xml, ops, tag):
    f_in, f_out = Path(work) / f"{tag}_in.xml", Path(work) / f"{tag}_out.xml"
    f_in.write_text(area_xml)
    subprocess.run(java_tool(work) + ["edit", str(f_in) if area_xml else "-", str(f_out)] + [str(o) for o in ops],
                   check=True, capture_output=True)
    return area_inner(f_out.read_text())


def replace_element(zx, tag, inner):
    i = zx.index(f"<{tag}>")
    j = zx.index(f"</{tag}>", i) + len(f"</{tag}>")
    return zx[:i] + f"<{tag}>\n" + inner + f"\n</{tag}>" + zx[j:]


def element(zx, tag):
    i = zx.index(f"<{tag}>")
    return zx[i:zx.index(f"</{tag}>", i) + len(f"</{tag}>")]


# ----------------------------------------------------------------------------- checks
def ref_check(content):
    """Every XStream reference must resolve to a real (non-reference) element."""
    root = ET.fromstring(content)
    xs = XS(root)
    bad, n = [], 0
    for el in root.iter():
        r = el.attrib.get("reference")
        if r is None:
            continue
        n += 1
        tgt = xs._walk(el, r)
        if tgt is None or "reference" in tgt.attrib:
            bad.append((el.tag, r, None if tgt is None else tgt.tag))
    return n, bad


def inspect_check(path):
    p = subprocess.run([sys.executable, str(HERE / "cmpgn_inspect.py"), str(path), "--check"],
                       capture_output=True, text=True)
    tail = "\n".join(l for l in p.stdout.splitlines() if re.search(r"^\s*assets:", l))
    return p.returncode == 0, tail


def list_in_asset_map(content, md5s):
    """MapTool loads only the assets named in content.xml's top-level <assetMap> (PersistenceUtil.loadCampaign).
    An image that is in the zip but not listed there is a red X in MapTool. Add an entry per new asset."""
    i = content.rindex("</assetMap>")
    add = "".join(f"    <entry>\n      <net.rptools.lib.MD5Key>\n        <id>{m}</id>\n      </net.rptools.lib.MD5Key>\n      <null/>\n    </entry>\n"
                  for m in md5s)
    j = content.rindex("\n", 0, i) + 1
    return content[:j] + add + content[j:]


def write_cmpgn(src, dst, content):
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        have = set(zin.namelist())
        fresh = [m for m in new_assets if f"assets/{m}" not in have]
        if fresh:
            content = list_in_asset_map(content, fresh)
        for item in zin.infolist():
            if item.filename == "content.xml":
                zout.writestr(item, content.encode("utf-8"))
            elif item.filename in extra_files:
                continue
            elif "libraries/libraries.json" in extra_files and item.filename.startswith("libraries/assets/"):
                continue   # library replaced: drop the old add-on zip
            else:
                zout.writestr(item, zin.read(item.filename))
        added = 0
        for md5, (desc, ext, data) in new_assets.items():
            if f"assets/{md5}" not in have:
                zout.writestr(f"assets/{md5}", desc)
                zout.writestr(f"assets/{md5}.{ext}", data)
                added += 1
        for name, data in extra_files.items():
            zout.writestr(name, data)
    new_assets.clear()
    extra_files.clear()
    return added


# ----------------------------------------------------------------------------- the steps
def step1_walls_fog(s, work, log):
    z = Zone(s, "BloodOmenss")
    topo = element(z.x, "topology")
    terr = materialize_mbl(topo, element(z.x, "topologyTerrain"))
    ops = []
    for k, (x, y) in DOORS.items():
        ops += ["sub", x - DOOR_MARGIN, y - DOOR_MARGIN, 111 + 2 * DOOR_MARGIN, 102 + 2 * DOOR_MARGIN]
        log.append(f"opening {k}: rect x {x - DOOR_MARGIN}-{x + 111 + DOOR_MARGIN}, y {y - DOOR_MARGIN}-{y + 102 + DOOR_MARGIN}")
    for k, (x, y, w, h) in EXTRA_OPEN.items():
        ops += ["sub", x, y, w, h]
        log.append(f"opening {k}: rect x {x}-{x + w}, y {y}-{y + h}")
    for k, rects in EXTRA_WALLS.items():
        for (x, y, w, h) in rects:
            ops += ["add", x, y, w, h]
        log.append(f"wall {k}: {len(rects)} rect(s) added to VBL and MBL")
    vbl = area_edit(work, topo, ops, "vbl")
    mbl = area_edit(work, terr, ops, "mbl")
    z.x = replace_element(z.x, "topology", vbl)
    z.x = replace_element(z.x, "topologyTerrain", mbl)
    z.x = z.x.replace("<hasFog>false</hasFog>", "<hasFog>true</hasFog>", 1)
    fog = area_edit(work, "", ["add", *ROOM_K], "fog")
    z.x = replace_element(z.x, "exposedArea", fog)
    log.append(f"fog ON, exposedArea = room K {ROOM_K}")
    return z.put(s)


def step2_blood_tokens(s, work, log):
    z = Zone(s, "BloodOmenss")
    for t in tokens_in(z.x):
        if t[2].startswith("Door ActionPad"):
            def f(tx, ind):
                tx = hide_gm(tx, ind)
                # token VBL (only AP10 has it): drop the field = no token VBL
                tx = re.sub(r"\n" + ind + r"<vbl>.*?\n" + ind + r"</vbl>", "", tx, flags=re.S)
                return tx
            z.edit_tok(t[2], f)
    log.append("11 Door ActionPads -> GM layer, hidden; AP10 token VBL removed")
    # QA 11 dec: each pad still carries its own token MBL (and VBL), so players could not walk through any opening.
    # Park pads 1-10 east of the map image (like the zombies). Pad 11 stays: it keeps the outer gate of A shut.
    for i in range(1, 11):
        z.edit_tok(f"Door ActionPad {i}", lambda tx, ind, i=i: move(tx, ind, 38 + (i - 1) % 5, 6 + 2 * ((i - 1) // 5)))
    log.append("Door ActionPads 1-10 parked at [38-42, 6/8] (their token MBL blocked players in every opening); pad 11 kept")
    for i, nm in enumerate(["Zombie", "Zombie 1", "Zombie 2", "Zombie 3", "Zombie 4", "Zombie 5"]):
        z.edit_tok(nm, lambda tx, ind, i=i: move(hide_gm(tx, ind), ind, 34 + i % 3, 2 + i // 3))
    log.append("6 zombies parked hidden on the GM layer at [34-36, 2-3] (east of the map image)")
    z.edit_tok("Janus (Threshold Vision)", lambda tx, ind: move(hide_gm(tx, ind), ind, 16, 21))
    log.append("Janus (Threshold Vision): M [16,12] -> T, design (13,18) = MT [16,21], GM layer, hidden (same token, macros kept)")
    new = [
        ("S7_Vercingetorix_Bound", "Vercingetorix, Bound", 13, 17, "GM", False, False),
        ("S7_Thusnelda", "Thusnelda (if with the party)", 7, 18, "GM", False, False),
        ("S7_Skeleton", "Skeleton 1", 11, 16, "GM", False, False),
        ("S7_Skeleton", "Skeleton 2", 12, 18, "GM", False, False),
        ("S7_Skeleton", "Skeleton 3", 16, 16, "GM", False, False),
        ("S7_Skeleton", "Skeleton 4", 16, 18, "GM", False, False),
        ("S6_Wraith", "Chieftain Wraith 1", 7, 17, "GM", False, False),
        ("S6_Wraith", "Chieftain Wraith 2", 7, 19, "GM", False, False),
        ("S6_Yochlol", "Yochlol (optional)", 27, 18, "GM", False, False),
        ("S7_Mars", "Mars", 16, 26, "GM", False, True),
        ("S6_Glabrezu", "Glabrezu (bargain only)", 19, 22, "GM", False, True),
        ("S7_Caesar_Chain_Winch", "Chain Winch NW", 15, 23, "OBJECT", True, False),
        ("S7_Caesar_Chain_Winch", "Chain Winch NE", 18, 23, "OBJECT", True, False),
        ("S7_Caesar_Chain_Winch", "Chain Winch SW", 15, 26, "OBJECT", True, False),
        ("S7_Caesar_Chain_Winch", "Chain Winch SE", 18, 26, "OBJECT", True, False),
    ]
    append_tokens(z, [rptok_token(*n) for n in new])
    for n in new:
        log.append(f"added {n[1]} ({n[0]}.rptok) at [{n[2]},{n[3]}] {n[4]}{' Large' if n[6] else ''}"
                   f"{'' if n[5] else ' hidden'}")
    return z.put(s)


def step3_fort(s, work, log):
    z = Zone(s, "Fort Vindula")
    for nm in ("Stone_Golem 3", "Stone_Golem 4"):
        z.edit_tok(nm, lambda tx, ind: set_prop(set_prop(set_large(hide_gm(tx, ind), ind), "HP", 178), "MaxHP", 178))
    log.append("Stone_Golem 3 [239,65] and Stone_Golem 4 [235,62]: Large, GM, hidden, HP/MaxHP 178")
    for i, nm in enumerate(("Stone_Golem", "Stone_Golem 1", "Stone_Golem 2", "Stone_Golem 5")):
        z.edit_tok(nm, lambda tx, ind, i=i: set_field(move(hide_gm(tx, ind), ind, 226 + 2 * (i % 2), 72 + 2 * (i // 2)),
                                                      ind, "name", f"{nm} (spare)"))
    log.append("Stone_Golem, 1, 2, 5: renamed '(spare)', parked hidden at [226-228, 72-74]")
    z.edit_tok("Thusnelda 1", lambda tx, ind: move(hide_gm(tx, ind), ind, 237, 64))
    log.append("Thusnelda 1: village [238,40] -> stone ring [237,64], GM layer, hidden")
    for nm in ("Bone Naga", "Bone Naga 1", "Bone Naga 2"):
        z.edit_tok(nm, lambda tx, ind: set_large(hide_gm(tx, ind), ind))
    log.append("Bone Naga x3: Large, GM layer, hidden (use 2 as decor; plan)")
    z.edit_tok("Myling", lambda tx, ind: set_prop(set_prop(set_prop(set_prop(tx, "AC", 11), "HP", 13), "MaxHP", 13), "CR", "1/2"))
    log.append("Myling [253,3]: AC 11, HP 13/13, CR 1/2 (final_statblocks.html)")
    return z.put(s)


def step4_pcs(s, work, log):
    z = Zone(s, "Fort Vindula")
    z.edit_tok("Tanis bint Abdmelqart", lambda tx, ind: set_field(tx, ind, "name", "Tanit bint Abdmelqart"))
    z.edit_tok("Ursula Günther", lambda tx, ind: set_prop(
        tx, "HP", re.search(r"<string>maxhp</string>.*?<value class=\"string\">([^<]*)<", tx, re.S).group(1)))
    s = z.put(s)
    log.append("Fort Vindula: 'Tanis bint Abdmelqart' -> 'Tanit bint Abdmelqart'; Ursula HP = MaxHP")
    z = Zone(s, "0.0 Simple 5e Library")
    z.edit_tok("Ursula Günther", lambda tx, ind: set_prop(
        tx, "HP", re.search(r"<string>maxhp</string>.*?<value class=\"string\">([^<]*)<", tx, re.S).group(1)))
    log.append("Library copy of Ursula: HP = MaxHP (Lib:Tanis / Lib:Tanit library tokens NOT renamed)")
    return z.put(s)


# ----------------------------------------------------------------------------- step 5: room objects (design doc)
def marker_png(label, fill, ring):
    """Own artwork: a round marker with the object code (no third-party image)."""
    from PIL import Image, ImageDraw, ImageFont
    import io
    im = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((4, 4, 123, 123), fill=fill, outline=ring, width=8)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 40 if len(label) <= 3 else 28)
    except OSError:
        font = ImageFont.load_default()
    w = d.textlength(label, font=font)
    d.text(((128 - w) / 2, 64 - 24 if len(label) <= 3 else 64 - 17), label, fill=ring, font=font)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return b.getvalue()


def xml_esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def plain_token(name, png, label, px, py, layer, visible, notes, gm_notes, size=50, props=None):
    """A free-size (size x size px) token with our own marker image, built like MapTool's own XML."""
    import hashlib
    md5 = hashlib.md5(png).hexdigest()
    new_assets[md5] = ((f"<net.rptools.maptool.model.Asset>\n  <id>\n    <id>{md5}</id>\n  </id>\n"
                        f"  <name>{label.lower()}</name>\n  <extension>png</extension>\n"
                        f"  <type>IMAGE</type>\n</net.rptools.maptool.model.Asset>\n"), "png", png)
    pm = "".join(f"<entry><string>{k.lower()}</string><net.rptools.CaseInsensitiveHashMap_-KeyValue>"
                 f"<key>{k}</key><value class=\"string\">{xml_esc(str(v))}</value>"
                 f"</net.rptools.CaseInsensitiveHashMap_-KeyValue></entry>" for k, v in (props or {}).items())
    xml = (f"<net.rptools.maptool.model.Token><id reference=\"../../net.rptools.maptool.model.GUID\"/>"
           f"<beingImpersonated>false</beingImpersonated><exposedAreaGUID><baGUID>{guid()}</baGUID></exposedAreaGUID>"
           f"<imageAssetMap><entry><null/><net.rptools.lib.MD5Key><id>{md5}</id></net.rptools.lib.MD5Key></entry></imageAssetMap>"
           f"<x>{px}</x><y>{py}</y><z>0</z><anchorX>0</anchorX><anchorY>0</anchorY><sizeScale>1.0</sizeScale>"
           f"<lastX>0</lastX><lastY>0</lastY><snapToScale>false</snapToScale><width>{size}</width><height>{size}</height>"
           f"<isoWidth>{size}</isoWidth><isoHeight>{size}</isoHeight><scaleX>1.0</scaleX><scaleY>1.0</scaleY><sizeMap/>"
           f"<snapToGrid>false</snapToGrid><isVisible>{'true' if visible else 'false'}</isVisible>"
           f"<visibleOnlyToOwner>false</visibleOnlyToOwner><vblColorSensitivity>-1</vblColorSensitivity>"
           f"<alwaysVisibleTolerance>2</alwaysVisibleTolerance><isAlwaysVisible>false</isAlwaysVisible>"
           f"<name>{xml_esc(name)}</name><ownerList/><ownerType>0</ownerType><tokenShape>TOP_DOWN</tokenShape>"
           f"<tokenType>OBJECT</tokenType><layer>{layer}</layer><propertyType>Basic</propertyType>"
           f"<tokenOpacity>1.0</tokenOpacity><isFlippedX>false</isFlippedX><isFlippedY>false</isFlippedY>"
           f"<isFlippedIso>false</isFlippedIso><uniqueLightSources class=\"linked-hash-map\"/><lightSourceList/>"
           f"<hasSight>false</hasSight><notes>{xml_esc(notes)}</notes><gmNotes>{xml_esc(gm_notes)}</gmNotes>"
           f"<gmNotesType>text/plain</gmNotesType><propertyMapCI><store>{pm}</store></propertyMapCI><state/>"
           f"<macroPropertiesMap/><speechMap/></net.rptools.maptool.model.Token>")
    xml = xml.replace("><", ">\n  <")  # one field per line, like MapTool writes it (tokens_in() relies on this)
    return (f"<entry><net.rptools.maptool.model.GUID><baGUID>{guid()}</baGUID></net.rptools.maptool.model.GUID>"
            f"{xml}</entry>")


SOFT_LOCK_GM = ("Zachte grendel naar F (s7_kamers_ontwerp.md). Fase 0-1 (voor Vercingetorix): wie de inham of de kloof "
                "instapt: DC 15 Wis; mislukt = bang tot einde volgende beurt en terug naar J; gelukt = mag in de inham "
                "staan en F inkijken, elke beurt IN F kost 2d6 vuur. Vercingetorix zegt alleen: 'Not before me.' "
                "Fase 2 (na Vercingetorix): warme wind, geen worp. Fase 3: Janus op MT [16,21], houdt niemand tegen. "
                "Token weg (of naar GM-laag) in fase 2.")
ADER_GM = ("[voorstel, check met GM] De Aderloper (kluwen bloedrank). Fase 1: I -> oostgang; fase 2: O6 -> J; fase 3: "
           "inham van F. Wie hij raakt: DC 12 Dex of vastgegrepen (ontsnappen Athletics DC 12, 1 actie) en 1d6 "
           "necrotisch. AC 10; weg met elk vuur, radiant of 5 schade. Pilaar in I verbrand: hij verschrompelt. "
           "Bereikt hij F: lost op in het altaar, de slag versnelt.")
TENSION_GM = ("Spanning (s7_finale_plan.md): 0-1 = Schoon, 2-3 = Duur, 4+ = Bijna mislukt; bij 6 sluit de zetel zich op "
              "wie de speer vasthoudt. Teller staat in het label (zichtbaar voor iedereen) en in property Tension. "
              "Knoppen op dit token: Tension +1 / -1 / reset, de vijf gaven, Sun-Path reset.")


def step5_objects(s, work, log):
    sys.path.insert(0, str(HERE))
    import s7_objects
    z = Zone(s, "BloodOmenss")
    objs = s7_objects.parse()
    used = {}
    entries = []
    quad = [(25, 25), (0, 0), (50, 0), (0, 50), (50, 50)]
    for o in objs:
        c, r = o["cell"]
        k = used.get((c, r), 0)
        used[(c, r)] = k + 1
        dx, dy = quad[k % len(quad)]
        label = o["code"] + (o["name"].rsplit("_", 1)[1][0] if o["code"] in ("K3", "J4") else "")
        png = marker_png(label, (40, 28, 20, 255) if o["visible"] else (60, 20, 20, 255),
                         (214, 170, 80, 255) if o["visible"] else (230, 90, 90, 255))
        entries.append(plain_token(o["name"], png, label, c * 100 + dx, r * 100 + dy, o["layer"], o["visible"],
                                   o["notes"], o["gm_notes"]))
    log.append(f"{len(objs)} S7_Obj_* tokens from s7_kamers_ontwerp.md (50x50 px markers, MapTool cell = design + 3, "
               f"Notes EN for players, GM Notes NL); C1 on GM layer (hidden until seen)")
    entries.append(plain_token("S7_Obj_T0_Soft_Lock", marker_png("T0", (90, 15, 15, 255), (255, 120, 60, 255)), "T0",
                               1525, 2025, "OBJECT", True,
                               "Red pressure fills the throat of stone, like heat with a face. It pushes back.",
                               SOFT_LOCK_GM))
    entries.append(plain_token("Aderloper", marker_png("AL", (70, 0, 10, 255), (220, 30, 40, 255)), "AL",
                               2700, 1900, "GM", False, "A knot of blood-red vine, dragging itself along the veins.",
                               ADER_GM, size=100))
    entries.append(plain_token("S7 Tension", marker_png("SP", (20, 20, 50, 255), (200, 200, 255, 255)), "SP",
                               1960, 2470, "OBJECT", True, "The ritual's tension.", TENSION_GM, size=100,
                               props={"Tension": 0}))
    append_tokens(z, entries)
    log.append("added S7_Obj_T0_Soft_Lock (T, OBJECT), Aderloper (I, GM hidden), S7 Tension counter (F east, OBJECT)")
    return z.put(s)


# ----------------------------------------------------------------------------- step 6: macros (gm_tools/s7_audit_macros.md)
import html as _html
import uuid as _uuid


def _macros(tx):
    """[(start, end, label, command)] of every MacroButtonProperties in a token."""
    out = []
    for m in re.finditer(r"<net\.rptools\.maptool\.model\.MacroButtonProperties>.*?</net\.rptools\.maptool\.model\.MacroButtonProperties>", tx, re.S):
        lab = re.search(r"<label>(.*?)</label>", m.group(0), re.S)
        cmd = re.search(r"<command>(.*?)</command>", m.group(0), re.S)
        out.append((m.start(), m.end(), _html.unescape(lab.group(1)) if lab else "",
                    _html.unescape(cmd.group(1)) if cmd else ""))
    return out


def set_command(tx, pred, new_cmd, stats, tag):
    """Replace the command of every macro whose label satisfies pred(label) (new_cmd may be a function)."""
    n = 0
    for st, en, lab, cmd in reversed(_macros(tx)):
        if not pred(lab):
            continue
        c = new_cmd(lab, cmd) if callable(new_cmd) else new_cmd
        if c is None or c == cmd:
            continue
        block = tx[st:en]
        block = re.sub(r"<command>.*?</command>", lambda m: "<command>" + xml_esc(c) + "</command>", block, count=1, flags=re.S)
        tx = tx[:st] + block + tx[en:]
        n += 1
    stats[tag] = stats.get(tag, 0) + n
    return tx


def add_macro(tx, label, cmd, group, color="maroon"):
    keys = [int(k) for k in re.findall(r"<entry>\s*<int>(\d+)</int>\s*<net\.rptools\.maptool\.model\.MacroButtonProperties>", tx)]
    k = max(keys + [0]) + 1
    e = (f"<entry><int>{k}</int><net.rptools.maptool.model.MacroButtonProperties>"
         f"<macroUUID>{_uuid.uuid4()}</macroUUID><saveLocation>Token</saveLocation><index>{k}</index>"
         f"<colorKey>{color}</colorKey><hotKey>None</hotKey><command>{xml_esc(cmd)}</command>"
         f"<label>{xml_esc(label)}</label><group>{xml_esc(group)}</group><sortby></sortby><autoExecute>true</autoExecute>"
         f"<includeLabel>false</includeLabel><applyToTokens>false</applyToTokens><fontColorKey>white</fontColorKey>"
         f"<fontSize>1.00em</fontSize><minWidth></minWidth><maxWidth/><allowPlayerEdits>false</allowPlayerEdits><toolTip/>"
         f"<displayHotKey>true</displayHotKey><commonMacro>false</commonMacro><compareGroup>true</compareGroup>"
         f"<compareSortPrefix>true</compareSortPrefix><compareCommand>true</compareCommand><compareIncludeLabel>true</compareIncludeLabel>"
         f"<compareAutoExecute>true</compareAutoExecute><compareApplyToSelectedTokens>true</compareApplyToSelectedTokens>"
         f"</net.rptools.maptool.model.MacroButtonProperties></entry>")
    if "<macroPropertiesMap/>" in tx:
        return tx.replace("<macroPropertiesMap/>", "<macroPropertiesMap>" + e + "</macroPropertiesMap>", 1)
    i = tx.rindex("</macroPropertiesMap>")
    return tx[:i] + e + tx[i:]


def put_prop(tx, key, value):
    try:
        return set_prop(tx, key, value)
    except SystemExit:
        e = (f"<entry><string>{key.lower()}</string><net.rptools.CaseInsensitiveHashMap_-KeyValue><key>{key}</key>"
             f"<value class=\"string\">{xml_esc(str(value))}</value></net.rptools.CaseInsensitiveHashMap_-KeyValue></entry>")
        if re.search(r"<propertyMapCI>\s*<store/>", tx):
            return re.sub(r"<propertyMapCI>\s*<store/>", "<propertyMapCI><store>" + e + "</store>", tx, count=1)
        i = tx.index("</store>", tx.index("<propertyMapCI>"))
        return tx[:i] + e + tx[i:]


def _starts(prefix):
    return lambda lab: _html.unescape(re.sub(r"<[^>]+>", "", lab)).startswith(prefix)


def step6_macros(s, work, log):
    sys.path.insert(0, str(HERE))
    import s7_macros as M
    stats = {}
    # a Shadow Demon for Mars' Summon the Fallen (max 1 tonight), hidden in F
    z = Zone(s, "BloodOmenss")
    append_tokens(z, [rptok_token("S7_Shadow_Demon", "Shadow Demon", 14, 24, "GM", False, False)])
    s = z.put(s)
    log.append("added Shadow Demon (S7_Shadow_Demon.rptok) hidden in F [14,24] for Summon the Fallen")

    def per_token(zone_name, want):
        nonlocal s
        z = Zone(s, zone_name)
        for st, en, nm, ind in tokens_in(z.x):
            if not want(nm):
                continue
            z.edit_tok(nm, lambda tx, ind, nm=nm: fix_token(nm, tx))
        s = z.put(s)

    def fix_token(nm, tx):
        if nm == "Mars":
            for lab, cmd in M.MARS.items():
                tx = set_command(tx, _starts(lab), cmd, stats, "Mars")
            for lab, cmd, grp in M.MARS_NEW:
                tx = add_macro(tx, lab, cmd, grp)
            tx = put_prop(put_prop(tx, "MarsFase", 1), "AC", 22)
        elif nm.startswith("Vercingetorix"):
            for lab, cmd in M.VERC.items():
                tx = set_command(tx, _starts(lab), cmd, stats, "Vercingetorix")
            for lab, cmd, grp in M.VERC_NEW:
                tx = add_macro(tx, lab, cmd, grp)
        elif nm in M.WINCHES:
            for lab, cmd, grp in M.WINCH:
                tx = add_macro(tx, lab, cmd, grp)
            tx = re.sub(r"<gmNotes>.*?</gmNotes>", "<gmNotes>" + xml_esc(M.WINCH_GM) + "</gmNotes>", tx, count=1, flags=re.S)
            stats["winch"] = stats.get("winch", 0) + 1
        elif nm.startswith("S7_Obj_J4_Firebowl_"):
            tx = add_macro(tx, "Light the bowl", M.sun_bowl(nm[-1]), "Sun-Path")
            stats["firebowl"] = stats.get("firebowl", 0) + 1
        elif nm == "S7 Tension":
            for lab, cmd, grp in M.TENSION:
                tx = add_macro(tx, lab, cmd, grp)
            tx = put_prop(tx, "SunPath", "")
        for key, cmds in M.SIMPLE.items():
            if nm.startswith(key):
                for lab, cmd in cmds.items():
                    tx = set_command(tx, _starts(lab), cmd, stats, key)
        if nm.startswith("Thusnelda"):
            tx = set_command(tx, _starts("Ritual Clock"), M.THUS_CLOCK[2][1], stats, "Thusnelda clock")
            tx = set_command(tx, lambda l: "Ritual Clock" in l, M.THUS_CLOCK[2][1], stats, "Thusnelda clock")
            for lab, cmd, grp in M.THUS_CLOCK[:2]:
                tx = add_macro(tx, lab, cmd, grp)
            tx = put_prop(tx, "KlokRonde", 2)
        # framework saves/skills/info: numbers to the GM only
        tx = set_command(tx, lambda l: True, lambda lab, cmd: M.privatize(re.sub(r"<[^>]+>", "", lab) if not lab.startswith("<b>Roll") and not lab.startswith("<b>End") else lab, cmd),
                         stats, "framework->GM")
        tx = set_command(tx, lambda l: True, lambda lab, cmd: M.slash_first(cmd), stats, "slash command moved to front")
        return tx

    monsters_blood = lambda nm: nm.startswith("S7_Obj_J4_Firebowl_") or not nm.startswith(("S7_Obj_", "Door ActionPad", "Aderloper"))
    per_token("BloodOmenss", monsters_blood)
    fort = ("Stone_Golem", "Bone Naga", "Thusnelda 1", "Myling")
    per_token("Fort Vindula", lambda nm: nm.startswith(fort))

    # PC cantrips at level 5+ (all copies of the PC tokens, any map)
    pcs = 0
    for zn in ("Fort Vindula", "0.0 Simple 5e Library"):
        z = Zone(s, zn)
        for st, en, nm, ind in tokens_in(z.x):
            t0 = z.x[st:en]
            t = t0
            t = set_command(t, _starts("Toll the Dead"), lambda l, c: c.replace("[e: 1d8] necrotic", "[e: 2d8] necrotic (missing HP: [e: 2d12])").replace("1d12 necrotic instead", "2d12 necrotic instead"), stats, "cantrip")
            t = set_command(t, _starts("Vicious Mockery"), lambda l, c: c.replace("[e: 1d4] psychic", "[e: 2d4] psychic"), stats, "cantrip")
            t = set_command(t, _starts("Primal Savagery"), lambda l, c: c.replace("[e: 1d10] acid", "[e: 2d10] acid"), stats, "cantrip")
            t = set_command(t, _starts("Booming Blade"), lambda l, c: c.replace("thunder<br>", "thunder + [e: 1d8] thunder (Booming Blade, level 5+)<br>", 1).replace("+1d8 thunder damage", "+2d8 thunder damage"), stats, "cantrip")
            if _html.unescape(nm).startswith(("Iris", "Julia Jana", "Tanit", "Rivia", "Ursula")):
                t = set_command(t, lambda l: True, lambda lab, cmd: M.slash_first(cmd), stats, "slash command moved to front (PCs)")
            if t != t0:
                z.x = z.x[:st] + t + z.x[en:]
                pcs += 1
        s = z.put(s)
    for k, v in sorted(stats.items()):
        log.append(f"macros rewritten/added: {k}: {v}")
    log.append(f"PC tokens with cantrip dice for level 5+: {pcs}")
    return s


# ----------------------------------------------------------------------------- step 7: ownership, Lore2, lore popup
PCS = ("Iris", "Julia Jana", "Tanit", "Rivia", "Ursula")
LORE_NS = "net.shadowofmars.lore"
# QA 11 dec: a player on another map (e.g. Handouts) got "token id unknown": the link now carries the map.
LORE_MTS = r"""[h: id = json.get(macro.args, "id")]
[h: mp = json.get(macro.args, "map")]
[h, if(mp == ""): mp = getCurrentMapName()]
[h: tierState = getLibProperty("tierState", "Lib:ShadowOfMars")]
[h, if(tierState == ""): tierState = "Lore2"]
[h: base = getLibProperty("audioBase", "Lib:ShadowOfMars")]
[h: nm = getProperty("LoreTitle", id, mp)]
[h, if(nm == ""): nm = getName(id, mp)]
[h: t1 = getNotes(id, mp)]
[h: gmn = getGMNotes(id, mp)]
[h: s2 = indexOf(gmn, "<!--tier2-->")]
[h: e2 = indexOf(gmn, "<!--/tier2-->")]
[h: t2 = ""]
[h, if(s2 >= 0 && e2 > s2): t2 = substring(gmn, s2 + 12, e2)]
[h: unlocked = 0]
[h: hasState = listFind(getTokenStates(), tierState) >= 0]
[h, if(hasState): unlocked = getState(tierState, id, mp)]
[h: sa = indexOf(gmn, "<!--audio:")]
[h: clip = ""]
[h, if(sa >= 0): clip = substring(gmn, sa + 10, indexOf(gmn, "-->", sa))]
[h: img = getTokenPortrait("", id, mp)]
[h, if(img == ""): img = getTokenImage("", id, mp)]
[h: listen = if(clip == "" || base == "", "", "<p><a id='listen' href='" + macroLinkText("listen@lib:net.shadowofmars.lore", "none", clip) + "'>&#9654; Listen / Read to me</a></p>")]
[h: more = if(unlocked && t2 != "", "<hr><p><i>" + t2 + "</i></p>", "")]
[h: page = "<html><head><title>" + nm + "</title></head><body style='background:#241c15;color:#eadbc0;font-family:serif;padding:8px'><h2>" + nm + "</h2><img id='pic' src='" + img + "' style='max-width:200px;float:right;margin-left:8px'><div>" + t1 + "</div>" + more + listen + "</body></html>"]
[dialog5("Lore: " + nm, "width=520; height=440; temporary=1"): {[r: page]}]
"""
LISTEN_MTS = r"""[h: clip = macro.args]
[h: base = getLibProperty("audioBase", "Lib:ShadowOfMars")]
[h: r = if(base == "", 0, playStream(base + clip, 1, 1.0))]
[h, if(r != 1): broadcast("Audio not found: " + clip, getPlayerName())]
"""
LORE_LINK = ('[h: t = getProperty("LoreTitle")][h, if(t == ""): t = getName()]'
             '[h: lnk = macroLink("Lore: " + t, "lore@lib:' + LORE_NS + '", "none", json.set("{}", "id", currentToken(), "map", getCurrentMapName()))]'
             '[h: broadcast("<i>Click to read:</i> " + lnk)]')
LORE2_STATE = """        <entry>
          <string>Lore2</string>
          <net.rptools.maptool.client.ui.token.ColorDotTokenOverlay>
            <name>Lore2</name>
            <order>52</order>
            <group>S7</group>
            <mouseover>false</mouseover>
            <opacity>80</opacity>
            <showGM>true</showGM>
            <showOwner>false</showOwner>
            <showOthers>false</showOthers>
            <color>
              <red>230</red>
              <green>180</green>
              <blue>40</blue>
              <alpha>255</alpha>
            </color>
            <stroke>
              <width>3.0</width>
              <join>2</join>
              <cap>0</cap>
              <miterlimit>10.0</miterlimit>
              <dash__phase>0.0</dash__phase>
            </stroke>
            <corner>SOUTH_EAST</corner>
          </net.rptools.maptool.client.ui.token.ColorDotTokenOverlay>
        </entry>
"""


def zone_names(s):
    return re.findall(r"<boardChanged>[^<]*</boardChanged>\s*<name>([^<]*)</name>", s)


def lore_mtlib():
    import io, json
    lib = {"name": "Lore", "version": "0.2.0", "namespace": LORE_NS,
           "description": "S7: lore popups, heartbeat overlay, GM ritual panel, portal (own work; add-on layout after "
                          "Tdue21/MapTool-Notebook, MIT, and icarean/Time_tracker, CC0)",
           "shortDescription": "Lore", "allowsUriAccess": True, "authors": ["GM"], "license": "private"}
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        sys.path.insert(0, str(HERE))
        import s7_ritual as R
        files = [("library.json", json.dumps(lib, indent=1)),
                 ("mts_properties.json", json.dumps({"properties": []})),
                 ("library/mtscript/public/lore.mts", LORE_MTS),
                 ("library/mtscript/public/listen.mts", LISTEN_MTS),
                 # step 8: heartbeat overlay, GM ritual panel, portal/look (s7_ritual.py)
                 ("events.json", json.dumps({"events": [{"name": "onInit", "mts": "onInit"}], "legacyEvents": []}, indent=1)),
                 ("library/mtscript/public/onInit.mts", R.ONINIT_MTS + (HERE / "hall/sound/onInit_append.mts").read_text(encoding="utf-8")),   # QA 11 dec: MapTool looks event macros up under public/
                 ("library/mtscript/public/hb.mts", R.HB_MTS),
                 ("library/mtscript/public/look.mts", R.LOOK_MTS),
                 ("library/mtscript/public/ritual.mts", R.ritual_mts()),
                 ("library/mtscript/public/ract.mts", R.ract_mts())]
        files += R.extra_files()   # v3: S7 Tonight panel (tonight_map.json) and the refresh helper
        files += [(f"library/mtscript/public/{n}.mts", (HERE / f"hall/sound/{n}.mts").read_text(encoding="utf-8")) for n in ("sound", "sndact", "sndplay")]
        for name, data in files:
            zi = zipfile.ZipInfo(name, (2026, 12, 11, 0, 0, 0))   # fixed date: same bytes every build
            z.writestr(zi, data)
    return lib, buf.getvalue()


def step7_lore_owner(s, work, log):
    import hashlib, json
    # 1. ownership: every non-PC token owned by ALL becomes GM-only (built-in owner setting)
    changed = kept = 0
    for zn in zone_names(s):
        z = Zone(s, zn)
        for st, en, nm, ind in reversed(tokens_in(z.x)):
            t = z.x[st:en]
            if f"\n{ind}<ownerType>1</ownerType>" not in t:
                continue
            if _html.unescape(nm).startswith(PCS) or nm.startswith("Lib:"):
                kept += 1
                continue
            z.x = z.x[:st] + t.replace(f"\n{ind}<ownerType>1</ownerType>", f"\n{ind}<ownerType>0</ownerType>", 1) + z.x[en:]
            changed += 1
        s = z.put(s)
    log.append(f"ownership: {changed} non-PC tokens from ALL to GM-only; {kept} PC/Lib tokens left as they were")
    # 1b. broadcast() is a trusted function: a macro players may edit is untrusted, so its GM-only
    #     broadcast fails ("You do not have permission to call the broadcast function"). Every
    #     macro that sends numbers to the GM gets "Allow players to edit macro" off.
    n_trust = 0
    def _lock(m):
        nonlocal n_trust
        b = m.group(0)
        if ("&quot;gm&quot;)" in b or '"gm")' in b) and "<allowPlayerEdits>true</allowPlayerEdits>" in b:
            n_trust += 1
            return b.replace("<allowPlayerEdits>true</allowPlayerEdits>", "<allowPlayerEdits>false</allowPlayerEdits>")
        return b
    s = re.sub(r"<net\.rptools\.maptool\.model\.MacroButtonProperties>.*?</net\.rptools\.maptool\.model\.MacroButtonProperties>",
               _lock, s, flags=re.S)
    log.append(f"trusted macros: {n_trust} GM-broadcast buttons set to 'players may not edit' (else broadcast is refused)")
    # 2. state Lore2 (Campaign Properties > States), GM-only dot
    if "<string>Lore2</string>" not in s:
        i = s.index("</tokenStates>")
        i = s.rindex("\n", 0, i) + 1
        s = s[:i] + LORE2_STATE + s[i:]
        log.append("campaign state 'Lore2' added (gold dot, GM-only)")
    # 3. lore add-on library in the save (as in gm_tools/s7_audio_spike.md, without audio)
    lib, data = lore_mtlib()
    md5 = hashlib.md5(data).hexdigest()
    extra_files["libraries/libraries.json"] = json.dumps({"libraries": [{"details": lib, "md5Hash": md5}]}, indent=1).encode()
    extra_files[f"libraries/assets/{md5}"] = data
    log.append(f"add-on library {LORE_NS} (lore, listen) md5 {md5}")
    # 4. Lib:ShadowOfMars settings, lore button + readable title on the S7 objects
    sys.path.insert(0, str(HERE))
    import s7_objects
    titles = {"S7_Obj_" + o["name"].split("S7_Obj_")[-1] if o["name"].startswith("S7_Obj_") else o["name"]: o["title"]
              for o in s7_objects.parse()}
    n_lib = n_obj = 0
    for zn in zone_names(s):
        z = Zone(s, zn)
        for st, en, nm, ind in reversed(tokens_in(z.x)):
            t0 = z.x[st:en]
            t = t0
            if nm == "Lib:ShadowOfMars":
                t = put_prop(put_prop(t, "tierState", "Lore2"), "audioBase", "")
                n_lib += 1
            elif nm.startswith("S7_Obj_") and "Lore: link to players" not in t:
                t = add_macro(t, "Lore: link to players", LORE_LINK, "Lore", color="teal")
                if nm in titles:
                    t = put_prop(t, "LoreTitle", titles[nm])
                n_obj += 1
            if t != t0:
                z.x = z.x[:st] + t + z.x[en:]
        s = z.put(s)
    log.append(f"Lib:ShadowOfMars tierState=Lore2, audioBase='' (no audio yet): {n_lib}; lore buttons on objects: {n_obj}")
    return s


def _transparent_png():
    from PIL import Image
    import io
    b = io.BytesIO()
    Image.new("RGBA", (64, 64), (0, 0, 0, 0)).save(b, "PNG")
    return b.getvalue()


def _extras():
    """{object code: (clip, english text)} from the *Extra (clip ...)* lines in s7_kamers_ontwerp.md."""
    doc = (BASE / "gm_tools/s7_kamers_ontwerp.md").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^- \*\*([A-Z]\d) [^*]+\*\*.*?(?=^- \*\*|^\*\*Statisch|^## |\Z)", doc, re.S | re.M):
        e = re.search(r"\*Extra \(clip `([^`]+)`[^\n]*?\):\*\s*\"(.+?)\"\s*$", m.group(0), re.M)
        if e:
            out[m.group(1)] = (e.group(1), e.group(2))
    return out


GM_PANEL_BTN = ("<net.rptools.maptool.model.MacroButtonProperties><macroUUID>{uuid}</macroUUID><saveLocation>GmPanel</saveLocation>"
                "<index>{idx}</index><colorKey>maroon</colorKey><hotKey>None</hotKey><command>{cmd}</command><label>{label}</label>"
                "<group>S7</group><sortby></sortby><autoExecute>true</autoExecute><includeLabel>false</includeLabel>"
                "<applyToTokens>false</applyToTokens><fontColorKey>white</fontColorKey><fontSize>1.00em</fontSize><minWidth></minWidth>"
                "<maxWidth/><allowPlayerEdits>false</allowPlayerEdits><toolTip/><displayHotKey>true</displayHotKey><commonMacro>false</commonMacro>"
                "<compareGroup>true</compareGroup><compareSortPrefix>true</compareSortPrefix><compareCommand>true</compareCommand>"
                "<compareIncludeLabel>true</compareIncludeLabel><compareAutoExecute>true</compareAutoExecute>"
                "<compareApplyToSelectedTokens>true</compareApplyToSelectedTokens></net.rptools.maptool.model.MacroButtonProperties>\n      ")


def step8_atmosphere(s, work, log):
    """Prior-art top 10 (gm_tools/s7_maptool_prior_art.md): 1 heartbeat overlay, 2 red light from F,
    3 portal, 4 GM ritual panel, 7 initiative Hide NPCs, 8 halos, 9 lore tier 2, 10 room view.
    5 (night) is an optional switch in the panel, OFF by default; 6 (sound) is skipped."""
    import hashlib, json
    sys.path.insert(0, str(HERE))
    import s7_ritual as R
    # add-on library with the new macros (same namespace as the lore popups)
    lib, data = lore_mtlib()
    md5 = hashlib.md5(data).hexdigest()
    extra_files["libraries/libraries.json"] = json.dumps({"libraries": [{"details": lib, "md5Hash": md5}]}, indent=1).encode()
    extra_files[f"libraries/assets/{md5}"] = data
    log.append(f"add-on {LORE_NS} 0.2.0: + onInit, hb (overlay), ritual + ract (GM panel), look; md5 {md5}")
    # 2. light group S7: three red auras
    if "<string>S7</string>\n          <linked-hash-map>" not in s:
        i = s.index("</lightSourcesMap>")
        i = s.rindex("\n", 0, i) + 1
        s = s[:i] + "        " + R.light_sources_xml(guid) + "\n" + s[i:]
        log.append("light group 'S7': S7 Red 1/2/3 (red auras 10/25/45 ft)")
    z = Zone(s, "BloodOmenss")
    if "<name>S7 Red Glow</name>" not in z.x:
        e = plain_token("S7 Red Glow", _transparent_png(), "s7_red_glow", 1600, 2400, "OBJECT", True,
                        "", "Carries the red light of the heartbeat (S7 Ritual panel). Invisible image; do not delete.", size=100)
        append_tokens(z, [e])
        log.append("token 'S7 Red Glow' (Object layer, transparent) on the altar in F")
    # 8. halos in existing buttons, new halo buttons
    halo = {"Lock chain": '[h: setHalo("#D4A017")]', "Unlock chain": '[h: setHalo("None")]',
            "Mars phase 3": '[h: setHalo("#CC0000")]', "Mars phase 1": '[h: setHalo("None")]', "Mars phase 2": '[h: setHalo("None")]'}
    stats = {}
    for st, en, nm, ind in reversed(tokens_in(z.x)):
        t0 = z.x[st:en]
        t = t0
        for pre, h in halo.items():
            # a slash command must stay the first text of the macro, so the halo goes at the end
            t = set_command(t, _starts(pre), lambda lab, cmd, h=h: cmd if h in cmd else cmd + h, stats, "halo")
        if nm == "Vercingetorix, Bound" and "Halo: bound" not in t:
            t = add_macro(t, "Halo: bound (grey)", '[h: setHalo("#8A8A8A")][h: broadcast("Vercingetorix: grey halo.", "gm")]', "S7", color="gray")
            t = add_macro(t, "Halo: clear", '[h: setHalo("None")]', "S7", color="gray")
            stats["halo buttons"] = stats.get("halo buttons", 0) + 2
        if nm == "Aderloper" and "Halo: near" not in t:
            t = add_macro(t, "Halo: near the box (red)", '[h: setHalo("#AA2222")][h: broadcast("Aderloper: red halo.", "gm")]', "S7", color="red")
            t = add_macro(t, "Halo: burned (clear)", '[h: setHalo("None")]', "S7", color="gray")
            stats["halo buttons"] = stats.get("halo buttons", 0) + 2
        if nm == "S7 Tension" and "S7 Ritual panel" not in t:
            t = add_macro(t, "S7 Ritual panel", '[h, macro("ritual@lib:' + LORE_NS + '"): ""][h: abort(0)]', "Ritual", color="black")
        if t != t0:
            z.x = z.x[:st] + t + z.x[en:]
    log.append(f"halos: {stats}")
    # 9. lore tier 2: the English 'Extra' text from s7_kamers_ontwerp.md, released by the GM per object
    ex = _extras()
    n9 = 0
    for st, en, nm, ind in reversed(tokens_in(z.x)):
        if not nm.startswith("S7_Obj_"):
            continue
        code = nm.split("_")[2]
        if code not in ex:
            continue
        t = z.x[st:en]
        if "&lt;!--tier2--&gt;" in t:
            continue
        clip, text = ex[code]
        tag = xml_esc("<!--tier2-->" + text + "<!--/tier2--><!--audio:" + clip + ".wav-->")
        t = re.sub(r"(<gmNotes>)(.*?)(</gmNotes>)", lambda m: m.group(1) + m.group(2) + "\n" + tag + m.group(3), t, count=1, flags=re.S)
        t = add_macro(t, "Lore: tier 2 on/off", '[h: x = 1 - getState("Lore2")][h: setState("Lore2", x)]'
                      '[h: broadcast("<b>" + getName() + "</b>: lore tier 2 " + if(x, "released (players see the extra text in the popup)", "hidden") + ".", "gm")]',
                      "Lore", color="teal")
        z.x = z.x[:st] + t + z.x[en:]
        n9 += 1
    log.append(f"lore tier 2 text + 'Lore: tier 2 on/off' button on {n9} objects (codes {sorted(ex)})")
    s = z.put(s)
    # 7. initiative: Hide NPCs on every map
    n7 = s.count("<hideNPC>false</hideNPC>")
    s = s.replace("<hideNPC>false</hideNPC>", "<hideNPC>true</hideNPC>")
    log.append(f"initiative 'Hide NPCs' on: {n7} maps")
    # 4. GM panel button
    if "S7 Ritual panel</label>" not in s.split("<gmMacroButtonProperties>")[1].split("</gmMacroButtonProperties>")[0]:
        b = GM_PANEL_BTN.format(uuid=_uuid.uuid4(), idx=900, label="S7 Ritual panel",
                                cmd=xml_esc('[h, macro("ritual@lib:' + LORE_NS + '"): ""][h: abort(0)]'))
        i = s.index("</gmMacroButtonProperties>")
        i = s.rindex("\n", 0, i) + 1
        s = s[:i] + "      " + b + s[i:]
        log.append("GM panel button 'S7 Ritual panel'")
    return s


STATUS_STATES = {"Alive": (60, 170, 60), "Missing": (230, 140, 20)}


def _state_xml(name, rgb, order):
    """A campaign state like Lore2 (coloured dot), but players see it (showOthers)."""
    x = LORE2_STATE.replace("<string>Lore2</string>", f"<string>{name}</string>").replace("<name>Lore2</name>", f"<name>{name}</name>")
    x = x.replace("<order>52</order>", f"<order>{order}</order>").replace("<group>S7</group>", "<group>Status</group>")
    x = x.replace("<showOwner>false</showOwner>", "<showOwner>true</showOwner>").replace("<showOthers>false</showOthers>", "<showOthers>true</showOthers>")
    x = re.sub(r"<red>\d+</red>", f"<red>{rgb[0]}</red>", x)
    x = re.sub(r"<green>\d+</green>", f"<green>{rgb[1]}</green>", x)
    x = re.sub(r"<blue>\d+</blue>", f"<blue>{rgb[2]}</blue>", x)
    return x.replace("<corner>SOUTH_EAST</corner>", "<corner>NORTH_EAST</corner>")


def _asset(data, ext, label):
    import hashlib
    md5 = hashlib.md5(data).hexdigest()
    new_assets[md5] = ((f"<net.rptools.maptool.model.Asset>\n  <id>\n    <id>{md5}</id>\n  </id>\n"
                        f"  <name>{xml_esc(label)}</name>\n  <extension>{ext}</extension>\n"
                        f"  <type>IMAGE</type>\n</net.rptools.maptool.model.Asset>\n"), ext, data)
    return md5


def _rptok_images(path):
    """(image bytes, ext, portrait bytes or None) from an .rptok (zip with content.xml + assets/<md5>.<ext>)."""
    with zipfile.ZipFile(path) as z:
        c = z.read("content.xml").decode("utf-8", "ignore")
        names = z.namelist()

        def get(md5):
            f = next((n for n in names if n.startswith(f"assets/{md5}.")), None)
            return (z.read(f), f.rsplit(".", 1)[1]) if f else (None, None)
        img = re.search(r"<imageAssetMap>.*?<id>([0-9a-f]{32})</id>", c, re.S)
        por = re.search(r"<portraitImage>\s*<id>([0-9a-f]{32})</id>", c)
        data, ext = get(img.group(1)) if img else (None, None)
        pdata = get(por.group(1))[0] if por else None
        return data, ext, pdata


def rich_token(name, md5, w, h, layer, visible, notes, gm_notes, portrait=None, handout=None, states=(), ttype="NPC"):
    """Like plain_token, plus width/height, Portrait, Handout and states (all built-in token fields)."""
    st = "".join(f"<entry><string>{k}</string><boolean>true</boolean></entry>" for k in states)
    xml = (f"<net.rptools.maptool.model.Token><id reference=\"../../net.rptools.maptool.model.GUID\"/>"
           f"<beingImpersonated>false</beingImpersonated><exposedAreaGUID><baGUID>{guid()}</baGUID></exposedAreaGUID>"
           f"<imageAssetMap><entry><null/><net.rptools.lib.MD5Key><id>{md5}</id></net.rptools.lib.MD5Key></entry></imageAssetMap>"
           f"<x>{{X}}</x><y>{{Y}}</y><z>0</z><anchorX>0</anchorX><anchorY>0</anchorY><sizeScale>1.0</sizeScale>"
           f"<lastX>0</lastX><lastY>0</lastY><snapToScale>false</snapToScale><width>{w}</width><height>{h}</height>"
           f"<isoWidth>{w}</isoWidth><isoHeight>{h}</isoHeight><scaleX>1.0</scaleX><scaleY>1.0</scaleY><sizeMap/>"
           f"<snapToGrid>false</snapToGrid><isVisible>{'true' if visible else 'false'}</isVisible>"
           f"<visibleOnlyToOwner>false</visibleOnlyToOwner><vblColorSensitivity>-1</vblColorSensitivity>"
           f"<alwaysVisibleTolerance>2</alwaysVisibleTolerance><isAlwaysVisible>false</isAlwaysVisible>"
           f"<name>{xml_esc(name)}</name><ownerList/><ownerType>0</ownerType><tokenShape>TOP_DOWN</tokenShape>"
           f"<tokenType>{ttype}</tokenType><layer>{layer}</layer><propertyType>Basic</propertyType>"
           f"<tokenOpacity>1.0</tokenOpacity><isFlippedX>false</isFlippedX><isFlippedY>false</isFlippedY>"
           f"<isFlippedIso>false</isFlippedIso>"
           + (f"<charsheetImage><id>{handout}</id></charsheetImage>" if handout else "")
           + (f"<portraitImage><id>{portrait}</id></portraitImage>" if portrait else "")
           + f"<uniqueLightSources class=\"linked-hash-map\"/><lightSourceList/>"
           f"<hasSight>false</hasSight><notes>{xml_esc(notes)}</notes><gmNotes>{xml_esc(gm_notes)}</gmNotes>"
           f"<gmNotesType>text/plain</gmNotesType><propertyMapCI><store/></propertyMapCI>"
           + (f"<state>{st}</state>" if st else "<state/>")
           + f"<macroPropertiesMap/><speechMap/></net.rptools.maptool.model.Token>")
    xml = xml.replace("><", ">\n  <")
    return (f"<entry><net.rptools.maptool.model.GUID><baGUID>{guid()}</baGUID></net.rptools.maptool.model.GUID>"
            f"{xml}</entry>")


def _label(text, x, y, size=28):
    return (f"<entry><net.rptools.maptool.model.GUID><baGUID>{guid()}</baGUID></net.rptools.maptool.model.GUID>"
            f"<net.rptools.maptool.model.Label><id reference=\"../../net.rptools.maptool.model.GUID\"/>"
            f"<label>{xml_esc(text)}</label><x>{x}</x><y>{y}</y><showBackground>true</showBackground>"
            f"<showBorder>true</showBorder><borderArc>10</borderArc><borderColor>-16777216</borderColor><borderWidth>2</borderWidth>"
            f"<foregroundColor>-16777216</foregroundColor><backgroundColor>-1323064</backgroundColor><fontSize>{size}</fontSize>"
            f"</net.rptools.maptool.model.Label></entry>")


def step9_handouts(s, work, log):
    """Map 'Handouts': every handout the players received and every NPC they met (s7_handouts_people.json),
    rows per session, built-in Handout/Portrait/Notes and status states. Old handout images go to the GM layer."""
    import json
    spec = json.loads((HERE / "s7_handouts_people.json").read_text(encoding="utf-8"))
    # status states
    for i, (nm, rgb) in enumerate(STATUS_STATES.items()):
        if f"<string>{nm}</string>\n          <net.rptools.maptool.client.ui.token.ColorDotTokenOverlay>" not in s:
            k = s.index("</tokenStates>")
            k = s.rindex("\n", 0, k) + 1
            s = s[:k] + _state_xml(nm, rgb, 60 + i) + s[k:]
            log.append(f"campaign state '{nm}' (players see it)")
    z = Zone(s, "Handouts")
    if "S7 Handouts</label>" in z.x:
        log.append("Handouts map already built: skipped")
        return z.put(s)
    # old handout images: keep, but GM layer and hidden
    n_old = 0
    for st, en, nm, ind in reversed(tokens_in(z.x)):
        t = z.x[st:en]
        t2 = re.sub(r"(\n" + ind + r"<layer>)\w+(</layer>)", r"\1GM\2", t, count=1)
        t2 = re.sub(r"(\n" + ind + r"<isVisible>)\w+(</isVisible>)", r"\1false\2", t2, count=1)
        if t2 != t:
            z.x = z.x[:st] + t2 + z.x[en:]
            n_old += 1
    log.append(f"old handout tokens to GM layer, hidden: {n_old}")
    ROW, X0, PX0 = 420, 300, 4600       # px per session row; handouts from x=300, people from x=4600
    entries, labels = [], [_label("S7 Handouts", X0, 60, 40), _label("People we met", PX0, 60, 40)]
    sess_y = {s_: 200 + (s_ - 1) * ROW for s_ in range(1, 7)}
    for s_, y in sess_y.items():
        labels.append(_label(f"Session {s_}", 40, y + 150))
    col = {}
    gm_row_y = 200 + 6 * ROW + 120
    # no label on the GM row: labels are public and would tell players that more handouts exist
    gx = X0
    n_h = n_hidden = 0
    for h in spec["handouts"]:
        private = h["notes_en"].startswith("Private")
        if h.get("image"):
            data = (BASE / h["image"]).read_bytes()
            md5 = _asset(data, h["image"].rsplit(".", 1)[1].lower(), h["id"])
        else:
            md5 = _asset(marker_png("DOC", (60, 45, 30, 255), (230, 210, 170, 255)), "png", h["id"])
        title = h.get("title") or h["id"]
        notes = h["notes_en"]
        gm = ("Gegeven aan tafel" if h["given"] else "Nog niet gegeven") + f" ({h.get('evidence', '')})."
        if private:
            gm += " PRIVE: alleen voor de genoemde speler. Toon het hem/haar met rechtsklik > Show Handout, of zet het token zichtbaar."
        if h["given"] and not private:
            s_ = h["session"] or 1
            x = X0 + col.get(s_, 0) * 230
            col[s_] = col.get(s_, 0) + 1
            entries.append(rich_token(title, md5, 200, 280, "TOKEN", True, notes, gm, portrait=md5, handout=md5)
                           .replace("{X}", str(x)).replace("{Y}", str(sess_y[s_])))
            n_h += 1
        else:
            entries.append(rich_token(title, md5, 150, 210, "GM", False, notes, gm, portrait=md5, handout=md5)
                           .replace("{X}", str(gx)).replace("{Y}", str(gm_row_y)))
            gx += 170
            n_hidden += 1
    pcol = {}
    n_p = 0
    for p in spec["people"]:
        img = por = None
        if p.get("rptok"):
            data, ext, pdata = _rptok_images(BASE / p["rptok"])
            if data:
                img = _asset(data, ext, p["name"])
                por = _asset(pdata, "png", p["name"] + " portrait") if pdata else img
        if not img:
            initials = "".join(w[0] for w in re.sub(r"\(.*?\)", "", p["name"]).split()[:2]).upper()
            img = por = _asset(marker_png(initials, (40, 40, 60, 255), (220, 200, 150, 255)), "png", p["name"])
        s_ = p["session_met"] or 1
        x = PX0 + pcol.get(s_, 0) * 170
        pcol[s_] = pcol.get(s_, 0) + 1
        state = {"alive": "Alive", "dead": "Dead", "missing": "Missing"}[p["status"]]
        entries.append(rich_token(p["name"], img, 140, 140, "TOKEN", True, p["notes_en"],
                                  p.get("gm_notes_nl", "") + f" | Bron: {p.get('evidence', '')}", portrait=por, states=(state,))
                       .replace("{X}", str(x)).replace("{Y}", str(sess_y[s_] + 60)))
        n_p += 1
    append_tokens(z, entries)
    z.x = z.x.replace('<labels class="linked-hash-map"/>', '<labels class="linked-hash-map">' + "".join(labels) + "</labels>", 1)
    s = z.put(s)
    log.append(f"Handouts map: {n_h} handouts visible (rows per session), {n_hidden} on the GM layer, {n_p} people with status state; {len(labels)} labels")
    return s


def step10_fixes(s, work, log):
    """QA D2 (new player name) + audit fixes of 12 dec (see s7_fixes.py)."""
    sys.path.insert(0, str(HERE))
    import s7_fixes
    return s7_fixes.step10(s, work, log, sys.modules[__name__])


def step11_fixes_r8(s, work, log):
    """Round 8/10 fixes (s7_fixes_r8.py): audio paths out of player chat, Lair /me, Summon line, Iris-only K2/K5."""
    sys.path.insert(0, str(HERE))
    import s7_fixes_r8
    return s7_fixes_r8.patch(s, log)


def step12_fixes_r13(s, work, log):
    """Round 13 fixes (s7_fixes_r13.py): BloodOmenss hidden until portal/room view, recharge rolls, I1 Iris-only,
    clean token names, GM text out of player Notes. Gets this module so the library lands in *our* extra_files."""
    sys.path.insert(0, str(HERE))
    import s7_fixes_r13
    return s7_fixes_r13.patch(s, log, sys.modules[__name__])


def step13_fixes_r15(s, work, log):
    """Round 15 fix (s7_fixes_r15.py): lib onCampaignLoad macros no longer write lib properties on player clients
    (those writes raced with other players' connects: NullPointerException "zone" is null)."""
    sys.path.insert(0, str(HERE))
    import s7_fixes_r15
    return s7_fixes_r15.patch(s, log)


def step14_fixes_r16(s, work, log):
    """Round 16 (GM walkthrough 12 dec, s7_fixes_r16.py): cut-monster buttons relabelled (GESCHRAPT), Vercingetorix
    Gergovia line, the war god's voice lines, shadow wolves / DC 16 note in Mars phase 1."""
    sys.path.insert(0, str(HERE))
    import s7_fixes_r16
    return s7_fixes_r16.patch(s, log)


def step15_fixes_r17(s, work, log):
    """Round 17 (s7_fixes_r17.py): object player notes from the design doc, Iris hidden, ritual panel rebuilt."""
    sys.path.insert(0, str(HERE))
    import s7_fixes_r17
    s = s7_fixes_r17.patch(s, log, sys.modules[__name__])
    s7_fixes_r17.library(sys.modules[__name__], log)
    return s


STEPS = {1: step1_walls_fog, 2: step2_blood_tokens, 3: step3_fort, 4: step4_pcs, 5: step5_objects, 6: step6_macros, 7: step7_lore_owner, 8: step8_atmosphere, 9: step9_handouts, 10: step10_fixes,
         11: step11_fixes_r8, 12: step12_fixes_r13, 13: step13_fixes_r15, 14: step14_fixes_r16, 15: step15_fixes_r17}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=os.environ.get("S7_WORK", "/tmp/s7_build"))
    ap.add_argument("--steps", default="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15")
    ap.add_argument("--fresh", action="store_true", help="start again from 3nov.cmpgn")
    ap.add_argument("--dst", help="write here instead of Maptool/campaigns/5e/s7_finale.cmpgn (scratch rebuild)")
    a = ap.parse_args()
    global DST
    if a.dst:
        DST = Path(a.dst).resolve()
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    if a.fresh or not DST.exists():
        shutil.copy2(SRC, DST)
        print(f"copied {SRC.name} -> {DST.name}")
    n0, bad0 = ref_check(zipfile.ZipFile(DST).read("content.xml").decode("utf-8"))
    print(f"baseline references: {n0}, broken: {len(bad0)}")
    for k in [int(x) for x in a.steps.split(",")]:
        backup = work / f"s7_finale.before_step{k}.cmpgn"
        shutil.copy2(DST, backup)
        s = zipfile.ZipFile(backup).read("content.xml").decode("utf-8")
        log = []
        s = STEPS[k](s, work, log)
        n, bad = ref_check(s)
        added = write_cmpgn(backup, DST, s)
        ok, tail = inspect_check(DST)
        print(f"== step {k}: {STEPS[k].__name__}")
        for line in log:
            print("   " + line)
        print(f"   new assets: {added}; references: {n} (broken {len(bad)}); --check: {'PASS' if ok else 'FAIL'}")
        print("   " + tail.replace("\n", "\n   "))
        if bad or not ok:
            shutil.copy2(backup, DST)
            print(f"   ROLLBACK: restored {backup.name}; first broken refs: {bad[:5]}")
            sys.exit(1)


if __name__ == "__main__":
    main()
