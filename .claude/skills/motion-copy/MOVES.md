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

## From R6 and R7 (1080p; px of the 1280x720 stage)
**Measured frame by frame** (`library/tracks/r6.json`, `r7.json`; the cross of every track was looked at in 12 pictures). "Sway" is what is left when the slow way of the thing is taken out, full height from top to bottom.

| how a thing keeps alive (M) | sway | tilt | one round | engine |
|---|---|---|---|---|
| small creature hovering (20 tracks) | up and down 9 px, big ones 15-20; sideways only 4 | 2-3 degrees | 1.2-1.4 s, never the same twice | `idle:"hover"` or track `r6.golden-hop.small`, `r6.small-hops.small`, `r6.two-hover.left` |
| person standing, talking (13) | 6 px each way, 15 when turning to somebody | 2-4, 7-10 to look at a sheet | 1.4-1.6 s | `idle:"stand"`, `r7.talk-stand.person`, `r6.two-read.left` |
| body in a storm | 40-75 px both ways | up to 25 | 1.3-1.6 s | `idle:"wild"`, `r7.dive.person`, `r7.shaken-in-wind.person` |
| body in pain | 27-48 px, short and hard | 7 | .4-.9 s | `r7.pain-tremble.body`, `.body-2`, `.head` |
| body torn in a whirl | 15 px sideways, 8 up | 0 | .4 s | `r7.torn-in-whirl.person` |
| fall seen from far, glide | 1 px: nothing sways, only the way counts | under 1 | - | `r7.head-first-fall.person`, `r7.slow-glide.person` |

Our old standing drift (6 px, 3.7 s a round) was three times too slow for a small creature; that is why ours looked asleep.

| single moves (M) | numbers | track |
|---|---|---|
| Two dive through the picture | both sway against each other; for 3.4 s nearly in place, then a jump of 80-140 px in .2 s | `r7.dive.person`, `.helper` |
| Grabs in the fall | upper one comes down 284 px in 1.4 s and passes 180 px over to the other, tilt 22 -> 8; the lower hardly gives way | `r7.grab-in-fall.*` |
| Holds up a microphone | never holds it still: up 70 px in .6, stands .6, swings 140 px to the side and leans 14 in 1.1, back and 210 down in .9, out again 160 px with 16 degrees in .9, then sinks away | `r7.holds-up-microphone.hand` |
| Floats from lying to upright | 450 px right and 80 down in 9.4 s without one stop, grows .8 -> 1.5 (camera) | `r7.drifts-from-flat-to-upright.head` |
| Big one passes the camera | 200 -> 985 px in 3 s, last .3 s at 1200 px a second | `r7.big-one-passes-camera.helper` |
| Two drill downwards | both nearly nailed to the camera, shaking 30 px up and down and 12 degrees, hard and uneven; the world flies past | `r7.drills-down.person`, `.helper` |
| Leans into the wind | body turns 0 -> -16 degrees in 4.6 s and sinks 60 px, the head gives way the other way, 21 -> 10, and wobbles 10 px | `r7.leans-in-wind.body`, `.head` |
| Glides through marble | brakes 35 px back to the left in 1 s, turns, then faster and faster to the right, 215 px in 3 s, grows x1.27 (turning not measured) | `r7.glides-through-marble.helper` |
| Ears hurt | head rocks 30 px to the side and back in .7 s, eyes shut, tilt stays | `r7.ears-hurt.head` |
| Falls to the border | sinks away in 7.7 s: size 1.2 -> .54, 220 px up the picture | `r7.falls-to-border.person` |
| Head first | turned 165 and 180 degrees, get smaller 1.07 -> .75 in 4.2 s | `r7.head-first-fall.*` |
| Shows a stone | hand nearly still for 9.8 s, camera comes in x1.34; the face looks over twice (50 px, 5 degrees), the round is 3.3 s | `r7.shows-stone.*` |
| Machine lifts its head | comes down into the picture 280 px in 3.6 s while the camera nears x1.45, tilt 0 -> -10 | `r6.machine-lifts-head.head`, `.machine-comes-near.head` |
| Talking mask | bobs 20 px up and down, one round 1.3 s, for as long as letters come; tilt stands at 12 | `r6.mask-talks.mask` |
| Big judge | sinks and rises 15-20 px, moves over 170 px and shrinks to .83 in 1 s when the small one comes; another time it comes down on them: x.9 -> 1.8 in .5 s, last bit in .3, then only hovers | `r6.big-judge.judge`, `r6.judge-leans-in.judge` |
| Look through a slit | pupil stands 1.0 s, creeps, then across 435 px in .3 s (2300 px a second at its fastest), stands | `r6.look-through-slit.pupil` |
| Lands after a wide throw | cup comes in from the side 120 px, brakes in .4, then only the eye moves | `r6.cup-turns-angry.cup` |
| Reads, then decides | leans 12 degrees to the first text in .4 s and comes back slowly over 2 s; 4.4 s later a hop with x1.1 and -18 to the other text, back in .8 | `r6.reads-then-decides.body` |
| Laughs | up and down 9-11 px each .9-1.0 s, tilt 3-5 | `r6.laughing-face.face` |
| Two clink glasses | bottle first dips back .5 s (tilt -18 -> -23), then 150 px to the other and upright in .7, touches, swings back 11 degrees, comes forward a little once more; heads move only with the camera | `r6.toast.*` |
| Boat | tilt 13 stays, rocks 13 px and 3 degrees each .7 s, drives 440 px in 3.1 s | `r6.boat-rides.boat` |
| Big one reaches out of a frame | head 240 px left and 130 down in 3.5 s, tilt 11 -> -20, slow in and out | `r6.arm-reaches-out.head` |
| Lamp searches | swings 20 degrees in 1.7 s, the light sweeps with it | `r6.searching-beam.one` |
| Speaker | walks 390 px across the stage in 2.2 s, quick at first and slower and slower, then arm work with 2-6 degrees of body | `r6.speaker-on-stage.man` |

