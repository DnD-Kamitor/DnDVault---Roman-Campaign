#!/usr/bin/env python3
"""Round 11 (S7 finale): mechanical cross-check of all S7 documents against each other and the save.

Reads (never writes):
  gm_tools/s7_*.md, s7_kamers_audio.json, s7_kamers.html, s7_avondboek.html, chapter06_finale.qmd,
  campaign_so_far.qmd, CAMPAIGN_LOG.md, players/*.json, npcs/*.json, bestiary.qmd, handouts_data/*.json
  and a token dump of the save made by s7_dump_save.py (JSON).

Usage:
  python3 scripts/maptool/qa/s7_dump_save.py Maptool/campaigns/5e/s7_finale.cmpgn /tmp/save.json
  python3 scripts/maptool/qa/s7_crosscheck.py /tmp/save.json [section ...]
Sections: objects buttons rooms dcs npcs pcs times lore handouts tension items avondhtml
Every finding is printed as 'MISMATCH <section>: ...'.
"""
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GM = ROOT / "gm_tools"
sys.path.insert(0, str(ROOT / "scripts/maptool"))

FINDINGS = []


def mismatch(section, msg):
    FINDINGS.append((section, msg))
    print(f"MISMATCH {section}: {msg}")


def read(p):
    return Path(p).read_text(encoding="utf-8")


def strip_html(s):
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def norm(s):
    s = html.unescape(s or "")
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("—", ",").replace("–", "-").replace("−", "-")
    s = re.sub(r"[*`_]", "", s)
    return re.sub(r"\s+", " ", s).strip().strip('"').strip()


# ----------------------------------------------------------------------------- sources
def docs():
    d = {p.name: read(p) for p in sorted(GM.glob("s7_*.md"))}
    d["chapter06_finale.qmd"] = read(GM / "chapter06_finale.qmd")
    d["campaign_so_far.qmd"] = read(ROOT / "campaign_so_far.qmd")
    d["CAMPAIGN_LOG.md"] = read(ROOT / "CAMPAIGN_LOG.md")
    d["s7_kamers.html"] = strip_html(read(GM / "s7_kamers.html"))
    return d


AUDIO = json.loads(read(GM / "s7_kamers_audio.json"))
AVOND = read(GM / "s7_avondboek.md")


def save_tokens(save):
    return json.loads(read(save))


# ----------------------------------------------------------------------------- 1 objects
def sec_objects(S):
    """kamers_ontwerp objects (via s7_objects.parse) vs save S7_Obj tokens vs audio json vs avondboek."""
    from s7_objects import parse
    objs = {o["name"]: o for o in parse()}
    toks = {t["name"]: t for t in S["tokens"] if t["name"].startswith("S7_Obj_")}
    print(f"\n== objects: {len(objs)} in kamers_ontwerp, {len(toks)} S7_Obj tokens in save")
    for n in sorted(set(objs) - set(toks)):
        mismatch("objects", f"{n} in kamers_ontwerp.md but no token in save")
    for n in sorted(set(toks) - set(objs)):
        mismatch("objects", f"token {n} in save but not in kamers_ontwerp.md MapTool lines")
    audio_by_obj = {a["object"]: a for a in AUDIO if a["type"] == "extra"}
    print(f"{'token':34} {'layer':6} {'clip(save)':24} {'clip(json)':24} notes gm")
    for n in sorted(set(objs) & set(toks)):
        o, t = objs[n], toks[n]
        gm = t["gmNotes"]
        clip_save = (re.search(r"<!--audio:(s7_trace_\w+)\.wav-->", gm) or [None, ""])[1]
        tier2 = (re.search(r"<!--tier2-->(.*?)<!--/tier2-->", gm, re.S) or [None, ""])[1]
        gm_main = re.sub(r"<!--tier2-->.*", "", gm, flags=re.S)
        a = audio_by_obj.get(o["code"])
        clip_json = a["id"] if a else ""
        ok_notes = norm(t["notes"]) == norm(o["notes"])
        ok_gm = norm(gm_main) == norm(o["gm_notes"])
        print(f"{n:34} {t['layer']:6} {clip_save:24} {clip_json:24} {'ok' if ok_notes else 'DIFF':4} {'ok' if ok_gm else 'DIFF'}")
        if not ok_notes:
            mismatch("objects", f"{n} player Notes differ: save={norm(t['notes'])[:160]!r} | kamers={norm(o['notes'])[:160]!r}")
        if not ok_gm:
            a1, b1 = norm(gm_main), norm(o["gm_notes"])
            i = next((k for k in range(min(len(a1), len(b1))) if a1[k] != b1[k]), min(len(a1), len(b1)))
            mismatch("objects", f"{n} GM Notes differ at char {i}: save=...{a1[max(0,i-60):i+120]!r} | kamers=...{b1[max(0,i-60):i+120]!r}")
        if clip_save != clip_json:
            mismatch("objects", f"{n} audio clip save={clip_save or '-'} json={clip_json or '-'}")
        if a and tier2 and norm(tier2) != norm(a["text"]):
            mismatch("objects", f"{n} tier-2 text differs from s7_kamers_audio.json {a['id']}")
        if a and not tier2:
            mismatch("objects", f"{n} has clip {a['id']} in json but no tier-2 text in save")
        want_layer = "GM" if a and a["unlock"] in ("after_check", "iris_only") else None
        if o["layer"] != t["layer"] and not (o["layer"] == "OBJECT" and t["layer"] == "OBJECT"):
            mismatch("objects", f"{n} layer save={t['layer']} kamers={o['layer']}")
    # avondboek lore list: '<code> ... (clip id' or 'clip id'
    av = {}
    for m in re.finditer(r"\b([A-NT]\d)\b[^·\n(]*?\((?:clip )?([a-z]+_0\d)|\b([A-NT]\d)\b[^·\n]*?: clip ([a-z]+_0\d)", AVOND):
        code = m.group(1) or m.group(3)
        clip = m.group(2) or m.group(4)
        av[code] = "s7_trace_" + clip
    print(f"avondboek names {len(av)} object->clip pairs")
    for code, clip in sorted(av.items()):
        j = audio_by_obj.get(code)
        if not j:
            # maybe the clip sits on another object in the json
            other = [a["object"] for a in AUDIO if a["id"] == clip]
            mismatch("objects", f"avondboek puts {clip} on {code}; json has it on {other or 'nothing'}")
        elif j["id"] != clip:
            mismatch("objects", f"avondboek puts {clip} on {code}; json says {code} = {j['id']}")


