# How the studied films are drawn
Read before drawing anything; it stands above `HAND.md`, `LOOK.md` and the older pieces of the store where they disagree (those pieces still carry cream rims, wine shade and cut facets: take their build and movement, not their paint). Seen in 34 full-size frames of three wide films, numbers from seven (`library/hues.json`). Pieces: `engine/src/things/bright.tsx` (`Soft Shine Ray Ground Sunk Close Toon`, colour ladders `INK`). Construction is learned, never a person, an animal, a logo or a picture of theirs.
The look the user has already approved in other pictures (`library/look_lock.json`) is not repainted because of this page.

## Three looks: `rich` always, the others only when asked for by name
| name | the user calls it | what it is | models |
|---|---|---|---|
| **`rich`**, the standard | «تفاصيل الغامق بألوان كثير الألوان» | every detail of `night` (crowds, planks, shelves, breaking parts, cast shadows, large turned hero), in the colours of `bright` (four to six strong families, no black, no brown); `"soft"` finish; **since the first long film always with "Deep light" (below)** | kinds `r_..`, `rich1-10.tsx` |
| `bright`, only by name | «ألوان أكثر» | strong colours everywhere, four or five families, rich rooms, round toy-like forms with a soft run of colour, ground coloured, not black; no `"soft"` | kinds `h_..`, `bright1-8.tsx` |
| `night`, only when asked for by name | «ألوان أغمق» | one light, the rest sinks into nearly black (H12), few large forms, `"soft"` finish | kinds `n_..`, `night1-3, 6-8.tsx` |

The user: details of `night`, colours of `bright`; later: softer and simpler ("Calm places"). The marks for `night` below do not decide. One film, one look.

### How `rich` is painted
1. **Draw as for `night`, paint as for `bright`:** same room, same things, same light and shadow shapes, nothing left out, nothing blurred away. A blurred wall is a fault; a calm one with large silhouettes is right (H16).
2. **Colours by group, never by a filter over the picture** (tried: pupils and writing vanish, everything gets one hue): ground, room, people, helpers, hero. Ground and room are two different families that both differ from the hero's.
3. The hero keeps his colours, also his dark parts (numbers, mouth, pupils, writing). Only what stands round him gets lighter.
4. Ground = a run of three to five strong colours or one strong colour in three tones. No black, no brown, no grey; the darkest large area is a clear indigo, violet or teal (lightness 25 or more). Cast shadows deep violet or blue. Near cropped things at the edge: plum or violet, not black.
5. Things in the room have colours of their own (books pink, violet, mint; drawers yellow), one step quieter than the hero.
6. **Crowd = single people:** coat, hair, skin from lists of six; the first row takes 16 % of the ground colour, each row farther away more, up to 72 %, so that a full hall stays behind the hero. Heads seen from behind never yellow or skin-coloured: they look bald.
7. The light stays: one source, a lit field with sharp borders, cast shadows. Lamp off = the hue turns (orange, then violet and blue), never black.
8. Small dark flying things (papers, stones, birds) in front of the picture: middle blue or violet with a light side, never navy blocks over the whole frame. Sections 1, 2, 4, 5 hold for all three (in `bright` a run of colour inside a large form is welcome); section 3 is written for `night`, of it `bright` keeps: one source named before drawing, one hero, the camera moves its place.

### Deep light: the standard finish of `rich` (H14)
Studied films: light 19-49 of 100, 29-78 % dark; ONE hue rules, only people and lamps shine.
1. Paint bright and in full detail as above; the engine lowers each SHAPE (`things/deep.ts`): large far ones to a deep tone of one hue, small ones half, near the light less; people, writing, sun, lamps stay lit.
2. Scene: `"soft":{"at":[x,y],"deep":{"at":[x,y],"r":560,"hue":290,"k":0.95}}`; `at` where the hero stands, `r` 480 room - 640 land. Model: all 68 of `example/borrowed-name/film.json`.
3. **Hue by the story:** night, prison 245-275 · secret, money, name 285-325 · danger, court 340-5 · hospital, water 195-230 · day outside 255-270. With `deep` never 40-190 (brown, olive): green, red and yellow grounds are painted as Calm places. Neighbours differ (H15).
4. **Rest:** two to four day scenes stay light (`k` .15-.6).
5. People, animals, talking things, pages, cards: `tools/mark.py FILE Piece ..` (`data-fg="1"` on the group), else they sink into the wall.
6. **Measure five scenes before drawing the rest:** `tools/light.py check PIC ..`.

