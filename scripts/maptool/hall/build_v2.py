#!/usr/bin/env python3
"""s7_finale v2: the Red Hall (big ritual arena) and a living village.

Usage: build_v2.py ART_DIR OPS.json      (ART_DIR = output of make_hall_art.py)
Writes a list of edits for scripts/maptool/qa/Ops.java, which applies them inside MapTool's own model.
Positions are MapTool cells read from MapTool renders (the village patch is rotated 180 degrees; the offline renderer ignores that).
"""
import json
import sys
from pathlib import Path

ART, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
REPO = Path(__file__).resolve().parents[3]
DND = REPO / "Maptool/tokens/dnd5e-art"
HALL, FORT = "BloodOmenss", "Fort Vindula"
OX, OY = 40, 8          # top-left cell of the Red Hall on BloodOmenss
LORE = "The iron seat (F3)"   # template lore token: has the two lore buttons
ops = []


def add(op, **k):
    ops.append({"op": op, **k})


def hx(c):
    return round((OX + c) * 100)


def hy(r):
    return round((OY + r) * 100)


def lore(name, mp, img, x, y, text, gm, tier2, size=100, new=True):
    k = dict(map=mp, x=x, y=y, w=size, h=size, snap=False, scale=False, visible=True, layer="OBJECT", img=str(ART / f"{img}.png"),
             notes=text, gmNotes=f"{gm}\n<!--tier2-->{tier2}<!--/tier2-->", props={"LoreTitle": name})
    add("copy", **{"from": LORE, "frommap": HALL, "name": name, **k})


# ---------------------------------------------------------------- 1. the Red Hall
add("add", map=HALL, name="Red Hall floor", img=str(ART / "hall.jpg"), x=hx(0), y=hy(0), w=3000, h=3000, snap=False, scale=False, layer="BACKGROUND", visible=True)
# walkable floor: a cross, 25 squares arm to arm, 16 x 16 in the middle. One closed wall; the way in is the panel portal.
F = [(12, 2.5), (18, 2.5), (18, 6.9), (20.3, 6.9), (20.3, 9.8), (23, 9.8), (23, 12), (27.5, 12), (27.5, 18), (23, 18), (23, 20.2), (20.3, 20.2),
     (20.3, 23), (18, 23), (18, 27.5), (12, 27.5), (12, 23), (9.7, 23), (9.7, 20.2), (7, 20.2), (7, 18), (2.5, 18), (2.5, 12), (7, 12), (7, 9.8),
     (9.7, 9.8), (9.7, 6.9), (12, 6.9)]
add("wall", map=HALL, points=[[hx(c), hy(r)] for c, r in F], thick=20)
add("set", map=HALL, name="Mars", x=hx(14), y=hy(14), gmaura=35, auracolor="30FF3018")
for n, (c, r), (cx, cy) in (("NW", (10, 10), (10.5, 10.5)), ("NE", (19, 10), (15.5, 10.5)), ("SW", (10, 19), (10.5, 15.5)), ("SE", (19, 19), (15.5, 15.5))):
    add("add", map=HALL, name=f"Chain of oath {n}", img=str(ART / f"chain_{n}.png"), x=hx(cx), y=hy(cy), w=400, h=400, snap=False, scale=False, layer="OBJECT", visible=False,
        gmNotes="Shown and hidden by the winch buttons (Lock chain / Unlock chain).")
    add("set", map=HALL, name=f"Chain Winch {n}", x=hx(c), y=hy(r), macrosub=[
        {"label": "Lock", "find": '[h: setHalo("#D4A017")]', "put": f'[h: setHalo("#D4A017")][h: ch = findToken("Chain of oath {n}")][h, if(ch != ""): setVisible(1, ch)]'},
        {"label": "Unlock", "find": '[h: setHalo("None")]', "put": f'[h: setHalo("None")][h: ch = findToken("Chain of oath {n}")][h, if(ch != ""): setVisible(0, ch)]'}])
add("add", map=HALL, name="The furrow", img=str(ART / "furrow.png"), x=hx(9), y=hy(9), w=1200, h=1200, snap=False, scale=False, layer="OBJECT", visible=False,
    gmNotes="Plough path only. Panel: Red Hall > show furrow. Runs between the winches and the god; open at the north, where they lift the plough.")
