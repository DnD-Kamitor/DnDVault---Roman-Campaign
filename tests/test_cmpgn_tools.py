"""Tests for scripts/maptool (cmpgn_inspect / cmpgn_diff).

The fixture is a tiny synthetic MapTool campaign built in code (no third-party maps,
no binary files committed). It mirrors the real 1.18.8 layout: content.xml with
XStream `reference=` paths, properties.xml, assets/<md5> descriptors + assets/<md5>.png.
"""
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts/maptool"))
from cmpgn_lib import Campaign, px_to_cell  # noqa: E402
from cmpgn_diff import diff_reports  # noqa: E402

PNG_1X1 = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c6360000002000154a24f5b0000000049454e44ae426082")
IMG = "a" * 32       # good image
MAPIMG = "b" * 32    # background map image
MISSING = "c" * 32   # referenced, not in archive
BROKEN = "d" * 32    # malformed descriptor
MEDIUM = "fwABAc9lFSoFAAAAKgABAQ=="


def token(guid, name, x, y, layer="TOKEN", img=IMG, macros=(), free=None, visible=True,
          img_ref=None, owner_all=False):
    if img_ref:
        image = f'<net.rptools.lib.MD5Key reference="{img_ref}"/>'
    else:
        image = f"<net.rptools.lib.MD5Key><id>{img}</id></net.rptools.lib.MD5Key>"
    mac = "".join(
        f"<entry><int>{i}</int><net.rptools.maptool.model.MacroButtonProperties>"
        f"<label>{m}</label><command>/me {m}</command></net.rptools.maptool.model.MacroButtonProperties></entry>"
        for i, m in enumerate(macros, 1))
    size = (f"<snapToScale>false</snapToScale><width>{free[0]}</width><height>{free[1]}</height>"
            f"<scaleX>1.0</scaleX><scaleY>1.0</scaleY>") if free else "<snapToScale>true</snapToScale>"
    return f"""<entry><net.rptools.maptool.model.GUID><baGUID>{guid}</baGUID></net.rptools.maptool.model.GUID>
<net.rptools.maptool.model.Token><id reference="../../net.rptools.maptool.model.GUID"/>
<imageAssetMap><entry><null/>{image}</entry></imageAssetMap>
<x>{x}</x><y>{y}</y>{size}
<sizeMap><entry><string>net.rptools.maptool.model.SquareGrid</string>
<net.rptools.maptool.model.GUID><baGUID>{MEDIUM}</baGUID></net.rptools.maptool.model.GUID></entry></sizeMap>
<isVisible>{str(visible).lower()}</isVisible><visibleOnlyToOwner>false</visibleOnlyToOwner>
<name>{name}</name><ownerList/><ownerType>{1 if owner_all else 0}</ownerType>
<tokenType>NPC</tokenType><layer>{layer}</layer>
<macroPropertiesMap>{mac}</macroPropertiesMap></net.rptools.maptool.model.Token></entry>"""