**Faces (M, brow, eye white and mouth found by colour in each frame, `tools/track_color.py`):**

| what the face does | numbers |
|---|---|
| Blink | 9 frames = .3 s: open part 100, 84, 60, 24, shut one frame, 24, 60, 83, 100 of 100. 2.2 s to the next. It comes just before the look or the mood changes, never in the middle of one |
| Mood turns (worried -> suspicious) | blink; .15 s after it one brow alone turns from -25 to +3 degrees in .27 s, middle part fastest, no overshoot; the other brow sinks 5 px. Two unequal brows are the whole expression |
| Shock | in this order: lids tear open x1.3 in .2 s; .07 s later the brows fly up 45 px of 480 in .27 s; mouth opens .2 s after the lids; .4 s later one blink. Eye open is 85 px high, before the shock 62, squinting against light 30 |
| Eyes looking away | head and brows go with them slowly: brows lean 8 degrees more in 1.2 s, eye whites get slanted, the pupil sits at the rim |
| Squint in strong light | eye stays a slit for 2.6 s (read by eye); .6 s after the hand covers the lamp it opens to 59 px, in .3 s |

**Lightning (M, light and length read on each frame):** the main stem stands in full length from one frame to the next; its first arm .07 s later, side arms .1-.3 s, the tip then creeps on 2-3 px a frame. Stands .6-.8 s, goes in .1-.25 with the whole bolt paling at once. The next stands .3 s later at the same root with other arms; 3 roots lit at once, 4 at most. The shaft of light behind is there .3 s before the bolt and stays after it.
**Bolt in slow time (M):** 6.6 s in all. The tip runs 290 px in the first .5 s, 390 at 1.5, then stands almost 2.5 s while the arms fill; second run 435 -> 750 from 3.9 to 6.6 s, then it stops. Light of the picture 1 -> 20 in 1.5 s, 30 at 4, 53 at 6 (of 255).

**Read by eye from strips of 10-30 frames a second (all G):**
| move | how it goes | engine |
|---|---|---|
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

