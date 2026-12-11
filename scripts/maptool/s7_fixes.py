"""Step 10 of build_s7_finale.py: fixes from the visual QA (D2) and the audits of 12 dec 2026
(gm_tools/s7_audit_spreuken_statblokken.md section 6, gm_tools/s7_walkthrough_scenes_puzzels.md section 7).
Every edit is a plain string edit on one token; each counter must end up > 0 or the build stops."""
import html as _html
import re
import uuid as _uuid

# ---------- D2: a player with a NEW name gave the GM a "LibraryNotValidException" dialog ----------
# Root cause (QA 12 dec): Lib:DiceOverlay's onCampaignLoad creates "Lib:<player>" on the PLAYER's client.
# On the GM, who also hosts the server, MapTool 1.18.8 fires TokensAdded twice (server copy, then client copy);
# the first event is handled before the client copy exists -> "Lib:Token can no longer be found".
# Fix: a player whose Lib token is missing asks the GM to create it, then runs onCampaignLoad again.
D2_ANCHOR = '[h: tokMap = getTokenMap(LtokName)]\n'
D2_GUARD = ('[h: tokMap = getTokenMap(LtokName)]\n'
            '[h, if(!isGM() && findToken(LtokName, libMap) == ""), CODE: {\n'
            '\t[h: execLink(macroLinkText("makePlayerLib@" + this, "none", json.set("{}", "player", tName)), 1, "gm")]\n'
            '\t[h: abort(0)]\n'
            '}]\n')
D2_MAKE = '''[h: p = json.get(macro.args, "player")]
[h: this = getMacroLocation()]
[h: libMap = getTokenMap(this)]
[h: LtokName = "Lib:" + p]
[h, if(findToken(LtokName, libMap) == ""), CODE: {
	[h: img = json.get(json.get(json.get(getLibProperty("Lib" + listGet(this, 1, ":"), this), "DOsettings"), "DOimages"), "doIMGLibPlayerToken")]
	[h: tX = getTokenX(0, this, libMap)]
	[h: tY = getTokenY(0, this, libMap)]
	[h: tokID = createToken(json.set("{}", "name", LtokName, "tokenImage", "asset://" + img, "size", "medium", "layer", "token", "gmName", "", "relativeto", "map", "x", 0, "y", 0))]
	[h, if(getTokenMap(tokID) != libMap): moveTokenToMap(tokID, libMap, tX, tY + 1); moveToken(tX, tY + 1, 0, tokID)]
	[h: setNotes("This token is used to track a variety of player customizable and/or player sensitive elements.", tokID, libMap)]
	[h: setGMNotes("Created by " + this + " for " + p, tokID, libMap)]
}]
[h: execLink(macroLinkText("onCampaignLoad@" + this, "none", ""), 1, p)]'''

GOLEM_SLOW = ('/me [h: r = 1d6][h: broadcast("<b>" + getName() + ": Slow (recharge 5-6)</b><br>Recharge roll " + r + '
              'if(r>=5, ": READY. One or more creatures it can see within 10 ft: DC 17 Wis or slowed 1 minute (save at end of each turn).", '
              '": not ready."), "gm")]grinds, and the air around it thickens.')
NAGA_BOLT = ('/me [h: d = 8d6][h: broadcast("<b>" + getName() + ": Lightning Bolt</b><br>100 ft x 5 ft line: DC 12 Dex, " + d + '
             '" lightning, half (" + floor(d/2) + ") on a success.", "gm")]opens its jaw, and green lightning cracks down the bone road. '
             'Everyone in the line: Dexterity saving throw!')
YOCH_SLAM = ('/me lashes out of the red light![h: atk = 1d20][h: dmg0 = 1d6][h: dmg1 = 3d6][h: broadcast("<b>" + getName() + ": Slam (finale)</b><br>to-hit <b>" '
             '+ (atk+6) + "</b>" + if(atk==20, " <b>NAT 20</b>", "") + " | dmg " + (dmg0+2) + " bludgeoning + " + dmg1 + " poison<br><i>Finale version: 40 HP, '
             'one Slam per round, Mars has one legendary action fewer while it lives.</i>", "gm")]')
MARS_LAIR = ('[h: broadcast("<b>Lair (TUNING T1, init 20, phase 1-2, once per ritual)</b>: one locked winch slips loose unless a creature is within 5 ft of it. '
             'If it slips: click <b>Unlock chain</b> on that winch AND <b>Mars phase 1: chains loose</b> (AC 22, no Legendary Resistance back). '
             'Do not want T1? Just never click this.", "gm")]/me \'s chains groan; somewhere a pawl slips.')