def build(path, tokens=None, zone_name="Test Map"):
    if tokens is None:
        tokens = [
            token("TOK1", "Legionary", 110, 70, owner_all=True),
            # XStream back-reference to TOK1's image key (5 levels up to tokenMap)
            token("TOK2", "Legionary 2", 160, 70,
                  img_ref="../../../../../entry/net.rptools.maptool.model.Token/imageAssetMap/entry/net.rptools.lib.MD5Key"),
            token("TOK3", "Hidden Cultist", 210, 120, layer="HIDDEN"),
            token("TOK4", "Lib:Test", 10, 20, macros=("onCampaignLoad", "Attack")),
            token("TOK5", "Ghost", 260, 120, img=MISSING, visible=False),
            token("MAP1", "Dungeon map", 10, 20, layer="BACKGROUND", img=MAPIMG, free=(1000, 500)),
        ]
    content = f"""<net.rptools.maptool.util.PersistenceUtil_-PersistedCampaign><campaign>
<id><baGUID>CAMP</baGUID></id>
<zones class="java.util.Collections$SynchronizedMap" serialization="custom">
<java.util.Collections_-SynchronizedMap><default><m class="linked-hash-map"><entry>
<net.rptools.maptool.model.GUID><baGUID>ZONE1</baGUID></net.rptools.maptool.model.GUID>
<net.rptools.maptool.model.Zone><id reference="../../net.rptools.maptool.model.GUID"/>
<grid class="net.rptools.maptool.model.SquareGrid"><offsetX>10</offsetX><offsetY>20</offsetY><size>50</size></grid>
<unitsPerCell>5.0</unitsPerCell><drawables/><gmDrawables/><objectDrawables/><backgroundDrawables/>
<labels class="linked-hash-map"/><tokenMap>{''.join(tokens)}</tokenMap>
<initiativeList><tokens><net.rptools.maptool.model.InitiativeList_-TokenInitiative><id><baGUID>TOK1</baGUID></id>
</net.rptools.maptool.model.InitiativeList_-TokenInitiative></tokens></initiativeList>
<hasFog>true</hasFog>
<topology><curves><sun.awt.geom.Order0><direction>1</direction><x>60.0</x><y>70.0</y></sun.awt.geom.Order0>
<sun.awt.geom.Order1><direction>1</direction><x0>60.0</x0><y0>70.0</y0><x1>60.0</x1><y1>170.0</y1></sun.awt.geom.Order1>
<sun.awt.geom.Order1><direction>-1</direction><x0>160.0</x0><y0>70.0</y0><x1>160.0</x1><y1>170.0</y1></sun.awt.geom.Order1>
</curves></topology><hillVbl/><pitVbl/><coverVbl/>
<topologyTerrain><curves><sun.awt.geom.Order1 reference="../../../topology/curves/sun.awt.geom.Order1"/>
<sun.awt.geom.Order1 reference="../../../topology/curves/sun.awt.geom.Order1[2]"/></curves></topologyTerrain>
<backgroundPaint class="net.rptools.maptool.model.drawing.DrawableColorPaint"><color>-1</color></backgroundPaint>
<name>{zone_name}</name><isVisible>true</isVisible><visionType>OFF</visionType><lightingStyle>OVERTOP</lightingStyle>
</net.rptools.maptool.model.Zone></entry></m></default></java.util.Collections_-SynchronizedMap></zones>
<name>Fixture</name><campaignProperties/>
<macroButtonProperties><net.rptools.maptool.model.MacroButtonProperties><label>Campaign Hello</label>
</net.rptools.maptool.model.MacroButtonProperties></macroButtonProperties>
<gmMacroButtonProperties/></campaign>
<currentZoneId reference="../campaign/zones/java.util.Collections_-SynchronizedMap/default/m/entry/net.rptools.maptool.model.GUID"/>
</net.rptools.maptool.util.PersistenceUtil_-PersistedCampaign>"""
    props = ("<map><entry><string>campaignVersion</string><string>1.15.0</string></entry>"
             "<entry><string>version</string><string>1.18.8</string></entry></map>")

    def desc(md5, name):
        return (f"<net.rptools.maptool.model.Asset><id><id>{md5}</id></id><name>{name}</name>"
                f"<extension>png</extension><type>IMAGE</type></net.rptools.maptool.model.Asset>")

    with zipfile.ZipFile(path, "w") as z:
        z.writestr("content.xml", content)
        z.writestr("properties.xml", props)
        for md5, name in ((IMG, "legionary"), (MAPIMG, "map")):
            z.writestr(f"assets/{md5}", desc(md5, name))
            z.writestr(f"assets/{md5}.png", PNG_1X1)
        z.writestr(f"assets/{BROKEN}", "<net.rptools.maptool.model.Asset><id><id>")  # truncated XML
        z.writestr(f"assets/{BROKEN}.png", PNG_1X1)
        z.writestr("libraries/libraries.json", "{}")
    return path


@pytest.fixture
def camp(tmp_path):
    return build(tmp_path / "fixture.cmpgn")


def tok(report, name):
    return next(t for t in report["zones"][0]["tokens"] if t["name"] == name)


def test_px_to_cell_matches_maptool_squaregrid():
    assert px_to_cell(110, 70, 50, 10, 20) == [2, 1]
    assert px_to_cell(9, 19, 50, 10, 20) == [-1, -1]   # floor, not truncation
    assert px_to_cell(10, 20, 50, 10, 20) == [0, 0]


def test_zone_grid_and_current_zone(camp):
    r = Campaign(camp).report()
    z = r["zones"][0]
    assert r["current_zone"] == "Test Map"
    assert z["grid"] == {"type": "SquareGrid", "size": 50, "offset": [10, 20], "units_per_cell": 5.0}
    assert z["layers"] == {"TOKEN": 4, "GM": 1, "BACKGROUND": 1}
    assert z["initiative"] == ["Legionary"]
    assert r["properties"]["version"] == "1.18.8"


def test_token_positions_sizes_and_flags(camp):
    r = Campaign(camp).report()
    leg = tok(r, "Legionary")
    assert leg["cell"] == [2, 1] and leg["size"] == "Medium" and leg["owner"] == "ALL"
    assert tok(r, "Hidden Cultist")["layer"] == "GM"          # HIDDEN is the old name of GM
    assert tok(r, "Ghost")["visible_to_players"] is False
    bg = tok(r, "Dungeon map")
    assert bg["size"] == "free" and bg["cells_wh"] == [20.0, 10.0]
    assert bg["grid_aligned_origin"] is True


def test_xstream_reference_is_resolved(camp):
    r = Campaign(camp).report()
    assert tok(r, "Legionary 2")["images"] == [IMG]
    assert tok(r, "Legionary 2")["id"] == "TOK2"


def test_lib_token_and_macros(camp):
    r = Campaign(camp).report()
    assert r["lib_tokens"] == [{"name": "Lib:Test", "zone": "Test Map", "macros": ["onCampaignLoad", "Attack"]}]
    assert r["campaign_macros"] == ["Campaign Hello"]


