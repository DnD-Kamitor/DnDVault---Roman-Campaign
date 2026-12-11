#!/usr/bin/env python3
"""MTScript for the S7 finale save (used by build_s7_finale.py step 6).

Rules (gm_tools/s7_audit_macros.md, Chris 11 dec 2026):
- monster numbers (to-hit, damage, DC, save, HP) go to the GM only: broadcast(..., "gm");
- players see one short English flavour line (/me on the same line as the last ']');
- no automatic hit/miss: the GM compares the to-hit with the AC himself;
- real dice on every click.
Everything uses MapTool built-ins: broadcast(), /me, /self, token states, token properties, setLabel().
"""
import re


def _q(t):
    return t.replace('"', "'")


def gm(expr_parts):
    """MTScript string concatenation for broadcast()."""
    return " + ".join(expr_parts)


def attack(title, bonus, dmg, flavor, note="", count=None):
    """dmg: list of (dice, flat, type). count: MTScript expression for repeated attacks (multiattack)."""
    rolls = "[h: atk = 1d20]" + "".join(f"[h: dmg{i} = {d}][h: crt{i} = {d}]" for i, (d, f, t) in enumerate(dmg))
    dparts = []
    for i, (d, f, t) in enumerate(dmg):
        dparts.append(f'(dmg{i}+{f})' if f else f'dmg{i}')
        dparts.append(f'" {t}"' + (' + " + "' if i < len(dmg) - 1 else ''))
    crit = " + ".join(f"crt{i}" for i in range(len(dmg)))
    line = (f'"<br>" + "to-hit <b>" + (atk+{bonus}) + "</b>" + if(atk==20, " <b>NAT 20</b>", "") + if(atk==1, " (nat 1)", "")'
            f' + " | dmg " + {" + ".join(dparts)} + if(atk==20, " | crit: add " + ({crit}), "")')
    if count:
        body = (f"[h: out = \"\"][h, count({count}), code: {{[atk = 1d20]"
                + "".join(f"[dmg{i} = {d}][crt{i} = {d}]" for i, (d, f, t) in enumerate(dmg))
                + f"[out = out + {line}]}}]")
        head = f'"<b>" + getName() + ": {_q(title)}</b> x" + {count}'
        cmd = f'/me {flavor}' + body + f'[h: broadcast({head} + out + "{note}", "gm")]'
    else:
        cmd = f'/me {flavor}' + rolls + f'[h: broadcast("<b>" + getName() + ": {_q(title)}</b>" + {line} + "{note}", "gm")]'
    return cmd


def gm_only(title, text, flavor=None, pre=""):
    """A rule/effect: details to the GM, optional public flavour line."""
    out = pre + f'[h: broadcast("<b>" + getName() + ": {_q(title)}</b><br>{text}", "gm")]'
    return (f"/me {flavor}" if flavor else "") + out


# ----------------------------------------------------------------------------- monsters (stat blocks: final_statblocks.html / audit)
FASE = '[h: f = number(getProperty("MarsFase"))][h, if(f < 1): f = 1]'
MARS = {
    "Divine Pilum": FASE + '[h: n = if(f==1, 3, if(f==2, 2, 1))]' + attack(
        "Divine Pilum", 10, [("2d6", 5, "piercing"), ("1d6", 0, "radiant")],
        "hurls pilums wreathed in war-fire!", count="n",
        note="<br><i>Phase \" + f + \": Multiattack \" + n + \", legendary actions \" + if(f==3,1,2) + \". Reach 10 ft / range 60 ft.</i>"),
    "War Cry": gm_only("War Cry", "DC 18 Wis, each creature within 30 ft that can hear him: frightened 1 minute, repeat save at the end of each turn. Recharge 5-6.",
                       "roars two hundred years of unfinished war! Everyone within 30 ft: make a Wisdom saving throw!"),
    "Legendary: Pilum Strike": FASE + attack("Legendary: Pilum Strike (1)", 10, [("2d6", 5, "piercing"), ("1d6", 0, "radiant")],
                                             "strikes as you turn away!",
                                             note="<br><i>Legendary actions per round: \" + if(f==3,1,2) + \" (phase \" + f + \").</i>"),
}
MARS_NEW = [
    ("Legendary: Divine Presence (1)", gm_only("Divine Presence (1)", "One creature within 60 ft: DC 18 Wis or frightened until the end of its next turn.",
                                               "turns his gaze on one of you. Wisdom saving throw!"), "Legendary"),
    ("Legendary: Divine Smite (2)", FASE + '[h: s = 3d8]' + '[h: broadcast("<b>" + getName() + ": Divine Smite (2)</b><br>" + if(f==3, "UNAVAILABLE: the bloodline is severed (phase 3).", "His next Pilum hit this round deals +<b>" + s + "</b> radiant (3d8)."), "gm")]/me [r: if(f==3, "reaches for the fire and finds it gone.", "draws the red light into his spear-hand.")]', "Legendary"),
    ("Legendary: Summon the Fallen (2)", gm_only("Summon the Fallen (2)", "One Shadow Demon steps out of the red light: max 1 tonight (or the yochlol). NOT available if the K bones were scattered (sabotage K). Token 'Shadow Demon' waits hidden in F: move it, then make it visible.",
                                                "raises a hand, and something steps out of the red light."), "Legendary"),
    ("Mars phase 1: chains loose", '[h: setProperty("MarsFase", 1)][h: setProperty("AC", 22)][h: broadcast("<b>Mars phase 1</b>: AC 22, Legendary Resistance 3/day, Multiattack 3, 2 legendary actions, Summon max 1.", "gm")]', "Ritual"),
    ("Mars phase 2: chains locked", '[h: setProperty("MarsFase", 2)][h: setProperty("AC", 16)][h: broadcast("<b>Mars phase 2</b>: AC 16, NO Legendary Resistance, speed 0, Multiattack 2, 2 legendary actions.", "gm")]/me strains against four chains, and they hold.', "Ritual"),
    ("Mars phase 3: bloodline severed", '[h: setProperty("MarsFase", 3)][h: setProperty("AC", 16)][h: broadcast("<b>Mars phase 3</b>: AC 16, no LR, Multiattack 1, 1 legendary action, NO Divine Smite.", "gm")]/me staggers as the old words unbind him.', "Ritual"),
]