## From R8 (short, upright, 60 fps; px of the 540x960 frame; M = measured, E = by eye)
- **Lift-off** (M, body `r8.float`, 6.2 s): knees give for .3 s, body rises, near arm goes up first, far leg last. Then ONE turn in 3.4 s, not even: head goes down in .8 s, stays there .9 s, comes up in 1.5 s. Arms and legs follow the trunk 5-8 frames late and never stand still.
- **Trip** (M, body `r8.trip`, 1.6 s): foot stops, trunk goes on: it leans 35 degrees in .3 s, near arm flies back over the head, the free leg folds to the seat. Eyes half shut until the hit, wide open 2 frames after it.
- **Falling with the body** (M): camera turns 27 degrees in .8 s after the hit, so the ground leaves the picture as a slope; then the person nearly stands in the picture and only the colour goes by.
- **Through a line** (M): water line passes the body from head to foot in 1.4 s; above it all colours, below it one flat red. The line has a slow wave (21 px high, 250 long).
- **Sinking** (E): 1 s nothing, then slowly down, legs trail and straighten, bubbles in a bow, .2 s apart, 3 to 20 px.
- **Name out of the back** (M): letters from 2.4 times to 1 in .35 s, then 9% a second smaller while the hole goes on.
- **Row of points in a thread** (M): 54 px apart, 150 px a second, the head of the row reaches the next cell after .4 s.
- **Fly through a thing** (E): camera goes into a bright point in .25 s, blurred, and comes out in the next size.
- **Turn into a shape** (E): person goes black in .3 s while the organ lights up in the same place.

## From R9, R10, R11 (three shorts; px of the 540x960 frame; by eye on a grid, times from the frames)
- **Step sign:** swings in from above in .25 s, tilted, stands straight after .15 s more; its number is a second small plate below.
- **Line, then glow:** inner line is drawn red in .6 s, then burns yellow .3 s, then the rest gets dark.
- **Out through a lens:** round picture grows from the point that is spoken of, .4 s, until its edge leaves the picture: we are inside, no cut.
- **One by one into the dark:** .4-.5 s apart, colour turns in .2 s, a closed eye is the last thing.
- **Pattern becomes person:** pattern goes on moving while the dark round it is cut to a body in .4 s; then the pattern fades into real clothes in .3 s.
- **Rise through layers:** 2400 px in 3 s in three pushes with rests between; near clouds go 1.3 times as fast.
- **Light as a switch:** one frame, then rays that turn; things make a small jump.
- **Plug docks:** .24 s flight, .06 s between two plugs, needle goes in .06 s later in .14 s.
- **Flood:** front 0 to 1080 in 1.5 s, slow at first; its back follows .4 s later.
- **Seas in a globe:** level falls evenly .66 of the ball in 1.8 s, rises again in 1.8 s with two pushes.
- **Weather comes in:** clouds from both sides in .35 s, over the mark by 18 px, back in .15 s; rain .3 s later, slanted 20 degrees.
- **Rush along pipes:** 2230 px in 2 s, fastest in the middle, last 120 px take .4 s.
- **Letters swim, then stand:** .8 s loose in the liquid, .45 s together, hidden by a burst, then the name 7 degrees tilted, arrow drawn in .3 s.
- **Blast:** one white frame, 90% of its size in .25 s, then 5% a second; camera leaves it after .7 s straight up, 900 px in .9 s.
- **A day in 5 s:** sun even on a bow, sky changes in the last third only, digits run 3 s and stand 1 s.
- **Ring:** ride on the line 1.8 s near, then back to .47 of the size in .7 s; the last place pops while we go back.

## The camera, over all 570 shots of the seven films (`tools/shots.py numbers [TAG]`; M)
A shot stands in only 22 of 100. It goes in (30) or back (35), usually with a slide (49), 2.7% of size a second. The way is nearly even with soft ends: 17% done after a fifth of the shot, 39, 65, 85 (202 shots). Shots begin hard 58, fast 14, slow 27.

