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