VERC = {
    "Dread Spatha": attack("Dread Spatha", 9, [("1d8", 5, "slashing"), ("2d8", 0, "necrotic")],
                           "drives forward with a blade that has swung since 52 BC!",
                           note="<br><i>Duel: 1 attack per round. Full fight: 3.</i>"),
    "Fear Aura": gm_only("Fear Aura", "DC 15 Wis, every creature within 30 ft that can see him: frightened 1 minute, repeat save at the end of each turn. Recharge 5-6.",
                         "becomes unbearable to look at. Everyone within 30 ft: make a Wisdom saving throw!"),
    "Command the Fallen": "[h: n = 1d4]" + gm_only("Command the Fallen (1/day)", "\" + n + \" skeletons (S7_Skeleton tokens in J, GM layer) act on his initiative.",
                                                     "slams his sword into the floor, and the dead claw up through the stone."),
    "Champion's Duel": gm_only("Champion's Duel", "If a PC issues a formal challenge (Ursula is the natural one), he fights one-on-one and holds the skeletons back. Not mercy: the last honour he has left."),
}
VERC_NEW = [("Parry (reaction)", gm_only("Parry", "+4 AC against one melee attack that would hit him (reaction)."), "Combat")]

SIMPLE = {  # token name -> {label startswith: command}
    "Skeleton": {"Shortsword": attack("Shortsword", 4, [("1d6", 2, "piercing")], "creaks forward and stabs with a corroded shortsword!"),
                 "Shortbow": attack("Shortbow", 4, [("1d6", 2, "piercing")], "draws a warped bow with a dry rattle of bone!")},
    "Chieftain Wraith": {"Life Drain": attack("Life Drain", 6, [("4d8", 3, "necrotic")], "surges through the air, reaching for the soul!",
                                              note="<br>On a hit: DC 14 Con or max HP reduced by the damage (until long rest).")},
    "Yochlol": {"Slam": attack("Slam", 6, [("1d6", 2, "bludgeoning"), ("3d6", 0, "poison")], "lashes out from the blood-growth pillar!",
                               note="<br><i>Multiattack 2. Reach 10 ft while rooted.</i>")},
    "Glabrezu": {"Pincer": attack("Pincer", 9, [("2d10", 5, "bludgeoning")], "lunges with a massive crab-like claw!",
                                  note="<br>Hit, Medium or smaller: grappled (escape DC 15)."),
                 "Fist": attack("Fist", 9, [("2d4", 2, "bludgeoning")], "drives a fist forward!",
                                note="<br><i>Multiattack: 2 Pincers + 2 Fists, or 2 Pincers + 1 spell.</i>")},
    "Janus": {"Attack": attack("Attack", 2, [("1d8", 0, "bludgeoning")], "turns one face towards you, and the threshold strikes!"),
              "Voice: Threshold of Janus": "/me [r: \"<b>Janus speaks</b> (the old face, to Julia Jana): <i>'Child of my house. You came the long way.'</i><br>Then both voices, a breath apart: <i>'A door closes from one side. Who will stand on the far side?'</i>\"]"},
    "Thusnelda": {"Shortsword": attack("Shortsword", 4, [("1d6", 2, "piercing")], "strikes with a short blade!"),
                  "Shortbow": attack("Shortbow", 4, [("1d6", 2, "piercing")], "looses an arrow!")},
    "Stone_Golem": {"Slam": attack("Slam", 10, [("3d8", 6, "bludgeoning")], "swings a fist of carved stone!",
                                   note="<br><i>Multiattack 2. AC of the golem: still open (Chris).</i>"),
                    "Slow": "[h: r = 1d6]" + gm_only("Slow (recharge 5-6)", "Recharge roll \" + r + \"\" + if(r>=5, \": READY. Creatures within 10 ft: DC 17 Con or slowed 1 minute (save each turn).\", \": not ready.\") + \"",
                                                    "[r: if(r>=5, \"stills the air around it. Everyone within 10 ft: Constitution saving throw!\", \"grinds, and nothing happens.\")]")},
    "Bone Naga": {"Bite": attack("Bite", 5, [("1d6", 3, "piercing"), ("3d6", 0, "poison")], "strikes with a skeletal, fang-bare jaw!"),
                  "Hold Person": gm_only("Hold Person", "One humanoid within 60 ft: DC 12 Wis or paralyzed (repeat save at the end of each turn).",
                                         "hisses a word that isn't breath. One of you: Wisdom saving throw!"),
                  "Ray of Enfeeblement": attack("Ray of Enfeeblement", 4, [("2d8", 0, "necrotic")], "traces a withering ray from an eye socket!",
                                                note="<br>Hit: while the spell lasts, the target's Strength weapon attacks deal half damage. An action ends it early.")},
    "Shadow Demon": {"Claw": attack("Claw", 5, [("2d6", 3, "psychic")], "rakes with claws of living shadow!",
                                    note="<br><i>With advantage: 4d6+3 instead.</i>")},
    "Myling": {"Bone Chill Touch": attack("Bone Chill Touch", 3, [("1d8", 0, "cold")], "surges forward with frost-burned hands!",
                                          note="<br>Hit: DC 11 Con or slowed (speed -10 ft) until the end of its next turn."),
               "Wail of the Lost": '/me opens its hollow mouth in a keening shriek![h: r = 1d6][h: dmg = 3d6][h: broadcast("<b>" + getName() + ": Wail of the Lost (recharge 5-6)</b><br>Recharge roll " + r + if(r >= 5, ": READY. Within 30 ft: DC 12 Wis or " + dmg + " psychic and frightened until the end of their next turn (half, not frightened, on a save).", ": not ready, nothing happens."), "gm")]'},
    "Zombie": {"Slam": attack("Slam", 3, [("1d6", 1, "bludgeoning")], "lurches forward and slams with a rotting fist!"),
               "Undead Fortitude": '[h: ok = input("dmg|0|Damage that reduced it to 0 HP|TEXT")][h: abort(ok)][h: dmg = number(dmg)][h: s = 1d20+3][h: broadcast("<b>" + getName() + ": Undead Fortitude</b><br>Con save <b>" + s + "</b> vs DC " + (5+dmg) + " (not vs radiant or a crit).", "gm")]'},
}

