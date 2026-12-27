# Moves learned (times in seconds, sizes in px of an 854x480 frame, 30 fps)
Source R1: first 30 s of a flat-vector science explainer. M = tracked, G = read from the grid.

| move | how it goes | code in example/src/v3.tsx (engine: see right column of ENGINE.md) |
|---|---|---|
| Slow pull-back that follows an action (M) | object scale 1.52 -> 1.0 over 1.0-2.9, fastest at 1.5; again .95 -> .71 over 7.2-8.4; between them it creeps, never stops | `Shot1`, `M.stone` |
| Hands before the face (G) | one hand from behind the object at .3, the other at .75; each rises, turns over the edge and grips (1.1 and 1.55) | `Hand`, order changes at the grip |
| Villain rises (M) | from behind the object at 1.75, up 200 px in 1.7 s, growing 62 -> 108 (eye distance), slowing at the top | `Head`, `Body` |
| Never still (M) | the head drifts and tilts all the time: 20-60 px moves lasting 1-2 s, with tilts up to 64 degrees toward what is being explained | `M.head` |
| Late body (G) | smoke follows the head some frames behind; lumps swell and shrink on their own clocks | `Body` |
| Blink (M) | 4-7 frames, every 3-6 s, often as it changes direction | `M.blink` |
| World appears (G) | smoke parts, surroundings fade in .8 s while the camera pulls back; the next pull-back shows the full field | `env`, `sky` |
| Vertical whip (G) | 9.4-10.0; the new scene drops from above, slow start, peak near 9.7, soft landing; vertical blur only | `Video` |
| Label opens (G) | box widens from its centre in .45, text slides up inside; closes the same way in .55 | `Label` |
| People grid (G) | 7x4 icons grow one by one, .055 apart, rows .36 apart; then the affected ones change colour within .4-.9 | `Icons` |
| Pointer line (G) | grows from the place on the map to the number in .45, before the number appears; leaves backwards in .3 | `Line`, `Txt` |
| Infection ring (G) | red core stays, orange ring spreads and fades every 1.2 | `Glow` |
| Loss bar (G) | bar fills 1.3, then a red outlined block eats it from the end in 1.05, the number follows | `Shot2` |
| Parallax drift (G) | planet .65 px/s, panels 1.1-1.45 px/s, in one direction all shot long | `d`, `p`, `q` |
| Light follows the villain (G) | large soft red glow behind it, trailing its moves | `M.glow` |
| Flare before leaving (G) | yellow light grows on the place of interest during the last 1.3 | `flare` |

Tracks ready for any picture (`library/tracks/r1.json`): `r1.villain-rise.{head,handL,handR}` 7.7 s (rise behind an object at stage 640,520; starts hidden) · `r1.villain-explains.{head,handL,handR}` 20 s (moves around x 330-1080 and leans to what it explains) · `r1.pullback.object` 9.5 s.
From the rest of R1, single parts: see the list printed by `python -c "import json;print({k:len(v)/30 for k,v in json.load(open('library/tracks/r1.json'))['tracks'].items()})"`. `r1.looms-over.head` hangs over a tiny person, sways and tilts, 6.7 s (M). `r1.warns.head` 3 s (M). `r1.feverish.head` large face turning on a pillow (M).

| move | how it goes | engine |
|---|---|---|
| Tiny person, huge villain (G) | person 1/6 of the picture height at the bottom, still; villain above, 2/3 of the width, moving; person swapped by one blink of light on the word that corrects | `image` small + rig with `track` r1.looms-over |
| Three equal scenes (G) | same frame, same label place, 4.2 s each, darkness to light in the first .8 s of each | copy the scene, change picture and light |
| Rise behind a worker (G) | person small at the left, busy; over 2.7 s the villain comes up from behind the ground at the right; camera then pulls back .75 in 2 s | rig behind a foreground strip, keys on y |
| Graph attacked (G) | line draws itself 2.5 s; then its hands come in and pull the line | `chart`, rig, `shakes` |
| Window into the small (G) | round lens beside the worker; content changes while the frame stays | `lens` |
| Timeline ride (G) | camera slides along the ground; each era has its own object and label | wide row of layers, `camera` x keys |

