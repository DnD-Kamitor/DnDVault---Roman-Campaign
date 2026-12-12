#!/usr/bin/env python3
"""Bouwt gm_tools/s7_kamers.html uit gm_tools/s7_kamers_ontwerp.md.

Gebruik: python3 gm_tools/build_s7_kamers_html.py [md] [html]
Geen externe afhankelijkheden. De CSS staat in dit bestand. (Geschreven 12 dec 2026: de
vorige html had geen generator in de repo en werd per blok bijgewerkt.)
"""
import html as H
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MD = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "s7_kamers_ontwerp.md"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "s7_kamers.html"

CSS = r"""
:root { --bg:#14120e; --panel:#1e1b15; --gold:#e8c860; --dim:#9a8f78; --text:#e6dcc6; --ra:#d8c8a0; --red:#e66; --line:#3a3428; --blue:#9cc4e8; }
* { box-sizing:border-box; }
body { background:var(--bg); color:var(--text); font-family:Georgia, serif; margin:0; padding:16px; line-height:1.42; font-size:15px; }
h1 { color:var(--gold); font-size:1.5em; margin:0 0 4px; }
.sub { color:var(--dim); font-size:0.9em; margin-bottom:14px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(460px, 1fr)); gap:14px; }
.card { background:var(--panel); border:1px solid var(--line); border-left:4px solid var(--gold); border-radius:6px; padding:12px 14px; }
.card h2 { margin:0 0 6px; font-size:1.15em; color:var(--gold); }
.card.info { border-left-color:#c8b8f0; } .card.info h2 { color:#c8b8f0; }
.letter { display:inline-block; min-width:1.6em; text-align:center; background:#3a2a10; border:1px solid var(--gold); border-radius:50%; margin-right:4px; }
.badges span { display:inline-block; font-size:0.75em; color:var(--bg); background:var(--gold); border-radius:3px; padding:1px 6px; margin:0 4px 6px 0; }
.fn { font-size:0.92em; } .why, .plek { color:var(--dim); font-size:0.82em; margin-top:4px; }
.ra { color:var(--ra); font-style:italic; border-left:2px solid #6a5a38; padding:4px 0 4px 10px; margin:8px 0; font-size:0.95em; }
.obj { border-top:1px solid var(--line); padding:6px 0; font-size:0.86em; }
.oh b { color:var(--gold); } .pos { color:var(--dim); font-size:0.9em; }
.nar { color:#d8b8e8; font-style:italic; margin:2px 0; } .rw { font-style:normal; color:#e8c860; font-size:0.92em; }
.do { margin:2px 0; } .pn { color:var(--blue); margin:2px 0; } .gn { margin:2px 0; } .who { color:var(--dim); font-size:0.85em; }
.lbl { font-size:0.75em; text-transform:uppercase; letter-spacing:0.05em; border:1px solid var(--line); border-radius:3px; padding:0 4px; margin-right:4px; color:var(--dim); }
.key { font-size:0.82em; margin-top:8px; border-collapse:collapse; width:100%; }
.key td { vertical-align:top; padding:2px 6px; border-top:1px solid var(--line); }
.key td:first-child { color:var(--gold); white-space:nowrap; }
table.t { border-collapse:collapse; width:100%; font-size:0.82em; margin:6px 0; }
table.t th { color:var(--gold); text-align:left; border-bottom:1px solid var(--line); padding:3px 5px; }
table.t td { border-top:1px solid var(--line); padding:3px 5px; vertical-align:top; }
pre { font-size:0.72em; color:var(--ra); background:#18150f; padding:6px; overflow-x:auto; }
code { font-size:0.9em; color:#cfc2a0; }
.note { color:var(--dim); font-size:0.85em; border-left:2px solid var(--line); padding-left:8px; }
p { margin:6px 0; font-size:0.9em; } ul { margin:4px 0 4px 18px; padding:0; font-size:0.88em; }
h3 { color:#c8b8f0; font-size:0.95em; margin:10px 0 2px; }
.tbs { font-size:0.88em; margin-top:6px; border-left:3px solid var(--gold); padding-left:8px; }
.extra { font-size:0.88em; margin:6px 0; }
h1.part { margin:20px 0 10px; font-size:1.2em; }
@media (max-width:520px){ .grid{ grid-template-columns:1fr; } }
@media print {
  body { background:#fff; color:#000; font-size:10.5pt; padding:0; }
  .card { background:#fff; border:1px solid #999; border-left:4px solid #8a6d1a; break-inside:avoid; page-break-inside:avoid; margin-bottom:8px; }
  .card h2, h1, .oh b, .key td:first-child, table.t th { color:#5a4510; }
  .ra { color:#333; } .pn { color:#1a4a7a; } .why, .plek, .who, .pos, .sub { color:#555; }
  .badges span { background:#ddd; color:#000; }
  .grid { display:block; }
  .room { page-break-before:auto; }
  pre { background:#f4f4f4; color:#000; }
}
"""

