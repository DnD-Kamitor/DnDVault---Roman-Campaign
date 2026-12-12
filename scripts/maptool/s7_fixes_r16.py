#!/usr/bin/env python3
"""Round 16 fixes: the GM's walkthrough of 12 Dec 2026 (gm_tools/s7_avondboek.md, "Wat is er veranderd").

Idempotent string edits on content.xml (a second run changes nothing). Standalone on a save:

  python3 scripts/maptool/s7_fixes_r16.py IN.cmpgn OUT.cmpgn      # MapTool must be closed

  R16-1  Cut monsters (golems, nagas, glabrezu): their Onthul buttons are relabelled "(GESCHRAPT) ..." so the GM does
         not click them; Glabrezu's "Voice: Mocking Entrance" becomes "(GESCHRAPT) Voice: Mocking Entrance".
         "Onthul: Mars (verbergt Glabrezu)" is relabelled "Onthul: Mars (de oorlogsgod)" (same command).
  R16-2  Vercingetorix never says "Gaul": Final Death voice and the J2 lore GM note use the Gergovia question; his
         Entrance says two hundred years (not three).
  R16-3  The war god's voice lines (Challenge, Chained Roar) rewritten: terse, ancient, never welcoming the spear's
         destruction; speaker shown as THE WAR GOD.
  R16-4  "Mars phase 1" GM text: shadow wolves (legendary = wolf bites, DC 15 Str or prone in phase 1), 4 players =
         T2 off, blood step DC 16 at the anvil.
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LABELS = {
    "<label>Onthul: golems 3+4 (klok 0)</label>": "<label>(GESCHRAPT) Onthul: golems 3+4</label>",
    "<label>Onthul: 2 naga&apos;s (brug)</label>": "<label>(GESCHRAPT) Onthul: naga&apos;s</label>",
    "<label>Onthul: 2 naga's (brug)</label>": "<label>(GESCHRAPT) Onthul: naga's</label>",
    "<label>Onthul: Glabrezu (koopje)</label>": "<label>(GESCHRAPT) Onthul: Glabrezu</label>",
    "<label>Onthul: Mars (verbergt Glabrezu)</label>": "<label>Onthul: Mars (de oorlogsgod)</label>",
    "<label>Voice: Mocking Entrance</label>": "<label>(GESCHRAPT) Voice: Mocking Entrance</label>",
}

TEXT = {
    # R16-2
    "Again. Always again. Three hundred years beneath the frost... Tell me this time is the one that ends it.":
        "Again. Always again. Tell me this time is the one that ends it.",
    ("VERCINGETORIX (FINAL DEATH):&lt;/b&gt; 'The four iron chain winches at the granite altar... forged by "
     "Caesar\\'s engineers to bind a god. Lock the four iron rings... shatter his armor... only then can the spear "
     "break! Tell me... does Gaul still stand?'"):
        ("VERCINGETORIX (FINAL DEATH):&lt;/b&gt; 'Below there are four winches, forged by the engineers of Caesar to "
         "hold a god still. Lock all four rings and his armour opens. Speak the binding backwards, at the anvil. Then "
         "break it on the anvil... or find what it was before it was a spear. Someone has to hold the door shut from "
         "the far side. Tell me... do the Arverni still light their fires on Gergovia?'"),
    '("Tell me... does Gaul still stand?")': '("Tell me... do the Arverni still light their fires on Gergovia?")',
    # R16-3
    ("MARS:&lt;/b&gt; 'MORTALS. You have carried my anchor through ash and blood... Give me the spear and be "
     "remembered, or stand between a god and his war and be erased!'"):
        ("THE WAR GOD:&lt;/b&gt; 'Everyone who comes here brings me something. Flint. Bronze. Sons. You have "
         "brought me my own spear. Leave it. Walk out into the rain.'"),
    ("MARS (ROARING):&lt;/b&gt; 'The chains! The Gallic chains! Fools... mortals... you have starved me, but you "
     "have not ended what I am!'"):
        ("THE WAR GOD (ROARING):&lt;/b&gt; 'Oaths. You forged my chains from oaths. Men break oaths. Every chain "
         "breaks. No. Not yet. Not to you.'"),
    # R16-4
    "&lt;br&gt;Summon the Fallen: NOT tonight (C6).\"":
        ("&lt;br&gt;Summon the Fallen: NOT tonight (C6).&lt;br&gt;&lt;b&gt;12 dec:&lt;/b&gt; two shadow wolves at his "
         "heels do his legendary actions (Legendary: Pilum Strike = a wolf bite; phase 1: DC 15 Str or prone). "
         "4 players = Tuning T2 off. Blood step: DC 16 at the anvil.\""),
}


def patch(s, log):
    n = 0
    for old, new in LABELS.items():
        c = s.count(old)
        s = s.replace(old, new)
        n += c
    log.append(f"R16-1 labels relabelled: {n}")
    for key, (old, new) in enumerate(TEXT.items()):
        c = s.count(old)
        s = s.replace(old, new)
        log.append(f"R16 text #{key}: {c} replaced ({new[:50]!r}...)")
    return s


def main():
    import build_s7_finale as B
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    z = zipfile.ZipFile(src)
    s = z.read("content.xml").decode("utf-8")
    n0, bad0 = B.ref_check(s)
    log = []
    s2 = patch(s, log)
    n, bad = B.ref_check(s2)
    for line in log:
        print(line)
    if bad or n != n0:
        print(f"REFERENCE CHECK FAILED: before {n0}/{len(bad0)} after {n}/{len(bad)}; nothing written")
        sys.exit(1)
    tmp = dst.with_name(dst.name + ".r16tmp")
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
