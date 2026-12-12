#!/usr/bin/env python3
"""Round 11 (S7 finale): mechanical cross-check of all S7 documents against each other and the save.

Reads (never writes):
  gm_tools/s7_*.md, s7_kamers_audio.json, s7_kamers.html, s7_avondboek.html, chapter06_finale.qmd,
  campaign_so_far.qmd, CAMPAIGN_LOG.md, players/*.json, npcs/*.json, bestiary.qmd, handouts_data/*.json
  and a token dump of the save made by s7_dump_save.py (JSON).

Usage:
  python3 scripts/maptool/qa/s7_dump_save.py Maptool/campaigns/5e/s7_finale.cmpgn /tmp/save.json
  python3 scripts/maptool/qa/s7_crosscheck.py /tmp/save.json [section ...]
Sections: objects buttons rooms npcs pcs times questions handouts kamershtml avondhtml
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
        elif where == ["in-macro-text"] and re.match(r"^[A-Z][a-z]+( [A-Za-z:()]+)*$", s) and len(s) > 3:
            pre = sorted(lab for lab in labels if lab.startswith(n) and lab != n)
            if pre:
                mismatch("buttons", f"avondboek `{s}` is not an exact button label; save has {pre}")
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


# ----------------------------------------------------------------------------- 4 creatures (HP/AC)
CREATURES = {  # avondboek name -> (save token, npcs/*.json)
    "Mars": ("Mars", "mars"),
    "Vercingetorix": ("Vercingetorix, Bound", "vercingetorix_bound"),
    "Stone Golem": ("Stone_Golem 3", "stone_golem"),
    "Bone Naga": ("Bone Naga", "bone_naga"),
    "Yochlol": ("Yochlol", "yochlol"),
    "Glabrezu": ("Glabrezu", "glabrezu"),
    "Thusnelda": ("Thusnelda 1", "thusnelda"),
    "Chieftain Wraith": ("Chieftain Wraith 1", "wraith"),
    "Janus": ("Janus", "janus_threshold"),
    "Shadow Demon": ("Shadow Demon", "shadow_demon"),
    "Myling": ("Myling", "myling"),
}


def statblock_html():
    t = strip_html(read(GM / "final_statblocks.html"))
    out = {}
    for m in re.finditer(r"Armor Class (\d+)[^H]{0,60}Hit Points (\d+)", t):
        head = t[max(0, m.start() - 400):m.start()]
        out[m.start()] = (head, int(m.group(1)), int(m.group(2)))
    return out


def sec_npcs(S):
    tok = {t["name"]: t for t in S["tokens"] if t["map"] != "Handouts"}   # Handouts has its own "Janus" portrait
    sb = statblock_html()
    print("\n== npcs: name | save HP/AC (layer) | npcs json HP/AC | final_statblocks HP/AC | avondboek")
    print("| Wezen | Save-token | Save HP/AC | npcs/*.json HP/AC | final_statblocks HP/AC | Avondboek |")
    print("|---|---|---|---|---|---|")
    for nm, (tn, jn) in CREATURES.items():
        t = tok.get(tn)
        shp = f"{t['props'].get('HP')}/{t['props'].get('AC')}" if t else "MISSING"
        j = json.loads(read(ROOT / f"npcs/{jn}.json"))
        jhp = f"{j.get('hp')}/{j.get('ac')}"
        hits = [f"{hp}/{ac}" for (head, ac, hp) in sb.values() if nm.split()[0] in head[-250:]]
        av = []
        live = "\n".join(l for l in AVOND.split("\n") if not l.startswith("| C"))  # C-table quotes old values
        for m in re.finditer(re.escape(nm) + r"[^.|]{0,60}?(AC (\d+)[,/ ]+HP (\d+)|\b(\d\d+) HP)", re.sub(r"\*\*", "", live), flags=re.I):
            av.append(f"{m.group(3)}/{m.group(2)}" if m.group(2) else f"{m.group(4)}/-")
        print(f"| {nm} | {tn} | {shp} | {jhp} | {','.join(hits) or '-'} | {','.join(sorted(set(av))) or '-'} |")
        if t and shp != jhp:
            mismatch("npcs", f"{nm}: save {tn} HP/AC {shp} but npcs/{jn}.json {jhp}")
        for a in set(av):
            hp = a.split("/")[0]
            if t and hp != t["props"].get("HP"):
                mismatch("npcs", f"{nm}: avondboek says {hp} HP, save {tn} has {t['props'].get('HP')}")
        if t:
            m = re.search(r"\bHP (\d+)", t.get("notes", ""))
            if m and m.group(1) != t["props"].get("HP"):
                mismatch("npcs", f"{tn}: token Notes say HP {m.group(1)}, property HP is {t['props'].get('HP')}")
            m = re.search(r"\bCR (\d+)", t.get("notes", ""))
            if m and m.group(1) != t["props"].get("CR"):
                mismatch("npcs", f"{tn}: token Notes say CR {m.group(1)}, property CR is {t['props'].get('CR')}")
            if re.search(r"Session 5", t.get("notes", "") + t.get("gmNotes", "")):
                mismatch("npcs", f"{tn}: Notes/GM notes still describe the old 'Session 5' plan")


# ----------------------------------------------------------------------------- 5 PCs
PCS = {"Iris": "Iris", "Julia Jana": "Julia_Jana", "Rivia Calida Mendera": "Tess",
       "Tanit bint Abdmelqart": "Tanit", "Ursula Günther": "Ursula"}


def sec_pcs(S, D):
    aud = D["s7_audit_spelers.md"]
    print("\n== pcs")
    print("| PC | players/*.json level, HP, AC | save HP/MaxHP, AC, prof (Fort Vindula) | audit_spelers L7 HP / AC |")
    print("|---|---|---|---|")
    for name, jf in PCS.items():
        j = json.loads(read(ROOT / f"players/{jf}.json"))
        lvl = j.get("level") or "+".join(f"{c['name']} {c['level']}" for c in j.get("classes", []))
        js = f"L{lvl}, {j['hp_max']}, {j.get('ac_override')}"
        toks = [t for t in S["tokens"] if t["name"] == name and t["map"] in ("Fort Vindula", "BloodOmenss")]
        ss = "; ".join(f"{t['props'].get('HP')}/{t['props'].get('MaxHP')}, {t['props'].get('AC')}, +{t['props'].get('Proficiency')}" for t in toks) or "MISSING"
        first = name.split()[0]
        m = re.search(r"### " + re.escape(first) + r"[^\n]*\n(?:[^\n]*\n){0,5}?\| \*\*HP / AC\*\* \| ≈ (\d+)[^/]*/ (\d+)", aud)
        au = f"{m.group(1)} / {m.group(2)}" if m else "?"
        print(f"| {name} | {js} | {ss} | {au} |")
        for t in toks:
            if m and (t["props"].get("MaxHP") != m.group(1) or t["props"].get("AC") != m.group(2)):
                mismatch("pcs", f"{name}: save {t['props'].get('MaxHP')}/{t['props'].get('AC')} vs audit L7 {au}")
        if str(j.get("level")) != "7":
            mismatch("pcs", f"{name}: players/{jf}.json is level {lvl}, HP {j['hp_max']}, AC {j.get('ac_override')}; save holds L7 estimate ({ss})")


# ----------------------------------------------------------------------------- 6 times
def table_times(text, hdr):
    i = text.find(hdr)
    rows = []
    for l in text[i:].split("\n")[2:]:
        if not l.startswith("|"):
            break
        c = [x.strip() for x in l.strip("|").split("|")]
        rows.append(c)
    return rows


def sec_times(S, D):
    print("\n== times: chapter06 'evening in one table' vs avondboek spiekbrief tijdplan")
    ch = table_times(D["chapter06_finale.qmd"], "| Time | Scene |")
    av = table_times(AVOND, "| Tijd | Scène |")
    avs = [(re.sub(r"\*", "", r[0]).split("-")[0].strip("() "), r[1]) for r in av]
    print("| chapter06 | scene | avondboek | scene |\n|---|---|---|---|")
    import itertools
    for a, b in itertools.zip_longest(ch, avs, fillvalue=("", "")):
        print(f"| {a[0]} | {a[1][:45]} | {b[0]} | {re.sub(r'[\\[\\]]|\\(#\\w+\\)', '', b[1])[:45]} |")
    chset = {re.sub(r"\*", "", r[0]) for r in ch}
    avset = {t for t, _ in avs}
    for t in sorted(chset - avset):
        mismatch("times", f"chapter06 has a scene starting {t}; the avondboek tijdplan has no scene starting then")
    for t in sorted(avset - chset):
        mismatch("times", f"avondboek tijdplan has a scene starting {t}; chapter06 has none")
    cp = re.findall(r"\*\*(\d:\d\d)\*\*", AVOND[AVOND.find("### A1"):AVOND.find("### A2")])
    chk = re.findall(r"in room J by (\d:\d\d), initiative in F by (\d:\d\d), the spear broken by (\d:\d\d)", D["chapter06_finale.qmd"])
    print("  checkpoints avondboek A1:", cp, " chapter06:", chk)
    if chk and list(chk[0]) != cp[:3]:
        mismatch("times", f"hard checkpoints differ: avondboek A1 {cp} vs chapter06 {chk[0]}")


# ----------------------------------------------------------------------------- 7 open-question ids
def sec_questions(S, D):
    ov = D["s7_OPEN_VRAGEN.md"]
    ids = dict(re.findall(r"^\| ([A-E]\d+) \| ([^|]+)\|", ov, flags=re.M))
    print(f"\n== questions: {len(ids)} ids in s7_OPEN_VRAGEN.md")
    for f in ("campaign_so_far.qmd", "chapter06_finale.qmd"):
        for qid in sorted(set(re.findall(r"question ([A-E]\d)\b|\(([A-E]\d)\)", D[f]))):
            q = qid[0] or qid[1]
            print(f"  {f}: {q} -> {norm(ids.get(q, 'MISSING'))[:70]}")
            if q not in ids:
                mismatch("questions", f"{f} cites open question {q}, not in s7_OPEN_VRAGEN.md")


# ----------------------------------------------------------------------------- 8 handouts
def sec_handouts(S, D):
    print("\n== handouts")
    names = {t["name"] for t in S["tokens"] if t["map"] == "Handouts"}
    for n, title in re.findall(r"Handout (\d+): ([A-Z][^.|*]+)", AVOND):
        f = ROOT / f"handouts_data/handout_{int(n):02d}.json"
        j = json.loads(read(f)) if f.exists() else {}
        ok_json = j.get("name", "").endswith(title.strip())
        ok_save = title.strip() in names
        print(f"  Handout {n}: '{title.strip()}' json={'ok' if ok_json else j.get('name')} save={'ok' if ok_save else 'MISSING'}")
        if not ok_json:
            mismatch("handouts", f"avondboek Handout {n} '{title}' vs handouts_data {j.get('name')}")
        if not ok_save:
            mismatch("handouts", f"avondboek Handout {n} '{title}' has no token on the save's Handouts map")


# ----------------------------------------------------------------------------- 9 kamers.html freshness
def sec_kamershtml(S, D):
    from s7_objects import parse
    h = norm(D["s7_kamers.html"])
    md = read(GM / "s7_kamers_ontwerp.md")
    print("\n== kamershtml: does s7_kamers.html carry the current .md text?")
    n = 0
    for a in AUDIO:
        if a.get("text") and norm(a["text"])[:160] not in h and a["id"] in md:
            mismatch("kamershtml", f"read-aloud {a['id']} text not in s7_kamers.html")
            n += 1
    for o in parse():
        for k in ("notes", "gm"):
            v = norm(re.split(r"<!--", o.get(k) or "")[0])[:150]
            if v and v not in h:
                mismatch("kamershtml", f"{o['name']} {k} text not in s7_kamers.html")
                n += 1
    print(f"  {n} stale blocks")


# ----------------------------------------------------------------------------- 10 avondboek html == md
def sec_avondhtml(S, D):
    import subprocess, tempfile
    cur = read(GM / "s7_avondboek.html")
    styles = re.findall(r"<style>.*?</style>", cur, flags=re.S)
    with tempfile.TemporaryDirectory() as td:
        head = Path(td) / "head.html"
        head.write_text("\n".join(l[2:] if l.startswith("  ") else l for l in styles[-1].split("\n")) + "\n")
        out = Path(td) / "out.html"
        # same command as the committed html: the <title> is overridden to "Sessie 7: het avondboek"
        subprocess.run(["pandoc", str(GM / "s7_avondboek.md"), "-s", "-M", "title=Sessie 7: het avondboek",
                        "-H", str(head), "-o", str(out)], check=True)
        new = out.read_text()
    a, b = strip_html(cur), strip_html(new)
    print(f"\n== avondhtml: committed html text {'==' if a == b else '!='} pandoc(md) text")
    if a != b:
        import difflib
        sa, sb_ = a.split(". "), b.split(". ")
        for l in difflib.unified_diff(sa, sb_, lineterm="", n=0):
            if l[:1] in "+-" and not l.startswith(("+++", "---")):
                print("   ", l[:160])
        mismatch("avondhtml", "s7_avondboek.html is not the pandoc render of s7_avondboek.md")


if __name__ == "__main__":
    S = save_tokens(sys.argv[1])
    D = docs()
    want = sys.argv[2:] or ["objects", "buttons", "rooms", "npcs", "pcs", "times", "questions", "handouts", "kamershtml", "avondhtml"]
    for w in want:
        fn = globals()[f"sec_{w}"]
        fn(S, D) if fn.__code__.co_argcount == 2 else fn(S)
    print(f"\n{len(FINDINGS)} mismatches")