### Calm places (H15, H16): softer and simpler
Asked for by the user. Middle forms in a picture: studied 5, ours 36; small ones 24 and 109.
1. Same people and movement, quiet place: layer `"calm":true`; the place asks `useCalm()` (`things/calm.tsx`: `Field Disc TownMass Rise`): one ground colour in near tones, two to four large silhouettes, one big light. Models `an_porsche an_farm an_bank an_silver`. The full place stays in the code.
2. Out: rows of windows, bricks, pipes, flowers, bystanders. In: what the sentence names or somebody touches.
3. Final colours, no `deep`: `"soft":{"at":[x,y],"glow":0.7}`. Hue by turns: red street, green day, emerald bank, teal hall; violet only for night or secret.
4. The hero keeps every detail and our own face (H7a).

## 1. People
**Large faces: the eight approved ones are the model** (`things/faces.tsx`: `FaceBig`; kinds `faceeffort facefear facedoubt facesorrow facewonder faceanger facebliss facepain`; pictures locked in `look_lock.json`). The user chose them and their colours; no judge and no number overrides that. First the event, then its feeling, then its row in `library/face_worlds.json`: ONE light colours skin, hair, clothes and room together, a second large area stands against it, one small thing clashes. The same person changes colour when the feeling changes, and keeps skull, hair form and clothes, so that they are recognised. Folds, a shaped nose and fingers as in the eight are right there.
**Small people** (table) are simpler and take the same colours; `Toon` in `bright.tsx` is only for them.

| part | how |
|---|---|
| head | one closed round form, wide at the cheeks, large (a third of a small person). Skin orange-peach, tan or deep; in a coloured light the WHOLE person takes that colour (all blue in a dark office, pink and mint on a yellow ground) |
| hair | one mass with two or three bumps, any strong colour: wine, blue, green, orange, pink |
| eyes | large face: white ovals, big navy pupil that touches the lid, one white dot. Small person: two dark round dots |
| brows, folds, mouth | blunt capsules; mouth a short capsule until something happens, then a big form with one row of teeth |
| nose (small people) | nothing, or a short hook in the shade colour; blush spots on the cheeks |
| arm | upper arm and forearm one sausage; the near forearm one step hotter; short puffed or rolled sleeve |
| hand | block with three or four fat fingers, no nails, no knuckles |
| body | egg or bean, trousers wide like balloons, tiny shoes |
| pose | exaggerated: hangs over the table, throws both arms up, crouches. Never upright beside the thing |