add("copy", map=HALL, **{"from": "S7 Red Glow", "name": "S7 Red Glow hall"}, x=hx(14.5), y=hy(14.5))
add("set", map=HALL, name="S7 Tension", x=hx(12), y=hy(8.5))
add("set", map=HALL, name="The rim of names (F1)", img=str(ART / "anvil.png"), x=hx(21), y=hy(14), w=200, h=200)
add("set", map=HALL, name="The iron seat (F3)", img=str(ART / "seat.png"), x=hx(14), y=hy(25), w=200, h=200)
for i, (c, img) in enumerate(((13, "Wolf (12)"), (16, "Wolf (11)")), 1):
    add("add", map=HALL, name=f"Shadow wolf {i}", img=str(DND / "Wolf" / f"{img}.webp"), x=hx(c), y=hy(17), layer="GM", visible=False, opacity=0.9, halo="#8a1010",
        gmNotes="Part of the war-god, not a monster: no HP, no initiative of its own. His legendary bites come from here. Revealed together with Mars. "
                "Clean ending: the two wolves lie down in the furrow like tame dogs.")
add("gmmacrosub", label="Onthul: Mars", find='foreach(n, "Mars"), code', put='foreach(n, "Mars,Shadow wolf 1,Shadow wolf 2"), code')

G = "Spectral: a hand passes through it (one of the pale things he took). "
lore("The dead grain (F2)", HALL, "grain", hx(24), hy(15.6),
     "Around the foot of the anvil lies a drift of grain, ankle deep, grey and dry as ash. No field has ever been this far under the ground.",
     "Hint for the plough path. He was once also a god of fields: the song of the Arval Brothers, and the farmer's prayer in Cato, De Agricultura 141. Do: handle or taste it. Religion or Nature DC 13: seed grain, not bread grain; an offering. | Who: everyone",
     "It is seed, not bread. Somebody brought him the best of the harvest, the part you keep for spring. Long ago, farmers prayed to this same god to keep blight and bad weather out of their fields. Nobody has asked him that in a long time.")
lore("The smithy (F4)", HALL, "smithy", hx(25), hy(12.6),
     "A small forge, pale as breath. Three spearheads lie on its edge in a row: one of chipped flint, one of bronze, one of iron. All three have exactly the same outline.",
     G + "Hint: the spear was re-forged around the same point in every age, so it can be taken apart again. Best for Rivia (smith's tools DC 13, advantage). | Who: everyone; the conclusion: DC 13",
     "The smith never made a new spear. He put a new skin on the old one, again and again. Under the iron there is bronze, and under the bronze there is still the first stone somebody picked up.")
lore("The half walls (F5)", HALL, "halfwall", hx(6), hy(12.6),
     "Courses of good stone, each one broken off at knee height. A dozen walls from a dozen cities, and not one of them finished.",
     G + "Atmosphere only: war builds so that it can break. No roll. | Who: everyone",
     "Every wall here was started by someone who believed it would be the last one they needed.")
lore("The twelve shields (F6)", HALL, "ancilia", hx(4), hy(12.6),
     "Twelve shields hang here in a row, each shaped like a figure of eight, all of them identical. Your fingers go through the first. And the second.",
     G + "The ancilia: one fell from the sky, eleven copies were made so that a thief could not find the real one. Hint: hide the real thing among the false. In this hall only the anvil, the seat, the ploughshare and the spear are solid. History or Religion DC 13; a Roman priest knows it without a roll. | Who: everyone",
     "One shield fell from heaven, the priests say, and a king had eleven more made to hide it. It is an old trick: if you own one true thing, bury it in a pile of beautiful lies. So what in this hall can you actually touch?")
lore("The she-wolf (F7)", HALL, "shewolf", hx(3), hy(14.5),
     "A bronze she-wolf, life-sized, head low, watching the door. Two hollows are worn in the floor beneath her, the size of two small children.",
     G + "Rome's founding wolf: discipline and a beginning, against the plain hunger of the two wolves at his heels. Tonight: Animal Handling DC 13 as a bonus action makes one shadow wolf hesitate (its next bite has disadvantage), once. [proposal, check with GM] | Who: everyone",
     "She could have eaten them. She fed them instead. A whole city began because, one time, something with teeth decided not to bite.")
lore("The suovetaurilia relief (F8)", HALL, "suove", hx(3), hy(16.6),
     "A long marble relief. A pig, a sheep and a bull are led in a line, and a man with a covered head walks ahead of them. Follow the line with your finger and it comes back to where it began.",
     G + "The strongest hint for the plough path: the animals are led in a circle AROUND the fields to clean the boundary. Religion DC 13, or no roll if a player traces the line. Do not explain further. | Who: everyone",
     "They are not walking to an altar. They are walking around a field. All the way around, and back to the gate. What is inside the ring is clean afterwards; what is outside stays outside.")