## From R2 (chapter of 209 s; px of a 960x540 frame)
Tracks (`library/tracks/r2.json`): `r2.person-listens.{head,chest}` 3.7 s, stands, leans 12 degrees in, blinks (M) · `r2.person-bends-shrugs.{head,chest}` 4.9 s, bent down to something small, straightens at 1.3, shrugs from 2.5, trembles (M) · `r2.villain-clings.head` 4.9 s, hangs over a shoulder, leaning 31-41 degrees (M) · `r2.villain-hovers.head` 4.6 s (M) · `r2.villain-surges.head` 4.7 s, rises, jumps at the viewer at 1.7-2.4, settles (M) · `r2.face-fills-screen.head` 4.3 s, huge face weighing left and right (M).

| move | how it goes | engine |
|---|---|---|
| Person bends to look (M) | chest 0 -> -30 degrees and head -40 in .5, knees bend, the camera pulls back 2:1 in the same .9 s so that the small thing enters the frame | rig, both tracks, camera s |
| Shrug (G) | forearms swing out to level in .25, up to the shoulders in .25, held; head tilts 10-20 the other way | rig `pose` on forearms |
| Changed person (G) | face turns red, eyes glow, sparks at the hands in bursts of .4 with .3 of quiet | second head picture, `glow` as part `layer` |
| Group turns bad (G) | eyes light .4, everything shrinks to .8 and darkens in .8, red smoke comes from behind the feet | `keys` s, `shade`, `clouds` |
| One picture, three states (G) | same frame for 12 s: labels in, labels out, dark, core opens, camera .8, light again | one scene, `window`/`lens`, `shade` keys |
| Wave through a crowd (G) | one figure lights .5; ring grows from it over the whole picture in 1.7 and everything inside changes colour; more thin rings every .7 | `crowd` with `waves` |
| Divided screen (G) | white bar slides in from the right .5 to the middle; left goes on, right stays calm; later it slides out left and the calm side takes over | two `window` layers with keys x |
| Crowd steps back (G) | figures shrink to a third in one push while 8 single ones light up one after another, .1 apart | `crowd` keys s, `hot` with times |
| Eyes in the dark (G) | leaves cover the picture from the sides (.4), part; two eyes open from a line in .2; blink at 2.3; they grow 1.3 in 4 s; close to a line, and open as somebody else's eyes | `svg` or pictures with depth 1.6 |
| Comic panels (G) | panel slides in from the edge .35; the panel before loses its colour as the next arrives; camera slides right to the next pair; smoke and drops leave their panel | `window` layers, `filter` saturate, wide camera keys x |
| Squares wipe (G) | light squares of many sizes fly over from the right in .5, dark behind them | `row` of `svg` squares, or join `whip-left` |
| Snake over a map (G) | a tail 60% as long as its way runs between people for 1.4 s, a red pool stays under each one it passes; the head bursts into the villain at .3; again over cities | `ribbon`, `ring`, rig `in` pop |
| Graves multiply (M head, G rest) | five graves; villain jumps forward and the camera goes back to .42; behind them a hill of graves rises to the right | `crowd` with `hill`, `row` keys s |
| Into a newspaper (G) | paper leaves its place, fills the screen in 1.0 while the photo gets its colours and starts to live | join `through`, or image keys s |
| Lights out round one bed (G) | room fades to black in .5, only bed and nurse stay; they shrink to a third in .5; the villain unfolds from behind them | `shade`, keys s, rig behind |
| Number becomes a face (G) | one skull, two, four, ... camera back without a stop for 4 s until they are dots; the face comes through behind the dots 1.2; dots fade | `crowd` with `img`, `step` .17, keys s; rig behind |