| the shot is... | seconds (half of all) | camera | note |
|---|---|---|---|
| size, distance (`scale`) | 3.3-10.4 | back 65 of 100, never stands, 4.4% a second | the thing gets small in front of our eyes |
| something becomes many (`multiply`) | 3.4-8.4 | back 66, never stands | one film |
| reveal | 2.6-9.6 | back 63 | what was hidden enters from the edge |
| row of panels or a grid | 1.8-7.6 | back 55-63 | the camera makes room for the next one |
| how it works (`mechanism`) | 4.2-10.4 | back 44, in 31, slow | |
| feeling, close to a person | 2.0-5.9 | in 42-53 | comes nearer to the hard sentence |
| title | 1.6-3.8 | in 73 | |
| own words on the screen | 2.2-7.5 | in 48 | |
| number, comparison | 4.2-11.6 | stands 26-28 or creeps | the eye must read |
| holding still on purpose (`hold`) | 5.4-16.3 | stands 33 | change .8, the calmest shots |
| way (`travel`) | 2.4-9.5 | slides 48 px a second | |
| years (`history`) | 1.0-3.7 | stands 43 | change 4.4: hard cuts do the work, light pictures |
| attack | 2.1-6.3 | in 40 | change 2.8, twice the middle |
| victory | 2.5-6.0 | stands 33 | begins hard only 45 |

**Bodies with bending arms and legs** (runs, climbing, the arm of the big machine) are measured only as single pieces (head, chest, hand, shin) in `library/motion/`, not as one body. The flight of the swarm of balls, marble folds and lines of force have only field numbers (speed, share, direction). Rows above that say G stay G.

## Every second of the seven films (3091 s, 570 shots; `tools/movers.py`, `library/motion/`; M)
Every shot was measured on every frame: 88% of the seconds have at least one piece that goes its own way, 9% only pieces that go with the camera, 3% only a field or events, 6 s nothing at all. Against 98 tracks proved by hand: half of them within 1.4 px (R6) and 1.9 px (R7), 89 of 98 within 6 px, and it held a piece without a break for about 70% of the time of the hand track; very fast shaking (pain, drilling), and faces that change shape are where it fails, use the hand tracks there. On test pictures with a known way it was off by .1-.7 px in the middle, 4 at worst.
One shot: `movers.py list rN T`. A piece you want to use: `movers.py track rN T PART NAME` -> a track for any layer.

**The three curves (they replace the usual ease-in-out, which is too sharp in the middle and too symmetrical):**
| way | done after each tenth of the time | seconds (quarter, middle, quarter) | engine |
|---|---|---|---|
| from rest to rest (173) | 7, 16, 29, 44, 61, 73, 84, 92, 97, 100 | .53 .77 1.2; 160-320 px .77, over 320 px still only .57 | `e:"way"`, now the default of `keys` |
| comes in moving, stops (254) | 30, 46, 59, 69, 78, 85, 91, 95, 98, 100 | .33 .47 .8 | `e:"stop"`, default of `in` left right up rise |
| starts and leaves (287) | 6, 11, 17, 24, 34, 44, 56, 70, 85, 100 | .27 .33 .5 | `e:"away"`, default of `out` |

- A longer way does not take longer: 50 px and 500 px both take .5-.8 s, only the speed changes (140 px a second at the peak for 25-60 px, 1000 for 250-500).
- Swinging back before the start is rare (8 of 100 over 5% of the way). Going too far and coming back: 31 of 100, then 5-27% of the way. So not every move bounces: one in three.
- Things that grow out of nothing: .4-.65 s, 6-11% too big, then back = `pop`.
- Things that belong together start one after another .1-.44 s apart, middle .23.
- Something pops up, vanishes, lights up or changes colour 2.8 times a second; a change that spreads takes .33 s (.23-.6), one that comes as a whole .23 (.1-.4).
- Neighbours that move together do it in the same frame (144 of 173 pairs); where one follows, it is 1-2 or 4-6 frames late.

