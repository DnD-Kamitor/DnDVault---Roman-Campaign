#!/usr/bin/env python3
"""Inspect a MapTool campaign (.cmpgn) read-only and print what is really in it.

  python3 scripts/maptool/cmpgn_inspect.py Maptool/campaigns/5e/15nov.cmpgn
  python3 scripts/maptool/cmpgn_inspect.py FILE --map "BloodOmenss"     # tokens of one map only
  python3 scripts/maptool/cmpgn_inspect.py FILE --json > out.json       # full machine-readable report
  python3 scripts/maptool/cmpgn_inspect.py FILE --check                 # exit 1 on missing/broken assets

Positions are given in grid cells [col,row] = floor((px - gridOffset) / gridSize), the same maths
as MapTool's SquareGrid.convert(). Free-size tokens (maps, handouts) show their span in cells.
The file is never modified.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cmpgn_lib import Campaign  # noqa: E402


def flags(t):
    f = []
    if not t["visible_to_players"]:
        f.append("hidden")
    if t["visible_only_to_owner"]:
        f.append("owner-only")
    if t["lib"]:
        f.append("LIB")
    if t["vbl"]:
        f.append("tokenVBL")
    if t["image_missing"]:
        f.append("IMAGE-MISSING")
    if t["owner"] == "ALL":
        f.append("owner:ALL")
    elif t["owner"]:
        f.append("owner:" + ",".join(t["owner"]))
    return " ".join(f)


def print_text(r, only_map=None, max_tokens=None):
    p = r["properties"]
    print(f"Campaign: {r['file']}")
    print(f"  saved by MapTool {p.get('version')} (campaignVersion {p.get('campaignVersion')})")
    print(f"  opens on map: {r['current_zone']!r}")
    a = r["assets"]
    print(f"  assets: {a['count']} in archive, {a['referenced']} referenced, "
          f"{len(a['missing'])} MISSING, {len(a['broken'])} BROKEN, {a['unreferenced']} unreferenced, "
          f"{len(a.get('not_listed', []))} NOT-IN-ASSETMAP")
    users = {}
    for z in r["zones"]:
        for t in z["tokens"]:
            for i in t["image_missing"]:
                users.setdefault(i, []).append(f"{t['name']} @ {z['name']}")
    users_all = {}
    for z in r["zones"]:
        for t in z["tokens"]:
            for i in t.get("images", []):
                users_all.setdefault(i, []).append(f"{t['name']} @ {z['name']}")
    for k in a["missing"]:
        u = users.get(k)
        print(f"    MISSING asset {k} used by: {', '.join(u[:5]) if u else 'non-token reference (state/bar/paint)'}")
    for k in a.get("not_listed", []):
        u = users_all.get(k)
        print(f"    NOT-IN-ASSETMAP {k} (in the zip, but MapTool will not load it: red X) used by: {', '.join(u[:5]) if u else 'non-token reference'}")
    for k, issues in a["broken"].items():
        print(f"    BROKEN asset {k}: {'; '.join(issues)}")
    for k in r["problems"]:
        print(f"    PROBLEM {k}")
    print(f"  campaign macros: {len(r['campaign_macros'])}, GM macros: {len(r['gm_macros'])}")
    print(f"  add-on libraries: {r['archive_extra'].get('libraries/libraries.json')}")
    print(f"\nMaps ({len(r['zones'])}):")
    for z in r["zones"]:
        if only_map and only_map.lower() not in z["name"].lower():
            continue
        g = z["grid"]
        vbl = ", ".join(f"{k}:{v['curves']}" for k, v in z["vbl"].items() if v["present"]) or "none"
        bg = z["background_paint"] or {}
        print(f"\n== {z['name']!r}  (players can see map: {z['player_visible']})")
        print(f"   grid {g['type']} {g['size']}px/cell offset {g['offset']} = {g['units_per_cell']} ft/cell;"
              f" fog {z['fog']}; vision {z['vision']}; lighting {z['lighting']}")
        print(f"   layers {z['layers']}; VBL/MBL curves {vbl}; walls {z['walls']}; labels {z['labels']};"
              f" drawings {z['drawings']}")
        print(f"   background paint {bg.get('kind')} {bg.get('asset') or bg.get('color') or ''};"
              f" map image (Map Properties) {z['map_asset']}")
        if z["initiative"]:
            print(f"   initiative: {', '.join(str(n) for n in z['initiative'])}")
        for t in z["backgrounds"]:
            kind = "MAP IMAGE" if max(t.get("cells_wh") or [0]) >= 5 else "bg stamp "
            print(f"   {kind} {t['name']!r} at cell {t['cell']} spans {t.get('cells_wh')} cells"
                  f" ({t.get('px_wh')} px) grid-aligned origin: {t.get('grid_aligned_origin')}")
        shown = [t for t in z["tokens"] if t["layer"] != "BACKGROUND"]
        print(f"   tokens on TOKEN/GM/OBJECT layers: {len(shown)}")
        for t in shown[: max_tokens or None]:
            size = t["size"] if t["size"] != "free" else f"free {t['cells_wh']}c"
            print(f"     [{t['layer']:<6}] {t['name'][:40]:<40} cell {str(t['cell']):<12} {size:<14}"
                  f" macros {len(t['macros']):<3} {flags(t)}")
        if max_tokens and len(shown) > max_tokens:
            print(f"     ... {len(shown) - max_tokens} more (use --map NAME --all)")
    print(f"\nLib tokens ({len(r['lib_tokens'])}):")
    for lt in r["lib_tokens"]:
        print(f"  {lt['name']} on {lt['zone']!r}: {len(lt['macros'])} macros")
        if lt["macros"]:
            names = [re.sub(r"<[^>]+>", "", m).strip() or "(no label)" for m in lt["macros"]]
            print("     " + ", ".join(names))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmpgn")
    ap.add_argument("--json", action="store_true", help="print the full report as JSON")
    ap.add_argument("--map", help="only show maps whose name contains this text")
    ap.add_argument("--all", action="store_true", help="list every token (default: first 15 per map)")
    ap.add_argument("--check", action="store_true", help="exit 1 if assets are missing or broken")
    a = ap.parse_args()
    r = Campaign(a.cmpgn).report()
    if a.json:
        json.dump(r, sys.stdout, indent=1, default=str)
        print()
    else:
        print_text(r, a.map, None if (a.all or a.map) else 15)
    if a.check and (r["assets"]["missing"] or r["assets"]["broken"] or r["assets"].get("not_listed") or r["problems"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
