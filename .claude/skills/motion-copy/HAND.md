# The hand: what makes a scene look drawn by the studied studio
Read before drawing or planning any scene. A blind judge put every one of our pictures aside at once (likeness 50 of 100, people 32, depth 45, light 58) while `style.py` said PASS: colours and density were learned, light, acting and staging were not. Tools: `engine/src/things/hand.tsx`. Worked scenes: `engine/src/things/staged.tsx` (nine). Test sheet of all poses and faces: kind `actors` (`faces:1`).

## 1. One light, and it lands on everything
Name the source before anything else (lamp, window, screen, the thing itself, fire). Then, in this order:
| what | how |
|---|---|
| cut light: shade and rim | `<Lit to={[x,y]} c sh w s k>` round every person and big thing, and round the PARTS that overlap (arm before chest). The shade has a sharp edge, the rim is thick towards the light and thins out to nothing. c = the colour of THAT source, saturated; never cream everywhere. Things in the background get no rim |
| light on the floor or table under it | `<Pool>`; shadow thrown away from it: `<Drop dx dz>` |
| the way of the light | `<Beam>`: cut out like paper with sharp sides, makes the colours inside stronger; never a milky cone, never one that lights nothing |
| everybody takes some of its colour | `world={[colour,.1-.2]}` on `Actor`; far crowds .5-.65, so they sink into the air |
| last layer of the scene | `<Grade x y c sh>`: colours near the light stay, far ones sink into the shade colour. Old scenes and ordered pictures get it from film.json: `"light":{"x":,"y":,"c":,"sh":,"k":.6,"l":.2}` on the scene, `"lit":{"to":[-.7,-.7],"c":,"sh":}` on an object layer. Captions stay above it |
The light is an actor too: when the story turns, move it, change its colour (green = right, red = wrong), let it reach a new thing.

## 2. People act
`<Actor pose face build ...>`: 300 high, feet at 0,0, looks right (`flip={-1}` left).
- Pose is the sentence. `pose={act([[0,'sitthink'],[1.8,'sittalk']],t)}` goes there in .4 s with a small swing. 15 poses in `POSES`; make a new one from angles (0 down, 90 forward, 180 up).
- Hands touch what they work on: `toR={[x,y]}` / `toL` puts the hand there, the elbow follows.
- No two alike in one picture: other build (`[width, belly, height]`), other hair, other pose, other height of the head. Four people = four opinions (one shows, one leans in, one doubts, one thinks).
- Eyes look at what matters now, 2-4 frames before the head and the hand. Brow and mouth change with the story: -1 sad, 0, 1 angry, 2 raised.
- Someone who watches makes a machine or a graph readable: small person for scale, big cropped one near the camera for feeling.

- Built from few simple forms: large head (`head` 1.32), tapered limbs without folds, mitten hands with three thick fingers. Eyes are dark dots; white eyes only behind glasses, in fear (`eye` over 1) or very close (`white:1`).

## 3. The room is seen at an angle
`cam({yaw,pitch,d,f,cx,cy,at})` gives `p(x,y,z)` -> place and size. `Box3` = lit box with drawings on its faces, `On` = any flat drawing lying on a wall, floor or page, `poly` = floor and walls.
- yaw 17-32, pitch 8-25; the camera drifts a few degrees through the scene, so near and far slide against each other.
- Subject beside the middle. Something large and cropped at the edge that is DRAWN: `Fronds` (leaves), a reel, a person; never a black smudge out of focus.
- Front view only for a reason (a face, a plan, a cut open thing), at most one scene in four.
- Text is the last means: a card lies on a wall or stands in the room and takes its light.

## 4. Backgrounds are one idea, nothing is stamped
- `Motif` = one motif in two or three near tones, large to small: `papers`, `arches`, `tiles`, `reels`. `Fronds` for plants. `Clutter` (shelf of small things) in at most one scene of a film: in four scenes it was the first thing that gave us away.
- Sharp finish: no blur on planes, at most eight dust points, dark parts really dark, no veil of light over the whole picture.
- One bright thing in a picture; the rest two tones down. Flat plates with a hard shadow, no bevelled slabs, no 3D balls with soft shine.
- Gaps uneven, paper edges bent, rays of different width. A repeated thing needs three differences: size, lean, tone.

## Wrong / right
- Same bust four times with new ties / four poses round one lamp.
- Sun in the sky, people without a bright edge / every head has its rim on the side of the sun.
- Machine from the front in the middle of a shelf line / 24 degrees turned, its side in shade, somebody feeds it, a dark reel near the camera.
- Arm that ends beside the thing / `toR` on the thing.
- Person cut at the hip who floats behind a table / stand them on the floor of the room and let the table cover them.
- Shade blurred like an airbrush (both judges, first reason) / shade cut with a sharp edge.
- Grade over the captions: they turn grey / captions above it.

## Gate
1. `tools/exam.py plan FILM`: every scene has `"hand":{"light":"lamp over the table","view":"angle","acting":"she feeds the machine, he doubts"}`; at most one in four `front`; people not in the same pose twice.
2. `tools/exam.py mix ...` with a new seed, then a fresh judge (`agents/hand-judge.md`). Compare with the last results below; lower than the last one = not finished.