## From R3 (chapter of 298 s; px of a 960x540 frame)
Whole body (`library/bodies.json`, tool `track_body.py`): `r3.puppet-on-strings` 2.6 s, ten joints, 79 frames, drawn figure covers the filmed one by .85 (worst .80) (M). It is a slow, hanging run, **not a walk**: feet touch nothing.
Tracks (`library/tracks/r3.json`): `r3.villain-owns-world.head` 12 s, looks over a globe, tilt -14..38 (M) · `r3.villain-recoils.head` 5.3 s, thrown back when the light comes at .7, then weighs left and right, tilt -21..27 (M) · `r3.face-over-puppet.head` 10.2 s, huge face, almost still, sinks and rises 40 px, no tilt (M). Hands were tried and lost.

| move | how it goes | engine |
|---|---|---|
| Run on strings (M) | legs wide -> body sinks forward 40 degrees -> stands on the back leg, front knee up -> body upright .5 -> back leg thrown up behind; 2.6 s for one round; hands stay up because strings hold them | rig with `body`, strings = parts with `act.plumb` |
| Strings (G) | thin line from every hand and foot to the villain's claws; claws rise and fall slowly against each other | part `layer` svg line + `plumb` |
| Villain behind the puppet (G) | dark; two blurred lights open 252; face fades in 254-256 under them; hands never leave the frame | `glow`, rig `in` fade 2 s |
| Slanted line wipe (G) | white line, top leaning right, crosses in .8, new picture behind it | join `slant` |
| Scope hunt (G) | round window wanders 2 s with one overshoot; locks; target gets sharp in .3; red light; label 1.5 later; scope leaves outward | `lens` keys, `sharpAt`, `ring`, `label` |
| Living arms (G) | every arm bends on its own phase, more at the tip; eye looks around | `tentacles` |
| Loops open (G) | arms rolled in a ball open one cell after another, .4 each | `tentacles` with `open` 0 -> 1 |
| Panels squeeze (G) | side panels push in .5-.7, the middle gets narrow and turns yellow | `window` with keys x |
| Sliding halves (G) | new picture pushes in from the right to the middle, next one pushes both on | `window` with keys x |
| Grid dies (G) | all turn red together 1.2; then they go dark from one corner to the other in 4 | `crowd` waves, `sweep` |
| Body fills (G) | colour rises from the feet in 3, bar beside it slows at the end | `window` keys + `bar` |
| Two lines tell a story (G) | line heads are small figures; they stop; the time axis is pressed together in 1.4 and the lines go on; dotted wall between phases; names under the axis | `lines` with `view`, `marks` |
| Villain behind the numbers (G) | same graph, face at 20% and blurred behind it | rig with `o`, `blur` |
| Light pushes back (M head, G rest) | dome pops .45 with green rings; 4.7 s later rays shoot out in .8, villain gets pale and shakes behind them | `svg` dome, `rays`, track `r3.villain-recoils.head` |
| Old video game (G) | square pixels, health bars, text box typed letter by letter, moves in steps | `svg`, `bar`, `text`; not built as one layer yet |

## From R4 (last chapter, 257 s of story; px of a 960x540 frame)
Tracks (`library/tracks/r4.json`): `r4.villain-bottled.head` 6.8 s, weighs left and right 3.7 s, is pulled up, then shrinks from 1 to .2 in 3 s (M; 16% of the frames had low certainty and were checked by eye) · `r4.villain-returns.head` 4.1 s, attacks over a horizon (M) · `r4.parachute.box` 1.9 s, falls and swings, getting smaller (M). Mean change of a frame .84; one window of .8 s in 18 is nearly still.

