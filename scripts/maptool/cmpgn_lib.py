"""Read-only parser for MapTool campaign files (.cmpgn), MapTool 1.18.x.

A .cmpgn is a zip (MapTool's PackedFile):
  content.xml          XStream serialization of PersistenceUtil$PersistedCampaign
  properties.xml       version + campaignVersion
  assets/<md5>         XML descriptor (net.rptools.maptool.model.Asset: id, name, extension, type)
  assets/<md5>.<ext>   the binary image/sound data
  data/game-data.json, libraries/libraries.json   (1.11+ game data / add-on libraries)
Campaign thumbnails are NOT in the zip; MapTool writes them to <datadir>/campaignthumbs/.

Sources: github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/maptool/util/PersistenceUtil.java
         github.com/RPTools/maptool/blob/1.18.8/src/main/java/net/rptools/lib/io/PackedFile.java

This module never writes. It opens the zip read-only.
"""
from __future__ import annotations

import json
import re
import zipfile
import xml.etree.ElementTree as ET

MD5_RE = re.compile(r"^[0-9a-f]{32}$")

# Default footprints (src/main/resources/net/rptools/maptool/model/*GridFootprints.xml, 1.18.8).
# value = (name, cells occupied per side on a square grid; Fine..Small occupy 1 cell but draw smaller)
FOOTPRINTS = {
    "fwABAc1lFSoBAAAAKgABAQ==": ("Fine", 1),
    "fwABAc1lFSoCAAAAKgABAQ==": ("Diminutive", 1),
    "fwABAc5lFSoDAAAAKgABAA==": ("Tiny", 1),
    "fwABAc5lFSoEAAAAKgABAA==": ("Small", 1),
    "fwABAc9lFSoFAAAAKgABAQ==": ("Medium", 1),
    "fwABAdBlFSoGAAAAKgABAA==": ("Large", 2),
    "fwABAdBlFSoHAAAAKgABAA==": ("Huge", 3),
    "fwABAdFlFSoIAAAAKgABAQ==": ("Gargantuan", 4),
    "fwABAeFlFSoJAAAAKgABAQ==": ("Colossal", 6),
    # hex footprints that sometimes end up on tokens copied from hex maps
    "fwABAQllXDgBAAAAOAABAQ==": ("hex-Medium", 1),
    "fwABAQllXDgCAAAAOAABAQ==": ("hex-Large", 2),
    "fwABAQllXDgDAAAAOAABAQ==": ("hex-Huge", 3),
}

VBL_FIELDS = {  # zone field -> meaning
    "topology": "wall VBL",
    "hillVbl": "hill VBL",
    "pitVbl": "pit VBL",
    "coverVbl": "cover VBL",
    "topologyTerrain": "MBL",
}


# --------------------------------------------------------------------------- XStream helpers
class XS:
    """ElementTree wrapper that resolves XStream `reference="../a/b[2]"` paths."""

    def __init__(self, root: ET.Element):
        self.root = root
        self.parent = {c: p for p in root.iter() for c in p}

    def deref(self, el):
        seen = 0
        while el is not None and "reference" in el.attrib and seen < 50:
            el = self._walk(el, el.attrib["reference"])
            seen += 1
        return el

    def _walk(self, el, path):
        cur = el
        for step in path.split("/"):
            if cur is None:
                return None
            if step == "..":
                cur = self.parent.get(cur)
                continue
            m = re.match(r"^(.+?)(?:\[(\d+)\])?$", step)
            tag, idx = m.group(1), int(m.group(2) or 1)
            kids = [c for c in cur if c.tag == tag]
            cur = kids[idx - 1] if len(kids) >= idx else None
        return cur

    def text(self, el, path, default=None):
        node = el.find(path) if el is not None else None
        node = self.deref(node)
        if node is None or node.text is None:
            return default
        return node.text.strip()


def _bool(v):
    return str(v).strip().lower() == "true"


