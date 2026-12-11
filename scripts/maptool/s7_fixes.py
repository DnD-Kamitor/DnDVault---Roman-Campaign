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


# ---------- round 11 (gm_tools/s7_ronde11_kruiscontrole.md section 4) ----------
MARS_NOTES = ("Mars, the starved avatar. AC 22 (16 once all four chains are locked). Divine Pilum +10, 2d6+5 piercing + 1d6 radiant. "
              "Phase 1: 4 Pilum (3 without tuning T2), 2 legendary actions, Legendary Resistance 3/day. "
              "Phase 2 (4 winches locked): 2 Pilum, 2 legendary, AC 16, no LR, speed 0. Phase 3 (bloodline cut): 1 Pilum, 1 legendary. Session 7.")
MARS_GM = ("Sessie 7, finale in F (avondboek #mars). Eén uitkomst: de speer wordt vernietigd. Fase 1 kettingen los: AC 22, 4 Pilum (T2), "
           "2 legendary, LR 3/dag. Fase 2 (4 winches vast): AC 16, 2 Pilum, 2 legendary, geen LR, speed 0. Fase 3 (bloedlijn door): "
           "1 Pilum, 1 legendary, geen Divine Smite. Legendary: Pilum Strike (1), Divine Presence (1, DC 18 Wis), Divine Smite (2). "
           "Summon the Fallen: NIET vanavond (C6). War Cry recharge 5-6, DC 18 Wis. Doelkeuze: Multiattack op wie het laatst aan het ritueel "
           "werkte, legendary op een ander, nooit meer dan 2 keer per ronde op dezelfde PC. Glipt een pal (T1): Unlock chain + Mars phase 1, geen LR terug.")
WINCH_NOTES = ("Four iron winches stand by the pillars, older than anything else in the room that is made of iron. Each is stamped with "
               "Roman workshop marks too worn to read, and a small charging bull.")
WINCH_GM = ("Lore F2 (s7_kamers_ontwerp.md): Caesars ingenieurs smeedden ze 'to bind a god'; de stier is het embleem van Caesars legioenen. "
            "Rivia of smith's tools: één pal zit vast door roest, olie uit G = voordeel op die winch.")
SESSION5_TOKENS = ("Vercingetorix, Bound", "Bone Naga", "Chieftain Wraith", "Janus (Threshold Vision)")

# ---------- round 14 (gm_tools/s7_ronde14_rodeteam.md section 6) ----------
LEAK = re.compile(r"\bCR\b|\bHP\b|\bAC\b|\bDC\b|\.mp3|AUDIO|SECRET|\bGM\b|Session \d|Sessions \d|reveal only", re.I)
PLAYER_NOTES = {
    "Vercingetorix, Bound": "A tall man in rusted Gallic armour. He watches you, and says nothing. He is not breathing.",
    "Chieftain Wraith 1": "A suit of good Germanic mail with nobody inside it.",
    "Chieftain Wraith 2": "A suit of good Germanic mail with nobody inside it.",
    "Janus (Threshold Vision)": "A face in the archway that looks both ways at once.",
    "Glabrezu (bargain only)": "Something huge and patient, with four arms, two of them pincers. It would rather talk.",
    "Mars": "A god in red light, starved and furious, held to his altar.",
    "Thusnelda 1": "Thusnelda, the völva of the village. He sings to the stones.",
    "Thusnelda (if with the party)": "Thusnelda, the völva of the village.",
}
# one-click reveal buttons for the GM panel (round 14 risk 1): label -> (map, tokens)
REVEALS = [
    ("Onthul: Thusnelda 1 (Gaard)", "Fort Vindula", ["Thusnelda 1"]),
    ("Onthul: golems 3+4 (klok 0)", "Fort Vindula", ["Stone_Golem 3", "Stone_Golem 4"]),
    ("Onthul: 2 naga's (brug)", "Fort Vindula", ["Bone Naga", "Bone Naga 1"]),
    ("Onthul: hoofdmannen (K)", "BloodOmenss", ["Chieftain Wraith 1", "Chieftain Wraith 2"]),
    ("Onthul: Thusnelda in K (kwam mee)", "BloodOmenss", ["Thusnelda (if with the party)"]),
    ("Onthul: Janus (drempel)", "BloodOmenss", ["Janus (Threshold Vision)"]),
    ("Onthul: Glabrezu (koopje)", "BloodOmenss", ["Glabrezu (bargain only)"]),
    ("Onthul: Mars (verbergt Glabrezu)", "BloodOmenss", ["Mars"]),
]