| move | how it goes | engine |
|---|---|---|
| Three cards (G) | card slides in from the right .5; the earlier ones shrink and move aside in the same .5; camera goes into the last one .8 | `window` keys, join `through` |
| Portal (G) | small white ring at the point of interest grows over the picture in .4-.5 | join `portal` |
| Torn picture (G) | zigzag line from top to bottom, halves go on separately | join `bolt` |
| Plug sticks (G) | drifts in for 3.7 s turning, last 20 px in .15, white zigzag marks .25, word, machine shakes .35 and stops | `wedge`, `enzyme` jamAt, `svg`, `speech` |
| Machine scene lives (G) | two near strands, blurred, turn; far plugs drift across in 5 s; nothing cuts | `helix` depth 1.15 blur 4.5, `wedge` depth .4 blur 5 |
| Wheel breaks (G) | dashed links crumble 1.2, then frames and names turn red one after another | `line`, `lens`, `label` keys color |
| Sheets fly (G) | one calendar sheet each .4 | `calendar` |
| Number from behind an edge (G) | rises out of a hidden line .5, a red glow grows behind it 2.5 | `text` in rise, `glow` |
| Arm as a wipe (G) | a huge arm sweeps over the picture in 1.0, new place behind it | `image` keys, join fade under it |
| Map fills (G) | the map stands 3.5 s with one sentence; patches fade in 1.3 while the words name them | `worldmap` |
| Second villain (G) | comes up behind the horizon in .4, exactly on its word | rig keys y |
| Ride of years (G) | axis and camera run together; stem .3, year, picture pops, words; next one 1-1.5 s later, every stem another height | `timeline`, camera keys x |
| Into the bottle (M head, G rest) | bottle rises .8 under it; cone of smoke; faster and faster; quiet .4; lid drops, violet light | track, `suction`, `bottle` twice |
| Parcels (M one, G rest) | nine in 7 s, each falls about 3 s and shrinks with distance, near ones pass the camera; under them the land changes colour in 2.4 | `parcel` keys, `globe` healAt healLand |
| Domes (G) | one large, then three small .5 apart, then a shield from the top to both sides | `bubble`, `shield` |

## From R5 (opinion film, 1080p60, 291 s of story; px of the 1280x720 stage)
Tracks (`library/tracks/r5.json`): `r5.person-floats.body` 4.4 s, body hangs in the air and rises and sinks (M).

| move | how it goes | engine |
|---|---|---|
| Place sinks (M) | exactly 15 px a second for 8 s, no easing at all; the tall part tilts, slow at first; nothing else happens, that is the weight of it | keys y with e `lin`, `islet` lean, `swamp` |
| Person floats (M) | up and down 26 px each way, one round in 2.4 s (sine); knees and arms follow a little later; camera moves back 1.6 -> 1 in 3 s | track, camera s |
| Lights on the body (G) | brain, hands, eyes: each lights in .3 exactly on its word, the last one goes out as the next comes; the halo behind grows with each | rig parts with `layer` glow |
| Two lines race (M) | first: .8 of its height after 1 s, then flatter and flatter; second: flat, only a third of the way after 2.5 s, then steep; both arrive at 5.8 s | `braid` go / go2 |
| Name box (G) | opens as a thin line, .35 to full width, rides on the head of the line, closes the same way | `names` of `braid`, label in wide |
| Star at the meeting (G) | warm glow 1.5 s before, figures get pale, star .2, beams breathe on | `flash` in `braid` |
| Graph becomes a road (M path, G rest) | camera stands 7.9 s, starts slowly for 1.7 s, then 310 px/s right and 200 up for the rest; background changes twice by slow fades (night, clouds) under the running line | camera keys, `shade` in fade |
| Four distances (G) | over the shoulder 3.5 s, face 2.5 s, body among sheets 2.5 s, face closer and red 1.5 s, tiny in the room 4 s, mouth and eyes fill the picture 3.7 s; hard cuts | one scene each |
| Face under strain (G) | brows come down, sweat pearls appear one by one, one eye twitches wider than the other, white scratch marks at the pencil; the skin gets redder from picture to picture, not inside one | rig pose, `svg` marks |
| Collapse (G) | falls on the hands .5, stays down 2 s, lifts only the head 1; at the end colour leaves the picture in .3 (all violet-grey) | rig pose, `shade` |
| Success (G) | the sheet shines first, light on the face, eyes turn gold, room turns gold 1.4, sheet is lifted 1, circle closes on the person | `lightfloor` goldAt, `flash`, join `iris` |
| Fog with pixels (G) | green rises from the ground .8 while the figure comes up in front of it .75; square pixels fly | `fog` |
| Noise closes in (G) | hundreds of small green pages leave three holes with three people; a white line cuts them free, dark squares fly off | `swarm` or `fog`, join `slant` |
| Light from the screen (G) | green on chin and one cheek only while the key is down, .3 | `glow` clipped by the part |
| Years (G) | one picture every 1.6 s, hard cuts, date label never moves | short scenes |
| Three faces in a row (G) | each pops up from a small square in .3, the older ones move aside in the same time | `window` keys |
| Statue (G) | cloud of dust hides it 2 s, out of it comes the good version | `clouds`, two pictures |