def test_missing_and_broken_assets(camp):
    r = Campaign(camp).report()
    assert r["assets"]["missing"] == [MISSING]
    assert BROKEN in r["assets"]["broken"]
    assert tok(r, "Ghost")["image_missing"] == [MISSING]
    assert tok(r, "Legionary")["image_missing"] == []


def test_asset_not_in_asset_map_is_flagged(tmp_path):
    """MapTool only loads assets listed in content.xml <assetMap>; others are a red X (S7 build, 11 dec 2026)."""
    p = build(tmp_path / "am.cmpgn")
    with zipfile.ZipFile(p) as z:
        files = {n: z.read(n) for n in z.namelist()}
    c = files["content.xml"].decode()
    c = c.replace("</campaign>", "</campaign><assetMap><entry><net.rptools.lib.MD5Key><id>"
                  + IMG + "</id></net.rptools.lib.MD5Key><null/></entry></assetMap>")
    files["content.xml"] = c.encode()
    with zipfile.ZipFile(p, "w") as z:
        for n, d in files.items():
            z.writestr(n, d)
    r = Campaign(p).report()
    assert r["assets"]["not_listed"] == [MAPIMG]


def test_vbl_detected_with_cell_bbox(camp):
    z = Campaign(camp).report()["zones"][0]
    assert z["vbl"]["topology"]["present"] and z["vbl"]["topology"]["curves"] == 3
    assert z["vbl"]["topology"]["bbox_cells"] == [1, 1, 3, 3]
    # MBL made of XStream references to the VBL edges must resolve to the same box
    assert z["vbl"]["topologyTerrain"]["curves"] == 2
    assert z["vbl"]["topologyTerrain"]["bbox_cells"] == [1, 1, 3, 3]


def test_inspect_is_read_only_and_check_flag(camp):
    before = camp.read_bytes()
    script = BASE / "scripts/maptool/cmpgn_inspect.py"
    out = subprocess.run([sys.executable, str(script), str(camp), "--json"], capture_output=True, text=True)
    assert out.returncode == 0 and json.loads(out.stdout)["zones"][0]["name"] == "Test Map"
    chk = subprocess.run([sys.executable, str(script), str(camp), "--check"], capture_output=True, text=True)
    assert chk.returncode == 1 and "MISSING asset" in chk.stdout
    assert camp.read_bytes() == before


def test_diff_detects_move_add_remove_rename(tmp_path):
    a = build(tmp_path / "a.cmpgn")
    b = build(tmp_path / "b.cmpgn", zone_name="Renamed Map", tokens=[
        token("TOK1", "Legionary", 160, 120, owner_all=True),        # moved 1 cell right, 1 down
        token("TOK3", "Hidden Cultist", 210, 120, layer="TOKEN"),    # revealed GM -> TOKEN
        token("TOK4", "Lib:Test", 10, 20, macros=("onCampaignLoad",)),
        token("NEW1", "Wolf", 60, 70),
        token("MAP1", "Dungeon map", 10, 20, layer="BACKGROUND", img=MAPIMG, free=(1000, 500)),
    ])
    d = diff_reports(Campaign(a).report(), Campaign(b).report())
    z = d["zones_changed"][0]
    assert z["settings"]["name"] == ["Test Map", "Renamed Map"]
    assert [t["name"] for t in z["tokens_added"]] == ["Wolf"]
    assert sorted(t["name"] for t in z["tokens_removed"]) == ["Ghost", "Legionary 2"]
    ch = {t["name"]: t["changes"] for t in z["tokens_changed"]}
    assert ch["Legionary"]["cell"] == [[2, 1], [3, 2]]
    assert ch["Hidden Cultist"]["layer"] == ["GM", "TOKEN"]
    assert ch["Lib:Test"]["macros"]["removed"] == ["Attack"]
    assert d["campaign"]["current_zone"] == ["Test Map", "Renamed Map"]


def test_diff_identical_is_empty(camp):
    r = Campaign(camp).report()
    d = diff_reports(r, Campaign(camp).report())
    assert not d["zones_changed"] and not d["campaign"]


def test_render_draws_map_and_grid(camp, tmp_path):
    from PIL import Image
    out = tmp_path / "r.png"
    script = BASE / "scripts/maptool/cmpgn_render.py"
    res = subprocess.run([sys.executable, str(script), str(camp), "--map", "Test", "--out", str(out),
                          "--cell", "10"], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    im = Image.open(out)
    # background image is 1000x500 MapTool px = 20x10 cells -> 200x100 output px at 10 px/cell
    assert abs(im.width - 201) <= 1 and abs(im.height - 101) <= 1
    assert "grid 50px offset (10,20)" in res.stdout
    # VBL rectangle x 60..160, y 70..170 is filled inside and not outside (0.2 output px per MapTool px)
    px = im.convert("RGB").load()
    inside, outside = px[(115 - 10) * 0.2, (125 - 20) * 0.2], px[(400 - 10) * 0.2, (300 - 20) * 0.2]
    assert inside != outside and inside[2] > outside[2]
