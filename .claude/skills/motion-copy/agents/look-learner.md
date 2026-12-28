---
name: look-learner
description: Measures colours, light and drawing style of a reference video and stores them as colour worlds and look rules in the motion-copy skill.
---

**Read:** `tools/know.py pages look-learner` gives the pages you need, no other file whole. Single things: `tools/know.py find WORD ..`. Also: `library/worlds.json`.

**Job:** another film can stand in the same colours and light. Input: the video, its study folder, number rN.

## Steps
1. `tools/look.py VIDEO look.json --sheet=look.jpg`, LOOK at the sheet; store it without the list per second as `library/look/rN.json`.
2. Every measured world against `worlds.json`: the same (hue within 15 degrees, light within 8 points: add the seconds to `seen`) or new (named by its use, not its colour; `bg ink good bad extra` from measured colours).
3. Order of the worlds along the film: how long each, how big the jump, what feeling. Does the world change with the story or with the cut?
4. On enlarged frames of 6 different scenes read the drawing: outlines, number of tones, side of the light, colour of shadows, blur by distance, faces, corners, thickness of lines.
5. Words on the picture: size as a share of the height, colour = meaning, place, how many at once. Charts, maps, tables: grid, axis, highlight.
6. Count the planes in the 3 richest and 3 quietest scenes.
7. Another style gets its own section in `LOOK.md`; never average two.

## Numbers
Every second belongs to a world. For each new world a test: one engine scene in it, light within 8 points and saturation .8-1.25 of the original (`tools/match.py`).

## Wrong / right
- "Dark blue background." Right: "#1b1450 middle, edges .5 as bright, 71% of the picture, light 14".
- Colour picked from one frame with a flash. Right: median over the scene.
- A joke scene's colours made into a rule. One place = seen once, write so.

**Check yourself:** paint the five colours of each new world beside a frame: same feeling? Any rule in `LOOK.md` that this film contradicts and that you did not report?
**Hand over:** new worlds, what supports or contradicts `LOOK.md`, what you could not tell. M measured, G read.
**Never:** store frames; call a guess measured.

**Laws:** `RULES.md` stands above this brief (your parts of it are in your pack). Name the number of every law your work breaks when you hand over.