**How this film is drawn (seen at 1080p)**: no outlines; every part has one soft gradient from its own colour into the colour of the room (legs fade into violet, hands into red), that is what makes a flat figure sit in the light. One rim or cheek takes the colour of the lamp. Eyes are large, white and never empty: a cut-out shine, looking at the thing. Hands have four fingers, thick and round. Near sheets are plain dark and a little blurred, far ones have a drawing on them. Gradients are smooth, edges sharp, no texture except in the picture inside the picture.

## From R6 and R7 (1080p; times read from strips of 10-30 frames a second, not tracked: all G)
| move | how it goes | engine |
|---|---|---|
| Bolt | grows in .13 s from the root, arms at the same time; stands .55 with small flicker, goes in .25; the next one before the last is gone: 2-3 stand at once; the light behind jumps with it | `storm` strikes |
| Bolt in slow time | the same root again every .5 s, each time 40-50 px longer, whole scene 6 s | `storm`, twelve strikes at one x y |
| Fall into marble | small figures over haze; the border rises 500 px in 3 s and tilts; hard cut into the deep; figures shoot in .45 s from the top edge to their place, then brake; behind them a trail of balls that goes from white-cyan over yellow to pink in 1.5 s and stays behind when they slow down | `flow` edgeKeys, `pod` hotAt hotEnd fat |
| Folds of marble | never stop, never repeat: 1.4-1.7 folds pass a point in a second near the border, .4 as background of a title | `flow` speed |
| Way on the map | dots run inwards at even speed for 7 s, ring closes round the end, words "we are here" beside it; the map itself turns .7 degrees a second | `strata` way here drift |
| Map becomes ball | near quarter shrinks to .42 in .85 s (in) and fades while the whole ball comes from 1.9 to 1 (out) | `strata` keys, `cutball` keys |
| Card opens, camera goes in | stands 1.9 s, then x3.1 in .55 s (in) into the open card, cut, its title fills the picture and grows 10% in 3 s | `board`, camera keys |
| Found through the glass | ring closes .45, four arrows step outwards 12 px in turn, name plate opens wide .35, letters after it | `visor` marks |
| Wave of sound | one line; wave writes itself from the left, as fast as the sound; short bang = high then long tail, endless bang = equally high | `soundwave` |
| One becomes many | one figure alone 3 s; camera back x.6 in 1 s while the others drop in .1 apart, near ones cut by the edge; a cloud of squares rises between them and spreads in 4 s | camera keys, `critter` in, `bitcloud` |
| Army | camera back all the time at even speed; the turn to red runs outwards from one figure, .16 s for each place | `horde` badAt badStep |
| Way through a maze | red and torn for .8 s, squares fall off; turns green as the light starts; light runs without stopping, corners sharp, 2.4 s for the whole way; flag waves last | `maze` goodAt go flagAt |
| Net grows | from four knots outwards, each generation .35 s after the last, camera back at the same time; hole opens in the middle .5 s, then the eye | `net` at d holeAt |
| Store turns | single things turn first, one every .5 s; then frame, beams, crowd, all within .6 s | `store` badAt badD |
| Thought | halves slide apart .5, light branches jump out .2, letters 20 a second, everything else is still | `thought` |
| Place is hit | flickers three times in .4 s, turns bright, ragged red edge pops, squares rise, name comes .4 s later | `islands` hitList, `label` |