## 2. Things
Every corner round, plates thick like toys, legs and beams swell or taper. Two or three tones: coral, crimson; mint, teal; violet, indigo. **A form is FLAT: one clean colour, ONE opaque darker tone cut along its own outline on the far side (a sixth to a third of the form), on a large thing one flat lighter form too.** Same hue family for all three. Small things: `Cut` in `bright.tsx`. **On everything over a tenth of the picture draw the shade as its own path**: it wraps the form, wide where the light is far, gone where it is near, 2-4 patches on a hero. A dark copy pushed to one side gives a rim of equal width and looks like a sticker (`history/EXAMS.md`: 56 before, 55 after). A run of colour belongs to sky, ground, light and glow, and to at most ONE big round hero (a ball, an animal's body). No white pill highlights, no gloss, no orange-to-pink-to-violet inside one thing. No cream edge round everything; a light edge only where a strong light stands, in the colour of that light. Household things get one odd idea (a machine with a face, a drawer that peeps).

**The finish does the runs, not the drawer.** Draw flat; `engine/src/things/softdom.ts` (`"soft"` in film.json, of the film or of a scene: `at` light point, `k` strength, `r` corners, `glow`, `beam`) gives every large form one gradient whose hue turns towards the light, rounds corners, lets shining things bloom and cones of light fade. `data-flat` on a group keeps it out. Paired exam, same twelve scenes in one set: old bright round drawing 62, hard cut redraw 51, the same redraw with the finish 62, studied 96; six scenes with the finish 64-80. **Not settled:** the six scenes redrawn by H13 got 43 (old 38, studied 95) from two fresh judges, who asked for flat cut tones again. Agreed by all judges, whatever the paint: overlapping merged masses instead of single finished objects in a row, one ruling hue with a rare accent, skulls that differ with small features instead of the same ball head with big eyes, no gloss dash or rim that the one light does not cause, a third of the picture calm. Next trial: ONE scene by these five, tested, before any film is repainted.

This page once said "the run inside a form is soft". That was wrong: both blind judges of draft 9 of `hundred-years` (likeness 46 and 48) named airbrushed, glossy volume first, and frames of six studied films laid side by side show flat forms. Share of bright pixels in a soft run, flat ones left over: four tall films .18-.33, ours .83; the wide films .76-.82 only because light and haze lie over the picture.

## 3. Light
**One light rules the picture and the rest sinks.** Measured, 48 pictures of each of seven studied films: in 21 to 85 of 100 pictures more than half of the area is darker than lightness 25; draft 9 of `hundred-years` had 0 of 100, its darkest tenth lay at 25 where the wide films have 0 to 15. First write down the one source and what it hits; those things keep full colour, everything else goes into three close dark tones of the ground hue. Four or five colour families stay, but only the lit ones shout. Day scenes are bright all over: one or two in a film, not all.
**Proved** (`exam.py each`, two blind judges, hidden studied pictures 97): the same scene, same things, same words, redrawn by this rule: 44 -> 76 and 67 -> 74 (`h_year`), 46 -> 74 and 61 -> 77 (`h_rust`). Nothing else we tried moved the mark. Measured in 34 studied pictures and 24 of our old ones: nearly black (lightness under 15) 42 % of the picture against 1, middle light 18 % against 53, quiet area 47 % against 31. **How the two were done:**
1. Ground: one dark hue in three or four close tones, 30 to 55 % of the picture nearly black (`#0c0828`, `#04141c`: always a hue, never grey), the room a few large silhouettes.
2. Light: ONE lamp, window or shining thing. Its beam is a flat clear shape with sharp sides, its pool on the floor a flat bright field in the light's colour, cut by hard cast shadows of the hero.
3. What the light hits has full colour in two or three flat tones with cut borders. What it does not hit is REPAINTED in dark tones of the ground, also half of a thing when the border runs over it.
4. One hero, 40 to 60 % of the height, turned (never square to the camera), everything else smaller, overlapped, cropped or a silhouette. Never a row of equal things.
5. Shapes ARE round and simple (H13): circles, capsules, long arcs, thick limbs, corners all rounded alike. The rule that stood here ("no toys, a sharp corner against each curve") was tried on fourteen scenes and lowered the likeness from 62 to 51: chipped facets, thin sticks, realistic faces, black wedges, tangled heaps.
6. Glow only on the source.
**The camera moves its place:** from above, over a shoulder, from the floor, very close, tiny figure in a wide space. Frontal stage at most one scene in four (`HAND.md` 4). The room behind is drawn in full, three or four opaque layers that overlap, each a tone apart, no ghost silhouettes.
The thing itself shines: white heart, its colour, a long soft tail, and that colour lies on faces and things near it. Beams are coloured (mint on violet, green on blue) and fade out; the floor under them turns into that hue with a soft edge. At most one dark floor oval.

## 4. Ground and detail
- Two hues in the ground, violet to blue, violet to teal, orange to yellow, indigo to magenta; the edge of the picture is the second hue, not black.
- Rich but quiet (since "Calm places": four to eight things, large): heaps of paper, shelves, windows, clouds, drawn in tones two or three steps from the ground. They are found at the second look; the hero is found at the first. Measured: their pictures have FEWER hard edges than ours had, not more.
- One near thing cropped at the edge, dark and slightly blurred; something always drifts (paper, sparks, dust in two colours).

## 5. Colour of one scene: write it down first
`ground 2 hues | hero | clothes or second thing | light | plant, liquid or screen` - for example violet-blue | coral typewriter | mint coat | yellow star | green plant. Then `hues.py show PICTURE`: at least 4 families over 1.5 %, wine under 10 %, cream under 3 %, edge under .143.
