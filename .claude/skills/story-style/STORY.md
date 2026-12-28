# Story and camera: write this before drawing anything

Why this file exists: the first toenail film was well drawn and still failed. The user's words: the toe does not look like a human foot, it does not show in detail how and why it happened, the idea was not understood, no proper script, no proper camera or angle. All true. The film showed a cut, then a swelling; nothing visible caused the swelling. **A film without a visible cause is not finished, however good the drawing is.**

## 1 What the seven references really do
Each follows ONE hero object through a chain. Each link is a change of shape that anyone can see, and each link causes the next.
| film | hero | chain in the bad panel | the same moment in the good panel |
|---|---|---|---|
| shaving | the hair stump | blade cuts it to a sharp point below the skin - it grows - it bends - it stabs back into the skin - white cells come - pus | stump stays blunt above the skin - it grows straight out |
| nose hair | the empty root hole | hair is torn out - hole fills with blood - germs use the hole - it swells - white cells - pus | hair is cut - no hole - germs stay outside on the stump |
| grey hair | the root | pulled out - grows back thinner - pulled again - thinner - inflamed - scar, no hair | cut - grows back equal - cut again - equal |
| pimple | the sac | squeezed - bursts sideways under the skin - germs spread - bigger wound - scar pit | covered - white cells empty the sac - flat |
| shower | the oil layer | hot water melts it - drops float away - water leaves - skin dries and cracks | oil layer stays - water stays in |
| sleep | the dark lumps on the brain | daylight - lumps grow and join | night - blue streams wash them off |
Three things follow. **(a)** the damage enters through something the wrong act made (point, hole, tear, bare layer). **(b)** The good panel gets the same attack (same growth, same germs, same water) and it finds no way in. **(c)** The outside result carries the mark of the inside (curled hairs, scar pit, bald spot).

## 2 The script sheet
Write it into the scenario file (`SCENARIO.md` section 4 gives the order, `tools/scenario.py check` tests points 1 to 4 and 6).
The difference card and the caption of `IDEAS.md` come first. The hero object below is the thing that carries **the one number**; every shot must show that number in both panels.
1. **One sentence of cause:** "Because X, Y; therefore Z." If it needs a second sentence, the idea is too big for 24 s.
2. **Hero object:** what the camera follows from second 0 to 16. It must be visible in every scene, outside too.
3. **Chain:** 5 to 7 links written as "because ... therefore ...". For each link: what shape changes, at which second, and what the good panel does at that second. A link that can only be explained in words is redrawn or dropped. A link without a source is dropped.
4. **The turn:** one moment around second 9 where it goes wrong for good (it bursts, it stabs, it tears). Everything before leads to it: slow approach, tension, then one quick movement and one sound. Leave half a second of rest before it.
5. **The proof:** the mark of the inside seen from outside at 16.6.
6. **Counter-attack:** the same threat visits the good panel and fails, visibly.

## 3 The camera is part of the story
Measured in the rebuilt references:
| place | angle | movement |
|---|---|---|
| inside | from 13 to 15 degrees above, side on | turns once, from about 7 degrees on one side to 3 on the other in 12 s; grows 10 to 19 percent, most of it between second 9 and 13 when the turn comes |
| outside | lens 28 to 30 degrees, never straight on | swings 18 to 35 degrees across the outside act; before the cut it goes in (shower: from the whole back to the neck, 2.4 times larger) |
| sleep | no cut at all | one long push from the bedroom into the opened head |
Write a shot list with a reason for each shot: **where** (what tells me the place), **what** (what must I look at), **why this angle** (which one shows the hero's movement in the picture plane, not towards the lens).
- **First second names the place.** Show the hero's neighbours: nose with lips and cheek, neck with beard and mouth, toe with the whole foot. A body part alone in the air is not recognised.
- **Bridge into the hidden place.** The last outside frame and the first inside frame have the same direction, the same place in the picture and the same tool in the same position. The camera travels there; the viewer is never dropped.
- **The bridge back is a promise.** Write one line for the last inside frame and one for the first outside frame: what stands where. The same swelling, liquid or hair must stand at the same place, and the cause must be visible from outside (here: the skin lies over the nail corner). This is the shot people remember.
- **Nothing vanishes in one frame.** At the cut into the body the part behind the plane dissolves in 0.3 s and the real front piece comes towards us and leaves (`Cap` in `src/nailcut.js`).
- **The good side has its own event.** Something the viewer can see happens there too, in the same seconds: the attack arrives, meets the right shape and fails.
- **A tool acts only where it touches.** It is shut before the piece comes off, and the piece is as wide as the tool.
- **The danger stands ready by second 5.** At 300 px a stranger can point at the thing that will do harm. It nearly touches; then it presses, rests half a second, goes through.
- **Cut open the same body part** when the outer shape helps (toe with its round tip, head with the brain). The flat skin block is right only when the place is just "skin".
- **Movement across the picture.** What grows, stabs or flows moves left to right or up and down, never towards the lens.
- **Go nearer for the cause, back for the result.** In numbers: hold (at most 1.05) until the turn, one push to about 1.4 over 3 s with the hero in the centre, hold; go back only outside.
- **Every link has a visible cause.** Before drawing, ask of each step: what touches what? A thing moves only after it is touched, a germ enters only through the opening that was made, and the good side meets the same attack on the same place and holds.

## 4 Real shapes
A known body part must be recognised at 300 px width by someone who was not told. Own formulas gave a sausage; a real body mesh gave a foot at once. Use `src/footmesh.js` (from the MakeHuman base body, CC0) and cut other parts from the same source (`tools/bodypart.py`): hand, foot, ear, face, neck, back. Then add by hand what the mesh lacks: nails, folds, colour, hair.

## 5 Gates, in this order. Do not draw details before gate 2 is passed
0. **Difference gate:** one still of the inside, second 9, both panels, no clock. A stranger says in one sentence what differs. If the number does not lie in the picture plane, choose another cut before anything else.
1. **Script gate:** the sheet of section 2 and the shot list exist, each link has a source.
2. **Rough gate:** rough shapes, right camera, right timing. One sheet of 16 stills goes to a blind viewer (`agents/blind-viewer.md`) who knows nothing. They must name the body part, the two ways, the cause, the turn and the result. Any miss: change the script or the camera, not the texture.
3. **Drawing gate:** now surface, light, colour, small parts.
4. **Film gate:** render, checks of `BRAIN.md` section 8, blind viewer again, then `agents/style-judge.md`.
