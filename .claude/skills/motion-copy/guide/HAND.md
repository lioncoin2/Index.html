# The hand: our drawing tools and what the judges and the user taught us
How the studied films draw: `ORIGINALS.md`. This page: how WE get there with our parts, and what gave us away. Results of the exams: `history/EXAMS.md` (director only).

**Who counts first where two lines disagree:** 1 what the user approved (`library/look_lock.json`, `library/face_worlds.json`), 2 what was measured in the studied films, 3 what a judge says.
**Two layers of movement:** first the recorded movement of a real body (`library/bodymoves/README.md`, animals `library/gaits.json`), then the drawing on top. Never invent a walk or a gallop.

## 1 Light
Name the source first (lamp, window, screen, the thing itself), then:
| what | how |
|---|---|
| shade and rim | `<Lit to={[x,y]} c sh w s k>` round every person, big thing and overlapping PART; sharp edge, rim thick towards the light, runs out to nothing; c = saturated colour of the source, never cream. No rim in the background |
| on floor or table | `<Pool>`, shadow away from it `<Drop dx dz>` |
| way of the light | `<Beam>` with sharp sides, never a milky cone |
| everybody takes some of it | `world={[colour,.1-.2]}` on `Actor`; far crowds .5-.65 |
| last layer | `<Grade x y c sh>`, or in film.json `"light":{"x":,"y":,"c":,"sh":,"k":.6,"l":.2}`; captions above it |
- The light is an actor: when the story turns, move it or change its colour.
- White core, two rings of colour, neighbours tinted. A patch of light needs a window or lamp that throws it. Light from the ground has another colour than the ground behind.
- Shade is a pure colour MULTIPLIED over the form, never mixed in (milky). One see-through band over a whole thing (`Volume`) only on a ball, egg or cloud; everything else gets its own opaque shade that follows its outline, under a third of the form.
- Form = cut steps, air = gradient. **Tones follow size:** under 15 % of the picture height two flat tones; middle three with cut borders; hero over half the height four to six, plus marks in two sizes at the point of interest.

## 2 People
Large faces: `face-drawer`, the eight approved faces. Bodies: `body-drawer`.
- Small `<Actor pose face build>`: 300 high, feet at 0,0, looks right (`flip={-1}`). `pose={act([[0,'sitthink'],[1.8,'sittalk']],t)}`; 15 in `POSES`. Hands touch the work: `toR={[x,y]}` / `toL`.
- No two alike in one picture: build, hair, pose, height. Four people = four opinions. Panic = eyes wide open; half lids = doubt, tiredness.
- Eyes look at what matters, 2-4 frames before head and hand.
- Hand = chin to brow of the same person, one mass with three or four blunt lobes; far mitten, middle one mass with cuts, close separate fingers.
- **Whole bodies:** three to six closed smooth shapes, never separate pieces: `Limb`, `trunk`, `Shoe`, `Folk`, `Walker`, `PointHand` in `things/bodies.tsx`. Order: far arm, shoe, leg, neck, trunk, near arm, head. One view for the whole person. A knee bends toward where the figure faces, an elbow away. A pointing arm: elbow below the line shoulder-hand.
- **Contact:** what is held is inside the hand (a part behind, a part before), a foot stands on its ground at the speed of the ground, a shadow touches its foot.

## 3 Animals
Right joints first (`library/gaits.json`). Then toys, not wildlife pictures: 3-5 round masses, ONE outline, every tip round; eye a flat disc with a dot, 12-15 % of the head; no pale highlight pills. Seen as a black shape it must still be named. Body cut by two edges, axis tilted 10-20 degrees, a second actor who reacts.

## 4 Room and stage
- `cam({yaw,pitch,d,f,cx,cy,at})` gives `p(x,y,z)`; `Box3`, `On`, `poly`. Yaw 17-32, pitch 8-25, slow drift. Front view at most one scene in four.
- Subject beside the middle; something large, cropped and DRAWN at the edge (`Fronds`, a reel, a person), never a black smudge.
- `Motif` = one motif in two or three near tones. `Clutter` in at most one scene of a film. A repeated thing differs in size, lean and tone.
- Stage by turns: `disc` (one in four at most), `dark`, `pattern`, `crop`, `diagonal`, `through`, `symmetry`, `panels`, `above`, `below`.
- 12-25 small things on the ground in three sizes. A mark is a fold, vein, seam, rivet or drop at a joint, in three lengths; never strewn equal dashes.
- Text is the last means: a card that lies or stands in the room and takes its light.

## 5 Wrong / right
- Same bust four times with new ties / four poses round one lamp.
- Machine from the front in the middle / 24 degrees turned, side in shade, somebody feeds it, a dark reel near the camera.
- Arm that ends beside the thing / `toR` on the thing.
- Person cut at the hip floating behind a table / stands on the floor, the table covers them.
- One head, one eye, one crack, one gull for all scenes / small parts drawn anew, ground colours shared out beforehand.
- The same trick over every picture (tilt, dust, disc, wedge of light) / each scene its own.
- **Three seconds:** show the scene small to somebody who does not know it: who, does what, with what? Only then the way of drawing.
- **A repair keeps the look:** only the named fault; `tools/keep.py check KIND STILL` before anybody sees it.
- Kept laws are not the same hand: they stop faults, richness comes from soft light and overlapping volumes.

## Gate
1. `tools/exam.py plan FILM`: every scene has `"hand":{"light":,"view":,"acting":,"stage":}`; never the same stage or pose twice running.
2. `tools/exam.py mix` with wide films only and `--skip=r5hd:290-386,r7:0-9,r7:280-371,r7:755-840,r6:1242-1304` (start marks, adverts), new seed; two fresh `hand-judge`, two seeds. Judges differ by 5-12: only the mean of two counts, a step counts when it is larger than that. Look at the studied half before the judge gets it. The exam shows x 20-1260, y 20-580.
