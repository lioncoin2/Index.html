# The hand: what makes a scene look drawn by the studied studio
Read before drawing or planning any scene. A blind judge put every one of our pictures aside at once (likeness 50 of 100, people 32, depth 45, light 58) while `style.py` said PASS: colours and density were learned, light, acting and staging were not. Tools: `engine/src/things/hand.tsx`. Worked scenes: `engine/src/things/staged.tsx` (nine). Test sheet of all poses and faces: kind `actors` (`faces:1`).

**Who counts first, where two lines of this page disagree:** 1 the look the user has approved (`library/look_lock.json`, `tools/keep.py`), 2 what was measured in the studied films, 3 what a blind judge says. Judges' wishes about colour, softer shade or fewer details are for NEW things only; they once changed 17 of 18 approved pictures and the user saw it.
**Two layers of movement:** first the recorded movement of a real body (people: `library/bodymoves/README.md`, `<Moved>` or `moveAt`; animals: `library/gaits.json`), then the drawing on top. Never invent a walk, a lift or a gallop from memory.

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

## Learned from the clean exam
- **Kept laws are not the same hand.** All four groups broke at most one law of colour and form and stood at 40-45. The laws keep a picture from going wrong, they do not make it rich. "Too much wiped away" was measured too and is not the reason: middle forms, small stuff and soft edges lie inside the range of the studied films.
- **Shade over a finished form is multiplied by a bright pure colour, never mixed in.** Mixed in, dark parts turn milky and the whole thing looks fogged (lion, first trial). Multiplied, yellow sinks into red and dark stays dark.
- Light thrown up from the ground must be another colour than the ground behind, or the outline melts.
- A patch of light on the ground needs a window, door or lamp that throws it. Without one it reads as a mistake.
- **"Put more marks on it" makes a new give-away.** Told to put 8-15 marks on each big form, the drawer strewed equal short dashes; both judges named them. A mark is a fold, vein, seam, rivet or drop, gathered at joints and folds, in three lengths. Richness comes from soft light and overlapping volumes first.
- A rule for eyes ("lid, brow, second glint") gives one eye to all. Each face its own.
- The exam shows x 20-1260, y 20-580 of the picture: head and event lie inside.
- One drawer reuses his own crack, gull, window, eye and boat without noticing, and one ground colour (violet). Give each file a list: ground hues shared out beforehand (a third yellow, orange, teal, mint, rust or near-black), small parts drawn anew per scene.
- A creature put in quickly costs more than an empty scene: head, neck, back and feet are checked at double size before anything else.
- **Form = cut steps, air = gradient.** In the studied figures a body has two or three flat tones with sharp curved borders; softness belongs to glow, sky, water and to one large darkening over the whole picture. `Volume` therefore cuts now (`soft` = 1 only for glowing, wet or gas-like things). How soft our forms are could not be compared by number: the noise of film compression counts as gradient.
- Figures: head a third of the height, small eyes cut flat by the lid, brows at two angles, short mouth off the middle, no nose or wrist lines; torso and hips one tapered block; hand a mitten with two or three cuts; figure in the hue family opposite to the ground, one acid spot under 5 %.
- **Measures of a person** (read by eye by a blind judge, H = head height with hair; studied / ours in the first kit): eyes .15-.2 H with a coloured iris / .23 H white disc; brow a straight bar .15 H / arched with frown ticks; nose a light dot .05 H / dark wedge .15-.2; mouth small and soft / tooth slot; neck .35 H wide / .2; hand .25-.3 H with round fingers / .2 with dark slits; body a pear with thighs .4 H, sloping shoulders / box on thin legs; arms even bent tubes whose elbow is seen in the bend / sharp points; shade on skin under 15 % of the face / hard plane over 30-45 % (settled with the approved look: the shade stays CUT, with a sharp edge, only narrower, and never over an eye); skin takes the colour of the scene's light.
- **A repair keeps the look.** The user saw repaired scenes change their colours and way of drawing, and the user was right: round five of the animals lost a quarter of its colour strength (Lab chroma 55 to 42; scenes the user had liked). Repair ONLY the named fault: joint, hand, face, reading. Ground colour, light, colour of the hero, shade in cut steps, bright rims, thickness of forms stay as in the picture the user has seen. `tools/keep.py check KIND STILL` against `library/look_lock.json` (84 scenes) must say ok before anybody shows or commits a repair; another colour only when the user asks for it (`keep.py allow`). A judge's wish never outranks this.
- **Animals, what two judges agreed on word for word:** eye 1.5 times larger than the disc one draws first, upper lid over a quarter, glint a third of the pupil, thick brow; ONE outline for the body, joints never visible as stacked parts; no pale pills as highlights, instead a bright rim of 4-6 px along the lit outline; 12-20 things on the ground in three sizes and a dark cropped piece in front; vignette in deep violet or blue, never grey, never over the hero; axis tilted 10-20 degrees, body cut by two edges, a second actor at half size who reacts. True joints come first (`library/gaits.json` when it is there): a right body with these faults missing still scores 50.
- **Tones follow size.** The judges seemed to contradict each other (flat steps / rich tones) until the studied frames were sorted by size: a form under about 15 % of the picture height has two flat tones; a middle one three with cut borders; a hero over half the height four to six: base, shade in another hue, soft inner gradient, thin bounce of the ground's colour on the shadow side, two or three lights, plus marks in two sizes (1/10 and 1/30 of the form) gathered at the point of interest. The same for hands: far = mitten, middle = one mass with cuts, close = separate fingers with thumb and knuckle tone.
- Panic = eyes wide open. Half lids are for doubt and tiredness. The dark line of the upper lid is short and thin on a wide eye: round half the eye it reads as glasses.
- **No blanket shade.** `Volume` cuts one band across a whole thing; both judges saw it at once as a see-through slab. Use it only on a single simple form (ball, egg, cloud). Everything else gets its shade drawn: opaque, hue-shifted, following each form's own contour and ending at its outline, under a third of the form.
- Light: white core, two rings of colour, neighbours tinted, far side near black. Purple-orange in at most one of four scenes; one large field of yellow, cyan, mint or another clean hue on about 40 % of the picture.
- **Animals are toys, not wildlife pictures.** Both judges of the fourth round, first point: body and head in 3-5 round masses, eye one flat disc with a dot, 12-15 % of the head's width, no lashes, lid folds or iris rings; every tip rounded; tones 10-15 % apart with round-ended borders; no pale line along the top edge (tried, it took the strength out of the approved animals: tones and rims stay as in `look_lock.json`); 15-25 small things in three sizes round the hero, dark cropped planes at two sides.
- **Three seconds.** A viewer went through 38 pictures; what was named was seldom style: they could not tell WHO it was or WHAT was done (people from behind, under a cloak, in a far window, two giant legs), hands of the wrong size or without a grip, feet beside the footrest, hands in the fire, a horse nobody takes for a horse. So every scene is first shown small and for three seconds to somebody who does not know it: who, does what, with what. An animal is also shown as a black shape and must be named. Only then comes the way of drawing.
- **Hand size.** Wrist to finger tips = chin to brow of the same person; one mass, three or four blunt lobes, no nails, no wrinkles.
- **Contact.** What is bitten is between the jaws, what is held is inside the hand, a foot stands on its thread or ground, a shadow touches its foot.
- **Whole bodies.** A viewer refused every person of three scenes: arms that grew beside the neck, a balloon sleeve on a trunk, spikes at the knees, an ear in the air. The cause was one: people put together from separate pieces. In the studied films a body is three to six closed smooth shapes. Cure: `Limb`, `trunk`, `Shoe`, `Folk` in `things/bodies.tsx`. Order that hides every joint: far arm, shoe, leg, neck, trunk, near arm, head. Somebody who walks away from the camera gets smaller; who stays the same size walks towards it. Smooth pieces alone were not enough: the viewer refused the walking woman a second time, because her trunk was drawn from the front, her legs from the side and both shoulders stood out like handles. A walker has ONE view: `Walker`: trunk an egg about as wide as the head and leaning forward, hips one mass, near arm hanging before the trunk from the back shoulder, far arm coming out behind the chest. An arm that points: the elbow hangs BELOW the line shoulder-hand, never above; the arm is nearly straight; finger, forearm and the thing pointed at lie on one line; the arm comes up from below in half a second and then only beats lightly (`PointHand`). Ground speed is set to the foot, not to the eye.
- **Joints.** A viewer saw at once what no judge had named: a cyclist whose knees bent backwards, an arm without an elbow, a fist lying on a beam instead of holding it. A knee bends toward where the figure faces, an elbow away from it; both bones about equal, a visible corner; a hand that holds has a part behind the thing and a part before it (`Bones`, `Holds` in `things/wheels.tsx`). Look at every limb at five moments, not on one still.
- Exam: `--ref` only wide films; `--skip=r5hd:290-386,r7:0-9,r7:280-371,r7:755-840,r6:1242-1304` (start marks, adverts, shop). Look at the studied half before the judge gets it. Rows above the clean exam may hold such pictures; do not compare across.