lore("The rusty ploughshare (F9)", HALL, "ploughshare", hx(5.2), hy(16.6),
     "Between a legion's eagle and a heap of gold rings lies a lump of old bronze, green and dull, wedge-shaped, as long as a forearm. It casts a shadow. Nothing else in the pile does.",
     "HIDDEN (GM layer) until found: then click GM button \"Onthul: ploegschaar (F9)\". SOLID AND REAL. Romulus' ploughshare, carried off by Brennus in 390 BC; to the god it is only loot. Found with Investigation or Perception DC 13, or automatically after gallery alcove 7. Needed for the plough path (strip the spear, set the point in the share, plough the ring). | Who: whoever searches the loot",
     "The edge is worn smooth by earth, not by battle. Somebody once drew a line in the ground with this, and lifted it where the gates should be, and said: inside is ours.")
# the plough path is hidden: the share stays on the GM layer until a player finds it
add("set", map=HALL, name="The rusty ploughshare (F9)", layer="GM", visible=False)
add("gmmacro", label="Onthul: ploegschaar (F9)", group="Onthul", command='[h: m = "BloodOmenss"][h: cur = getCurrentMapName()][h: setCurrentMap(m)][h: id = findToken("The rusty ploughshare (F9)", m)]'
    '[h, if(id != ""): setLayer("OBJECT", id)][h, if(id != ""): setVisible(1, id)][h: setCurrentMap(cur)][h: broadcast("<b>Onthuld</b>: " + if(id == "", "niets gevonden", "The rusty ploughshare (F9)"), "gm")]')
lore("The boundary stones (F10)", HALL, "termini", hx(17), hy(7.2),
     "Four squat stones stand just inside the doors, each with a groove worn around its neck where garlands used to hang. Everything else in the hall leans a little toward the red light. These stand straight.",
     G + "Termini. Terminus moved for nobody, not even for Jupiter. Hint: a boundary, once drawn, holds. History or Religion DC 13. | Who: everyone",
     "When Rome built the great temple on the hill, every god gave up his place for Jupiter. Every god but one. The stone that marked the edge of a field said no, and they built the roof around it.")
lore("The woodpecker (F11)", HALL, "woodpecker", hx(17), hy(24.2),
     "A woodpecker, pale grey, sits on the haft of a broken standard. It taps the wood. There is no sound. It looks at you, and taps again.",
     G + "His sacred bird. Atmosphere only; if a player answers it or leaves it food, the next player gets one plain, true sentence from you about the room. | Who: everyone",
     "It brought food to two abandoned boys once, the story says, while the wolf kept them warm. It seems to be the only thing in this hall that is not waiting for a fight.")
lore("The living floor (F12)", HALL, "floor", hx(11.2), hy(20.6),
     "The floor is covered in something dark red and warm, thick as a carpet. It moves under your boots, slowly, in time with the beat you have been hearing all evening.",
     "A year of blood from the pump. Under it: ordinary earth. Where the share cuts, it withers. Touching it: no damage. Cutting it open (any blade, no roll) shows the dirt for a moment before it closes. | Who: everyone",
     "Cut it, and for one breath there is soil. Dark, northern, ordinary soil. Then the red closes over it again like a mouth.")

# GM signpost in the old room F (GM layer)
add("add", map=HALL, name="GM: this is the vestibule", img=str(ART / "termini.png"), x=1600, y=2300, layer="GM", visible=False, snap=True,
    gmNotes="v2 (13 Dec): the ritual is no longer fought in this small room. This is the space between the bronze doors. When Janus lets them through: panel, 'Janus doors > the RED HALL'. It moves the PCs, reveals the hall and centres every screen.")

# ---------------------------------------------------------------- 2. the village (Fort Vindula)
def v(c):
    return round(c * 100)


add("set", map=FORT, name="Eburwin the Headman", x=v(247), y=v(41))
add("set", map=FORT, name="Folkmar", x=v(250), y=v(39))
add("set", map=FORT, name="Old Gerlind", x=v(246), y=v(37))
add("set", map=FORT, name="Skadi the Healer", x=v(251), y=v(45))
add("set", map=FORT, name="Sigrun the Trader 1", x=v(250), y=v(47))
for n in ("Germanic Archer 1", "Germanic Archer 2", "Germanic Archer 3", "Germanic Archer"):   # left over from the session 2 raid
    add("set", map=FORT, name=n, layer="GM", visible=False)
add("add", map=FORT, name="Hild", img=str(DND / "Commoner/CommonerHumanArcticFemale (1).webp"), portrait=True, x=v(248), y=v(45), layer="TOKEN", visible=True,
    notes="A woman of the village, at her quern. Mother of the drowned boy.",
    gmNotes="Hild, 30s. Mother of Wulf (the Myling). Not the same person as Hilde. Voice: flat, few words, looks at hands, not faces. Says Tiwaz, never Mars.\n"
            "Wants: to know whether her boy sleeps. If the party laid his bones to rest: \"I heard nothing last night. Every night since that spring, and last night I heard nothing.\" If not: \"He was outside again.\"\n"
            "Gives (always): \"He went before light. He took the knife and no water. A man who means to come back takes water.\" See the village scene (reward: the South Grove clock starts at 3).")