THUS_CLOCK = [
    ("Ritual clock: start (2 rounds, village hostile)", '[h: setProperty("KlokRonde", 2)][h: broadcast("<b>Thusnelda ritual clock</b>: 2 rounds (village hostile since 15 nov). Intervene: DC 14 Persuasion (disadv. if the box is within 30 ft), DC 14 Religion or DC 13 grapple.", "gm")]', "Ritual"),
    ("Ritual clock: start (3 rounds)", '[h: setProperty("KlokRonde", 3)][h: broadcast("<b>Thusnelda ritual clock</b>: 3 rounds (village NOT hostile).", "gm")]', "Ritual"),
    ("Ritual clock: next round", '[h: k = number(getProperty("KlokRonde")) - 1][h, if(k < 0): k = 0][h: setProperty("KlokRonde", k)][h: broadcast("<b>Thusnelda ritual clock</b>: " + if(k > 0, k + " round(s) left.", "<b>0: Thusnelda dies, the bone-ward wakes: the Stone Golems tear loose.</b>"), "gm")]/me [r: if(k > 0, "sings louder; the blood runs into the stones.", "falls silent. The stones of the ring begin to move.")]', "Ritual"),
]

WINCHES = ["Chain Winch NW", "Chain Winch NE", "Chain Winch SW", "Chain Winch SE"]
_count = '[h: n = 0][h, foreach(w, "' + ",".join(WINCHES) + '"): n = n + getState("Restrained", findToken(w))]'
WINCH = [
    ("Lock chain", '[h: setState("Restrained", 1)]' + _count + '[h: m = findToken("Mars")][h: go = if(n == 4 && number(getProperty("MarsFase", m)) < 2, 1, 0)][h, if(go), code: {[setProperty("MarsFase", 2, m)][setProperty("AC", 16, m)]};{}][h: broadcast("<b>Winches locked: " + n + "/4</b>" + if(n == 4, " | Mars set to phase 2: AC 16, no Legendary Resistance, speed 0, Multiattack 2, 2 legendary.", ""), "gm")]/me : the chain snaps taut.', "Ritual"),
    ("Unlock chain", '[h: setState("Restrained", 0)]' + _count + '[h: broadcast("<b>Winches locked: " + n + "/4</b> (Mars phase is NOT changed back automatically).", "gm")]/me : the chain goes slack.', "Ritual"),
]
WINCH_GM = ("S7 ritueel stap 1 (s7_finale_plan.md): 1 actie per winch, DC 13 Athletics of thieves'/smith's tools "
            "(Rivia voordeel met de spijker). Knop 'Lock chain' zet de standaard-state Restrained op deze winch; bij 4/4 "
            "zet de knop Mars op fase 2 (AC 16, geen Legendary Resistance, Multiattack 2). 'Unlock chain' zet hem los.")