## Gate
1. `tools/exam.py plan FILM`: every scene has `"hand":{"light":"lamp over the table","view":"angle","acting":"she feeds the machine, he doubts","stage":"through"}`; at most one in four `front`; people not in the same pose twice. `stage` = `disc` (pale sun or moon behind the hero, one in four at most: 0 of 48 studied exam pictures had it, 7 of 12 of ours), `dark` (near black, the subject glows), `pattern` (one repeated form fills the picture), `crop` (one form fills 70 %), `diagonal`, `through` (seen through a frame, bars, a window), `symmetry`, `panels`, `above`, `below`; never the same twice running.
2. `tools/exam.py mix ...` (wide films only, skip list above) with a new seed, then a fresh judge (`agents/hand-judge.md`). Two judges, two seeds. Compare with the results below; lower than the last one = not finished.

## Results (blind judges, likeness of our pictures to the studied films, 100 = same hand)
| what was changed before it | total | shapes | light, colour | detail | people | depth | finish | told apart |
|---|---|---|---|---|---|---|---|---|
| nothing (first exam: captions still visible, one judge) | 50 | 62 | 58 | 52 | 32 | 45 | 50 | all |
| people act, rooms at an angle, light with rims; captions and writing out | 46, 45 | 47 | 57 | 48 | 31 | 50 | 43 | 45 of 46 |
| shade cut, simpler people, one motif behind them | 48, 51 | 52 | 55 | 52 | 37 | 55 | 46 | all |
| lit plane in place of the rim, exam pictures in full size | 50, 50 | 57 | 54 | 47 | 37 | 60 | 49 | all |
| shade and light change each material by itself | 53, 58 | 58 | 59 | 58 | 42 | 56 | 62 | 47 of 48 |
| six skulls, four kinds of eyes, elbows, sleeve and body one form, gripping hand | 44, 45 | 45 | 53 | 47 | 35 | 43 | 48 | 46 of 47 |
| nature, four scenes without people: one outline per tone in place of shaded balls | 49, 51 | 52 | 61 | 40 | - | 46 | 52 | all |
| same four: lit neighbours, lobed steam, swelling threads, ball with a dark side, near dark shape | 56, 63 | 61 | 68 | 54 | - | 60 | 56 | all |
| same four: water as one mass, four kinds of trees, hills in the colour of the sky, clamps, round nebula | 60, 60 | 57 | 68 | 60 | - | 62 | 56 | all |
| copies of 11 scenes as they stand (made before the store of pieces) | 47 | 58 | 60 | 32 | 50 | 35 | 42 | 16 of 22 |
| same four subjects, first time from pieces drawn beside their studied frames; valley after a phone film | 54, 61 | 63 | 63 | 47 | - | 53 | 55 | all |
| same four: geyser rebuilt after r7 18, 21, 23 and r5 80, light on arms and wall, strands in the funnel | 68, not told apart | 72 | 74 | 58 | - | 68 | 66 | 22 of 22 and 16 of 22 |
| fourteen studied places rebuilt the new way, frame open beside the drawing (the old copies above: 47) | 62 | 62 | 74 | 50 | - | 58 | 64 | 22 of 24 |
| fifteen living places rebuilt the same way; faults named: even light, one plane, the same cell turned, pipe end blank | 64 | 76 | 62 | 56 | 62 (figures) | 56 | 64 | 23 of 24 |
| ninety-two copied places (made, systems, everyday, places); faults named: flat tone and one hard patch, light touches nothing, things alone on an empty ground, screens and shelves without content | 52 | 60 | 55 | 45 | 35 | 50 | 55 | 23 of 24 |
| twenty-seven left-over things, first go with an even rim; faults named: rim is a sticker, paper-doll people with one face, one thing on an empty glow, copies of one shape, mid-bright all over. Answered by the fading rim + hard shadow in `RimLit` and by `PoseOne`; not judged again yet | 44 | 48 | 57 | 38 | 28 | 40 | 50 | 23 of 23 |
| sixty new things from knowledge (vehicles, places, forces, people who do something), quality up to 6; faults named: natural colours, a post card, whole side view in the centre, same light recipe on all | 38 | 45 | 30 | 50 | 25 | 40 | 50 | 25 of 25 |
| eighteen animals; faults named: neutral stand from the side, limbs with seams, even rim | 36 | 35 | 35 | 40 | 25 | 35 | 45 | 24 of 24 |
| the vehicles, places and forces once more, same drawings, now with a studied colour ladder where natural colours stood, camera close and tilted; faults named: one face for all, straight outlines, edge strip on everything, tilt and dust dots in every picture | 53 | 52 | 55 | 54 | 38 | 58 | 56 | 24 of 24 |
| eight large faces by `face-drawer` beside eight studied faces (judge had heard of a face test, so only half blind; two known characters came back in the studied half) | 59 | 62 | 55 | 60 | 57 | 58 | 63 | 16 of 16 |
| **clean exam from here on** (no tall films pressed flat, no adverts, no captions; `exam.py` now refuses tall films, the skip lists are in the row below); after the redraw by the laws: everyday things | 45 | 52 | 60 | 35 | 25 | 45 | 50 | 24 of 24 |
| same exam: vehicles and places | 43 | 55 | 50 | 35 | 30 | 45 | 45 | 24 of 24 |
| same exam: forces and organs | 43 | 58 | 45 | 35 | 15 | 45 | 42 | 22 of 22 |
| same exam: animals, second round. Faults named by all four: light touches nothing; forms over 200 px carry no marks; one stage (pale disc, gradient, hero in the middle); pegs instead of people, blank stares; open joins. Answer: `engine/src/things/light.tsx` | 40 | 45 | 48 | 30 | 35 | 38 | 42 | 24 of 24 |
| same exam: animals, third round (places with a story, light from a lamp, fire, flower; disc in 3 of 18); two judges; faults: side-on cut-outs with plank legs, one eye for all, even thin rim along the back though the fire is below, short blunt dashes strewn as filler | 46, 47 | 48 | 58 | 48 | 32 | 46 | 54 | 24 of 24, twice |
| same exam: forces and organs, third round (creatures and people put in); two judges, both had seen the old record in `RULES.md`; faults: creatures misbuilt (square snout, torn cat back, seal like a ball on a tube), equal edge strip, blank dust and splash, the same crack, gull, window and boat again, violet ground nearly everywhere | 49, 49 | 50 | 58 | 42 | 38 | 52 | 52 | 24 of 24, twice |
| same exam: vehicles and places, third round (people with faces and hands, new stages, no judge had seen a number); faults: airbrushed gradient on every form, doll stare and one face for all, tube arms and fingers drawn one by one, figure and ground in one hue, upright beside the object | 48, 47 | 49 | 55 | 45 | 36 | 50 | 52 | 24 of 24, twice |
| same exam: animals, fourth round (10 against 10; two pure text cards and two repeated scenes of ours taken out before judging); faults: realistic lidded eyes, pointed high-contrast patches, thin pale rim on every top edge, one giant animal on an empty stage, joints and contact wrong in nearly every scene | 48, 54 | 50 | 62 | 49 | 39 | 50 | 54 | 20 of 20, twice |
| same exam: everyday things, third round; faults: one see-through shade band laid over every object without following its form (our `Volume`), purple and orange in most scenes, things shown whole like icons, stiff people, gears overlapping instead of meshing | 61, 57 | 64 | 60 | 62 | 46 | 60 | 62 | 24 of 24, twice |
| same exam: nature and organs, fourth round (10 against 11; two text cards and one repeated scene taken out before judging); faults: one tone and one slab per form even when huge, bare large faces, no visible light source, half-shut eyes in panic, mitten and wedge hands, loose joints (scarf, sleeve, roof, ducts) | 50, 55 | 62 | 59 | 46 | 41 | 53 | 54 | 21 of 21, twice |
| same exam: the figure kit, first round (9 against 9, one judge); faults: hard diagonal shade plane over 30-45 % of the face, box bodies on thin legs, wedge noses, white disc eyes, tooth rows, thin necks, bare settings | 48 | 48 | 55 | 42 | 38 | 45 | 60 | 18 of 18 |
| same exam: animals, fifth round (10 against 12); no gain over round four although the bodies are truer; both judges name the same faults: white disc eyes, bodies put together from capsules, pale highlight pills, bare grounds, grey vignette, horse's near hind leg, camel's hump, elephant's trunk root, wolf's jaw | 51, 50 | 59 | 52 | 42 | 45 | 50 | 56 | 22 of 22, twice |
| same exam, all four groups on one day after the approved look came back and the faults named by the user were repaired (two judges each, 10-12 of ours against 11-12): vehicles and places; faults: one face for all with ringed iris, torn drawbridge, merged bodies, copied walkers | 42, 48 | 48 | 57 | 39 | 35 | 49 | 44 | 23 of 23, twice |
| animals; faults: realistic anatomy with facets, same rim on each, jaw lost in the moon, floating teeth | 45, 57 | 50 | 63 | 48 | 45 | 55 | 52 | 21 of 21, twice |
| everyday things; faults: light triangles out of the tree, loose felt, shade slabs off the rocket, mask-like woman | 60, 60 | 63 | 65 | 55 | 49 | 60 | 57 | 22 of 22, twice |
| nature and organs; faults: ram's horn off the skull, tube wolf, wave cut straight, detached forearm | 58, 50 | 57 | 58 | 54 | 44 | 54 | 52 | 22 of 22, twice |
| the film `hundred-years` (14 scenes, draft 5), against r5hd, r6, r7; two judges, two seeds. Faults named by both: one warm-dark pair per scene where the studied films set four or five saturated hues side by side; people half realistic (age lines, modelled nose and ear, single knuckles) instead of one clean form with simple eyes; light from a lamp with flat beam and floor pool instead of things that shine themselves; props built literally with straight edges; one hero on empty ground, no near blurred layer | 40, 45 | 46 | 41 | 44 | 31 | 49 | 44 | 24 of 24, twice |