**Sway of everything that seems to stand (1104 pieces, the slow way taken out):**
| size on the screen | up and down | sideways | tilt | one round |
|---|---|---|---|---|
| 60-120 px | 6 (2-13) | 5 | 1.0 (.6-2.9) | 1.3 s |
| 120-220 | 5 (2-13) | 5 | 1.1 (.4-3.2) | 1.4 |
| 220-400 | 5 (2-13) | 4 | .9 (.3-2.6) | 1.4 |
| 400-800 | 2 (.5-11) | 2 | .2 (0-.8) | 1.6 |

Figures and pictures up to 500 px now do this in the engine when no `idle` is given.

**How much is alive at once (`tools/lively.py`, `library/lively.json`; quarter, middle, quarter of all seconds):** 2 / **4** / 7 things go their own way; field (speed x share of smoke, liquid, crowd, far layers) 5 / **19** / 57; no film has a middle under 4 things or 9 field. Only 1.6% of the seconds stand still.
| the shot is... | things of their own | field | events a second |
|---|---|---|---|
| reveal | 6 | 17 | 2.9 |
| panels side by side | 6 | 26 | 3.7 |
| close to a face | 5 | 23 | 4.0 |
| feeling | 5 | 20 | 3.8 |
| one thing infects another | 5 | 8 | 3.9 |
| cell | 5 | 12 | 2.9 |
| travel | 5 | 43 | 3.3 |
| victory | 5 | 21 | 2.9 |
| villain | 4 | 28 | 2.8 |
| how it works | 4 | 17 | 2.4 |
| title | 4 | 42 | 2.7 |
| number, words, comparison | 3 | 5-8 | 1.8-2.5 |
| holding still on purpose | 3 | 6 | 2.1 |

Ours, measured the same way: `example/sun-journey` 4 things, field 46 = as alive as the films. `example/germ-secret` 2 things, field 5 = poorer than every studied film; its scenes g, e, d and b have a crowd or a map but hardly one thing with a way of its own and nothing that flows behind.

## Things that are not people, from open footage (M; numbers, curves, makers and licences in `library/nature.json`; h = share of the picture height)
Real footage teaches MOVEMENT only. How a thing is drawn comes from the studied films, never from the footage.
| move | what was measured | build it so |
|---|---|---|
| ground blast | width 90% in .3 s; height .11 at .2 s, .26 at 1.1, .39 at 3.1, .49 at 5.1 | width at once, height slower and slower; thin dark jets of very different height; pale dust from the FOOT after 3.5 s, the top stands |
| lava fountain | .55-.66 h high, .76-.90 wide; top swings each 2.7 s, width each 2.2 s, 3-4% only | a wall, not a point; drops rise in the middle, fall at the rims |
| falling lava | .14 h/s at the lip, .83 at the foot | whatever falls gets six times faster on the way |
| geyser | half height after 1/8 of the time; the white jet shows only at half of the time | steam first, water late, cloud leans with the wind |
| steam alone | .012-.045 h/s | almost still beside the water |
| bird leaves | bends .35 s, wings up .25-.3 s before the feet leave, beat .7 s (slow motion) | first beat = the leap; body UP while wings go DOWN; sinks after the third beat |
| jellyfish | one push each 1.3-1.4 s, area 10% smaller | a third closing, two thirds opening; arms a third of a push late, tips last |
| very big fish | one tail sweep about 2.5 s (weak) | big = slow |
| school | .10 h/s in the middle, .22 the fastest, direction all the same | speeds differ up to twice, directions do not |
| rocket | flame .11 h, then .26 for six seconds, then .8; nothing moves in the first third | light and fire long before movement; even, slow climb; clouds to both sides |
| flame without weight | bowl .65 h, still; after the end 80% in 2.5 s, 63% in 6, 38% in 20, split in two at 2/3 | rose goes first, blue last, one crescent is left |
| strand off the sun | rim swells 1.7 s, then out by .25 h in .4 s, hangs 1 s, sinks | long swelling, sudden throw, slow way back |
| two black holes | 49 degrees a second, even | rings outside turn slower |
| pulsar | beam 10 degrees each side in .3 s | only the beam is fast |
| lid shot off (133 times slowed) | off in .05 s | lid flat, net bulges behind, straps whip last |
| heaped clouds, time-lapse | drift .006 h/s, boil up .010 | they grow faster than they travel |

