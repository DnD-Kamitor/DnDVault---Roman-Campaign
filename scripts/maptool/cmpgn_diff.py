#!/usr/bin/env python3
"""Compare two MapTool campaign saves (.cmpgn) and list what changed. Read-only.

  python3 scripts/maptool/cmpgn_diff.py OLD.cmpgn NEW.cmpgn
  python3 scripts/maptool/cmpgn_diff.py OLD.cmpgn NEW.cmpgn --json

Maps and tokens are matched by their MapTool GUID, so a renamed token counts as "renamed",
not as removed + added. Movement is reported in grid cells.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cmpgn_lib import Campaign  # noqa: E402

TOKEN_FIELDS = ("name", "layer", "cell", "visible_to_players", "size", "owner", "cells_wh")


def diff_reports(a, b):
    out = {"zones_added": [], "zones_removed": [], "zones_changed": [], "campaign": {}}
    za = {z["id"]: z for z in a["zones"]}
    zb = {z["id"]: z for z in b["zones"]}
    for zid in zb.keys() - za.keys():
        z = zb[zid]
        out["zones_added"].append({"name": z["name"], "tokens": len(z["tokens"])})
    for zid in za.keys() - zb.keys():
        z = za[zid]
        out["zones_removed"].append({"name": z["name"], "tokens": len(z["tokens"])})
    for zid in za.keys() & zb.keys():
        z1, z2 = za[zid], zb[zid]
        ch = {"name": z2["name"]}
        for f in ("name", "player_visible", "grid", "fog", "vision", "lighting", "walls", "labels", "drawings"):
            if z1[f] != z2[f]:
                ch.setdefault("settings", {})[f] = [z1[f], z2[f]]
        for k in z1["vbl"]:
            if z1["vbl"][k]["curves"] != z2["vbl"][k]["curves"]:
                ch.setdefault("vbl", {})[k] = [z1["vbl"][k]["curves"], z2["vbl"][k]["curves"]]
        t1 = {t["id"]: t for t in z1["tokens"]}
        t2 = {t["id"]: t for t in z2["tokens"]}
        added = [t2[i] for i in t2.keys() - t1.keys()]
        removed = [t1[i] for i in t1.keys() - t2.keys()]
        changed = []
        for i in t1.keys() & t2.keys():
            d = {f: [t1[i].get(f), t2[i].get(f)] for f in TOKEN_FIELDS if t1[i].get(f) != t2[i].get(f)}
            if sorted(t1[i]["macros"]) != sorted(t2[i]["macros"]):
                d["macros"] = {"added": sorted(set(t2[i]["macros"]) - set(t1[i]["macros"])),
                               "removed": sorted(set(t1[i]["macros"]) - set(t2[i]["macros"]))}
            if t1[i]["images"] != t2[i]["images"]:
                d["image"] = [t1[i]["images"], t2[i]["images"]]
            if d:
                changed.append({"name": t2[i]["name"], "changes": d})
        if added:
            ch["tokens_added"] = [{"name": t["name"], "layer": t["layer"], "cell": t["cell"]} for t in added]
        if removed:
            ch["tokens_removed"] = [{"name": t["name"], "layer": t["layer"], "cell": t["cell"]} for t in removed]
        if changed:
            ch["tokens_changed"] = changed
        if len(ch) > 1:
            out["zones_changed"].append(ch)
    for f in ("current_zone", "name"):
        if a.get(f) != b.get(f):
            out["campaign"][f] = [a.get(f), b.get(f)]
    for f in ("campaign_macros", "gm_macros"):
        add, rem = sorted(set(b[f]) - set(a[f])), sorted(set(a[f]) - set(b[f]))
        if add or rem:
            out["campaign"][f] = {"added": add, "removed": rem}
    for f in ("count", "missing", "broken"):
        if a["assets"][f] != b["assets"][f]:
            out["campaign"]["assets_" + f] = [a["assets"][f], b["assets"][f]]
    if a["properties"] != b["properties"]:
        out["campaign"]["saved_by"] = [a["properties"], b["properties"]]
    return out


def print_text(d, a_name, b_name):
    print(f"OLD {a_name}\nNEW {b_name}\n")
    for k, v in d["campaign"].items():
        print(f"campaign {k}: {v}")
    for z in d["zones_added"]:
        print(f"+ map {z['name']!r} ({z['tokens']} tokens)")
    for z in d["zones_removed"]:
        print(f"- map {z['name']!r} ({z['tokens']} tokens)")
    for z in d["zones_changed"]:
        print(f"\n~ map {z['name']!r}")
        for k, v in z.get("settings", {}).items():
            print(f"    setting {k}: {v[0]} -> {v[1]}")
        for k, v in z.get("vbl", {}).items():
            print(f"    {k} curves: {v[0]} -> {v[1]}")
        for t in z.get("tokens_added", []):
            print(f"    + {t['name']} [{t['layer']}] at {t['cell']}")
        for t in z.get("tokens_removed", []):
            print(f"    - {t['name']} [{t['layer']}] was at {t['cell']}")
        for t in z.get("tokens_changed", []):
            parts = []
            for f, v in t["changes"].items():
                if f == "macros":
                    parts.append(f"macros +{len(v['added'])}/-{len(v['removed'])}")
                elif f == "image":
                    parts.append("image changed")
                else:
                    parts.append(f"{f} {v[0]} -> {v[1]}")
            print(f"    ~ {t['name']}: " + "; ".join(parts))
    if not (d["campaign"] or d["zones_added"] or d["zones_removed"] or d["zones_changed"]):
        print("No differences in maps, tokens, macros or assets.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    d = diff_reports(Campaign(a.old).report(), Campaign(a.new).report())
    if a.json:
        json.dump(d, sys.stdout, indent=1, default=str)
        print()
    else:
        print_text(d, a.old, a.new)


if __name__ == "__main__":
    main()