# ----------------------------------------------------------------------------- 2 buttons
def all_save_strings(S):
    names, labels, cmds = set(), set(), []
    for t in S["tokens"]:
        names.add(t["name"])
        for m in t["macros"]:
            labels.add(norm(strip_html(m["label"])))
            cmds.append(m["command"])
    for v in S["campaign_macros"].values():
        for m in v:
            labels.add(norm(strip_html(m["label"])))
            cmds.append(m["command"])
    cmds.extend(S.get("libraries", {}).values())
    return names, labels, "\n".join(cmds)


def sec_buttons(S):
    """Every `code span` in the avondboek that looks like a button/token/state must exist in the save."""
    names, labels, cmds = all_save_strings(S)
    cmd_text = norm(html.unescape(cmds))
    spans = sorted(set(re.findall(r"`([^`\n]+)`", AVOND)))
    bold = sorted(set(re.findall(r"\*\*(S7[^*]+|Janus|Thusnelda|Vercingetorix|Mars)\*\*", AVOND)))
    print(f"\n== buttons: {len(spans)} code spans in avondboek")
    skip = re.compile(r"\.(md|cmpgn|html|json|qmd)$|^(s7_|off$|-H$|<head>|/w$|\d)")
    for s in spans:
        if skip.search(s):
            continue
        n = norm(s)
        where = []
        if s in names or n in names:
            where.append("token")
        if n in labels:
            where.append("button")
        if n in cmd_text:
            where.append("in-macro-text")
        status = ",".join(where) or "MISSING"
        print(f"  {s!r:60} {status}")
        if not where:
            mismatch("buttons", f"avondboek names `{s}` but no token/button/macro text in the save has it")
    for b in bold:
        if b not in names and not any(x.startswith(b) for x in names):
            mismatch("buttons", f"avondboek bold token name **{b}** not a token name in save")


# ----------------------------------------------------------------------------- 3 rooms
def sec_rooms(S, D):
    print("\n== rooms")
    k = D["s7_kamers_ontwerp.md"]
    names = dict(re.findall(r"^## ([A-Z]): (.+)$", k, re.M))
    tab = dict((a, b) for a, b in re.findall(r"^\| \*\*([A-Z])\*\* \| ([^|]+?) \|", k, re.M))
    for r in sorted(set(names) | set(tab)):
        a, b = names.get(r, "-"), tab.get(r, "-")
        print(f"  {r}: heading={a!r} table={b!r}")
        if norm(a) != norm(b):
            mismatch("rooms", f"kamers_ontwerp room {r}: heading {a!r} vs overview table {b!r}")
    kh = D["s7_kamers.html"]
    for r, n in names.items():
        if f"{r} {n}" not in kh and n not in kh:
            mismatch("rooms", f"kamers.html lacks room name {r} {n!r}")
    # rooms with an audio read-aloud
    ra = {a["room"] for a in AUDIO if a["type"] == "read_aloud_live" and a["room"] != "gang"}
    for r in sorted(set(names) ^ ra):
        mismatch("rooms", f"room {r}: in kamers headings={r in names}, in audio json read-alouds={r in ra}")
    # openings table: O-number -> connects
    ops = re.findall(r"^\| \(?(O\d+)\)?[^|]*\| ([^|]+) \| ([^|]+) \|", k, re.M)
    print("  openings:", [(o, c.strip()) for o, _, c in ops])
    av_ops = re.findall(r"\b(O\d+)\b", AVOND)
    for o in sorted(set(av_ops)):
        if o not in {x for x, _, _ in ops}:
            mismatch("rooms", f"avondboek uses opening {o}, not in kamers openings table")
    # avondboek 'Show players room' letters must exist as rooms
    for r in re.findall(r"Show players room\*\*(?: \([^)]*\))?: `([A-Z])`", AVOND):
        if r not in names:
            mismatch("rooms", f"avondboek Show players room `{r}` not a kamers room")
    shows = re.findall(r"`([A-Z])`", AVOND)
    print("  avondboek room letters in code:", sorted(set(shows)))


if __name__ == "__main__":
    S = save_tokens(sys.argv[1])
    D = docs()
    want = sys.argv[2:] or ["objects", "buttons", "rooms"]
    for w in want:
        fn = globals()[f"sec_{w}"]
        fn(S, D) if fn.__code__.co_argcount == 2 else fn(S)
    print(f"\n{len(FINDINGS)} mismatches")