Common to all of them: (1) the start is the fastest part, only fire that lifts something waits; (2) the outline is ready long before the inside; (3) what hangs on comes last, a third of a beat late; (4) big = slow; (5) nothing stands quite still, but the swing is only 3-10%.

## How a face really moves (M, `engine/src/things/act.tsx`)
Brow, pupil, eye white and mouth followed by colour in each 2nd-4th frame of r5:17, r5:19, r7:35, r7:73 (px on a 1280 px stage). A spring drawn through the curves meets them within .4-1.6 px, so a face is written as beats (`feel(t, rest, [[time, pose], ..])`) and never as sines.

| part | how it goes | spring: delay s, speed, damping |
|---|---|---|
| lids | first of all; open in .2 s | 0, 18, .66 |
| eyes | jump, 2-4 frames, never glide | .02, 34, 1 |
| brows | .07 s after the lids; 60 px in .27 s, a fifth too far, back, still | .07, 12, .5 |
| mouth | .1-.2 s after the brows; turns 50 degrees and wanders 77 px when the head turns | .14, 8.5, .9 |
| head | 40-100 px, .4 s down, .9 s up | .1, 5.4, .66 |
| chin | drops with a fright, is pressed up by strain and a smile | .16, 9, .6 (set by eye) |
| body | goes after the head | .2, 4.5, .75 (set by eye) |
| hand | starts before the head when it is the cause | .08, 7, .62 (set by eye) |

- **Nothing stands.** In twelve studied face shots less than 1 of 100 frames has no movement of a part; ours of the first round 9-38. Between two beats the whole head drifts on, 15 px/s when calm, 30-50 under tension, always one way, not back and forth.
- **A new look is a new drawing of the whole face**, not of the pupils: in r5:17 brows go 62 px up, eyes 30, mouth turns from +20 to -30 degrees, whites sink from 105 to 70 high. All of it together says "looks away".
- **The blink hides the change**: lids shut at the end of one pose, the face comes out of the blink in the next one, 45-75 px away.
- **Under strain the pose goes on growing**: brows turn from 25 to 49 degrees in 1.7 s, the mouth from 8 to 19, on top a tremble of 3-6 px each 2nd frame. One eye comes out of the blink narrower than it went in, the other wider.
- Two changes in 3 s, not more; between them only drift and one blink.
- **A little back before going** (`feel` does it): head, body and hand first go .12 of the way against the movement, for .3 s.
- **The camera is never locked**: `push` of `play` brings the picture 4-6 % nearer in 2-3 s, ground less, near things more.
- **A blink belongs to the whole face**: brows sink 15 px, cheeks and under-lids rise 10, chin and mouth corners give a little, each some hundredths of a second after the lids. Lids that shut over an unmoved face were named by two blind judges.
- **The skull gives way**: `sq` 1.05 and `chin` 1 in a fright or wonder, `sq` .96 and `cheek` 1 under strain or in a smile.
- **A thing has its reason in the picture**: eyes follow the falling petal, the cup comes to the nose before the eyes open, the shoulder rises before the fist.
- Drops fly off once and are gone; a loop is seen at once.
- **The head tilts and hardly travels**: one tilt of 8-12 degrees in a shot, .4 s; way in px only half of that (`HEAD` in `acting.tsx`). Travel makes the picture jump, no tilt makes the head weightless.
- **Pace** (M, `tools/pace.py VIDEO`): grey change per .2 s in ten studied faces mean 1.8-10, most 4-7, peak 5-15.
- **Contact is computed, not placed**: what holds or pinches gets its place from the hand, its turn about the wrist included.
- A shot ends in another pose than it began.
(The lines without M from "A little back" on are answers to two blind judges, sizes set by eye, not measured.)