PARTS = {  # md-H1 begin -> titel in de html
    "Zijkamers": "Zijkamers (noord, oost) en G",
    "Het oude deel": "Het oude deel (zuid, alleen via F)",
}
KEYMAP = [("Statisch", "Statisch"), ("Beweegt / reageert", "Beweegt"), ("Schat", "Schat"),
          ("Geheimen en de finale", "Finale"), ("Gevaar", "Gevaar"), ("MapTool", "MapTool")]


def inline(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r"`([^`]+)`", keep, s)
    s = H.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: "<code>%s</code>" % H.escape(codes[int(m.group(1))], quote=False), s)


def unquote(s):
    s = s.strip()
    return s[1:-1] if len(s) > 1 and s[0] == '"' and s[-1] == '"' else s


def blocks(lines):
    """Generieke markdown-blokken naar html (paragraaf, lijst, tabel, quote, pre, h3)."""
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == "---":
            i += 1
        elif l.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>%s</pre>" % H.escape("\n".join(lines[i + 1:j]), quote=False))
            i = j + 1
        elif l.startswith("### "):
            out.append("<h3>%s</h3>" % inline(l[4:]))
            i += 1
        elif l.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in lines[i:j]]
            body = [r for k, r in enumerate(rows) if k != 1]
            t = "<table class='t'><tr>%s</tr>" % "".join("<th>%s</th>" % inline(c) for c in body[0])
            for r in body[1:]:
                t += "<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r)
            out.append(t + "</table>")
            i = j
        elif l.startswith(">"):
            j, buf = i, []
            while j < len(lines) and lines[j].startswith(">"):
                buf.append(lines[j].lstrip("> ").strip())
                j += 1
            out.append("<div class='ra'>%s</div>" % inline(" ".join(b for b in buf if b)))
            i = j
        elif re.match(r"^(- |\d+\. )", l):
            items, j = [], i
            while j < len(lines) and (re.match(r"^(- |\d+\. )", lines[j]) or (lines[j].startswith("  ") and lines[j].strip())):
                if re.match(r"^(- |\d+\. )", lines[j]):
                    items.append(re.sub(r"^(- |\d+\. )", "", lines[j]).strip())
                else:
                    items[-1] += " " + lines[j].strip()
                j += 1
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x) for x in items))
            i = j
        else:
            j, buf = i, []
            while j < len(lines) and lines[j].strip() and not re.match(r"^(- |\d+\. |\||>|```|### |---)", lines[j]):
                buf.append(lines[j].strip())
                j += 1
            out.append("<p>%s</p>" % inline(" ".join(buf)))
            i = j
    return "".join(out)


def info_card(title, lines):
    return "<div class='card info'><h2>%s</h2>%s</div>" % (inline(title), blocks(lines))


def para_after(lines, label):
    """Tekst van een '**Label:** ...' alinea (met doorlopende regels), of None."""
    for i, l in enumerate(lines):
        if l.startswith("**%s:**" % label) or l.startswith("**%s**" % label):
            buf = [l]
            j = i + 1
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(("**", "- ", ">", "|")):
                buf.append(lines[j])
                j += 1
            return " ".join(x.strip() for x in buf)
    return None