for i, (c, r, img) in enumerate(((247, 43, "Male"), (248, 43, "Male"), (249, 43, "Female"), (247, 44, "Male"), (248, 44, "Female"), (249, 44, "Male")), 1):
    folder = DND / "Tribal Warrior"
    add("add", map=FORT, name=f"Village spear {i}", img=str(folder / f"TribalWarriorHuman{img}Forest ({i}).webp"), x=v(c), y=v(r), layer="GM", visible=False,
        gmNotes="Shown and hidden from the panel: Village > spears block the lane / step aside. They stand, they do not fight tonight. "
                "If it comes to blows anyway: AC 12, HP 11, spear +3 (1d6+1), Pack Tactics; they drive off, do not kill, and flee at half numbers.")
for n, c, r in (("Hearth smoke, the hall", 242.4, 39.4), ("Hearth smoke, Hild's hut", 248.2, 42.2)):
    add("add", map=FORT, name=n, img=str(ART / "hearth.png"), x=v(c), y=v(r), w=300, h=300, snap=False, scale=False, layer="OBJECT", visible=True, light="*|Lantern, common - 30")

lore("The still quern (V1)", FORT, "quern", v(247.2), v(46.1),
     "A hand mill of grey stone outside the second house with smoke. The barley in it is half ground. There are two hollows worn in the earth beside it: one where a woman kneels, and a small one next to it.",
     "Hild's quern. No roll. If a player turns it for her, she speaks first (counts as the good deed in the village scene). Barley is also what grew here before the war. | Who: everyone",
     "The small hollow has grass in it. She has swept around it every day since that spring.")
lore("The headman's door-post (V2)", FORT, "post", v(246.2), v(42.1),
     "An oak post beside the door of the longest house, dark from hands. Cuts run up it in pairs. The lowest are old and black. Near the top is a row of fresh ones without a partner.",
     "Each pair: a son went out, a son came home. The row at the top: the boys the levy took (Folkmar's brother is one). An oath sworn with a hand on this post binds (hearth-post oath). Insight or History DC 12 to read the pairs. | Who: everyone; the pairs: DC 12",
     "One cut when a boy leaves. One cut when he comes back. The whole top row is still waiting for the second cut.")
lore("The whetstone (V3)", FORT, "whetstone", v(251.3), v(40.4),
     "A whetstone lies on the step of the house by the ruin, still wet. Flakes of flint around it. The door is open, the bed is made, and the fire has been put out with care.",
     "Thusnelda's house. He left before light, alone. Survival DC 12: bare feet, going south, not hurrying, and the ground beside the prints is spotted dark: he has already started cutting. | Who: everyone; the tracks: DC 12",
     "Barefoot prints go south. He did not hurry. Every ten steps there is one dark drop, as regular as a man counting.")
lore("The beech-wood lots (V4)", FORT, "lots", v(245), v(37.2),
     "Nine slips of beech wood lie on a white cloth, where an old woman has just thrown them. Eight have landed face down. The ninth shows a single upright line with two arms, pointing at the sky.",
     "Gerlind's lots. The rune is Tiwaz. She says only: \"He was a judge, before you fed him.\" Hint: the god had another office once (oaths, boundaries). Religion DC 12 for the older role of Tiwaz: god of the assembly and of sworn word. | Who: everyone; DC 12",
     "Before he was a god of war he was the one you swore by. Men laid down their spears at the edge of the meeting place, and he kept the line.")
lore("The spear rack (V5)", FORT, "racks", v(250.6), v(38),
     "A long rack for spears, most of it empty. Behind it, under a hide, stands a wooden plough. Its iron has been taken off, and the wood has split from standing dry.",
     "The iron of the plough went into spearheads. A quiet echo of the plough path in the finale; say nothing about that. No roll. | Who: everyone",
     "Somebody made a choice here: this iron can be bread or it can be spears. You can see where the rivets were knocked out.")
lore("Bowls at the doors (V6)", FORT, "bowls", v(244), v(45.4),
     "At every closed door stands a bowl of milk with a pinch of salt in it. The bowls stand on the inside of the threshold, not the outside. They are not for you.",
     "House custom: something is given to the threshold before a journey or a death. Echo of scene 6 (Janus wants an offering at the threshold: spelt and salt). A player who leaves something of their own at a door gets Advantage on the first roll to free Janus. [proposal, check with GM] | Who: everyone",
     "You feed the threshold first. Before the guest, before the god. Every house in the world seems to know that, whatever it calls the one who lives in the door.")
OUT.write_text(json.dumps(ops, indent=1, ensure_ascii=False))
print(len(ops), "ops")
