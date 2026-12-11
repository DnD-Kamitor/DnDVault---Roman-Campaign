#!/usr/bin/env python3
"""Round 11 cross-check: dump every token of a .cmpgn READ ONLY to JSON.

Per token: map, name, gmName, label, layer, visible, properties (key->value),
notes, gmNotes, macros (label, group, command). Also campaign/GM panel macros and the text of add-on libraries (.mts).
Usage: s7_dump_save.py <save.cmpgn> <out.json>
Never writes to the save (zipfile opened 'r').
"""
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cmpgn_lib import XS  # noqa: E402


def text(xs, el, path, default=""):
    v = xs.text(el, path, default)
    return v if v is not None else default


def macros_of(xs, node):
    out = []
    if node is None:
        return out
    for ent in node:
        mb = ent.find("net.rptools.maptool.model.MacroButtonProperties")
        if mb is None and ent.tag == "net.rptools.maptool.model.MacroButtonProperties":
            mb = ent
        mb = xs.deref(mb) if mb is not None else None
        if mb is None:
            continue
        out.append({"label": text(xs, mb, "label"), "group": text(xs, mb, "group"),
                    "command": text(xs, mb, "command")})
    return out


def main(save, out):
    z = zipfile.ZipFile(save, "r")
    root = ET.fromstring(z.read("content.xml"))
    xs = XS(root)
    camp = root.find("campaign")
    res = {"tokens": [], "campaign_macros": {}}
    for field in ("macroButtonProperties", "gmMacroButtonProperties"):
        res["campaign_macros"][field] = macros_of(xs, camp.find(field))
    m = camp.find("zones").find(".//m")
    for e in m.findall("entry"):
        zn = xs.deref(e.find("net.rptools.maptool.model.Zone"))
        if zn is None:
            continue
        zname = text(xs, zn, "name")
        for ent in zn.findall("tokenMap/entry"):
            tk = xs.deref(ent.find("net.rptools.maptool.model.Token"))
            if tk is None:
                continue
            props = {}
            for pe in tk.findall("propertyMapCI/store/entry"):
                kv = xs.deref(pe.find("net.rptools.CaseInsensitiveHashMap_-KeyValue"))
                if kv is None:
                    continue
                props[text(xs, kv, "key")] = text(xs, kv, "value")
            layer = text(xs, tk, "layer", "TOKEN")
            res["tokens"].append({
                "map": zname, "name": text(xs, tk, "name"), "gmName": text(xs, tk, "gmName"),
                "label": text(xs, tk, "label"), "layer": "GM" if layer == "HIDDEN" else layer,
                "visible": text(xs, tk, "isVisible", "true"), "type": text(xs, tk, "tokenType"),
                "notes": text(xs, tk, "notes"), "gmNotes": text(xs, tk, "gmNotes"),
                "props": props, "macros": macros_of(xs, tk.find("macroPropertiesMap")),
            })
    # add-on libraries (1.11+): libraries/assets/<md5> is itself a zip with .mts sources
    import io
    res["libraries"] = {}
    for n in z.namelist():
        if n.startswith("libraries/assets/"):
            try:
                inner = zipfile.ZipFile(io.BytesIO(z.read(n)))
            except zipfile.BadZipFile:
                continue
            for f in inner.namelist():
                if f.endswith((".mts", ".json", ".html", ".js", ".css")):
                    res["libraries"][f] = inner.read(f).decode("utf-8", "replace")
    Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(f"{len(res['tokens'])} tokens -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