**Movement exam** (since `strips`: ten frames of 2 s in one picture, 10 studied and 8 of ours mixed; small pictures, so not to be compared with the rows above)
| faces, state | drawing | movement | found |
|---|---|---|---|
| springs, new hands; faults: camera stands, mouths do not take part, broken overlaps | 84 | 66 | 8 of 8 |
| camera, anticipation, mouths, light over all; other judge; faults: blink in a still face, body does not answer, fist pops in, light dot on each nose | 73 | 62 | 8 of 8 |
| whole face in the blink, chin, body; two judges; faults: finger beside the claw, wrist cut off, picture changes twice as much as studied (13 grey levels against 6) | 70, 76 | 60, 63 | 8 of 8, twice |
| head calmed (`tools/pace.py` 9.7 -> 7.2), contacts hold; two judges; faults: head without weight (3 degrees, studied 13), eyes miss the falling petal, pose held, light inside a closed outline, corner plants | 72, 76 | 60, 60 | 8 of 8, twice |
| head tilts 8-12 degrees and hardly travels, eyes follow the event, other pose at the end; light as blurred ball and straight wedge over the face; faults: exactly these two in all eight, second half of the shot held, body still | 74, 70 | 70, 78 | 8 of 8, twice |
| light drawn into each form, ball and wedge gone, second thought at the end; faults: the same pale rim line along every face, too many small marks, shoulders stand | 74, 68 | 72, 60 | 8 of 8, twice |