def room_card(heading, lines):
    m = re.match(r"([A-Z]): (.+)", heading)
    letter, name = m.group(1), m.group(2)
    # opsplitsen: alles voor **Objecten:**, bullets, rest
    oi = next(i for i, l in enumerate(lines) if l.startswith("**Objecten:**"))
    head, rest = lines[:oi], lines[oi + 1:]
    bi = [i for i, l in enumerate(rest) if l.startswith("- **")]
    bullets_end = len(rest)
    for i in range(bi[-1] + 1, len(rest)):
        if rest[i].strip() and not rest[i].startswith(" "):
            bullets_end = i
            break
    obj_lines, tail = rest[:bullets_end], rest[bullets_end:]
    h = "<div class='card room r%s'><h2><span class='letter'>%s</span> %s</h2>" % (letter, letter, inline(name))
    sp = para_after(head, "Spelen")
    if sp:
        m2 = re.match(r"\*\*Spelen:\*\* (.*?) · \*\*Tijd:\*\* (.*)", sp)
        h += "<div class='badges'><span>%s</span><span>%s</span></div>" % (inline(m2.group(1)), inline(m2.group(2)))
    rol = para_after(head, "Rol in de machine")
    rol = re.sub(r"^\*\*Rol in de machine:\*\* ", "", rol)
    h += "<div class='fn'>%s</div>" % inline(rol)
    tbs = para_after(head, "Type / Beloning / Straf")
    if tbs:
        h += "<div class='tbs'>%s</div>" % inline(tbs)
    for lab, cls in (("Waarom hij bestaat", "why"), ("Plek", "plek")):
        p = para_after(head, lab)
        if p:
            h += "<div class='%s'>%s</div>" % (cls, inline(re.sub(r"^\*\*%s:\*\* " % lab, "", p)))
    # read-aloud
    for i, l in enumerate(head):
        mm = re.match(r"\*\*Read-aloud\*\*.*id `(s7_[A-Za-z_0-9]+)`", l)
        if mm:
            q = next(x for x in head[i + 1:] if x.startswith(">"))
            h += "<div class='ra'><code>%s</code> %s</div>" % (mm.group(1), inline(q.lstrip("> ").strip()))
    # overige blokken in het hoofd (tabellen, extra alinea's): alles wat niet al verwerkt is
    skip = ("**Rol in de machine:**", "**Waarom hij bestaat:**", "**Plek:**", "**Spelen:**", "**Type / Beloning / Straf:**", "**Read-aloud**")
    extra, i = [], 0
    while i < len(head):
        l = head[i]
        if l.startswith(skip):
            i += 1
            while i < len(head) and head[i].strip() and not head[i].startswith(("**", ">", "|")):
                i += 1
            if l.startswith("**Read-aloud**"):
                i += 1
                while i < len(head) and head[i].startswith(">"):
                    i += 1
            continue
        extra.append(l)
        i += 1
    ex = blocks(extra)
    if ex:
        h += "<div class='extra'>%s</div>" % ex
    # objecten
    objs, cur = [], None
    for l in obj_lines:
        if l.startswith("- **"):
            cur = [l, []]
            objs.append(cur)
        elif cur is not None and l.strip():
            cur[1].append(l.strip()[2:] if l.strip().startswith("- ") else l.strip())
    for first, subs in objs:
        mm = re.match(r"- \*\*([A-Z]\d) (.+?)\*\*(?: \((.*)\))?$", first)
        code, title, pos = mm.group(1), mm.group(2), mm.group(3)
        h += "<div class='obj'><div class='oh'><b>%s</b> %s%s</div>" % (
            code, inline(title), (" <span class='pos'>%s</span>" % inline(pos)) if pos else "")
        f = {}
        for s in subs:
            mm = re.match(r"\*(.+?):\*\s*(.*)$", s)
            f[mm.group(1)] = mm.group(2)
        who = tok = None
        for k, v in f.items():
            if k == "Doen":
                h += "<div class='do'>%s</div>" % inline(v)
            elif k.startswith("Notes"):
                h += "<div class='pn'><span class='lbl'>Notes</span> %s</div>" % inline(unquote(v))
            elif k == "GM Notes":
                h += "<div class='gn'><span class='lbl'>GM</span> %s</div>" % inline(v)
            elif k.startswith("Extra"):
                mc = re.match(r"Extra \(clip `(.+?)`, ca\. (\d+) s, optioneel; (.*)\)$", k)
                rw = f.get("Beloning voor wie luistert")
                h += "<div class='nar' data-clip='%s'><span class='lbl'>Extra</span> <code>%s</code> (%s s · %s) %s%s</div>" % (
                    mc.group(1), mc.group(1), mc.group(2), inline(mc.group(3)), inline(unquote(v)),
                    ("<div class='rw'>Beloning: %s</div>" % inline(rw)) if rw else "")
            elif k == "Wie kan het lezen":
                m3 = re.match(r"(.*?) · \*Token:\* `(.*)`$", v)
                who, tok = m3.group(1), m3.group(2)
        if who is not None:
            h += "<div class='who'>Lezen: %s · token <code>%s</code></div>" % (inline(who), H.escape(tok, quote=False))
        h += "</div>"
    # sleuteltabel
    h += "<table class='key'>"
    for lab, short in KEYMAP:
        p = para_after(tail, lab)
        if p:
            h += "<tr><td>%s</td><td>%s</td></tr>" % (short, inline(re.sub(r"^\*\*%s:\*\* " % re.escape(lab), "", p)))
    h += "</table>"
    # losse extra blokken in de staart (bijv. hoard-alinea's)
    tx, i = [], 0
    keys = tuple("**%s:**" % lab for lab, _ in KEYMAP)
    while i < len(tail):
        l = tail[i]
        if l.startswith(keys):
            i += 1
            while i < len(tail) and tail[i].strip() and not tail[i].startswith("**"):
                i += 1
            continue
        tx.append(l)
        i += 1
    ex2 = blocks(tx)
    if ex2:
        h = h.replace("<table class='key'>", "<div class='extra'>%s</div><table class='key'>" % ex2, 1)
    return h + "</div>"


