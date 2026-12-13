# Swarm goal: S7 "The Shadow of Mars", from tested v2 to a complete v3

**Goal.** By morning there is one save, `s7_finale_v3.cmpgn`, with which the GM can run the last session (tonight, 4 players, about 4 hours)
start to finish by clicking, in which every scene has something to see, hear and touch, and in which every button was pressed and every scene was
looked at in real MapTool by a GM client and a player client. If v3 is not better and as reliable as v2, the answer is "play v2", said plainly.

## Definition of done (each item needs evidence: a screenshot path or a log line)
1. Every scene in `gm_tools/s7_avondboek.md` (0, 0b, 1, 2, 3, side rooms, 4, gallery, 5, Caesar, 6, 7, 8) played once on v3 with the GM client AND a player client, using the buttons the book names. Screenshot of both sides per scene.
2. Every link in the S7 Ritual panel and every `Onthul:` button pressed at least once; result matches its label.
3. Players never see: GM notes, hidden tokens, the furrow, chains, War Cry ring or ploughshare before they are revealed.
4. 4 player clients at once, connected one by one, through all portals; nobody ends on a black screen or the wrong map.
5. `cmpgn_inspect.py --check`: 0 missing, 0 broken. `cmpgn_diff.py` v2 -> v3: only intended changes.
6. Save, close and reopen v3: the same state comes back.
7. A blind reader who has only the book and the save can say for each scene what to click, read and roll.
8. No open blocker. Anything untested is listed as untested.

## Hard limits
- NEVER touch `s7_finale.cmpgn`, `s7_finale_SAFE_*`, `s7_finale_v2.cmpgn`. Only the integrator writes `s7_finale_v3.cmpgn`. Work in `~/.local/share/s7swarm/<your part>/`.
- The campaign repo is PUBLIC: no `.cmpgn`, no Patreon maps or renders/screenshots of them, no secrets, no private player hints, no personal data in git. Only the integrator and the reporter commit (with push). Nothing is published, sent or bought; local models and free tools only. No model downloads (disk is nearly full: keep 15 GB free, clean your own sandboxes).
- Never kill a process you did not start (the GM may have MapTool open). No `pkill -f` at all (it also kills your own shell): use the pid files.
- Story choices belong to the GM. No new canon, no changed DCs, no extra combat, no changed outcomes or checkpoints. New ideas are marked "[proposal, check with GM]" and must be skippable. Failure costs damage, Tension or a condition, never extra fights.
- The plough path stays hidden. Player text: plain English, second person, short. The evening book is Dutch. Gods: tribesmen say Tiwaz, Romans say Mars.
- Prefer existing open source over building new; name the license.

## Tools
- Isolated MapTool pairs: `scripts/maptool/qa/mk_sandbox.sh DIR N` (read its header). Edits only through `Ops.java` (JSON op lists), never hand-edited XML.
- Build recipe of v2: `gm_tools/s7_ronde24_30_v2.md`.