Mean of the last two rows: drawing 71, movement 70. One judge differs from the next by up to 12 on the same film: only the mean of two counts.

Movement stood at 60-66 for five judges while single faults were repaired, and rose to 70-78 with the tilt of the head and eyes that answer the event. Two judges can ask for the opposite (slower, faster): the measured studied face decides. Any light trick put over all pictures alike (ball, wedge) becomes the new give-away: light is drawn into each form. The studied half comes back with the same few people, two strips carry captions; that helps every judge to sort.

The second judge of the last row put all twelve of our pictures into the better group and four studied pictures into the weaker one: the first exam that did not find us. The first judge of the row found all, at 68. One such result is no proof; the next exam needs more than four scenes. Eleven pairs (studied frame above, copy below) got 67 on average: layout 85, shapes 66, light 80, detail 63, finish 66; people 45, spray, coins and boats 57.

One judge differs from another by about 5, and one round from the next by about 10 even where nothing was changed (finish fell from 62 to 48 in the last row while only people were redrawn), so a step counts only when it is larger than that. The last row proves no gain for people: arms, hands and acting stay the first reason. People who carry a film are therefore ordered as pictures (`PROMPTS.md`, people sheet); drawn ones stay for small, far and dark figures. The first row was an easier exam and cannot be compared exactly.
Five rounds moved the groups by less than two judges differ from each other. What each round really brought are broken joins, and those anyone can see: so repairs go by the list of broken joins and by the user's eye, no more by the total.
**What still gives us away, in the order of the last judges:** one head for everybody; arms like tubes with hands that do not grip; shade in straight pieces over a face; shelves and plates without an idea; everything whole and at middle distance.
**Do next:** three or four different skulls and bodies; body, shoulder and arm as ONE outline; hands that close round the thing; a head that is squeezed and stretched by the feeling; one picture in four cropped hard. If people drawn by code stay under 60, order people as pictures (`PROMPTS.md`) and move them with rigs.