def _num(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def _guid(xs, el):
    el = xs.deref(el)
    if el is None:
        return None
    g = el.find("baGUID")
    return g.text.strip() if g is not None and g.text else None


def area_info(el, xs=None):
    """Summarise a serialized java.awt.geom.Area (curves of sun.awt.geom.OrderN).
    Curves can be XStream references to identical curves elsewhere (MBL often shares VBL edges)."""
    if el is None:
        return {"present": False, "curves": 0}
    curves = el.find("curves")
    items = list(curves) if curves is not None else []
    if xs is not None:
        items = [xs.deref(c) for c in items]
        items = [c for c in items if c is not None]
    xs, ys = [], []
    for c in items:
        for f in c:
            if f.text is None:
                continue
            if re.match(r"^c?x\d*$", f.tag):
                xs.append(_num(f.text))
            elif re.match(r"^c?y\d*$", f.tag):
                ys.append(_num(f.text))
    info = {"present": bool(items), "curves": len(items)}
    if xs and ys:
        info["bbox_px"] = [min(xs), min(ys), max(xs), max(ys)]
    return info


# --------------------------------------------------------------------------- grid maths
def px_to_cell(x, y, size, ox, oy):
    """SquareGrid.convert(ZonePoint): floor((x - offsetX) / size)."""
    if not size:
        return None
    return [int((x - ox) // size), int((y - oy) // size)]


# --------------------------------------------------------------------------- main parser
class Campaign:
    def __init__(self, path):
        self.path = str(path)
        self.zip = zipfile.ZipFile(self.path, "r")
        self.names = set(self.zip.namelist())
        self.problems: list[str] = []
        self.properties = self._properties()
        self.root = ET.fromstring(self.zip.read("content.xml"))
        self.xs = XS(self.root)
        self.assets = self._assets()

    # -- archive level
    def _properties(self):
        out = {}
        if "properties.xml" not in self.names:
            self.problems.append("properties.xml missing")
            return out
        try:
            r = ET.fromstring(self.zip.read("properties.xml"))
            for e in r.findall("entry"):
                kids = list(e)
                if len(kids) == 2:
                    out[kids[0].text] = kids[1].text
        except ET.ParseError as e:
            self.problems.append(f"properties.xml unreadable: {e}")
        return out

    def _assets(self):
        """Validate every assets/<md5> descriptor and its data file."""
        assets = {}
        data_files = {}
        for n in self.names:
            m = re.match(r"^assets/([0-9a-f]{32})(?:\.(\w+))?$", n)
            if not m:
                continue
            if m.group(2):
                data_files[m.group(1)] = n
            else:
                assets[m.group(1)] = {"descriptor": n, "ok": True, "issues": []}
        for md5, a in assets.items():
            try:
                d = ET.fromstring(self.zip.read(a["descriptor"]))
            except ET.ParseError as e:
                a["ok"] = False
                a["issues"].append(f"descriptor is not valid XML ({e})")
                continue
            if d.tag != "net.rptools.maptool.model.Asset":
                a["ok"] = False
                a["issues"].append(f"descriptor root is <{d.tag}>, expected net.rptools.maptool.model.Asset")
            inner = d.findtext("id/id")
            if inner and inner.strip() != md5:
                a["ok"] = False
                a["issues"].append(f"inner id {inner.strip()} != file name")
            a["name"] = d.findtext("name")
            a["type"] = d.findtext("type")
            ext = d.findtext("extension")
            a["extension"] = ext
            want = f"assets/{md5}.{ext or 'dat'}"
            if want not in self.names:
                a["ok"] = False
                a["issues"].append(f"data file {want} missing")
            else:
                a["bytes"] = self.zip.getinfo(want).file_size
        for md5 in data_files:
            if md5 not in assets:
                assets[md5] = {"descriptor": None, "ok": False,
                               "issues": ["data file without descriptor"]}
        return assets

    # -- content level
    def referenced_assets(self):
        """All MD5 keys referenced anywhere in content.xml (tokens, paints, states, bars...)."""
        refs = set()
        for el in self.root.iter():
            if el.tag in ("net.rptools.lib.MD5Key", "assetId", "mapAsset", "imageId") or el.tag.endswith("MD5Key"):
                el2 = self.xs.deref(el)
                if el2 is None:
                    continue
                t = el2.findtext("id")
                if t is None and el2.text and MD5_RE.match(el2.text.strip()):
                    t = el2.text
                if t and MD5_RE.match(t.strip()):
                    refs.add(t.strip())
        return refs

    def zones(self):
        camp = self.root.find("campaign")
        m = camp.find("zones").find(".//m") if camp is not None else None
        if m is None:
            return []
        out = []
        for e in m.findall("entry"):
            z = self.xs.deref(e.find("net.rptools.maptool.model.Zone"))
            if z is not None:
                out.append(z)
        return out

    def token_info(self, tk, grid):
        xs = self.xs
        size, ox, oy = grid["size"], grid["offset"][0], grid["offset"][1]
        x, y = _num(xs.text(tk, "x"), 0), _num(xs.text(tk, "y"), 0)
        layer = xs.text(tk, "layer", "TOKEN")
        if layer == "HIDDEN":
            layer = "GM"
        snap_scale = _bool(xs.text(tk, "snapToScale", "true"))
        info = {
            "id": _guid(xs, tk.find("id")),
            "name": xs.text(tk, "name", ""),
            "gm_name": xs.text(tk, "gmName"),
            "layer": layer,
            "type": xs.text(tk, "tokenType"),
            "x_px": x, "y_px": y,
            "cell": px_to_cell(x, y, size, ox, oy),
            "visible_to_players": _bool(xs.text(tk, "isVisible", "true")),
            "visible_only_to_owner": _bool(xs.text(tk, "visibleOnlyToOwner", "false")),
            "snap_to_grid": _bool(xs.text(tk, "snapToGrid", "true")),
            "lib": (xs.text(tk, "name", "") or "").lower().startswith("lib:"),
        }
        # owner: Token.OWNER_TYPE_ALL = 1, OWNER_TYPE_LIST = 0
        owners = [xs.deref(s).text for s in tk.findall("ownerList/*") if xs.deref(s) is not None]
        info["owner"] = "ALL" if xs.text(tk, "ownerType") == "1" else owners
        # size
        if snap_scale:
            fp = None
            for ent in tk.findall("sizeMap/entry"):
                fp = _guid(xs, ent.find("net.rptools.maptool.model.GUID"))
            name, cells = FOOTPRINTS.get(fp, ("Medium" if fp is None else f"custom:{fp}", 1))
            info["size"] = name
            info["cells_wh"] = [cells, cells]
        else:
            w = _num(xs.text(tk, "width"), 0) * _num(xs.text(tk, "scaleX"), 1)
            h = _num(xs.text(tk, "height"), 0) * _num(xs.text(tk, "scaleY"), 1)
            info["size"] = "free"
            info["px_wh"] = [round(w, 1), round(h, 1)]
            info["cells_wh"] = [round(w / size, 2), round(h / size, 2)] if size else None
            info["grid_aligned_origin"] = bool(size) and (x - ox) % size == 0 and (y - oy) % size == 0
        # image
        imgs = []
        for ent in tk.findall("imageAssetMap/entry"):
            k = xs.deref(ent.find("net.rptools.lib.MD5Key"))
            if k is not None and k.findtext("id"):
                imgs.append(k.findtext("id").strip())
        info["images"] = imgs
        # macros
        macros = []
        for ent in tk.findall("macroPropertiesMap/entry"):
            mb = xs.deref(ent.find("net.rptools.maptool.model.MacroButtonProperties"))
            if mb is not None:
                macros.append(xs.text(mb, "label", "") or "")
        info["macros"] = macros
        info["vbl"] = any(area_info(tk.find(f), xs)["present"] for f in ("vbl", "hillVbl", "pitVbl", "coverVbl", "mbl"))
        info["has_sight"] = _bool(xs.text(tk, "hasSight", "false"))
        info["lights"] = len(tk.findall("lightSourceList/*"))
        return info

    def zone_info(self, z):
        xs = self.xs
        g = xs.deref(z.find("grid"))
        gcls = (g.get("class") or "").rsplit(".", 1)[-1] if g is not None else None
        grid = {
            "type": gcls,
            "size": int(_num(xs.text(g, "size"), 0)) if g is not None else 0,
            "offset": [int(_num(xs.text(g, "offsetX"), 0)), int(_num(xs.text(g, "offsetY"), 0))],
            "units_per_cell": _num(xs.text(z, "unitsPerCell"), 5.0),
        }
        bp = xs.deref(z.find("backgroundPaint"))
        bg = None
        if bp is not None:
            bg = {"kind": (bp.get("class") or "").rsplit(".", 1)[-1],
                  "asset": bp.findtext("assetId/id"), "color": bp.findtext("color")}
        tokens = []
        for ent in z.findall("tokenMap/entry"):
            tk = xs.deref(ent.find("net.rptools.maptool.model.Token"))
            if tk is not None:
                tokens.append(self.token_info(tk, grid))
        layers = {}
        for t in tokens:
            layers[t["layer"]] = layers.get(t["layer"], 0) + 1
        vbl = {k: area_info(z.find(k), xs) for k in VBL_FIELDS}
        for k, v in vbl.items():
            if grid["size"] and "bbox_px" in v:
                x0, y0, x1, y1 = v["bbox_px"]
                v["bbox_cells"] = px_to_cell(x0, y0, grid["size"], *grid["offset"]) + \
                    px_to_cell(x1, y1, grid["size"], *grid["offset"])
        walls = z.find("walls/walls")
        init_ids = [_guid(xs, i.find("id")) for i in z.findall("initiativeList/tokens/*")]
        by_id = {t["id"]: t["name"] for t in tokens}
        return {
            "id": _guid(xs, z.find("id")),
            "name": xs.text(z, "name", ""),
            "player_visible": _bool(xs.text(z, "isVisible", "true")),
            "grid": grid,
            "fog": _bool(xs.text(z, "hasFog", "false")),
            "vision": xs.text(z, "visionType"),
            "lighting": xs.text(z, "lightingStyle"),
            "background_paint": bg,
            "map_asset": xs.text(z, "mapAsset/id"),
            "layers": layers,
            "tokens": tokens,
            "backgrounds": [t for t in tokens if t["layer"] == "BACKGROUND"],
            "vbl": vbl,
            "walls": len(list(walls)) if walls is not None else 0,
            "labels": len(z.findall("labels/entry")),
            "drawings": {k: len(list(z.find(k))) if z.find(k) is not None else 0
                         for k in ("drawables", "gmDrawables", "objectDrawables", "backgroundDrawables")},
            "initiative": [by_id.get(i, i) for i in init_ids],
        }

    def campaign_macros(self, field):
        camp = self.root.find("campaign")
        out = []
        node = camp.find(field) if camp is not None else None
        if node is None:
            return out
        for mb in node:
            mb = self.xs.deref(mb)
            out.append(self.xs.text(mb, "label", "") or "")
        return out

    def listed_assets(self):
        """MD5 keys in the top-level <assetMap>. MapTool (PersistenceUtil.loadCampaign) loads ONLY these
        from assets/: an image that is in the zip but not in assetMap shows as a red X in MapTool."""
        listed = set()
        am = self.root.find("assetMap")
        if am is None:
            return None
        for e in am.findall("entry"):
            kids = list(e)
            if not kids:
                continue
            el = self.xs.deref(kids[0])
            t = el.findtext("id") if el is not None else None
            if t and MD5_RE.match(t.strip()):
                listed.add(t.strip())
        return listed

    def report(self):
        zones = [self.zone_info(z) for z in self.zones()]
        cur = self.xs.deref(self.root.find("currentZoneId"))
        cur_id = _guid(self.xs, cur)
        refs = self.referenced_assets()
        missing = sorted(r for r in refs if r not in self.assets)
        broken = {k: v["issues"] for k, v in self.assets.items() if not v["ok"]}
        unused = sorted(k for k in self.assets if k not in refs)
        listed = self.listed_assets()
        not_listed = [] if listed is None else sorted(r for r in refs if r in self.assets and r not in listed)
        libs = []
        for z in zones:
            for t in z["tokens"]:
                if t["lib"]:
                    libs.append({"name": t["name"], "zone": z["name"], "macros": t["macros"]})
        img_ok = {k for k, v in self.assets.items() if v["ok"]}
        for z in zones:
            for t in z["tokens"]:
                t["image_missing"] = [i for i in t["images"] if i not in img_ok]
        extra = {}
        for f in ("libraries/libraries.json", "data/game-data.json"):
            if f in self.names:
                try:
                    extra[f] = json.loads(self.zip.read(f) or b"null")
                except ValueError:
                    extra[f] = "unreadable"
        return {
            "file": self.path,
            "properties": self.properties,
            "name": self.xs.text(self.root, "campaign/name"),
            "current_zone": next((z["name"] for z in zones if z["id"] == cur_id), None),
            "zones": zones,
            "lib_tokens": libs,
            "campaign_macros": self.campaign_macros("macroButtonProperties"),
            "gm_macros": self.campaign_macros("gmMacroButtonProperties"),
            "assets": {"count": len(self.assets), "referenced": len(refs),
                       "missing": missing, "broken": broken, "unreferenced": len(unused),
                       "not_listed": not_listed},
            "archive_extra": extra,
            "problems": self.problems,
        }