MARS_PHASE1 = ('[h: setProperty("MarsFase", 1)][h: setProperty("AC", 22)][h: t2 = if(getProperty("MarsT2") == "0", 3, 4)]'
               '[h: broadcast("<b>Mars phase 1: chains loose</b><br>AC 22. Divine Pilum x" + t2 + " (tuning T2 " + if(t2 == 4, "ON", "OFF") + "), 2 legendary actions.'
               '<br>Legendary Resistance: 3/day at the start of the fight; a slipped pawl gives <b>none back</b> (use what is left).'
               '<br>Summon the Fallen: NOT tonight (C6).", "gm")]')
MARS_T2_ON = '[h: setProperty("MarsT2", 1)][h: broadcast("<b>Mars tuning T2 ON</b>: phase 1 = 4 Divine Pilums.", "gm")]'
MARS_T2_OFF = '[h: setProperty("MarsT2", 0)][h: broadcast("<b>Mars tuning T2 OFF</b>: phase 1 = 3 Divine Pilums.", "gm")]'
TWILIGHT = ("/me uses Channel Divinity: Twilight Sanctuary!<br>Temp HP: [e: 1d6 + 7]<br><i style='color:gray'>(30 ft sphere, 1 minute, "
            "no concentration. Each ally ending its turn inside: these temp HP OR end charmed/frightened.)</i>")
TANIT = {
    "Eldritch Blast": ("/me casts Eldritch Blast (2 beams)![h: a1 = 1d20][h: a2 = 1d20]<br>Beam 1: ATK [r: a1 + 6][r: if(a1 == 20, \" <b>CRIT</b>\", \"\")] | DMG [r: 1d10] force"
                       "<br>Beam 2: ATK [r: a2 + 6][r: if(a2 == 20, \" <b>CRIT</b>\", \"\")] | DMG [r: 1d10] force<br><i style='color:gray'>(120 ft. Each beam its own target or the same one.)</i>"),
    "Hex": ("/me hexes a target!<br>Extra damage on each hit: [r: 1d6] necrotic<br><i style='color:gray'>(Bonus action, concentration, 90 ft. "
            "Disadvantage on checks with one chosen ability.)</i>"),
    "Armor of Agathys": ("/me casts Armor of Agathys!<br>Temp HP: 10 (2nd-level slot)<br><i style='color:gray'>(While the temp HP last, a creature that hits "
                         "her in melee takes 10 cold damage. 5 per slot level.)</i>"),
}
VERC_SPATHA_LABEL = "Legendary: Spatha (1), full fight only"
# level 7 values (gm_tools/s7_audit_spelers.md section 1; prof +3 for everyone)
PC_L7 = {"Iris": {"Proficiency": 3, "SpellSaveDC": 14, "HP": 52, "MaxHP": 52},
         "Julia Jana": {"Proficiency": 3, "SpellSaveDC": 15, "HP": 52, "MaxHP": 52},
         "Rivia Calida Mendera": {"Proficiency": 3, "SpellSaveDC": 15, "HP": 52, "MaxHP": 52},
         "Tanit bint Abdmelqart": {"Proficiency": 3, "SpellSaveDC": 14, "HP": 42, "MaxHP": 42},
         "Ursula Günther": {"Proficiency": 3, "HP": 80, "MaxHP": 80}}


def _lab(lab):
    return _html.unescape(re.sub(r"<[^>]+>", "", lab)).strip()


def _new_uuids(block):
    return re.sub(r"<macroUUID>[^<]*</macroUUID>", lambda m: f"<macroUUID>{_uuid.uuid4()}</macroUUID>", block)