def reveal_cmd(mp, names, hide=()):
    c = '[h: m = "' + mp + '"][h: cur = getCurrentMapName()][h: setCurrentMap(m)][h: done = ""]'
    c += '[h, foreach(n, "' + ",".join(names) + '"), code: {[h: id = findToken(n, m)][h, if(id != ""), code: {'
    c += '[h: setLayer("TOKEN", id)][h: setVisible(1, id)][h: done = listAppend(done, n)]};{}]}]'
    for h in hide:
        c += '[h: id = findToken("' + h + '", m)][h, if(id != ""), code: {[h: setVisible(0, id)][h: setLayer("GM", id)]};{}]'
    c += '[h: setCurrentMap(cur)][h: broadcast("<b>Onthuld</b> op " + m + ": " + if(done == "", "niets gevonden", done), "gm")]'
    return c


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
    # round 14: Mars image = marble head of the war god (npcs/portraits/stone_golem_mars_relief.jpg, museum photo)
    import io
    from PIL import Image
    im = Image.open(str(B.BASE / "npcs/portraits/stone_golem_mars_relief.jpg")).convert("RGB")
    w, h = im.size
    side = min(w, int(h * 0.62))
    im = im.crop(((w - side) // 2, int(h * 0.12), (w - side) // 2 + side, int(h * 0.12) + side)).resize((400, 400))
    buf = io.BytesIO(); im.save(buf, "PNG")
    MARS_IMG = B._asset(buf.getvalue(), "png", "Mars (marble head)")
    MARS_OLD = ("41fd503acd79c0c451cf8dc57baf7f52", "cef22d2e46735d3a7f17b709d30cf857")
    WINCH_CLIP, WINCH_X = B._extras()["F2"]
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
            # ---- round 11 ----
            def notes_sub(tt, field, fn, tag):
                m = re.search(r"(\n" + ind + "<" + field + r">)(.*?)(</" + field + ">)", tt, re.S)
                if not m:
                    return tt
                old = _html.unescape(m.group(2))
                new = fn(old)
                if new == old:
                    return tt
                bump(tag)
                return tt[:m.start(2)] + B.xml_esc(new) + tt[m.end(2):]
            if zn == "BloodOmenss" and n == "Yochlol (optional)":
                t = B.put_prop(t, "HP", "40"); t = B.put_prop(t, "MaxHP", "40"); bump("R11 yochlol 40 HP")
                t = notes_sub(t, "notes", lambda x: x.replace("CR 10.", "CR 6.", 1), "R11 yochlol CR note")
                t = notes_sub(t, "gmNotes", lambda x: x.replace("HP 65 (10d8 + 20)", "HP 40 tonight (avondboek C5)").replace("(1d6+3 bludgeoning + 6d6 poison)", "(1d6+2 bludgeoning + 3d6 poison, 1 Slam)"), "R11 yochlol gm note")
            if zn == "Fort Vindula" and n.startswith("Stone_Golem"):
                t = notes_sub(t, "notes", lambda x: x.replace("HP 120.", "HP 178.").replace("DC 17 Con save", "DC 17 Wis save"), "R11 golem note")
            if zn == "Fort Vindula" and n == "Myling":
                t = notes_sub(t, "notes", lambda x: x.replace("CR 1.", "CR 1/2.", 1), "R11 myling note")
            if zn == "BloodOmenss" and n == "Mars":
                t = notes_sub(t, "notes", lambda x: MARS_NOTES + (x[x.index("\n\n[AUDIO"):] if "\n\n[AUDIO" in x else ""), "R11 Mars notes")
                t = notes_sub(t, "gmNotes", lambda x: (x.split("\n")[0] + "\n\n" if x.startswith("SECRET") else "") + MARS_GM, "R11 Mars gm")
            if n.startswith(SESSION5_TOKENS):
                for f in ("notes", "gmNotes"):
                    t = notes_sub(t, f, lambda x: x.replace("Session 5", "Session 7").replace("session 5", "session 7"), "R11 Session 5->7")
            if zn == "BloodOmenss" and n.startswith("Chain Winch") and "LoreTitle" not in t:
                t = notes_sub(t, "notes", lambda x: WINCH_NOTES, "R11 winch lore")
                t = notes_sub(t, "gmNotes", lambda x: x + "\n" + WINCH_GM + "\n<!--tier2-->" + WINCH_X + "<!--/tier2--><!--audio:" + WINCH_CLIP + ".wav-->", "_")
                t = B.put_prop(t, "LoreTitle", "The four winches")
                t = B.add_macro(t, "Lore: link to players", B.LORE_LINK, "Lore", color="teal")
                t = B.add_macro(t, "Lore: tier 2 on/off", '[h: x = 1 - getState("Lore2")][h: setState("Lore2", x)]'
                                '[h: broadcast("<b>" + getName() + "</b>: lore tier 2 " + if(x, "released (players see the extra text in the popup)", "hidden") + ".", "gm")]',
                                "Lore", color="teal")
            # ---- round 14: no GM information in player-visible Notes, old Thusnelda hidden, Mars image ----
            if zn != "Handouts" and not n.startswith("Lib:") and "<tokenType>NPC</tokenType>" in t:
                m = re.search(r"(\n" + ind + r"<notes>)(.*?)(</notes>)", t, re.S)
                old = _html.unescape(m.group(2)) if m else ""
                if n in PLAYER_NOTES or (old and LEAK.search(old)):
                    new = PLAYER_NOTES.get(n, "")
                    if old != new and m:
                        t = t[:m.start(2)] + B.xml_esc(new) + t[m.end(2):]
                        if old and old not in _html.unescape(t):
                            t = notes_sub(t, "gmNotes", lambda x, o=old: x + "\n\n[Was in player Notes, moved 12 dec]\n" + o, "_")
                        bump("R14 Notes cleaned")
            if zn == "Fort Vindula" and n == "Thusnelda":
                t = re.sub(r"(\n" + ind + r"<layer>)\w+(</layer>)", r"\1GM\2", t, count=1)
                t = re.sub(r"(\n" + ind + r"<isVisible>)\w+(</isVisible>)", r"\1false\2", t, count=1)
                bump("R14 old Thusnelda hidden")
            if n == "Mars" and zn in ("BloodOmenss", "Handouts"):
                for old_md5 in re.findall(r"<id>([0-9a-f]{32})</id>", t):
                    if old_md5 in MARS_OLD:
                        t = t.replace(old_md5, MARS_IMG)
                bump("R14 Mars image")
            if t != t0:
                z.x = z.x[:a] + t + z.x[e:]
        s = z.put(s)
    # round 14: one-click reveal buttons on the GM panel (group "Onthul")
    gp = s.split("<gmMacroButtonProperties>")[1].split("</gmMacroButtonProperties>")[0]
    for k, (lab, mp, names) in enumerate(REVEALS):
        if "<label>" + B.xml_esc(lab) + "</label>" in gp:
            continue
        cmd = reveal_cmd(mp, names, hide=("Glabrezu (bargain only)",) if names == ["Mars"] else ())
        b = B.GM_PANEL_BTN.format(uuid=_uuid.uuid4(), idx=910 + k, label=B.xml_esc(lab), cmd=B.xml_esc(cmd)).replace("<group>S7</group>", "<group>Onthul</group>")
        i = s.index("</gmMacroButtonProperties>")
        i = s.rindex("\n", 0, i) + 1
        s = s[:i] + "      " + b + s[i:]
        bump("R14 reveal buttons")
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
            "24 PC level 7", "26 Tanit macros", "27 Mars lair + T2 switch", "28 Verc legendary spatha", "R9 MarsT2 = 1", "R9 Verc visible in J", "R11 yochlol 40 HP", "R11 yochlol CR note", "R11 golem note", "R11 myling note", "R11 Mars notes", "R11 Mars gm", "R11 Session 5->7", "R11 winch lore", "R14 Notes cleaned", "R14 old Thusnelda hidden", "R14 Mars image", "R14 reveal buttons"]
    missing = [k for k in need if not st.get(k)]
    if missing:
        raise SystemExit(f"step10: nothing changed for {missing}")
    return s
