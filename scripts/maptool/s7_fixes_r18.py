#!/usr/bin/env python3
"""Round 18 fixes: GM walkthrough in MapTool, 12 Dec 2026 (late evening).

  python3 scripts/maptool/s7_fixes_r18.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

  R18-1  Object tokens get readable names: "The slab (J1)" instead of "S7_Obj_J1_Slab" (GM: no codes up front, the
         code only at the end for reference). Lore popups use LoreTitle, so players see the plain title.
  R18-3  Mars (the war god) moves to the middle of F, between the four winches, where the bargain and the ritual happen.
  NOT here: deleting tokens (door ActionPads, glabrezu). XStream links are positional paths; deleting a token from the
  XML breaks them (tried: 21 broken references). Deletion is done inside MapTool itself (removeToken + MapTool save),
  see s7_r18_delete.mts. Pad 11 (gate of A) would then need a fixed wall: GATE_A below.

Idempotent: a second run changes nothing (renamed tokens no longer match, pads and glabrezu are gone).
Note: tools that look up "S7_Obj_*" names (qa/s7_crosscheck.py, s7_fixes_r17 notes sync) match on the "(J1)" code too.
"""
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

NAMES = {
    "S7_Obj_K1_Teeth": "The teeth (K1)",
    "S7_Obj_K2_Laconian": "A clipped line by the stair (K2)",
    "S7_Obj_K3_Niche_FEHU": "Niche, cattle rune (K3)",
    "S7_Obj_K3_Niche_OTHALAN": "Niche, house rune (K3)",
    "S7_Obj_K3_Niche_TIWAZ": "Niche, arrow rune (K3)",
    "S7_Obj_K5_Tithe_Hooks": "The tithe-hooks (K5)",
    "S7_Obj_O5_Bone_Curtain": "The bone curtain (O5)",
    "S7_Obj_J1_Slab": "The slab (J1)",
    "S7_Obj_J2_Six_Links": "Six links on the wall (J2)",
    "S7_Obj_J3_Torc": "The gold torc (J3)",
    "S7_Obj_J4_Firebowl_E": "Fire-bowl, east (J4)",
    "S7_Obj_J4_Firebowl_S": "Fire-bowl, south (J4)",
    "S7_Obj_J4_Firebowl_W": "Fire-bowl, west (J4)",
    "S7_Obj_J4_Firebowl_N": "Fire-bowl, north (J4)",
    "S7_Obj_T0_Soft_Lock": "The red throat (T0)",
    "S7_Obj_T1_Tally_Sticks": "The tally sticks (T1)",
    "S7_Obj_T2_Cleft": "The cleft (T2)",
    "S7_Obj_F1_Altar_Rim": "The rim of names (F1)",
    "S7_Obj_F3_Iron_Seat": "The iron seat (F3)",
    "S7_Obj_G1_Keepers_Chest": "The iron-bound chest (G1)",
    "S7_Obj_G3_Tablets": "The tablets on the table (G3)",
    "S7_Obj_I1_Pillar": "The pillar (I1)",
    "S7_Obj_I2_Patera": "The bronze dish (I2)",
    "S7_Obj_I3_Vein_Knot": "The vein-knot (I3)",
    "S7_Obj_H1_Reservoir": "The great cluster (H1)",
    "S7_Obj_H2_Diploma": "The man in the sac (H2)",
    "S7_Obj_M1_Basin": "The basin and the hurdle (M1)",
    "S7_Obj_M2_Oath_Chain": "The oath-chain (M2)",
    "S7_Obj_L1_Names": "Names under the cages (L1)",
    "S7_Obj_N1_Letter": "The letter tablet (N1)",
    "S7_Obj_N2_Purse": "The purse in purple-striped wool (N2)",
    "S7_Obj_N3_Journal": "The journal (N3)",
    "S7_Obj_A1_Pillars": "The pillars (A1)",
    "S7_Obj_A2_Skulls": "The two skulls (A2)",
    "S7_Obj_B1_Tiles": "The four tiles (B1)",
    "S7_Obj_B2_Scratched_Year": "The scratched year (B2)",
    "S7_Obj_C1_Arrow_Plate": "The arrow-plate (C1)",
    "S7_Obj_D1_Trophies": "Roman trophies (D1)",
    "S7_Obj_D2_Box": "The little box (D2)",
    "S7_Obj_E2_Ram_Blades": "The bright blades (E2)",
}
GATE_A = (1851, 4447, 111, 102)   # pad 11 rectangle: the old outer gate of A stays shut
MARS_F = (1600, 2400)             # Large token top-left: centre of the four winches in F


def code_of(name):
    """'S7_Obj_J1_Slab' or 'The slab (J1)' -> 'J1'; '' for other tokens."""
    if name.startswith("S7_Obj_"):
        return name.split("_")[2]
    m = re.search(r"\(([A-Z]\d)\)$", name)
    return m.group(1) if m else ""


def patch(s, log, B, work=None):
    n_name = n_pad = 0
    gate = False
    for zn in B.zone_names(s):
        z = B.Zone(s, zn)
        for st, en, nm, ind in reversed(B.tokens_in(z.x)):
            t = z.x[st:en]
            if nm in NAMES:
                new = NAMES[nm]
                t2 = t.replace(f"\n{ind}<name>{nm}</name>", f"\n{ind}<name>{B.xml_esc(new)}</name>", 1)
                z.x = z.x[:st] + t2 + z.x[en:]
                n_name += 1
            elif zn == "BloodOmenss" and nm == "Mars":
                t2 = re.sub(r"(\n" + ind + r"<x>)-?\d+(</x>)", lambda m: m.group(1) + str(MARS_F[0]) + m.group(2), t, count=1)
                t2 = re.sub(r"(\n" + ind + r"<y>)-?\d+(</y>)", lambda m: m.group(1) + str(MARS_F[1]) + m.group(2), t2, count=1)
                if t2 != t:
                    z.x = z.x[:st] + t2 + z.x[en:]
                    log.append(f"R18-3 Mars moved to the centre of F, px {MARS_F}")
        if gate:
            if work is None:
                raise SystemExit("R18-2 needs a work dir for the topology edit")
            ops = ["add", *GATE_A]
            topo = B.element(z.x, "topology")
            terr = B.materialize_mbl(topo, B.element(z.x, "topologyTerrain"))
            z.x = B.replace_element(z.x, "topology", B.area_edit(work, topo, ops, "vbl"))
            z.x = B.replace_element(z.x, "topologyTerrain", B.area_edit(work, terr, ops, "mbl"))
            log.append(f"R18-2 gate of A: fixed wall in VBL and MBL at {GATE_A}")
            gate = False
        s = z.put(s)
    log.append(f"R18-1 object tokens renamed: {n_name}")
    return s


def main():
    import tempfile
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    s = zipfile.ZipFile(src).read("content.xml").decode("utf-8")
    log = []
    with tempfile.TemporaryDirectory() as work:
        s2 = patch(s, log, B, work)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad:
        print(f"REFERENCE CHECK FAILED: {len(bad)} broken; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r18tmp")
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