def main():
    text = MD.read_text(encoding="utf-8")
    lines = text.split("\n")
    # secties: (level, titel, regels)
    secs, cur = [], None
    for l in lines[1:]:
        m = re.match(r"^(#{1,2}) (.+)$", l)
        if m:
            cur = [len(m.group(1)), m.group(2), []]
            secs.append(cur)
        elif cur:
            cur[2].append(l)
    out = ["<!DOCTYPE html>\n<html lang=\"nl\">\n<head>\n<meta charset=\"UTF-8\">\n"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
           "<title>S7 Rooms of the Temple</title>\n<style>%s</style>\n</head>\n<body>\n" % CSS,
           "<h1>Session 7: the rooms of the war-god's temple</h1>\n"
           "<div class='sub'>Blood Omens map (29×43, 5 ft per square) · coordinates (col, row) · one card per room · "
           "blue = player Notes (EN), the rest is GM. Source: gm_tools/s7_kamers_ontwerp.md. "
           "Map image itself not included (third-party).</div>\n<div class='grid'>\n"]
    stage = "intro"
    summaries = ("Wat de kamers de finale geven", "Schat in één lijst", "Extra's om zelf", "Open punten")
    gangen_seen = False
    for lvl, title, body in secs:
        is_room = bool(re.match(r"^[A-Z]: ", title))
        if lvl == 1:
            key = next((v for k, v in PARTS.items() if title.startswith(k)), title)
            out.append("</div><h1 class='part'>%s</h1><div class='grid'>\n" % inline(key))
            continue
        if stage == "intro" and (title.startswith("Het pelgrimspad") or is_room):
            out.append("</div><h1 class='part'>Route: pelgrimspad → K → Galerij → J → Caesar → Drempel → F</h1><div class='grid'>\n")
            stage = "route"
        if title.startswith(summaries):
            if not gangen_seen:
                pass
            if title.startswith("Wat de kamers de finale geven"):
                out.append("</div><h1 class='part'>Samenvattingen</h1><div class='grid'>\n")
        if is_room:
            out.append(room_card(title, body) + "\n")
        else:
            out.append(info_card(title, body) + "\n")
    out.append("</div>\n</body>\n</html>\n")
    OUT.write_text("".join(out), encoding="utf-8")
    print("geschreven:", OUT, len("".join(out)), "bytes")


if __name__ == "__main__":
    main()
