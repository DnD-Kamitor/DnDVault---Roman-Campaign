#!/usr/bin/env python3
"""Read gm_tools/s7_kamers_ontwerp.md and return the S7_Obj_* object tokens it asks for.

Each object: name, design cell (col,row), MapTool cell (= design + 3, see s7_audit_maptool.md),
layer, player Notes (EN, from *Notes (spelers, EN)*) and GM Notes (NL: Doen + GM Notes + who can read).
The design doc is the source of truth; this script only copies text, it writes nothing.

  python3 scripts/maptool/s7_objects.py          # print a table
"""
import re
from pathlib import Path

DOC = Path(__file__).resolve().parents[2] / "gm_tools/s7_kamers_ontwerp.md"
OFFSET = 3  # MapTool cell = design cell + 3 (cols and rows)


def _clean(t):
    t = re.sub(r"\*\*|\*", "", t).strip()
    return t.strip('"').replace("—", ",")


def parse(doc=DOC):
    text = doc.read_text(encoding="utf-8")
    # 1) object bullets: code, title, fields
    bullets = {}
    for m in re.finditer(r"^- \*\*([A-Z]\d) ([^*]+)\*\*.*?(?=^- \*\*|^\*\*Statisch|\Z)", text, re.S | re.M):
        block = m.group(0)
        f = {}
        for key, pat in (("doen", r"\*Doen:\*(.*)"), ("notes", r"\*Notes \(spelers, EN\):\*(.*)"),
                         ("gm", r"\*GM Notes:\*(.*)"), ("who", r"\*Wie kan het lezen:\*(.*?)·")):
            mm = re.search(pat, block)
            f[key] = _clean(mm.group(1)) if mm else ""
        tok = re.search(r"\*Token:\* `([^`]*)`", block)
        f["token"] = tok.group(1) if tok else ""
        f["title"] = m.group(2).strip()
        bullets[m.group(1)] = f
    # 2) MapTool lines: token name + design cell
    objs = []
    for line in re.findall(r"^\*\*MapTool:\*\*(.*)$", text, re.M):
        prev = None
        hidden = "verborgen tot gezien" in line
        for name, col, row in re.findall(r"`([^`]+)` \(kol (\d+), rij (\d+)\)", line):
            if name.startswith("_") and prev:
                name = prev.rsplit("_", 1)[0] + name
            if not name.startswith("S7_Obj_"):
                continue
            prev = name
            code = name.split("_")[2]
            b = bullets.get(code, {})
            gm = " | ".join(x for x in (b.get("gm", ""), "Doen: " + b["doen"] if b.get("doen") else "",
                                        "Wie: " + b["who"] if b.get("who") else "") if x)
            objs.append(dict(name=name, code=code, title=b.get("title", ""), design=(int(col), int(row)),
                             cell=(int(col) + OFFSET, int(row) + OFFSET),
                             layer="GM" if hidden else "OBJECT", visible=not hidden,
                             notes=b.get("notes", ""), gm_notes=gm))
    return objs


if __name__ == "__main__":
    for o in parse():
        print(f"{o['name']:32} design {o['design']} -> MT {o['cell']} {o['layer']:6} notes {len(o['notes']):3} gm {len(o['gm_notes']):4} | {o['title']}")