SUN = {"E": "east", "S": "south", "W": "west", "N": "north"}
def sun_bowl(d):
    return ('[h: t = findToken("S7 Tension")][h: seq = getProperty("SunPath", t) + "' + d + '"][h: ok = startsWith("ESWN", seq)]'
            '[h, if(ok): setProperty("SunPath", seq, t); setProperty("SunPath", "", t)]'
            '[h: broadcast("<b>Sun-Path</b>: " + if(!ok, "wrong order (" + seq + "): every bowl goes dark, start again.", '
            'if(seq == "ESWN", "<b>complete</b> (east, south, west, north).", seq + " so far, correct.")), "gm")]'
            '[h: broadcast(if(ok, "<i>The ' + SUN[d] + ' fire-bowl catches with a low roar.</i>", '
            '"<i>The ' + SUN[d] + ' bowl flares, and every fire in the hall gutters out.</i>"))]')

GIFTS = [("Feather", "Iris"), ("Key", "Julia Jana"), ("Nail", "Rivia"), ("Crust of bread", "Tanit"), ("Link", "Ursula")]
def gift(g, who):
    p = "Gift" + g.replace(" ", "")
    return (f'[h: u = getProperty("{p}")][h, if(u == 1): used = 1; used = 0]'
            f'[h, if(!used): setProperty("{p}", 1)]'
            f'[h: broadcast(if(used, "<b>{g}</b> ({who}) is already spent.", "<b>{g}</b> ({who}) spent: one reroll of a save against Mars or the spear."), "gm")]'
            f'[h, if(!used): broadcast("<i>{who}\'s {g.lower()} glows once and is gone: reroll that save.</i>")]')

def tension(delta=None, reset=False):
    calc = '[h: t = 0]' if reset else f'[h: t = number(getProperty("Tension")) + ({delta})][h, if(t < 0): t = 0][h, if(t > 6): t = 6]'
    return (calc + '[h: setProperty("Tension", t)][h: setLabel("Tension " + t + "/6")]'
            '[h: broadcast("<b>Tension " + t + "/6</b>: outcome so far <b>" + if(t <= 1, "Clean", if(t <= 3, "Costly", "Nearly failed")) + "</b>" + '
            'if(t >= 6, " | <b>6: the seat closes on whoever holds the spear.</b>", ""), "gm")]'
            '[h: broadcast("<i>Tension: " + t + " / 6</i>")]')

TENSION = [("Tension +1", tension(1), "Ritual"), ("Tension -1", tension(-1), "Ritual"), ("Tension reset (0)", tension(reset=True), "Ritual"),
           ("Sun-Path reset", '[h: setProperty("SunPath", "")][h: broadcast("<b>Sun-Path</b> reset.", "gm")]', "Ritual")] + \
          [(f"Gift: {g} ({w})", gift(g, w), "Gifts") for g, w in GIFTS] + \
          [("Gifts: reset all", "".join(f'[h: setProperty("Gift{g.replace(" ", "")}", 0)]' for g, _ in GIFTS) + '[h: broadcast("Gifts reset.", "gm")]', "Gifts")]