def step10(s, work, log, B):
    st = {}

    def bump(k, n=1):
        st[k] = st.get(k, 0) + n

    def setcmd(t, pred, fn, tag):
        return B.set_command(t, pred, fn, st, tag)

    def relabel(t, old_start, new, tag):
        out = t
        for a, e, lab, cmd in reversed(B._macros(t)):
            if _lab(lab).startswith(old_start):
                blk = out[a:e]
                blk = re.sub(r"<label>.*?</label>", lambda m: "<label>" + B.xml_esc(new) + "</label>", blk, count=1, flags=re.S)
                out = out[:a] + blk + out[e:]
                bump(tag)
        return out

    def rep(old, new, tag):
        def f(lab, cmd):
            if old in cmd:
                bump(tag)
                return cmd.replace(old, new)
            return None
        return f

    thus1_macros = None
    for zn in B.zone_names(s):
        z = B.Zone(s, zn)
        for a, e, nm, ind in reversed(B.tokens_in(z.x)):
            n = _html.unescape(nm)
            t0 = z.x[a:e]
            t = t0
            if n == "Lib:DiceOverlay" and "makePlayerLib" not in t:
                t = setcmd(t, lambda l: _lab(l) == "onCampaignLoad",
                           lambda l, c: c.replace(D2_ANCHOR, D2_GUARD, 1) if c.count(D2_ANCHOR) == 1 else None, "D2 guard")
                t = B.add_macro(t, "makePlayerLib", D2_MAKE, "S7 fix D2", color="gray")
                bump("D2 makePlayerLib")
            if n.startswith("Stone_Golem"):
                t = setcmd(t, lambda l: _lab(l).startswith("Slow"), GOLEM_SLOW, "1 golem Slow")
                t = setcmd(t, lambda l: _lab(l).startswith("Slam"),
                           rep("AC of the golem: still open (Chris).", "Multiattack 2. AC 17, HP 178 (SRD).", "2 golem Slam text"), "_")
            if zn == "Fort Vindula" and n == "Thusnelda 1":
                t = relabel(t, "Ritual Clock (Round 1-3)", "Ritual clock: next round", "4 Thusnelda label")
                t = setcmd(t, lambda l: _lab(l).startswith("Ritual clock: start (2 rounds"),
                           rep("Intervene: DC 14 Persuasion (disadv. if the box is within 30 ft), DC 14 Religion or DC 13 grapple.",
                               "Intervene: Persuasion DC 14 with evidence (adv.), DC 18 words only, disadv. if the box is within 30 ft; "
                               "Religion/History DC 14; grapple DC 13.", "5 Thusnelda intervene"), "_")
                m = re.search(r"<macroPropertiesMap>.*?</macroPropertiesMap>", t, re.S)
                thus1_macros = m.group(0)
            if n.startswith("Bone Naga"):
                if "Lightning Bolt" not in t:
                    t = B.add_macro(t, "Lightning Bolt", NAGA_BOLT, "Combat")
                    bump("6 naga Lightning Bolt")
                t = setcmd(t, lambda l: _lab(l).startswith("Tactics"),
                           rep("Bite (3d6 pierce + 3d6 poison)", "Bite (1d6+3 piercing + 3d6 poison)", "7 naga bite text"), "_")
            if zn == "BloodOmenss" and n == "Mars":
                t = setcmd(t, lambda l: _lab(l).startswith("Divine Pilum"),
                           rep('[h: n = if(f==1, 3, if(f==2, 2, 1))]',
                               '[h: n = if(f==1, if(getProperty("MarsT2") == "0", 3, 4), if(f==2, 2, 1))]', "T2 pilum count"), "_")
                t = relabel(t, "Divine Pilum", "Divine Pilum (phase: 4 / 2 / 1; T2)", "8 Mars pilum label")
                t = setcmd(t, lambda l: _lab(l).startswith("Mars phase 1"), MARS_PHASE1, "9 Mars phase1 text")
                t = B.put_prop(t, "MarsT2", "1")
                bump("R9 MarsT2 = 1")
                t = relabel(t, "Legendary: Summon the Fallen", "(NOT TONIGHT) Summon the Fallen", "10 Mars summon label")
                for k in ("dexsave", "intsave"):
                    t = B.put_prop(t, k, "0")
                bump("11 Mars saves")
                if "Lair (T1)" not in t:
                    t = B.add_macro(t, "Lair (T1): pawl slips", MARS_LAIR, "Tuning")
                    t = B.add_macro(t, "Tuning T2 on (4 pilums)", MARS_T2_ON, "Tuning")
                    t = B.add_macro(t, "Tuning T2 off (3 pilums)", MARS_T2_OFF, "Tuning")
                    bump("27 Mars lair + T2 switch")
            if zn == "BloodOmenss" and n == "Yochlol (optional)":
                if "Slam (finale" not in t:
                    t = B.add_macro(t, "Slam (finale: 1x, 3d6)", YOCH_SLAM, "Combat")
                    bump("12 yochlol finale slam")
                t = B.put_prop(t, "proficiency", "4")
                bump("13 yochlol prof")
            if zn == "BloodOmenss" and n == "Vercingetorix, Bound":
                t = B.put_prop(t, "chasave", "0")
                t = B.put_prop(t, "resistances", "necrotic; bludgeoning, piercing, and slashing from nonmagical weapons")
                bump("14-15 Verc props")
                # round 9: on the token layer and visible (fog hides him until J is seen), Large 2x2 at map [14-15, 16-17]
                # = design kol 11-12, rij 13-14: beside the slab, on no object token
                t = re.sub(r"<x>-?\d+</x><y>-?\d+</y>", "<x>1400</x><y>1600</y>", t, count=1)
                t = re.sub(r"<layer>[^<]*</layer>", "<layer>TOKEN</layer>", t, count=1)
                t = re.sub(r"<isVisible>[^<]*</isVisible>", "<isVisible>true</isVisible>", t, count=1)
                bump("R9 Verc visible in J")
                if VERC_SPATHA_LABEL not in t:
                    src = [(lab, cmd) for _a, _e, lab, cmd in B._macros(t) if _lab(lab).startswith("Dread Spatha")]
                    if src:
                        t = B.add_macro(t, VERC_SPATHA_LABEL, src[0][1], "Legendary")
                        bump("28 Verc legendary spatha")
            if zn == "BloodOmenss" and n == "Shadow Demon":
                t = B.put_prop(t, "dexterity", "17")
                bump("16 shadow demon dex")
            if zn in ("Fort Vindula", "0.0 Simple 5e Library"):
                if n == "Julia Jana":
                    t = setcmd(t, lambda l: _lab(l).startswith("Twilight Sanctuary"), TWILIGHT, "17 Julia sanctuary")
                if n == "Rivia Calida Mendera":
                    t = setcmd(t, lambda l: _lab(l).startswith("Defensive Field"),
                               rep("[e: Proficiency]", "Temp HP: 7", "19 Rivia field"), "_")
                    t = setcmd(t, lambda l: _lab(l).startswith("Thunderwave"),
                               rep("+1d8 per slot above 2nd", "+1d8 per slot above 1st", "20 Rivia thunderwave"), "_")
                if n == "Iris":
                    t = setcmd(t, lambda l: _lab(l).startswith("Guiding Bolt"),
                               rep("Free cast 2/LR (Star Map)", "Free cast 3/LR (Star Map, = prof)", "21 Iris bolt"), "_")
                if n == "Ursula Günther":
                    t = setcmd(t, lambda l: _lab(l).startswith("Mary"),
                               rep("1d12 + StrMod + Proficiency +2", "1d12 + StrMod + 2", "22 Ursula Mary dmg"), "_")
                    t = setcmd(t, lambda l: _lab(l).startswith("Reckless ATK"),
                               lambda l, c: (bump("23 Ursula reckless") or c.replace("[h: critRoll = 1d20]", "[h: a = 1d20][h: b = 1d20][h: critRoll = max(a, b)]", 1)
                                             .replace("ATK: [e: critRoll + StrMod + Proficiency]", "ATK: [e: critRoll + StrMod + Proficiency] (d20s [r: a] and [r: b])", 1))
                               if "critRoll = max(a, b)" not in c else None, "_")
                if n.startswith("Tanit"):
                    for lab, cmd in TANIT.items():
                        if f"<label>{lab}</label>" not in t:
                            t = B.add_macro(t, lab, cmd, "Spells")
                            bump("26 Tanit macros")
                if n in PC_L7:
                    for k, v in PC_L7[n].items():
                        t = B.put_prop(t, k, str(v))
                    bump("24 PC level 7")
            if t != t0:
                z.x = z.x[:a] + t + z.x[e:]
        s = z.put(s)
    # 3: the old visible "Thusnelda" gets exactly Thusnelda 1's (GM-only) macros
    if thus1_macros is None:
        raise SystemExit("Thusnelda 1 not found")
    z = B.Zone(s, "Fort Vindula")
    for a, e, nm, ind in reversed(B.tokens_in(z.x)):
        if _html.unescape(nm) == "Thusnelda":
            t = z.x[a:e]
            t = re.sub(r"<macroPropertiesMap>.*?</macroPropertiesMap>", lambda m: _new_uuids(thus1_macros), t, count=1, flags=re.S)
            z.x = z.x[:a] + t + z.x[e:]
            bump("3 Thusnelda macros copied")
    s = z.put(s)
    st.pop("_", None)
    for k in sorted(st):
        log.append(f"{k}: {st[k]}")
    need = ["D2 guard", "D2 makePlayerLib", "1 golem Slow", "2 golem Slam text", "3 Thusnelda macros copied", "4 Thusnelda label",
            "5 Thusnelda intervene", "6 naga Lightning Bolt", "7 naga bite text", "T2 pilum count", "8 Mars pilum label", "9 Mars phase1 text",
            "10 Mars summon label", "11 Mars saves", "12 yochlol finale slam", "13 yochlol prof", "14-15 Verc props", "16 shadow demon dex",
            "17 Julia sanctuary", "19 Rivia field", "20 Rivia thunderwave", "21 Iris bolt", "22 Ursula Mary dmg", "23 Ursula reckless",
            "24 PC level 7", "26 Tanit macros", "27 Mars lair + T2 switch", "28 Verc legendary spatha", "R9 MarsT2 = 1", "R9 Verc visible in J"]
    missing = [k for k in need if not st.get(k)]
    if missing:
        raise SystemExit(f"step10: nothing changed for {missing}")
    return s