# ----------------------------------------------------------------------------- generic privacy rewrite for monster framework macros
def slash_first(cmd):
    """MapTool runs a slash command (/me, /self, /emote) only when it is the very first text of the macro.
    '[h: x = 1d20]/me ...' prints a literal '/me'. If everything before the first top-level /me or /self is
    hidden [h...] blocks, move the slash command to the front (the blocks still run in the same order)."""
    if not cmd.startswith("[h"):
        return cmd
    depth, q, i, n = 0, None, 0, len(cmd)
    while i < n:
        ch = cmd[i]
        if q:
            if ch == q:
                q = None
        elif ch in "\"'" and depth > 0:
            q = ch
        elif ch == "[":
            if depth == 0 and not cmd.startswith("[h", i):
                return cmd
            depth += 1
        elif ch == "]":
            depth -= 1
        elif depth == 0:
            for sl in ("/me ", "/self ", "/emote "):
                if cmd.startswith(sl, i):
                    return sl + cmd[:i] + cmd[i + len(sl):]
            if not ch.isspace():
                return cmd
        i += 1
    return cmd


MYLING_BLANK = [  # the three Myling buttons without a label, recognised by their text
    ("broken wail", gm_only("Wail (1/day)", "DC 13 Wis or frightened 1 minute (repeat save at the end of each turn). Creatures immune to fear: no effect.",
                            "releases a child's broken wail! Wisdom saving throw!")),
    ("cold hands", '/me latches onto the target with cold hands![h: hit = 1d20+3][h: dmg = 1d6][h: broadcast("<b>" + getName() + ": Cling</b><br>to-hit <b>" + hit + "</b> | hit: grappled (escape DC 13 Str); each round grappled: " + dmg + " cold and speed 5 ft.", "gm")]'),
    ("burial rites", '[h: broadcast("<b>" + getName() + "</b>: if a PC kneels and speaks burial rites (any language), the Myling lets go, weeps and dissolves into light. No attack this round. 50 XP per player.", "gm")]/me stills as the words are spoken...'),
]


def privatize(label, cmd):
    """Framework saves/skills/info on monster tokens: numbers to the GM only. Returns new command or None."""
    plain = re.sub(r"<[^>]+>", "", label)
    if plain == "":
        for key, new in MYLING_BLANK:
            if key in cmd:
                return new
    m = re.match(r"/me attempts to Hide \(Stealth roll: <b>\[t: (.+?)\]</b>\)", cmd, re.S)
    if m:
        return f'/me tries to hide.[h: r = {m.group(1)}][h: broadcast("<b>" + getName() + "</b> Stealth (hide): <b>" + r + "</b>", "gm")]'
    if plain.startswith(("Stats", "Tactics")) and cmd.lstrip().startswith("/me"):
        return "/self " + re.sub(r"^\s*/me\s*", "", cmd)
    m = re.match(r"/me rolls an? (\w+) saving throw: \[t: (.+?)\]\s*$", cmd, re.S)
    if m:
        return f'[h: r = {m.group(2)}][h: broadcast("<b>" + getName() + "</b> {m.group(1)} save: <b>" + r + "</b>", "gm")]/me makes a {m.group(1)} saving throw.'
    m = re.match(r"/me attempts an? (.+?) check! \(\[t: (.+?)\]\)\s*$", cmd, re.S)
    if m:
        return f'[h: r = {m.group(2)}][h: broadcast("<b>" + getName() + "</b> {m.group(1)}: <b>" + r + "</b>", "gm")]/me tries something ({m.group(1)}).'
    if label.startswith("Unarmed ATK"):
        return attack("Unarmed strike", "Proficiency + StrMod", [("1d1", "StrMod", "bludgeoning")], "lashes out with a bare fist!")
    if label.startswith("Unarmed DMG"):
        return '[h: broadcast("<b>" + getName() + "</b> unarmed damage: " + (1 + StrMod) + " bludgeoning", "gm")]'
    if label.startswith("Voice") or label in ("<b>Roll Initiative</b>", "<b>End Turn</b>"):
        return None
    if not re.search(r"\d+d\d+|1d20|input\(", cmd) and re.match(r"\s*(/me\s*)?\[r[:,]", cmd):
        return "/self " + re.sub(r"^\s*/me\s*", "", cmd)
    return None


# PC cantrips at level 5+ (stays the same up to level 10)
PC_DICE = [("Toll the Dead", [("1d8", "2d8"), ("1d12", "2d12")]), ("Vicious Mockery", [("1d4", "2d4")]),
           ("Primal Savagery", [("1d10", "2d10")])]
