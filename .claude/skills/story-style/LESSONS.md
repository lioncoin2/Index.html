# Lessons (faults that really happened, with the cure)

Add one line per lesson. Delete a line that proves wrong.

## Shape
| symptom | cause | cure |
|---|---|---|
| back muscles read as breasts or buttocks | two round bumps and a deep groove between | flatten, wide smooth join (`smin` 1.5), shallow groove; look at the picture with fresh eyes for a wrong meaning |
| face looks like a mask, features too low | eyes, nose, mouth placed by feeling | measure the reference: eyes at half of the head, mouth at a third of the face; compress the lower part |
| curved rim looks like a polygon | few capsules between key points | sample a smooth curve into about 26 capsules |
| tips of hairs and hooks vanish | taper over the whole length | taper only the last part (`taper`), long taper only for hairs that are fine points in the reference |
| brain or tissue looks like broken plastic | folds from thresholded noise | folds from sine bands bent by noise, smooth edge |
| skull opening looks like a perfect ring | circle | add waves of 1, 2, 3 and 5 turns to the radius |
| flakes look like shards of glass | too many, standing up | fewer, flat, small tilt |
| a round spot looks stamped | same distance in all directions | noise on the edge, softer falloff |
| a face does not look like its model though each part is right | distances between the parts are off | set half the face width to 1 and write eye, brow, fringe, nose, mouth, chin as multiples in both pictures; move the largest error first |
| lips look like a sticker | separate tube laid on the face | join the lips to the face solid (`smin` .22), only paint them |
| hair looks like a hat | cap wider than the head, straight lower edge | cap follows the skull (about 6 percent wider), fringe high in the middle and low at the ears |
| a dot on a swelling floats or hides behind it | placed at a fixed point | take a point of the resting surface and move it with the same formula as the swelling |
| hairs that are cut show the bend they will have later | one curve for the whole story | straight hair until the cut, bent hair after it |
| a swelling becomes a horn, a saddle, or a torn flap | points of the skin pushed outwards | join a ball to the solid with `smin` and sculpt that small box again for every step (`nose.js`), about 0.2 s a frame |
| skin shows between the hairs of a head | bare skin under the strands | paint the scalp dark, then many thin strands (9000, radius .024) instead of few thick ones |
| garden looks like a toy | big round leaves, noisy grass | small leaves in uneven clumps at the sides, calm lawn, few blades |
| fingertips look like claws | grey wide nail tip, both nails face the camera | nail edge white and thin (5 percent), one finger turned away, both beside the tool, not tip to tip |
| a face passes in the small sheet and fails in the film (peg nose, eye on the cheek, "lip print") | thumbnails hide faults of shape | `tools/big.sh` for every new object: one moment at full size, reference left, ours right, before any judging |
| nose looks like a separate stick or three balls | parts joined to the face one after the other | join bridge and nostrils to each other first (`smin` .2), then the nose to the face (.2) |
| mouth has rough, broken lines | the whole figure is sculpted at .07, a lip needs .026 | a second small `sculpt` of the same solid only around the mouth, fine step, same paint, pushed out .006 |
| tiny dots drawn as short dashes | the hair is shorter than it is wide | keep length above twice the width, or draw a dot |
| bumps on skin look like glued pearls, or vanish when they shrink | fixed depth in the skin | sink them by a share of their size, more than half inside |
| cloth over a body hangs like a plank | the sheet falls straight down | slant it with the depth, start it close to the neck, next layer covers most of it |

## Camera and light
| symptom | cause | cure |
|---|---|---|
| the scene turns the wrong way | sign of the azimuth | positive azimuth moves the camera to +x; check against two frames, not one |
| skin looks like plastic | clearcoat and highlight too strong | clearcoat .1 to .2, roughness above .4, streaks lighter |
| shadow of a small thing reads as a hole | dark sharp shadow on skin | soften, or lift the thing away from the surface |
| all of it yellow | coloured light too strong | light nearly white, colour from the surfaces |
| all films a little too colourful, though each colour was picked from the reference | light adds its own saturation | measure the ratio of chroma over whole frames and correct it once for the engine (`film.sat`, .89 by default, in `page.html`); a daylight scene without skin (v3) needed 1.04 |
| a light beam has hard edges and draws an arc in the window | the cone ends inside the picture, same opacity to the rim | make the cone longer than the picture, fade it by the angle to the camera |
| reference looks pink next to ours, or the reverse | one file read as bt601, the other as bt709 | tag and convert to bt709 (`film.sh`, `beside.sh`, `score.py` do it) before any colour is judged |

## Motion
| symptom | cause | cure |
|---|---|---|
| late by 0.3 s against the reference | timing read from sheets with one frame per half second | read exact frames around the event |
| growth looks like a switch | all items start together | start times spread over 3 to 4 s |
| the tool leaves by the wrong way, or its handle covers the picture | only the arrival was compared | compare arrival and exit frame by frame: `pairs.sh` at 1.5 to 2.7 and 22 to 24 in steps of 0.2 to 0.3 s |
| a material change does nothing | the value is set again in every frame | search the `update` function for the same property first |
| good panel looks frozen | nothing left to happen | drift, bubbles, light, slow growth |
| rain, steam or drops jump at second 24 | their period does not divide 24 | feed them the shared clock that runs from -7.4 to 2.7, never the film second |
| an object comes back the wrong way | assumed that it returns as it left | look at the reference: in v3 it leaves to the right and drops back from above |
| a hair that grows looks crumpled | it was squeezed in height | keep its shape and uncover it with a clipping plane that moves up |
| the crowd of white cells arrives as a train of beads | equal delays and one path height | groups of 3 to 5 with a pause between groups, path height shifted per item |

## Camera and skin (round 3)
| symptom | cause | cure |
|---|---|---|
| the face never matches although each part is right | wrong side of the camera, corrected by moving parts | first find the angle: which nostril and which cheek edge are visible; only then move parts |
| nail looks like a sticker with grey rings | the thin shell throws a shadow on itself | nail `cast: false`, and sink it into the bed of the finger |
| clear drops look like oil or wax | one amber for liquid and for wax | one colour, one meaning: liquid pale blue, wax amber |
| things that must be seen in a hollow are missing | they run behind the skin or the organ | raise their depth at that part of the path, look at one big frame |
| an effect fades out in the result shot | fade planned for the loop starts too early | keep at least 85 percent until second 21, then return |

## Story
| symptom | cause | cure |
|---|---|---|
| the result reads the wrong way round: the harmful habit looks clean, the good one dirty | the damage sits inside, where the outside view does not show it | the last act must show the damage on the bad side for the whole hold, and the good side clean within 2 s; ask a judge who does not know the topic which side looks better |

## Sound
| symptom | cause | cure |
|---|---|---|
| effects cannot be heard | bed too loud in the mix | bed ducks 40 percent under effects; compare with `tools/bands.py` |
| no hush before the loop | loudness step flattened it | hush of 11 dB in the bed, effects lowered with it |
| the mix is boxy next to the reference | too much at 250 to 500 Hz | +4.5 dB at 180 Hz, -7 dB at 350 Hz (`shape` in `sound.py`), checked with `bands.py` |

## Work
| symptom | cause | cure |
|---|---|---|
| hours spent on what was already good | faults chosen by taste | `tools/score.py` lists the eight worst moments; start there |
| an hour lost on a render with a typing error | long render started without a test | `node --check` on every source, then one sheet, then the full render |
| the sheet did not change after a fix | the old picture was still there | tools delete their output first |
| the maker calls it very close, the judge gives 5.5 | the maker looked at the same few seconds again and again | give the judge both films, sheets every 1.5 s, before saying it is close |
| the judge's list is long and every point is small | faults were fixed one at a time | write all corrections of one film as one script, check with one sheet of the marked seconds, then render once |
| a rebuilt film carries a brand | sign copied from the reference | invented names only |
| a second look finds what the first missed | the maker sees the plan, not the picture | independent judge with no opinion given |
| the same fault marked in five films | the fault sits in a shared part (tissue, bulbs, vessels) | correct the shared part first, then look at each film again |
| cutting a hair reads as pulling it | the whole hair rises with its root | the cut piece shows a clean end, the stub stays in the skin; a root is shown only on the pulled hair |
| the closed blade misses the hair | only the open position was checked | check the tool in three seconds: open, touching, closed |
| the yellow film sits in the wrong place | drawn as an even band | the crest goes to the hair, the low part to the skin between hairs |
| a crust jumps in | one element faded in | cracks first, then the white crust about one second later |
| rain in front of the lens looks like plastic rods | solid tubes near the camera | soft textured planes, no shadow |
| flutes on a hair bulb | bark texture stretched round a wide shape | hold the texture's side coordinate constant at the bulb |
| the last seconds feel flat | the climax reaches its end value too early | let two or three values keep growing until the cut |
| the wash looks like fog | streams too wide and too many | few streams with clear gaps, drops on top |
| the sound is flat next to the reference though the loudness matches | mono, and the octave balance is off | measure with `tools/tone.py REF OURS`; put the measured balance in the cue file's `eq`; keep the side signal near -3 dB |
| the camera move stutters | one speed key too many in the middle | key the logarithm of the zoom at the start and the end only; make the camera's centre a function of the zoom, not of time |
| the good side solves the problem without a cause | things leave by themselves | show the force: liquid rises, spills over the rim and carries the waste away |
| flat signs (sound rings, arrows) look foreign in the scene | a symbol stands in for an event | move the real part: the drum and its bones shake |
| several seconds in the middle with nothing new | the state only gets stronger | bring in a new element every 2-3 s (fibres stay behind, then white cells arrive, then the throb) |
| cells or germs form a ring or a diamond | places dealt out by angle | random places with one heavier side and gaps |
| hair on the head is one black mass | strands too dark and all alike | near-black base, some brown and a few blue-grey strands, uneven parting |
| a drawn person's cheek ends inside the frame | the head solid is too narrow for a close-up | widen the solid behind the cheek; let skin fill the frame to the edge |
| skin looks like plastic | one even colour | pores weaker, larger soft patches of lighter and darker skin, one clear highlight |
| lips with torn edges | two solids joined with too small a blend for the mesh size | blend at least twice the mesh step |
| a light shaft draws a circle on the window | the cone cuts through the window plane | start the shaft's brightness only in front of that plane |
| a queued render stops half way | the background job reached its time limit while it waited | one script for the whole queue, with a long limit |
| the music feels chopped, the reference feels soft | bass, drum and effects all start within 4 ms | count hits with `tools/strikes.py`; swell every sound in over 20-45 ms, only the drum (`"beats"`) and one or two impacts may strike |
| foam looks like plaster | even surface, straight walls beside the shaved strip, no hair in it | slope the edge down to the skin, a few soft diagonal folds, single hairs coming through |
| hairs under the chin look like scribbles | they lie along the surface that faces away | on surfaces seen from below, stubble points at the viewer and is sparse |
| signs in a yard look pasted on | they stand perfectly still | slow turn and lean of 1-3 degrees, a different phase for each |
| a brain looks like cut wood or cracked stone | folds made from sine waves or from cell borders | build it from many long bent pads and keep the highest pad at every point; the creases then come by themselves, narrow and one-sided |
| a tool goes through a finger | hand and tool turn round different points | give the hand the turn of the tool; its place is measured along the tool |
| water looks like a cord with beads | a tube and balls laid over the surface | copy the surface itself, lift it a hair, and let transparency spread outwards from the opening |
| something hidden shows as loose discs before its time | it is only scaled flat, not switched off | switch it off until the thing covering it has left |
| our film is loud where the reference is quiet | only the average loudness was matched | `tools/level.py` writes the rise and fall per second into the cues; run it before the tone fit |
| the topic film has idle white cells | no enemy, so nothing to do | the cause must be seen: germs, dirt or acid first, then the cells attack it; look for a source that the cause is true |
| the drum hits are as many as in the reference but feel wrong | they sit at our own times | `tools/strikes.py` prints the seconds: the references beat every 0.8 s (75 a minute) in the tense part only, each film with its own start; write `"beats": [first, last, gain]` in the cues, and nothing else may strike there |
| a close-up face made from the general head never matches | the general head has other proportions than the crop shows | build the close-up as its own small solid (cheek, nose wing, lips) in the units of the panel |
| a sign that turns shows an ugly edge | real rotation of a flat board | squeeze its width instead; the reference does the same |
| moving the whole picture up spoils the perspective | the camera was moved | shift the image in the projection matrix (`elements[9]`), set to a fixed value, never added per frame |
| a liquid glow burns out to white | wide streams with added light | colour by thickness: violet edge, blue middle, white only in the core |
| lower jaw becomes a V | chin solid narrower than the jaw with a wide blend | chin about two thirds of the jaw width, jaw corners as own solids at mouth height |
| short stubble looks like a field of spikes | a whole hair scaled down keeps its thickness and bend | give stubs their own small dot shape; hide the long hair below a tenth of its length |
| one part sits right in one second and wrong in another | it was moved after checking a single time | compare at two times first: if it stays while the skin moves, the camera height is wrong, not the part |
| a swelling pops up out of nothing | redness and head arrive together | redness first, the head about half a second later, both fade slowly |
| light blue water over pink tissue turns grey | pale colour mixed with the pink behind it | a deeper, more saturated blue, one bright line at the surface, a few glints |
| the next shot contradicts the last one | the liquid had drained away before the cut | check the state on both sides of every cut |
| a side face does not match although every part was moved | the parts were guessed one by one | read the outline of the reference as a list of points, turn it into scene units, and build the profile from it |
| white cells look like stars or footballs | creases came from a flat texture that meets at the poles | crumple the ball itself with folds made from the solid |
| a counter runs like a stopwatch | the number follows the clock | step it once per item that arrives |
| a grown part shows a straight seam on the face | it had its own material and its box edge lay above the skin | share the skin's material, and sink the patch slightly below the skin away from the growth |
| a nose looks like a clown's ball with two handles | tip and wings too far apart with a small blend | overlap wings and tip, blend about as wide as the wing's radius |
| nostril hairs stick out like straws | thick, spread sideways | thin, tapering, nearly parallel, hanging down; more of them |
| drum hits feel early | the cue was set before the measured time to allow for the attack | a hit with a 1 ms attack belongs exactly on the measured time |
| the heartbeat sounds like a drum | one hard hit | two soft thumps below 150 Hz, 0.2 s apart |
| the tone fits over the whole film but not in one part | one tone curve for 24 seconds | `"bands": [[from, to, low, high, dB]]` in the cues corrects a stretch of time |
| all parts were corrected and the likeness hardly rose | the whole picture sat 20-40 px off, or 6 % too large | measure place, size and light first with `tools/align.py`; shift the picture, not the parts |
| the automatic fit makes a part too large | soft surfaces score better when enlarged | after `fit_all.sh` look at one sheet; where heads or hands are too large, bring the zoom back towards 1 in `src/fit/ID.json` |
| the fit must be made again and again | parts were redrawn after it | drawing first, fit last |
| flesh over a swelling is stretched into stripes | texture coordinates move with the surface | tie the texture to the place in the world, not to the height of the mesh |
| white cells arrive from everywhere like snow | every cell has its own start | one birth point runs along the vessel; cells are born small there and climb a curve to their place (`stream` in `parts.js`) |
| a crowd of cells becomes a pile on one side | places drawn at random | deal places round the target in even steps, with a small random part |
| the skin is a grid of thick dots | few roots, each too large | three times more roots at a third of the size; long hair and stubble mixed near the border |
| a steel tool looks like grey plastic | one colour on all faces | dark flat faces, bright narrow edges (`edge` in `tools.js`) |
| fingers too brown beside pale skin | the shared finger colour | tint the finger for each film against the reference, in light and in shade |
| liquid in front turns amber wax green | blue transparency drawn over yellow | draw the wax after the liquid |
| the sound matches in total but not from second to second | one tone curve and one level curve | `tools/tiles.py`: nine octaves in every second; three rounds of mix and measure |
| quiet seconds sound empty | our sounds stand alone with nothing between | held bass louder, plucked bass weaker, gentle levelling (`"even"`, .3) |
| a film without a reference has an unbalanced sound | nothing to measure against | give `tiles.py` several references of the family; it uses their mean |
| the inside scene looks flat next to the reference though every part is right | our camera stood still; the reference turns slowly round the scene, about 11 degrees in 12 seconds | `python3 tools/tilt.py FILM` prints how far the red vessel falls from left to right each second; feed the matching turn to `camera.aim` as the last value |
| hair looks like flat ribbons | few thick strands that also catch shadows from each other | three times more strands at half the width, small spread in direction and brightness, no received shadow |
| a beard sticks out sideways | strands follow the skin normal to the side | let the normal count little sideways and full forwards, so that hair hangs and bends down |
| thin pencil lines on a wet surface | folds shade each other at a flat viewing angle | switch off cast and received shadow on that surface and make the folds shallower towards the back |
| a gel surface looks dirty | a strong height texture | weak height texture; show the pools with colour: a darker ring round a lighter middle |
| a lump under the surface looks like a ball put on top | a separate sphere | lift the surface itself there, colour the top, and draw a pale ring round it |
| a swelling is only red paint | colour without shape | push the points of the mesh out along their normals together with the redness, and let both throb |
| a plaster stands above the skin on dark legs | it follows the front edge only | behind the front edge take the larger of edge and surface |
| a nose in close-up has a notch between tip and wing | tip and wing blended too tightly | blend the tip about as wide as half its radius; one soft wing below, one nostril |
| the second heartbeat counts as a strike of its own | both hits start equally hard | second hit at half the strength, rising over 0.1 s, without noise |
| small cues turn into strikes after `tiles.py` | the level fit lifts a quiet second and the sharp sound in it | give drops, pops and plops a slower start in `SOFT` |
| a correction round takes an hour | every round drew all 720 pictures | `tools/fast.sh`: every 5th picture, with sound; judge and correct on that copy, draw all 720 once at the end |
| a checking picture shows the old state | the render failed and the old picture stayed | delete the old picture first and read the error; `node tools/render.js ID DIR 24` prints it |
| "darker than the original" was wrong | judged by eye beside another colour | read the median colour of a 40 px patch in both films before naming a difference |
| goose bumps look like glued discs in clumps | single balls on the skin | draw round dots with a smallest distance into the height texture; colour stays that of the skin |
| a face has volume but not the right one | key light from the wrong side | look first which cheek and which side of the nose is dark in the reference |
| a sick face has a flat line as a mouth | lips blended into the face | push both lips forward (.07) and make the lower one thicker |
| a box looks matt although the material shines | only the edges in one plane are round | `rbox()`: all edges round; the light band sits on the edge |
| a head of hair is a smooth carpet | strands evenly spread | clump by noise: groups with one length, one lift and one brightness |
| swelling rises smoothly and says nothing | one slow curve | let it step up on the drum hits |
| rain falls through the body | streaks end at a fixed height | search the surface height for every streak and stop there |
| the redness stays full until the swelling is gone | one value drives size and colour | colour fades about 2 s earlier than the size |
| sound breathes more than the reference (LRA 8 against 4) | octave levels fitted before the levelling step | `"ride"`: one dB value per second as the last step, written by `tiles.py`; `tools/balance.sh` runs the whole loop |
| the film hums from the first second | sub-bass everywhere | under 80 Hz only in the tense part, second 6 to 18 (`"sub"`) |

## Round 7 (two independent judges, quick copies)
| symptom | cause | cure |
|---|---|---|
| the bass is there in every second and still sounds broken | loudness was balanced per second and octave, but no note was playing there: a filter cannot raise what does not exist | measure the bass every half second; lay one held note of the own chord under the holes and across the loop (`hold` in the cues) |
| a thin line and a small ball where a hair should begin to grow | the hair was uncovered from below, so its bulb was cut in half | grow the bulb as a whole (scale it from its foot) until it is complete, only then uncover the shaft |
| a patch or film looks like a dark disc | grey colour on a see-through sheet darkens the skin | light, warm colour, .5 opacity, a thin pale rim that throws no shadow |
| an oil or paint layer fades out evenly | one opacity for the whole layer | let it break into islands (`voro` cells) that shrink from their edges |
| foam looks like crumpled plaster | fine bumps too deep | big folds stay, fine noise a fifth, the bump map carries the grain |
| a closed mouth turns into a hole or loses its line | the groove between the lips is cut deeper than the lips are thick | a groove of negative radius plus a painted dark line; the lips stay apart at the corners |
| a correction makes it worse | the judge named a direction, the amount was guessed | measure the same spot in both pictures before and after; go half way, look, go on |
| an old check picture is taken for the new one | the render failed or the file name was different | delete old pictures first, and stop when the expected file is missing |

## Round 8 (two independent judges)
| symptom | cause | cure |
|---|---|---|
| a steep wall made from a stretched grid shows regular pleats, like a curtain | too few rows across the steep part | more rows in depth (`nz: 120` in `Section`), and an outline that wavers a little |
| blue water in a pink hole turns grey | a pale see-through blue mixes with its opposite colour | deeper, purer blue (0x2f9fe6) at .5 opacity |
| fingers look like a hose | even ring folds, one flat tone | folds at .15 of their depth, a third thicker, soft light and dark blotches (`finger({ fold: .15 })`) |
| white cells or bills melt into one lump | places drawn at random | give each its own slot with a gap of at least its own width, then add a little chance |
| a streak of hair looks like a leaf | every strand ends in a long soft point at about the same place | blunt ends (last fifth only), very different lengths, black strands between them |
| a flight of things is there too early or too long | the time was read from one picture | look at six frames of the reference round the event before setting start, number and duration |
| a spot is asked to be larger and becomes one red cloud | spots touch when the radius grows | grow by a sixth, look, stop when neighbours still have skin between them |
| a judge's number leads past the goal | it was applied in full | half the step, then the same spot in both pictures side by side |
| an event that was right becomes wrong after a correction | a judge read the time from sheets 1.3 s apart; the claim was off by .5 s | a time claim counts only after a strip of the original, one frame every .13 s round the event, shows it |
| a plaster floats over the skin | only the plaster was raised | raise the skin itself (`bump`) and lay the plaster on it with a gap of .06; the hump gets lower and wider as the spot heals |
| liquid streams look like fog | the opacity faded evenly from the middle to the rim | thinner tubes, and a steep step in opacity near the rim (`smoothstep(.3, .62, f)`), so that each stream has an edge |
| bass swells and stops happen at the wrong moment although every second has the right level | one value per second is too coarse | `tools/fine.py`: four layers in every fifth of a second, applied last; after three rounds bass and low middle are within about .8 dB. The treble stays 6 to 17 dB off where our sounds hold nothing up there: that needs a new sound, not a fader |
| bumps on skin stay equally strong while the story says that they calm down | one fixed `bumpScale` | make it a function of time and measure the contrast of the same patch at three moments in both films |
| a room looks flat and cold in daylight | glow over the whole picture hides window, sky and edges | less glow, a sky with colour in the glass, one light shaft with a hard lower edge, soft dark strips on the wall beside the curtains |
| a sheet or cloth ends in mid-air | its lower edge lies inside the picture | let it run on far below the frame, and lean it the way the reference leans |
| a swollen ball melts into the nose and loses its shape | the join was blended over more than half of its radius | blend over about .7 of the smaller radius: the ball stays round, the crease goes |
| a pout looks like a beak | deep groove, dark line, wide joins | shallow groove, half the line colour, both lips nearly as wide as each other |

## Round 9 (two more independent judges)
| symptom | cause | cure |
|---|---|---|
| new stubble lies sideways like splinters | short hairs were turned along the skin normal, and perspective tips them outwards | only dots use the normal; from the first visible length on, hairs lie along their growth direction |
| a swelling shows a sharp arc across the nose | the patch that is sculpted again ended while its blend was still changing the skin | let the blend reach at least as far as the swelling's radius, and sink the patch under the skin only where the blend has ended |
| fingertips close the gap that the nails should leave | the flesh is as long as the nail | shorten the flesh under the nail (`finger({ tp: .2 })`), so that the nail stands free |
| hair ends as a solid slab | equal density along the whole streak | fewer strands, very different lengths in fine clusters, a few strands across the parting |
| things pop up in place (germs in the ear film) | only their size was animated | let every new thing travel a short way from where it comes from, slowing down as it arrives |
| a part that should be healthy draws the eye | it shakes with a large, fast movement | movement of healthy parts: small (under 8 px) and slow |

## Round 10 (corrections after two judges on the full films)
| symptom | cause | cure |
|---|---|---|
| a seam runs round a swelling | the patch that is sculpted again was made from the plain shape, the base from a squeezed one | the same deformation function for both |
| nails float over the fingertip | the nail was moved, the flesh was not | lower the nail and let it lie in the flesh (`finger({ sit: 1 })`); keep the gap between the fingers, not between nail and finger |
| a correction from the last round looks worse | it was only compared with the original, not with our own last film | keep the last round's films and compare three ways: original, last round, now |
| something is missing in one panel only (a mouth), although both share one model | `tools/align.py` had moved the camera of that panel to fit another part (the foam) | if both panels of the original show the same view, both get the same row in `src/fit/ID.json`; then correct the part, not the camera |
| a comb of fine stripes on the rim of a hole | the depth function jumps at the rim, so one row of the grid spans a cliff | make the function continuous (a funnel); more rows, less bump and other shadows did not help |
| skin looks like hammered leather | bump of 1.8 on a large, evenly lit face | .4 on smooth skin; texture belongs to pores in close-up only |
| the last picture of an act contradicts the first of the next | the action was finished before the cut | cut while it is still going on: water still in the canal, then water running out |
| water sinks through a closed skin | the level was lowered because the scene had to end | leave it full, let it run over the rim, or cut |
| an inflamed place looks pale | one wide, soft cloud of red | a narrow, strong edge beside the wound on top of the cloud |

## Round 11 (corrections after a stricter judge)
| symptom | cause | cure |
|---|---|---|
| loudness fits in every band, yet a moment sounds like nothing is happening | levels were matched, pitch was not: the reference has a tone that rises while the hair is pulled, ours held one note | `tools/pitch.py` compares the strongest tone in every fifth of a second; write a glide into `hold` as `[from, to, Hz, loudness, end Hz]`, then `fine.py` again |
| nails look like stickers | the plate lay parallel to the skin, so its square root end was visible | tilt it about .25 rad: the root sinks into the flesh, the tip stands out, and a dark copy just below gives it an edge |
| lumps of a layer hang below the skin line | the front strip was thicker where islands remain | thin the strip everywhere and raise the islands on top of the surface |
| a swelling on a surface has a pleated foot and a black rim | a dome cut off with a square root | a smooth step over the whole radius, and let it end before the front edge |
| the same film gets 7.9 from one judge and 6 from the next | judges are not calibrated against each other | compare rounds only with the same judge or by faults removed; do not report a rise that is only a change of judge |
| a shadow stands where no hair is yet | a clipping plane cuts the drawing, not the shadow | `material.clipShadows = true` beside every `clippingPlanes` |
| a hair grows out of the skin as a finished rod | only its length was animated | let it start at a third of its thickness |
| spots and stubble change in one frame | a state was switched at a time | keep the two states as numbers and fade between them over 12 to 20 frames |
| a tool clears skin it has not reached | the edge of the cleared part sat in front of the tool's body | put the edge under the middle of the tool |
| leaves look like pebbles | round flattened spheres | pointed at both ends, half the size, more of them, lighter towards the top of the tree |
| a dark smudge beside hair | the colour under the hair reached further than the hair | give the paint and the strands the same limit |
| a judge asks for more notes in the air, the pictures show the same number | the judge estimated | count in both pictures before changing anything |

## Round 12

| What was seen | Cause | Rule |
|---|---|---|
| a correction broke a neighbour: a slimmer neck left the rim of the skull hanging in the air | the change was compared with the reference only at the place that was corrected | put three pictures side by side: reference, last round, now; look at the whole panel, not only at the corrected place |
| marks stay the same although many faults were removed | new faults came in with the corrections | a round counts only when the old list is shorter **and** nothing new is broken |
| tweezers spread like a V from the closed tips | both arms turned around the tip | real tweezers are joined at the far end: the `far` value of `pose` turns the arms there, the tips open and close |
| lips look like an open slit with a jagged rim | the crease was carved out of the solid, finer than the sculpting grid | let the lips meet in a small smooth union, keep the carved line shallow and paint the dark line |
| a nose looks like a tube | the bridge was joined to the face with a small radius | about .15 between bridge and face, tip and wings share one lower edge |
| white cells moved into a neat grid | positions came from rows and columns | shift every second row, and add noise of half the spacing |
| a sound that should stop still rings for a fifth of a second | levels were interpolated from the middle of one step to the middle of the next | `sound.py` holds each step and changes within .05 s |
| a stick narrows where a finger holds it | the finger cut into the stick | move the finger away until the full width of the stick shows |
| foam looks like clay | smooth surface, small difference between lit and shaded parts | fine noise in the thickness, stronger bump, lit part at full white, shaded part about a third darker |

## Toenail film (second film made from a topic name)
| symptom | cause | cure |
|---|---|---|
| a cut piece disappears in the air | it was hidden after a fixed time while still in the picture | let the tool carry the piece out; run a jump test over all frames (a change over twice the local median that is no cut and no fast tool) |
| a piece slides through the tool that cut it | piece and tool move on their own paths | one path: the piece takes the place and turn of the jaws from the moment of the cut |
| the tool sinks into skin like into fog | only the tool moves | calculate the lower outline of the tool and keep the skin under it (`y1` in `nail.js`) |
| the inside tool is not recognised | only the biting part was drawn | draw the parts people know it by: pin, lever, bright edges |
| the good side breaks its own rule (nail shorter than the toe) | the advice was read, the picture not measured against it | write the advice as a line in the picture and compare: free edge level with the tip of the toe |
| the result shot is dead for five seconds | the result is complete in its first frame | start it half developed and close to the spot, let it grow for two seconds, bring the last sign (pus) one second later, camera pulls back |
| inside and outside look like two different places | hard cut between them | before the cut the camera moves to the exact spot, after the inside act it starts from the same spot |
| germs leave the good side by themselves | no cause was drawn | something takes them away: they sit on the free edge and leave with the clipping |
| stair pattern on smooth skin | a colour edge narrower than the mesh step, not a shadow | make colour edges at least three mesh steps wide; test by switching the shadow off once |
| a slit in the side of a cut body | end cap bulges, the front cap is straight | the bulge starts at zero on the first row |

## Toenail film, made again (the user rejected the first one)
The user: the toe is not a human foot, the film does not show how and why it happened, no proper script, no proper camera. A blind viewer agreed. Cure: `STORY.md`, a real foot (`lab/src/foot.js`), a new script with one hidden spike as the hero.
| symptom | cause | cure |
|---|---|---|
| a finished, polished film is rejected as a whole | drawing was judged for weeks, the story never | gates of `STORY.md`: script, then rough stills to a blind viewer, only then drawing |
| the viewer sees a cut and a swelling and asks why | the link in between was only in the maker's head | give the cause a body: a spike that is seen at the cut, seen moving, seen entering the skin, seen again in the wound from outside |
| the most important action is hidden | the tool lies on top of the place it cuts | tool goes back between two bites, camera swings to the side, the cut-off piece leaves with the tool |
| "the nail does not move, the skin climbs on it" | even surface, slow start | visible marks on the moving thing (cross bands), a longer way, a wall that gives way in front of the point |
| a cut shape looks like torn plastic | a deep notch, a hole and a strip in one outline | one smooth curve and one point; anything else is taken away |
| a swelling looks like a painted cone | one steep bump and an even red spot | two wide low bumps of different height, one of them where the object enters, red strongest in the groove |
| jagged line where a plate meets the skin | the skin was cut away at the plate's edge in one mesh step | begin the hollow a little outside the edge and fade it over two or three mesh steps |
| age spots instead of living skin | noise with a hard threshold | skin life comes from redness at tips, knuckles and joints, raised veins and tendons, fine creases; no spots |
| a white tip painted on every nail looks like a manicure | hard, bright, wide border | thin, creamy, soft border; only the long nail shows a wide free edge |
| crowds (germs, cells, pus) bury the cause | large items centred on the wound | items at two thirds of the size, centred below the hero object; the hero stays free until the last inside second |
| a drop on living skin floats or sinks like a bean | one rigid shape placed by hand | a thin sheet that takes its height from the skin under it every frame (`Ooze` in `nail.js`) |
| three seconds after the cut into the body nothing happens and viewers leave | each step waited for the one before | overlap the steps: the next one starts while the last still moves |
| the germs and the wound look like two separate events | germs drifted in over whole skin | everything that enters must pass through the opening the wrong act made, one behind the other; draw the opening (dark slit, torn rim) first |
| flesh moves before anything touches it | movement timed by the clock, not by contact | derive the push from the place of the pushing thing (gap, contact, dent, rest, breakthrough) |
| the picture breathes | camera near before the turn, back out during the harm | hold up to the turn, one push over about 3 s, then hold; the outside act takes over the same zoom and centre |
| the blow is not felt | jab of 25 px in 3 frames, germs still moving, no sound edge | half a second of rest, jab of about 70 px in 4 frames, flesh shakes back, sharp sound on the same frame; no louder moment later |
| an infection floats in front of the cut | loose balls over the section | paint hollow, blood and pus into the section itself, put only a few solid items inside the hollow |
| the good side only looks on | attackers never reach the weak spot | the same attack at the same moment on the same place, and it bounces off |
| a liquid on skin has a torn or saw-tooth edge | separate sheet cutting through the skin | use the skin's own triangles, finer, lifted along the normal; the lift runs through zero smoothly |
| the inside looks dull beside the references | flesh about 50 levels too dark, cells grey, vessels dark | measure the median brightness of the inside (references 204 to 208 of 255) and lift the section, fat, vessels and cells to it; leave the background alone |
| the point that causes everything is not seen | the tool covers it, and it has the colour of the skin | bring the tool from the other side, take it out within 0.6 s, hold 0.5 s on the point; make the point wider and nearly white |
| pus as film, mound or run looks like clay | complicated shape, beige | one smooth pale yellow wet drop (about #FAF0AE) that comes out of the opening and swells for a second |
| a rotation jumps when something comes to rest | angle = time times a speed that changes | never multiply the running time by a changing factor; add up, or keep the speed constant |
| a second hole opens by itself in healthy flesh | hollow drawn as its own circle that grows | one wound only: a channel that starts at the tip and lengthens with the first germ, with a soft red rim |
| the cut result pops up away from the tool | cut line and jaw line have different slopes | shape the cut from the jaw: the jaw's line is the new edge, and the left-over point begins where the jaw ends |
| the proof outside shows another place than the inside | pus and redness placed by eye | let the pus climb to the place of the outside drop before the cut; centre the redness over the hollow |
| the cause is invisible in the result | notch, swelling and pus cover it | keep a free piece of the point outside the flesh, and put the drop beside the entry, not on it |
| the hero has the colour of the flesh | nail pink on pink | in the section: ivory plate, a dark contact line below it, flesh a little darker (check lightness: hero at least 15 above the flesh) |
| the film is well drawn, but nobody sees the point | the cut plane hides the one thing that differs (nail corner goes in sideways, cut was lengthwise) | write the difference card first, choose the cut from the one number, pass the difference gate with one still |
| both panels look like two different stories (sick, healthy) | the film shows the damage, not the difference | same second, same place, same thing, one changed quantity; let the good panel have its own events |
| deforming the outline drags bone and fat along | displacement reaches too deep | let it fade out between the full radius and half of it |
| cut face looks dull beside the rest | a flat plane facing the lens gets little key light | brighten the material (about 1.85 times), do not add light |
| the outside after the cut hides the wound | camera level with the front, the swelling covers it | come back out from the same side but 20 degrees higher, a little farther away |
| the first shot and the cut face show two different nails | the cut was drawn for the outside only | compute the cut face from the outside shape at the cut plane: a slanted edge outside is a missing side inside, and growth moves it sideways |
| the turn looks like a swap of shape | six quiet seconds, then everything in 0.1 s | spread the approach over the whole time before, let the stab be small, go on slowly after it |
| liquid looks like a stone or a worm | one solid that is moved | many small balls of different size: a heap where it forms, a thin row on the way, a flat heap where it comes out |
| the viewer loses the place at the cut | the body is suddenly open | take the front off like a slice in the first half second of the inside view |
| the cut face looks like a flat diagram | one plane with a normal that always points at the viewer | give every tissue a height (bone rim up, sponge holes down, fat lobes round, skin edge raised) and compute the normals; tilt the camera to 14-17 degrees |
| the slice that opens the body looks like a ball | an invented shape | use the outside model itself, clipped at the cut plane, in the same place and scale; only then slide it away |
| liquid made of balls looks like popcorn | each ball is its own object | mesh the balls anew for each picture as one smooth union; thin where it travels, wide where it rests |
| a wound opens away from the thing that makes it | the end place was used from the start | tie the place of the wound to the moving tip |
| the stab still looks like a swap | the skin waited at its final place | let the skin give way in front of the tip, then tear and close over it |
| the danger shows only after second 6 | the growth started slowly | give the moving part most of its way in the first two seconds of the inside view, so that it nearly touches by second 5; then let it press |
| a flat sheet stands behind a dent | the skin runs back at its rest height and a raised camera lifts it into view | behind the cut the skin must fall by at least depth x tan(camera height) |
| liquid on skin looks like a seed or a coin | a finished shape was laid on the skin | take points on the living skin from where it comes out to where it runs, flatten the balls along the skin normal, mesh them as one |
| a swelling looks like a box | the skin was pushed sideways by a fixed amount | one round bulge, highest where the harm goes in, fading out over a third of the part |
| inside and outside tell different stories | the two views were drawn alone | list what stands where at the last inside picture and put the same things at the same places in the first outside picture |
| the body vanishes in one frame when the film goes inside | the outside scene is simply replaced | put the outside model into the inside scene at the same place: the part behind the cut dissolves in 0.3 s, the part in front comes towards us and leaves; no standstill before it |
| a thin layer of liquid shows ribs or beads | it was built from balls | describe it by height over the surface: thickness as a function of the way it has run, thin at both ends |
| liquid laid as a patch on a steep swelling looks like a tooth or a hole | the patch copies the slope of the coarse skin | let it gather where liquid gathers: along the groove between two parts, uneven beads that melt into each other |
| ten rounds, and the mark stands still | single repairs of a scene that already works | stop when two rounds bring the same mark; take the general lessons into the next film |
| the colour of a layer changes in one frame | a switch `t > 7.2` picks another colour | every switch between two looks is a `ss` over at least a second; also at the ends of a torn pattern (0 and 1 are not reached by the pattern itself) |
| a swelling makes the part jump when it starts | the second shape is joined with a wide soft join, so it already pushes at size zero | start it below the surface by more than the width of the join |
| water starts everywhere at once | the amount is switched on | a front falls from the source: drops and splashes show only above it (0.3 s from head to waist) |
| white foam shimmers | bump relief finer than a pixel | half the relief, and the structure as soft colour spots |
| sound over 0 dB although the mix is under it | the loudness step pushes single hits, and AAC adds to them | `limit()` in `tools/sound.py`: true peak measured at 4 times the rate, about -2 dB in the finished file |
| hair, thin edges and small relief crawl when the camera moves | one picture point per screen point, four samples are not enough for hairs | `page.html` draws every picture two times larger and makes it smaller (`SS=2`, costs about a third more time; `SS=1` for quick stills) |
| a grain texture was put on the foam against the shimmer: it looked like marble | mirrored tiles show, and the cause was elsewhere | first look at the difference of two frames with the movement taken out; it shows where the shimmer is |
| tissue looks like smooth clay although it has a relief map | a bump map only shows where the light grazes, and the cut face looks straight at the lamp | bake the light of the relief into the colour map (upper left bright, lower right dark, about 6 levels of fine contrast), then only a weak bump |
| the background is "about right" and the whole film looks different | one glow guessed by eye | measure the reference background along one row and one column, store it as a table; remember that the page takes 11 percent of the saturation away |
| a nose looks like a ball with two more balls | tip and wings joined with a narrow join leave a pinch, and a wide join to the cheek leaves a bright ring | tip and wings in one wide join, nose to cheek in a narrow one, nostril as a soft arched hole; the shade beside the bridge makes the bridge |
| a line on a body (hair part, seam) looks broken in the middle | two bends added on top of the bend that the turning camera already gives | draw it nearly straight and let the curved body and the camera bend it |
| skin irritation looks like printed dots | round spots with one fixed edge | shift each centre a little, disturb the distance with coarse noise, let a weak wide red join them |
| foam looks like plaster | no trace of what is under it | leave a quarter of the hairs, shorter, poking through the thin part |
| a tool hides the result it just made | tool and result were placed at the same height | open the result a little ahead of the tool, so that both are seen in the first picture |
| big empty cheek or wall beside the subject | the subject alone was drawn | give the empty side one real thing that belongs there (sideburn, jaw shade), not more texture |
| goose bumps, pores, grains look like noise | too many, too small, all the same | fewer and bigger (half the number, 1.4 times the size), and clear differences in size |
| white blood cells look like snowballs | smooth sphere; flat facets came nearer, but read as cut glass | a fine ball with real dents of two sizes (about 9 percent of the radius), normals taken from the same formula, and blue-grey colour in the dents (`cells()` in `kit.js`) |
| corrections by eye go round in circles | two whole sheets compared from memory | `lab/tools/cmpt.sh` puts both pictures of the same second side by side in full size, `lab/tools/region.py` gives the numbers of one box; change only what the numbers or the eye can name |

## Round 15 (corrections after two new judges on round 14)
Round-14 marks: sleep 7, nose hair 8, buying 8.5, white hair 8, pimple 7.5, shaving 7.5, shower 7.5, ear (own topic) 8. The marks do not rise by themselves when the maker finds the film better: shaving went down although it was improved.

| What was seen | Cause | What to do |
|---|---|---|
| the music sounds restless next to the family, although level and tone fit | plucked notes, a bass pulse every .4 s, a detuned pad that throbs, and stairs in the gain curve; twice as many onsets as the references | one held pad: `tune` 0, `pulse` 0, `beat` .0006, `step` .001, effects quieter (`fx` .35 to .5) and with a slow start (`swell` .08); then three rounds of `fine.py`. Check with `tools/onset.py`: 9 to 16 in the band 120-350 Hz, the references have 10 to 13. Never take over the chords of a reference |
| a shape stays wrong after several rounds of colour work | its construction is wrong | read the outline in the reference in pixels, turn it into scene units and build the solid anew (nose of the pimple film) |
| a cut edge (bone, shell, peel) looks like a tube | a raised round band | a flat ribbon with its own colours that takes the normals of the skin below it |
| a hard seam on the skin | the shadow of a neighbour | switch the neighbour's shadow off first, then judge the shape |
| a shadow that has to lie at an exact place looks striped | several transparent painted layers | an invisible flat copy of the object just in front of the wall, pressed along the direction of the light: it melts into the real shadows |
| foam has line grain like cloth or paper | bump map and the shadow the surface throws on itself | paint a porous grain into the colour, weak bump, no shadow on itself; few large diagonal folds and a lip that hangs over |
| chrome looks like grey plastic | a metal colour has nothing to reflect | a small drawn surroundings picture with light and dark bands |
| a closed mouth looks open | the line ends inside the lips, the lower lip is a lens, and small caps show as ripples | the line is flat in the middle, falls at the ends and runs out past the corners (1.3 times the lip); lower lip a bar with a flat lower edge; 50 or more steps along the lip |
| tree crowns look like cut paper | flat leaves, too many, light | thick lumps with flat faces, half the number, a crown with gaps where the sky shows |
| a line pattern on cloth looks like corduroy | one direction only | two crossed waves and a third slanted one, about 4 percent of contrast; nearly nothing on white cloth in full light |
| helpers do not know where they come from | cells came in at the edge of the picture | they leave the vessel in groups of four, one behind the other |

## Scenario files (2026-12-28)
- The user asked that the whole method stands ready: how the scenario comes about, how the film is made, everything by script. Answer: `SCENARIO.md`, `lab/tools/scenario.py`, `lab/tools/make.sh`, `lab/src/play.js`. First film made this way: `blister`, from empty file to rough sheet without drawing code.
- Rough film first, stranger second, drawing last. A blind viewer read the first rough sheet of `blister` correctly (heel 90 of 100, right cause, one guess) before any detail was drawn. The first toenail film had no such step and failed.
- What the stranger named was cheap to cure in the file: liquid with the colour of pus is read as pus (each liquid its own colour: blue water or blister liquid, yellow pus); drops that rise must also fall; a stiff copy of the bump in the air is not a plaster (flat in the air, bent only when it touches); a ball stuck in a wound looks like popcorn (paint the wound, raise it a little); germs on a plaster leave with it, they do not vanish; no hairs on heel or palm.
- `scenario.py check` found two holes of two to three seconds in which nothing new happened. The eye had passed over them.
- Sources: the pages of `blister` were opened only after the film existed. One of three did not say what was noted (the roof as bandage was meant for a drained blister), and nothing yet supported that the body takes the liquid back, which the film draws. Two more pages closed the gap. Open each page before the stage is written.
- Money stories run from a file too now (`p_ledger`). The mower film was taken apart into numbers, signs and one thing in the yard; the same pictures as before came out (compared at four moments), then a coffee ledger from other numbers in one go. Making a finished film into a file with values is the cheapest way to a new pattern. First fault: the thing stood in front of the last sign, so it leaves before.

## Round 16 (corrections after two new judges on round 15)
Round-15 marks: sleep 7.5, nose hair 8, buying 8.5, white hair 8, pimple 7.5, shaving 8, shower 7, ear (own topic) 8.5, blister (own topic, from a file) 7.

| What was seen | Cause | What to do |
|---|---|---|
| the camera pumps: it slows down and speeds up at every key | `keys` eases in and out of each key | `glide(t, t0,v0, ...)` (`kit.js`) for every camera: one smooth line through all keys, still only at the ends of a rise. `keys` stays for things that really stop. Measure with `tools/camtrack.py` |
| the music sounds thin or stops for a moment | one layer (chords, high notes) drops out for half a second to three seconds, while loudness and tone balance of the whole film fit | `tools/holes.py REF NEW CUES`: lists the holes and writes `fill`; `sound.py` raises only the holes, with held chords and small bells of its own. 190 holes in seven films became 2 |
| what lies on a swollen place is buried | the path was taken from the healthy surface | move the path by the same formula as the swelling |
| a trickle made of balls looks like a corn cob | balls in a row | one tube with uneven thickness that grows (`setDrawRange`), and one bead at its end |
| foam reads as grey cloth with a hard lower slab | upper and lower part have two very different tones, strong speckle | one woolly white mass: upper part only 5 to 25 percent darker, a soft border at the sides, three or four large diagonal folds, few hairs in it |
| the hairline curves the wrong way | several bends added up after single corrections | measure where the line crosses the left edge, the middle and the right edge of the picture, then set one bend |
| a nail looks painted on | same normals as the finger | crisp rounded base, clean half-moon, thin cuticle (`finger({ crisp: 1 })`) |
| pus comes out as a cloud | all balls at once | first a narrow column, then large balls beside the neck, then piles |
| a bump under a plaster pokes through it | the height was read at the resting place of the plaster | read the height at the moved place, at the same second |
| a thing that bends is missing, only its shadow is there | three.js hides a mesh by its first shape (frustum culling); film workers start at different seconds, so the stills are right and the film is wrong | `frustumCulled = false` on every mesh whose corners move; read `last-vs-first` of `loop_check.py` after the full film |

## Round 17 (corrections after two new judges on round 16)
Round-16 marks: sleep 7.5, nose hair 8, buying 8.5, white hair 8, pimple 7.5, shaving 8, shower 8, ear (own topic) 8.5, blister (own topic, from a file) 7. Only the shower film rose, by one point: the two rounds before were spent on many small things. From now on the largest visible difference first, checked with ours above and the reference below at the same second.

| What was seen | Cause | What to do |
|---|---|---|
| liquid from a wound looks like floating beads | round balls, slow fall, no contact with the skin | drops stretched along their way, fall in .3 to .5 s, then a flat wet spot on the skin (`jet`), outside a wet trace (`trickle`) |
| liquid in a room under the skin looks like a grey stone | flat floor, one tone | curved floor, a bright waterline, a dark line at the floor, three white glints that move with the level |
| new skin looks like a string of beads | cells drawn as balls in a row | one tongue of skin from each edge, thick at the edge, thin at its front, with a fine cell pattern as bump |
| a heel looks like a balloon | the free body mesh has no bones or tendons | `relief`: tendon as a ridge with a groove beside it, ankle bone, two creases, and a shadow on the background |
| things float over the cut | they were put in front of the cut face (z over 0), where there is no skin | whatever lies on the skin gets z below 0 |
| a tool comes from nowhere | no hand | two fingertips on it (`hold`) |
| water in a cut is a flat colour | same surface again, a hair higher | give the film a height that is round at its rim, a darker rim line and a white strip inside it |
| rain looks like glass rods | hard capsules | soft streaks, 1.2 to 1.5 times wider, only a tenth of them hard |
| flakes look like petals | curved and cream | flat, five corners, nearly white, 40 percent smaller, more of them |
| wet skin shines in large patches | bump too coarse | finer and stronger bump under the same gloss: the light breaks into small points |
| tree leaves look like pebbles | lumps with many faces | flat pointed eight-face leaves, a third fewer, sky between them |
| a hiss or a click that the reference does not have | the levels were only lifted, never cut | `tools/trim.py REF NEW CUES`: half seconds and layers that are more than 7 dB too loud get a cut |
| an act twice in one film got the other one's colour | a script changed "all acts of this kind" | name the act by kind and time, look at the stills once more after every script |

## Round 18 (after two new judges and the first mixing exam)
Round-17 marks: sleep 7, nose hair 7.5, buying 9, white hair 8.5, pimple 8, shaving 8, shower 8.5, ear (own topic) 8.5, blister (own topic, from a file) 7.5.

**Mixing exam** (`lab/tools/blind.py`): single pictures of the original and of ours in one folder, mixed; a judge who knows nothing sorts them. 28 of 28 were sorted right. A mark of 8 to 9 beside the original does not mean that nobody can tell. The exam names what gives a copy away; these were general causes in the engine, not faults of one film. Mend the engine first, the film after it.

| What gave it away | Cause | What to do |
|---|---|---|
| shadows with the same edge everywhere | plain shadow filter | the engine now widens the edge with the distance between the thing and the surface (`lights`, `lamp`: .06 on skin, .035 for a sunny street). A hair near the skin throws a clear shadow, a nose a soft one |
| skin like smooth plastic | bump only in the finest grain | the light on skin breaks in patches of a finger's width: medium and large waves in `skinBump`, little fine grain |
| top layer of the cut looks like paper with smeared marks | short grey strokes, thin dark lines | long fine fibres along the folds, and one fold over the next as a wide soft shadow with one sharp side; a crumbly warm cream rim below it, then a brown band, then pink |
| pink tissue too dark | dark creases only | base lighter; most of the relief as small bright flecks, in patches |
| hair as dull clay | rough, no reflections | `hairMat`: dark, glossy, window light in patches on the locks, a cool rim; the locks run from the crown to the edge |
| brain folds like contour lines on a map | sine of a strongly bent phase | cells (`voro`) with bent borders: broad puffy lobes, narrow creases, each crease with its own depth |
| swollen nostril: a disc of grey with a few stubs | colour painted where the old opening was, hairs hidden one by one | paint with the solid that really cuts the opening; move the tuft as one group with it |
| nose from the side: one lump with a hole | nostril cut into a full shape | build the parts that make the opening: side lobe, middle bar, floor between them; the hole is what stays free |
| pus as a star or a stone | strong lumps on a ball | a flat pool (`lump` .1), pale yellow, painted wound under it with a raised rim |

**How to compare a part:** cut the same window out of both at the same second, side by side, scaled up. Move parts by the pixels that are missing (pixels divided by pixels per unit). Four looks were enough for a nose that nine rounds of marks had not mended.

More from the same round, found by cutting a 400-pixel window out of both films:

| What was seen | Cause | What to do |
|---|---|---|
| fat cells look printed | lines drawn into the bump too, cells without grain | soft brown lines only in the colour; the relief is the same tissue grain that the pink part has |
| pink tissue looks flat next to the original | bump too weak under a coloured map | `bumpScale` 3.4 in the cut |
| hair in the cut is a smooth rubber tube | grooves only along the hair, 14 sides | short uneven grain, 24 sides, a small sharp highlight on the bulb |
| rumble below 76 Hz that nobody asked for, 15 to 30 dB over the original | the limiter and the moving levels make new low tones out of clean ones | `tools/trim.py REF NEW CUES --low`; the mixer makes these cuts last, after the limiter |

## Round 19 (after two new judges and the second mixing exam on round 18)
Round-18 marks: sleep 7, nose hair 7, buying 8, white hair 7.5, pimple 6.5, shaving 6.5, shower 7.5, ear (own topic) 7.5, blister (own topic, from a file) 6.5. New judges, stricter than the last ones. Mixing exam: 28 of 28 pictures sorted right, so a trained eye still tells every rebuild from its original (50 percent would mean nobody can tell). Seen alone each film was taken for one of the same series.
Signs that gave the copies away, strongest first: words on signs, hair as thick separate pieces, skin like airbrushed plastic, faces and noses (tip as a ball, thin nostril wing), the cream top layer too smooth and too thin, particles all alike and heaped, props without small parts, everything too clean.
The same fault in several films: chord notes vanish at 17 to 19 s between 500 and 2000 Hz (6 to 25 dB too quiet); shadows on skin brown where the originals are cool grey.

### Own topic from one sentence: scratching the skin (`scratch`)
| What was seen | Cause | What to do |
|---|---|---|
| nobody could know why the arm itches | the bite was covered by the hand in the first picture | show the cause where the loop closes: a mosquito lands, stings and leaves at 20 to 22.5 s, then the hand comes back |
| the wound looked as if it healed under the mosquito | two events at once | one thing is over (clean skin for at least .3 s) before the next begins |
| fingers end in the air | the finger solid is cut at 8.6 of its own units | `len` 13 to 18, so that they leave the picture |
| fine lines on the skin look like screws | the net of points is coarser than the line, and the line was pushed into the surface | `rings` 4 and `crop`, lines mostly as colour |
| pus like a potato or an egg | a round lump in front of the cut | a low pool inside the wound (z -.28, flat) |
| the lower film is empty after 13 s | nothing left to tell | the same germs fall on the bare, closed skin and find no way in: the message once more |
| a claim that sounds sure rests on mice | one study told by two news pages | count studies, not pages; name mice in the notes, draw only what health services say of people |

First version of `scratch`: 6.5 of 10 from a judge who had not seen the work (story 7.5, camera 8, skin 5.5). What the second version changed:

| What was seen | Cause | What to do |
|---|---|---|
| arm like smooth plastic | body colours one step too light and too even | base tone of the references (about 200, 155, 130), brown and pink patches of a finger's width, light from one side (`Body`, for every film) |
| scratching fingers like three tubes | single fingers without a hand | a whole hand: four fingers of different length and bend, knuckles, back of the hand (`claw`) |
| three strokes, but the notch looks the same after each | the surface was pushed down and all layers went down with it | what is taken away must be missing in the layers: `scrape` repaints them, each stroke deeper and narrower than the one before |
| the finger slides over the skin | no contact | `swell` with a moving x and a negative h under the fingertip, only while it presses |
| the most important stroke is the quietest | the sound list knew only the acts that scrape, not the one that breaks through | check that the turn is the loudest effect; add it by hand in `sound` |
| the ice lies on a cloth, the text says wrapped | text and picture made apart | read the tip aloud while looking at the picture |
| still 20 dB too quiet after the effect was added by hand | the tone course of another film (`tiles`, second by second) was laid over this one | measure the finished film, not the list; `scenario.py cues` now takes only the balance of the tones, not their course in time |

Second version of `scratch`: 7 of 10 from a new judge (colour and camera 8, story 7.5, drawing 6.5, materials 6, sound 6.5). Third version:

| What was seen | Cause | What to do |
|---|---|---|
| ice lay on the cloth outside, under a plastic dome inside | two different objects for one thing | the same bundle in both places; inside, the section also cuts the cloth open, so the wrapping is seen (`pack`, `ice`) |
| pus and blood hang in the hole like a potato | a ball placed in an opening | a fluid takes the shape of its vessel: `pool` |
| pale rectangle round the cut | the new layer colour was painted over the redness | lay on only the difference between the two layers |
| flat red discs in the air | splashes that land where there is no ground | `jet` with `splat: 0` next to an opening |
| scratches ribbed like a zip | fine lines painted into the corners of a coarse mesh | broad soft redness in the mesh, the fine line as a thin ribbon of its own |
| the first picture does not show the problem | the tool already covers it at second 0 | at second 0 the bite is free and the tool is on its way; the loop ends the same way |
| nerve ran through a hair root | nobody looked where the line ends | follow every line to its end |
| effects drown | everything sounded all the time | what only accompanies is played at .3 (`quiet` in the scenario); between effects it is nearly still |

Third version of `scratch`: 6.5 of 10 from a third judge (each judge sees the film for the first time, so the marks swing by about half a point; the faults count more than the mark). Fourth version:

| What was seen | Cause | What to do |
|---|---|---|
| a bare ice cube looks out of the cloth and lies on the skin | shown so that one sees it is ice; it showed the very thing the tip warns of | nothing in the picture may contradict the tip: closed cloth, the cubes only as bumps with cold blue damp patches (`pack`) |
| deep cuts outside at 2.4 s, whole skin inside at 2.7 s | the end was already shown at the beginning | before the cut only what is true at the start of the inside act: light, pink scratches (`scratch` with raw, opacity); the deep ones come at 16.6 s |
| fingers like stacked rings with loose ends at the knuckle | finished single fingers pushed into a hand | skin of fingers and hand modelled as one piece, only the nails added, a roll of skin over the root of each nail (`claw`) |
| the turn is hidden | the finger stood in front of the tear | finger gone .2 s after the tear, drops above the skin line |
| tones never stop | the held notes (`fill`) of the ear film were still in every scenario film | only the lowest layer is kept |
| germs rain on the ice | suggests that the ice keeps germs away | few there; the many land on the closed skin afterwards, that is the point |

Fourth version of `scratch`: 7 of 10 from a fourth judge. Fifth version:

| What was seen | Cause | What to do |
|---|---|---|
| the result at 16.6 s stands still | sore, redness and pus were all there on the first frame after the cut | the result happens on screen: start from the light scratches, then the lines open, the sore rises, pus comes last (about 1.8 s); camera swings 22 degrees in the same time |
| the scratching hand is a stamp | one pose for three strokes | `open` of the `claw` tool curls the fingers one after another during each stroke |
| the ice looks like a plastic tub | thin stiff shell with air round the cubes | thicker cloth close to the cubes, uneven folds, `sag`: it settles when it lands |
| germs fall out of the air on the good side | put there to show the difference | they lie on the skin from the start and stay there; the difference is closed skin, not the ice |
| blood jumps like hard seeds | only a jet | fewer drops, the pool wells up over the rim (`dome`) |
| hairs in clumps with bald places | random positions | evenly spread sequence with random length and angle (`fuzz`) |
| sounds of cells, germs and pus too faint after the turn | every accompanying sound was lowered by the same factor | after the turn these are raised by half instead of lowered (`scenario.py cues`) |

Fifth version of `scratch`: 7 of 10 from a fifth judge. Sixth version:

| What was seen | Cause | What to do |
|---|---|---|
| blood a hard plug, pus breaks through it with a torn edge | two opaque fluids cut through each other | one see-through fluid that changes colour from the middle outwards (`pool` with to, mix, dome as times), level with the skin; the germs are seen inside it |
| the hand hovers | no contact | under each nail the skin gives way and lies in shadow (built into the `claw` tool) |
| two loose fingers hold the ice, a whole hand scratches above | two different ways of drawing a hand in one picture | the same hand in both panels (`pack`, hand = size) |
| ragged white seams between the fingers | each point of the skin followed only the nearest finger | the pull is shared between neighbouring fingers |
| hair ends in a straight line, bald oval where the bite will be | hard limits | hair gets thinner and shorter towards the edge, bald only at the bite itself |
| the hush before the loop: -36 dB in version 4 (hole), -19 dB in version 5 (none) | judged by ear words, not by the references | measured in six references at 21.0 to 21.5 s: -27 to -29 dB; aim at that |
| nerve completely dark at the end of the good side | looks like a cure; the tip only promises less swelling | a faint glow stays |
| pus stayed brown in the film though single pictures were right | the colours were computed for every frame but not sent to the drawing (`needsUpdate`); single pictures are drawn fresh and hide such faults | after a new act changes something over time, look at frames out of the finished film, not only at stills |

Sixth version of `scratch`: 7.3 of 10 from a sixth judge. Seventh version:

| What was seen | Cause | What to do |
|---|---|---|
| arm flat, hand floats | a second lamp without shadow filled every shadow | `outside`: key 3.0 (lamp with shadow), soft .6 (lamp without); hand, pack and mosquito now throw clear shadows |
| the result is small | 50 of 720 pixels | camera closer (1.95), crater and swelling bigger, wet shine; the scratch lines are drawn before the pus |
| pack looks like plastic film | blue shone through strongly | cloth nearly opaque, only a hint of cold blue, dents under the finger tips |
| germs poke through the cloth | they lay under it | `germs` under [from, to, half width]: hidden while covered, there again when it lifts |
| germs only on the good side | the bad side showed them only on the nail | the same germs on the skin in both panels |
| nails stuck on, their root like a wire | a separate roll of skin | the fold is part of the finger's own shape |
| sound after the turn first too soft, then 7 dB too loud | the germs began before the time limit of the rule; then the factor was guessed | measure 800 to 2500 Hz per half second against two references after each change (theirs: about -30 to -37 dB) |

Seventh version of `scratch`: 7.4 of 10 from a seventh judge. Eighth version:

| What was seen | Cause | What to do |
|---|---|---|
| the hand reads as toes when only the tips are in the picture | first joint 3.5 half widths behind the tip, the back of the hand right after it | measured proportions of a finger: nail root at 2.1, last joint at 3.1, middle joint at 6, knuckle at 10 to 11 half widths (`claw`); the middle joint is the highest point |
| after the cut the injury starts again from nothing, for half a second the good side looks worse | everything began at zero to show it growing | the red, swollen, open bite is there on the first frame, only the pus and the depth grow; the good spot starts paler |
| deep line runs over the rim of the sore | drawn straight through | lines stop at the rim, stubs shorter than half a line are left out |
| germs in the middle only on the good side | hidden from the start on the bad side | same germs until the first scrape |
| all scrapes sound alike | one noise for seven strokes | each stroke gets its own pitch and rate (`scenario.py cues`) |

Eighth version of `scratch`: 7.3 of 10 from an eighth judge. The marks 7, 7, 7.3, 7.4, 7.3 stand still: small changes to the same shapes no longer raise them, the way of drawing had to change. Ninth version:

| What was seen | Cause | What to do |
|---|---|---|
| ragged brown edge round the nails | the skin net has cells of .056, the edge of the nail is finer than that | make the finger ends a second time with cells of .019 and let the coarse skin sink away below them (`join`, `under` in `claw`) |
| nails look like stuck-on plates | no reflection, the light comes from the wrong side | paint a window of light and a thin second streak into the colour of the nail; no shadow received |
| pack looks like foil | sharp folds, fine grid that flickers | soft folds, no grid, blue woven stripes of a kitchen towel |
| blood and pus as a wedge with black edges | the surface ran on into the furrows behind and had a skirt of folded triangles | points outside the pocket are drawn together onto its rim, dome as a circle seen from the side and from above |
| scratches like arrow-heads | width follows a strong noise, hard sides | width nearly even, both ends taper, sides fade to nothing (colour with a fourth value) |
| pus outside like a sticker | flat disc cut by the walls of the hole | smaller than the hole, domed, stands on the red, spots of a second colour (`soft`) |
| the break at 9.2 s is given away at 6.6 s | the groove was deep and dark after the first scrapes | shallow and pale until 9.2 s, then deep with a real burst of blood |
| shadow of the pack before the pack | it came from high up and far away | shorter, lower way in |

Ninth version of `scratch`: 7.4 of 10 from a ninth judge (story 8, sound 8, drawing 6.5). Tenth version, after laying the frames beside v5 and v2 again:

| What was seen | Cause | What to do |
|---|---|---|
| wooden, old hand | every joint, crease and tendon was modelled as its own strong form | the references use simple soft forms: one tube per finger, joints as slight swellings, creases a third as deep, no ridge of knuckles, the same skin colour as the limb it touches |
| sore looks like a pearl in a socket | hole with a ball in it | as in v5: one big red swelling, an uneven dark crust on it, pus on the crust, a few small yellow spots round it, no hole; flat things follow the curve of the skin (`drape`) |
| the last part before the cut stands still | all cells had arrived at 13.4 s | second group of cells closes in on the germs until 15.9 s, the swelling grows until the cut |
| cloth in the cut is another cloth than outside | plain grey, stiff | same white towel with blue stripes, steep sides that touch the ice, thinner layer below |
| tear seen too briefly, blood like beans | nail gone after .15 s, small drops | nail stays near the tear for half a second, fluid wells up at once, fewer and larger drops |
| line like a seam where a fine patch meets a coarse skin | both surfaces lie in the same place | let the patch dip under the coarse skin at its rim, and let the coarse skin sink away only well inside the patch |

Tenth version of `scratch`: 7.3 of 10 from a tenth judge. Eleventh version:

| What was seen | Cause | What to do |
|---|---|---|
| four fingers are one block with knuckles | a whole hand was modelled in a picture that has room for fingertips only | as in v5: few, large, long fingers that stand apart and leave the picture before the knuckles come (`claw` now three) |
| joints like knobs | every joined form swells at the seam by itself, and an extra form for the joint lay on top | no extra form at the joint, small rounding (.16 to .26) |
| hole in a finger | the box in which the form is sampled ended below its highest point | box 1.5 times as high as the finger is thick |
| pus like a cork | hard lower end | the lower end fades into the tissue, germs and cells stand round the wound and not round the nerve, the nerve grows dim |
| pack lands and flies off alone | the hand was only in the outside picture | a finger presses it down and lifts it in the cut too |
| sore shrinks to a dot | its size went to 0 | it fades (`fade`) at full size |

Eleventh version of `scratch`: **7.7 of 10** from an eleventh judge, the best so far (drawing 7.3, camera 8.4, story 8.2, sound 8.2). What moved it was not polish but giving up a form: the whole hand for three fingers. Twelfth version:

| What was seen | Cause | What to do |
|---|---|---|
| fingers dull and darker than the arm | measured: 185, 143, 120 against 252, 201, 169 in v5 | lighter base colour and some light of their own; measure the colour of a part against the same part in the reference before calling it right |
| fingers hover, no pressure | dent of .1, tips .04 above the skin, bite stands still | tips on the skin, dent twice as deep with a rim, the bite and its redness are pulled along with each stroke (`x`, `y` of `bump`, `red`, `paint` take keys) |
| hairs across the open wound | free radius smaller than the sore | `free` .36 |
| pus floats like a pebble | wide thin rim that looks out of focus, stood above the crust | firmer rim (`rim` .3), flat, in the crust; crust without gloss (`dull`) |
| wound in the cut like an egg in a cup | high dome, see-through | dome .1, nearly opaque |
| cloth is not read as ice | cubes only seen in the cut | two cubes look out from under the fold of the towel (`cubes` of `pack`), with cloth between ice and skin |
| the groove hardly gets deeper | three steps of the same depth | .13, .17, .2, still pale |

Twelfth version of `scratch`: 7 of 10 from a twelfth judge (drawing 6.5, sound 6). Lower than the eleventh although every listed fault was repaired: judges differ by about half a mark, and the small repairs left the largest thing in the picture, the arm, as it was. **Look at the biggest surface first.** Thirteenth version:

| What was seen | Cause | What to do |
|---|---|---|
| arm like a clay tube, mitten hand | tendons of .012 (cannot be seen), even light, no fine grain | tendons .03, wrist creases (`relief` with `lines`), less sky light and a stronger side light, `poreBump` |
| thumb without a nail | the nail was painted on the side that faces the camera, but on this thumb it looks upwards | read the position from the mesh (normals), nail with `face: 'y'` |
| pattern of the skin drawn out on the upper side | texture coordinates left out the depth there | one formula that runs round the limb without a branch |
| hairs like pencil marks | straight, equal, see-through sticks in random directions; smaller towards the rim | curved, tapered, one direction that turns slowly; fewer towards the rim instead of smaller |
| the skin tears after the nail has gone by | the hole opened over .4 s | open within .1 s behind the tip, blood at once |
| bare ice lies on the cloth | cubes stood on top | the cubes lie under the fold, it rises over them, half of each looks out |
| sore like popcorn in a hole | wide soft rims, dark middle | crust flat with a clear edge as in v5, one smooth head on it |
| music pumps under the drum | drum with sound up to 450 Hz, bed pushed down by every effect; measured 3.7 dB from one tenth of a second to the next at 100 to 300 Hz, references .7 to 1 | drum only under 100 Hz (`dark`), `duck` .1, `steady` holds the layer: 1.1 |
| holes in the middle of the sound | 300 to 1000 Hz fell to -69 dB, references never below -45 | `fill` for that layer |
| chirps without a pause | small sounds of germs, cells and drops 12 dB louder than in the references | rate 4 to 5 a second, a third of the loudness |

Thirteenth version of `scratch`: 7.2 of 10 from a thirteenth judge. Marks so far: 6.5, 7, 6.5, 7, 7, 7.3, 7.4, 7.3, 7.4, 7.3, 7.7, 7, 7.2. Every judge is new and strict, so single marks swing by half a point. **After every "small" change play the seconds it touches frame by frame**: the worst fault was new, made by the repair of a shadow. Fourteenth version:

| What was seen | Cause | What to do |
|---|---|---|
| the mosquito is gone from one frame to the next | hidden early so that its shadow would not stay behind | the insect flies out of the picture, only its shadow is switched off |
| ice lies bare in front of the fold | only the upper edge of the cloth covered it | a second fold covers the lower half, the ice looks out of the slit between them |
| blood like petals | 20 single see-through drops | the pool itself wells up to a dome over the rim (`dome` .24, `opacity` 1), five small drops |
| skin like leather, grey patch below the wrist | grain and net too strong, a bone bump of .09 threw a shadow | grain .5, net .05, bump .04 and wider |
| fingers slide as one block, grey | one path, curl too weak, base colour | the hand turns 5 degrees with each stroke, middle joints rise by .75, warmer colour |
| germs hang in front of the cut | straight way from the skin to the tissue | `via` through the opening |
| bald spot before the mosquito lands | hairs were kept away from the bite all the time | `free` takes keys |
| no breath before the hit | bass runs through | `still`: bass 14 dB down for half a second before the turning point; `even` .25 leaves more difference between loud and quiet |

Fourteenth version of `scratch`: 7.6 of 10 from a fourteenth judge (story 8.5). Fifteenth version:

| What was seen | Cause | What to do |
|---|---|---|
| the sore is a stuck-on blob, the arm does not swell | seen from straight above a swelling has no outline; four rounds of work on its colour did not help | **turn the camera, not the material**: `elev` -13 for the result, so the swelling stands in the outline of the arm; wet red crust, pus as a small dome |
| the mosquito does not bite | from above its sting points away from the viewer | `elev` -32 while it sits: profile, sting in the skin; 1.4 times as large |
| sore fades like a ghost | only the opacity changed | swelling and sore go down first, the rest fades |
| blood turns into pus like a change of paint | one body, one colour that changes | second body of pus that rises from below in front of the blood |
| arm small and dark, half of the picture empty | zoom 1.2 to 1.95 | zoom 1.5 to 2.15, more light |
| hiss between the effects | noise of the effects above 1.7 kHz | `gate`; whooshes at the cuts less than half as loud |
| nothing to hear while the cells arrive | small sounds taken down all together | thirteen single ticks, .27 s apart, very soft |

Fifteenth version of `scratch`: 7.9 of 10 from a fifteenth judge, the best so far. Turning the camera gave more than all work on the colours. Sixteenth version:

| What was seen | Cause | What to do |
|---|---|---|
| pus breaks through the blood with a sawtooth edge, a beige plate shows 1.5 s too early | two bodies in the same hole cut each other | one body, two colours: `pool` with `to` and `rise` (the second colour climbs from below, soft edge, spots, stained rim) |
| the sore lies on the skin like a sweet | only a hill below it | a small `bump` with negative height in the middle of the hill: a crater, the crust lies in it, two tiny crusts beside it |
| hairs look pasted on | all directions, dark, thick | less scatter in angle, lighter brown, thinner tip, ragged border |
| boxy shadow of the hand at the wrist | light too much from the side | light more from the front, shadows get shorter |
| thick rolls behind the nails, the same streak on each nail | folds .08 thick, one copy | folds .045, each nail its own window of light |
| the pack rises on one fingertip | one finger that only pushes | two fingers from above, the second one with `flip`: they pinch |
| lowest octave too strong | | `low` -4 dB; a soft wet sound while the pus rises |

Sixteenth version of `scratch`: 7.8 of 10 from a sixteenth judge (v15 had 7.9: the same within the spread of the judges). Seventeenth version:

| What was seen | Cause | What to do |
|---|---|---|
| the nail floats in front of the skin it scrapes | `z` .45, and its path is longer than the groove | `z` .12, path ends where the groove ends |
| pus like a pebble, for the fifth time | a body with its own hard outline laid on the skin | paint the wound into the skin (`paint`, `red`, a wide `scratch` line), one low dome of pus whose rim takes the colour of the flesh (`edge`), lifted a little (`z` .03) or the coloured rim is buried |
| the sore does not lie in the scratch line | the line was cut off at the sore and too pale | one dark tear runs under the pus along the middle line |
| mosquito with a hook for a mouth, legs in the air | thick curved tube, feet too far out | thin straight needle, feet nearer and lower, a small dent in the skin |
| germs gone for half a second at the hit | the blood covered the old ones before the new ones came | the swarm starts at 8.9 s from the nail |
| blue side stands still from 6 to 12 s | only slow changes | `tint` with `wave`: rings of cold run down from the pack; the swelling goes down further |
| cold quiets the itch nerve: no source | | looked up: CDC says an ice pack reduces swelling and itching; source and caption added |
| almost no bright sounds while the cells arrive | ticks of .02 s are too short to be heard under the drum | 13 small `pop` notes, uneven in time, -40 dB like the references |

Seventeenth version of `scratch`: 8.0 of 10 from a seventeenth judge, the best so far. Eighteenth version:

| What was seen | Cause | What to do |
|---|---|---|
| nobody finds the sting among legs and feelers | same black, same thickness, same angle | the part the story needs gets its own colour (pale brown), is twice as thick, and the legs keep away from it; its tip stands where the bump will rise |
| opening scratches 12 dB too soft, cut whoosh 10 dB too soft | effects were set by feeling | measure 1.2 to 8 kHz in steps of .2 s beside the reference: strokes -14 to -18 dB, whoosh at the cut -15 to -16; the bed ducks .3 under them |
| the cold pack lands without a sound | the thud sat at the last key instead of the landing | the cue is taken from the lowest point of the path, `smack` plus `thud` |
| pus like an egg, sixth time | one big light body in the middle | look at the reference again: v5 at 17.5 s has a dark, flat, broken crust in the middle and five or six small heads of pus round it, each on its own small bump. Several flat pieces that overlap read as crust, one body reads as a bean |
| white cells like marbles with grey patches | patches drawn into the colour, smooth outline | relief in three sizes, outline a little uneven, shadows cool lilac grey, nothing drawn |
| pus inside is an ochre block | colour too dark for the light in there | nearly white `to` colour, it climbs for 2.9 s |
| left finger hovers | the arm falls away under it | `roll` on the hand, path .06 deeper |
| little blue balls beside the pack say nothing | decoration | gone; the rings of cold are stronger |

Eighteenth version of `scratch`: 7.9 of 10 from an eighteenth judge (v15 7.9, v17 8.0: small repairs no longer move the mark; what is drawn wrongly from the ground up has to be drawn again). Nineteenth version, every point first laid beside the reference picture:

| What was seen | Cause | What to do |
|---|---|---|
| fingers on the pack look like two legs | both came straight down, nails on the outer edge | v5 at 5 s: they come in from the upper corners (`deg` 122, the second one `flip`), the broad nail looks at the viewer (`face` 2.2), the tips point down and inwards |
| crust like beans, dates, beads (seven versions) | a crust was always a squeezed ball | own act `scab`: a thin sheet that takes its height from the skin point by point, ragged outline, knobbly, dark in the hollows. It lies along the scratch |
| heads of pus like a necklace | a ring at one distance | five of different size, far apart, each with its own bump and red |
| bare arm reads as a heel | camera low and near, no thumb in the picture | `elev` -16 instead of -32, zoom 1.3: thumb, wrist and arm always in the picture |
| sting hidden under the head, then a plank | it went straight down | long, thin, pale, forwards and down; its shadow meets it at the tip; the animal stands further back so that the tip is where the bump rises |
| scratch marks airbrushed | the paint round the line was wider than the line | `welt` .035 (was .06), core darker |
| everything piles up in the middle third | white cells in a tight ring | ring 1.0 to 1.75, fewer in front, three quarters of the germs go |
| cold makes the nerve quite dark | says more than the caption | some sparks return after the pack is gone |
| emergency signs only in the scenario | | now in the caption, checked on the NHS page |

Nineteenth version: 7.3 of 10 from a nineteenth judge. The seven latest marks for nearly the same film lie between 7.2 and 8.0: one judge alone is worth about half a mark up or down, so a single mark does not tell whether a version is better. From now on two versions are shown to the same judge without saying which is newer. Twentieth version:

| What was seen | Cause | What to do |
|---|---|---|
| pus like a cork or tooth (ten versions) | a dome that fills the hole | v2, v5, v6 all do the same: a flat, smooth, dark yellow disc, wider than the hole, on top of the raised skin. Own act `cap` |
| crust like a leech on the skin | twice as thick as it should be, shiny, light brown | `scab` h .012, matt, dark red brown; the scratch line ends under it |
| toy mosquito, wings flicker | one wing that jumps between two places at 30 frames a second; plain balls | a beating wing is a fan of five pale wings that hardly moves; white rings on the legs, stripes on the back, head low, sting steep, body close to the skin |
| pack floats between the fingers | the cloth bulged upwards in the air | held at the edges it sags in the middle (`sheet` `hold`), the finger paths use the same seconds as `up` |
| fingers hide the bite, it lies on the edge of the arm | camera too low | `elev` 15 in the opening, 10 to 12 on the sore |
| infection quiet, hum lost on a phone | notes began 1.9 s after the tear; hum cut at 1.4 kHz | notes from .85 s after the tear, a little louder; hum of 560 Hz with overtones up to 5 kHz |

Twentieth version against the seventeenth (until then the one with the best mark), shown to one judge as P and Q without age: 7.6 against 6.9, better in all seven parts, 85 percent sure. This is the way to compare from now on; the marks of different judges are not to be laid side by side. Twenty-first version:

| What was seen | Cause | What to do |
|---|---|---|
| the wound inside is yellow, outside brown | two things drawn without looking at the cut between them | v5 at 9 to 16.6 s: a flat dark crust lies on yellow pus, and just this crust is seen on the skin after the cut. `cap` with `crust`. **What lies on the skin in the last picture inside must be the same thing in the first picture outside** |
| black wedge beside the crust | dark paint, dark line and the shade of a slope on one spot | line and paint two steps lighter, line half as wide |
| the sting cannot be seen while it stings | it pointed away from the viewer and had the colour of skin | the animal turns its head to the viewer (`deg` -26), sting dark, body over the red ground, wings less clear |
| lower picture stands still for 2.5 s at the end | the pack left too early | it leaves at 14.2 s, the cold fades until 16.2 s |
| pus dots stuck on | hills only as high as the dot | hills twice as high, so that each has a lit and a dark side |
| seven strokes alike, cut whoosh too bright | same length each time; up to 3.5 kHz | lengths .62, .9, .74 of the movement; whoosh up to 2.6 kHz |

Twenty-first against the twentieth version, same way of judging: 7.5 against 7.0, 85 percent sure (crust, scab, mosquito, moment the pack leaves). Twenty-second version:

| What was seen | Cause | What to do |
|---|---|---|
| fingers like jointed tubes, lumpy skin at the nail | parts of a finger joined with a narrow seam (.1 to .17), two extra folds at the root of the nail | thinner parts, joined softly (.24 to .3): the seam disappears, the joint stays; no extra folds, the nail lies in its bed |
| the hand slides as one block | all fingers bend nearly together | delays .7, 0, .36 of the stroke and different lengths 1.0, 1.2, 1.05 |
| mosquito hovers, three feet in the air | it stood level on a round arm | it leans as the skin slopes there (height left and right of the body), shorter legs, a small up and down while it drinks |
| the fight stands still at the end | germs only grow smaller | a second swarm of `germs`, size .26, from 12.9 s: broken pieces; only 12 percent of the whole ones stay; the nerve calms |
| red patch with a hard rim | several reds add up and are cut off at .92 | in `body.js` red above .5 now approaches .92 slowly |
| skin dull | clearcoat rough | `outside` option `gloss` .5: a wide wet light as in v5 (.7 burns out at the edge of the arm) |
| hairs like commas | thick, bent, standing up | a third thinner, flat on the skin, more of them, more uneven |
| whoosh at the cuts too bright | up to 2.6 kHz | up to 1.5 kHz |

Twenty-second against the twenty-first version, same way of judging: 8.2 against 7.6, 85 percent sure (mosquito, soft red, germs in pieces, fingers). Twenty-third version:

| What was seen | Cause | What to do |
|---|---|---|
| the sore vanishes in .7 s, both arms are equal again, the warning is wiped out | everything fades to 0 at the same time | big red and pus go first, a small dark mark, a dent and thin lines stay until the mosquito stands on them; a mark never as `paint` (round sticker) but as `red` plus one short `scratch` |
| feet of the mosquito beside their shadows | it stood at the height of the skin under its middle, but an arm falls away to both sides | it sits at the mean height of the skin under its left and right feet |
| end pieces of the fingers too short, rings at the joints | joint at 3.1 half widths; two pieces of the same thickness swell where they meet | joint at 3.5, second at 6.9; both pieces .06 thinner at the joint, so the swelling only fills it up |
| white glare beside the sore | one shine for all shots | `gloss` may be a key list: .22 on the sore, .5 on healthy skin |
| bite dull in the shadow of the hand | side light too weak | `soft` .95, red of the bite .7 to .95 |
| hairs stamped on | same thickness, same density | thickness .55 to 1.3, wider spread of direction, thick and thin places by noise |
| whoosh at the cuts still bright | 1.5 kHz | `hi` 700 for the two at the cuts |
| 16 bright peaks, references 10 to 14 | 16 notes | 14 notes, .42 s apart |

Round 19, v5 (seen beside the reference at the same second):

| What was seen | Cause | What to do |
|---|---|---|
| ball at the end of the nose | extra ellipsoid on the wing, sharp seam | wing = one tapering capsule from the bridge down to the corner (1.05 to .66), no second body |
| nostril a small black hole | hole too small and dark | larger slanted opening under the wing (.68 by .4), a wall behind it so that grey light stays in it, a floor set back |
| cheek without a round light | cheek too flat and wide | smaller in width, larger in depth (2.2, 2.25, 2.72): the round light comes by itself |
| scab a smooth bean | noise .34 | flat body with noise .5 in the outline and .7 in the height |
| fingers let go too soon, narrow notches | press ended at 5.75 s | press until 6.25 s, dents wider (.42) and farther out (1.38) |

Twenty-third against the twenty-second version, same way of judging: 8.0 against 7.7, 80 percent sure (mark that stays, quieter cuts). Twenty-fourth version:

| What was seen | Cause | What to do |
|---|---|---|
| fingers like bamboo | capsules in a row: every seam swells into a ring, whatever the radius | ONE body along a curved line: height and thickness are smooth functions of the length, joints only .05 to .08 thicker; tip and body meet with the same radius and plain `min` |
| infection too small and tidy | germs in a clump, cells in a ring round it | germs 120 over 1.5 by .66, cells from .15 outwards, so that they touch and cover |
| ice panel stands still | waves too faint | waves k 1 and .2 wide, cubes melt to .42, thicker cloth |
| scab flat with a notch | height .012, no shine | height .034, `wet` .5, other seed; the swelling beats once (h .56, .68, .6) |
| old mark and new sting mixed up | mark faded while the mosquito drank | it fades while the mosquito lands (-3.6 to -3.0) |
| hairs like pen strokes at the wrist | too many, too even | 1500, stronger taper, area moved up the arm (.85) |

Round 19, v6 (seen beside the reference at the same second):

| What was seen | Cause | What to do |
|---|---|---|
| beard with spikes at the outline | hairs point straight down where the skin runs inwards | where the skin turns away (n.x above .45) take the part along the normal out, leave .11 |
| hairs on the lower foam | poke test over the whole foam | only above the fold (`lipY` + .3), there dense (.5) |
| razor over the skin without pressing | no dent | `bump` under the head -.16, a small wave ahead of it; four blades, not two |
| cut hairs shrink all together | one fade for all | each has its own end, 1.95 s + random |
| razors 40 px beside the reference | times read by eye | read the head at three seconds, turn px into units (72 px = 1), shift the times |

Round 19, blister film (own topic, no reference):

| What was seen | Cause | What to do |
|---|---|---|
| sharp red hills beside the tear | roof of the pocket raised again (.42, .6) while the hole pulls it down | roof stays low (.28 to .1), one wide `swell` lifts everything, hole wider and shallower |
| pus like a jagged egg | `paint` has a hard ragged rim | blobs: one flat, `soft` and `edge` in the colour of the flesh, `lump` .17 (above .3 it looks like popcorn), z .03, `rough` .36 |
| white flaps round the wound | separate bodies as torn skin | leave them out: dark red `paint` below is enough |
| jagged moon on the nail | coarse nail mesh | `finger({ crisp: 1, arc: 0, grow: .05, sink: .02 })` for every hand |
| shadow of hand and foot on the background | wall that catches shadows | `wall: false` |
| empty blue panel at the end | plaster gone at 15.4 s | it leaves from 14.6 to 16.4 s |

Round 19, v1 (seen beside the reference at the same second):

| What was seen | Cause | What to do |
|---|---|---|
| brain with large flat fields | cells of the fold pattern too large | frequency 2.45 by 1.35 (was 1.75 by .95), depth .1 |
| blue glowing teeth at the hair rim | rim light of the hair at full strength | `rim: .25`, `clearcoat` .35, `roughness` .5 |
| nose a thin ridge | radius .155 | .215 to .24, set back by .05: square bridge |
| mouth too wide | half width .43 / .54 | .38 / .46 |
| scene orange too early | warm light from 2.4 s | from 3.9 to 6.2 s, key light starts almost white |

Round 19, v2 (seen beside the reference at the same second):

| What was seen | Cause | What to do |
|---|---|---|
| open scissors in front of the nose | open angle 18 until .8 s, tip outside | angle 22, 13 (.55 s), 7 (.85 s), 1; tip .22 up and .2 inwards, so that the hairs lie in front of it |
| nose shade only brown | one skin colour | fold beside the wing and rim of the hole go .3 to .4 towards a cool grey (`COOL`) in the vertex colour; on the cheek itself it looks like a blue ring |
| skin pulled up like a needle | hump .26 wide, .62 high | .48 wide, .52 high |

Scratch film, blind pair 24: v24 8.1, v23 7.7 (judge 85 % sure). What won: fingers as one body without rings, wider infection, one brown scab, larger mosquito. What still costs marks, and what v25 does about it:

| Fault named by the judge | What to do |
|---|---|
| fingers are plain tubes that move like a rake | every finger its own bend sideways and upwards, skin folds as cuts (not as bulges), a fuller pad, the skin gives way under each nail (`bump` with negative height on the same keys as the stroke) |
| cold drawn as rings looks like radar | `tint` with `front`: one soft blue layer that sinks down from the cloth; `nerve` with `stop`: one branch after the other falls silent |
| plug and scab look built from parts | `pool` with `soft` (side walls soak into the flesh), `cap` with `dry` (the crust closes from the rim inwards, it does not grow like a lid) |
| pustules like beads on a string | each its own size, hill, halo and time |
| healing is a cross-fade | `scab` with `fall`: it lifts and drops off, a pink dent stays |
| scratches hiss, buzz is one steady tone | `scrape` with `grain`, buzz with a wandering pitch and distance |

Round 19, v3, v4, v7, ear:

| What was seen | What to do |
|---|---|
| v4: the skin stood in a peak at the white hair for the whole film | the random height of the surface had a hill just there: level it between two points left and right of the hair |
| v4: light smear on the forehead | a narrow furrow under the parting ran on into the forehead: let it end before |
| v4: white cells climb as a chain | spread the middle points of their paths to both sides, .1 smaller |
| v7: goose bumps too small and even | grid 98 instead of 120, radius .026 to .046, height .36 to .86 |
| v7: many small cracks | cells a third larger, lines darker, fewer and deeper clefts, larger flakes that curl more |
| v3: leaves flat and pale | leaves a fifth smaller, darker base, few light ones |
| ear: sideburn like fur, pus like a worm | short hairs with one direction; radius of the trickle uneven, thin in the middle |

Scratch film, blind pair 25: v25 7.9, v24 7.8, judge only 57 % sure = no real gain. The infection and the buzz got better, the scab and the cold did not.

| What did not work | What v26 does |
|---|---|
| a scab that slides off and fades looks like a sticker, and it leaves while the place is still swollen (wrong as medicine too) | crust, pustules and redness shrink together, a small dent stays (`scab` without `fall`) |
| a pale blue over pink flesh turns mauve, like a bruise | a cyan colour (#80e4ff) with k near .7, one front with a bright lower edge |
| blue side without events from 6 to 12 s | `chill`: small specks of cold sink from the cloth down to the front, the nerve goes quiet as they pass |
| first picture shows only a red bump | the first stroke begins before the loop point, so picture 1 has the nails on the bite and the bite still in sight |
| too many things at the end of the infection | a third fewer cells and germs, the nerve steps back when the cells come |

Rule: when several things change in one version and the judge sees no gain, look which single change cost what the others won, and take that one back.

Scratch film, blind pair 26: v26 7.7, v25 7.1, judge 75 % sure. What won: the first picture is already in the middle of a scratch, cold is a clear cyan front, the scab shrinks in place.

| What still cost marks | What v27 does |
|---|---|
| specks of cold look pasted on and say "the skin freezes" (wrong for a wrapped ice pack) | `chill` out again; the front alone tells it |
| the nerve goes dark while the infection is worst | the nerve of the bad side keeps firing to the end |
| fingers glide over the skin | hand 30 degrees steeper, skin pulled along (.2), a dent under the nail (-.075) and a small fold pushed up in front of it |
| knuckle looks like a cuff on a doll when the finger is steep | thickening at the joint .03 instead of .075, folds shallower than those near the nail |
| harm is gone at once after healing | a dark dent stays until the mosquito stands on it |
| blue side quiet from 5 to 13 s | swelling and redness go down in three visible steps |

Scratch film, blind pair 27: v27 7.6, v26 7.9, judge 68 % sure = v27 was a step back, v26 stayed the better one.

| What made v27 worse | What v28 does |
|---|---|
| the dark mark was still open when the mosquito stood on it and then vanished: "the mosquito heals the wound" | the mark is held .9 s, then gone completely before the mosquito touches down |
| too few white cells, the defence looked scattered | 25 cells, released in groups of five (`cells` with `clump`) |
| without any specks the cold was only a stain | specks again, but as lit round pearls that end above the main nerve, like the pearls in the reference with the blue stream; flat white crystals looked like icons |

Kept from v27 (praised by the same judge): bright nerve to the end of the infection, the hand gone by 2.3 s, redder tissue before the cooling.

Rule: a state that has to be gone at the loop is taken away before the next actor arrives, never while it stands on it.

Scratch film, blind pair 28: v28 7.4, v26 7.2, judge 65 % sure = a small gain. Before v29 the same moments were looked at again in the reference with the pimple (v5):

| Moment | What the reference does | What v29 does |
|---|---|---|
| white cells | one birth point runs along the vessel; they grow there from small to full and climb as a chain | `cells` with `stream: [x0, x1]` |
| the lasting mark | stands alone about 2 s, sharp and dark, then goes at once and the next bite grows in the same place | healing .45 s earlier, mark alone 1.4 s, gone before the insect comes into the picture |
| first second | bright fingertips, target never in shadow, something bursts out | main light moved to the side away from the hand, so its shadow falls away from the bite; dry skin flies up behind the nails (`crumbs`) |
| cold | - | small ice cubes, the same form as the ones in the cloth, shrinking on the way down: one form tells where the cold comes from |

Rule: the main light stands on the side opposite to the tool or hand. One light on the wrong side cost more than all details of the hand.

Round 20, v1, the brain (four tries laid beside the reference at 3.5, 8 and 14.5 s):

| Try | Seen | 
|---|---|
| cells with narrow, sharp creases | paving stones |
| saw-tooth lines over the whole form | long parallel terraces |
| short winding cells, soft wide hollows (`ss(0, .62, e)`), depth changing along the hollow from nothing to full, few crisp steps on top | the folds of the original |

Rule: natural folds are never equally deep everywhere. Let a slow noise carry the depth, from flat to full.
The picture section too was off: head 18 px left and 22 px higher in the original between 8 and 13 s; camera target moved, not the head.

Scratch film, blind pair 29: v29 7.8, v28 7.5, judge 72 % sure = a small gain. What won: the bite stays bright in the first two seconds, dry skin flies, white cells leave the vessel in clumps, the mark is gone before the insect lands.

| What still cost marks | What v30 does (not judged yet) |
|---|---|
| the glow of the nerve could be pain, current or heat: "itch is not readable" | a visible cause: `itch`, violet balls of histamine from the vessel to the nerve (source 7 of the scenario) |
| the nerve glows equally from 7 to 16 s, so it stops meaning anything | dark for a moment at each stroke, then brighter than before: scratching helps briefly, then it is worse |
| blue side nearly still from 5 to 13 s | fewer and slower violet balls with the cold: something to follow, and the reason why the itch goes |
| ice cubes inside the flesh read as ice entering the body | `chill` taken out again; cold is only the front, its effect is shown on the violet balls |
| flakes like paper confetti | skin-coloured, curled, narrower, fewer, no shadow of their own, gone earlier |
| pale wedges on the back of the hand, stripe on the forearm | ridges lower, gloss about half |

Rule: a feeling (itch, pain, tiredness) needs a visible sender, a way and a receiver. A glow alone means nothing.

Scratch film, blind pair 30: v30 7.3, v29 7.5, judge 60 % sure = no gain, rather a small step back. The idea (a visible cause of the itch) was called the better one, its telling was not: the violet balls were never introduced, hardly grew with the scratching and were gone just when the nerve shone brightest.

| What was missing | What v31 does (not judged yet) |
|---|---|
| nobody sees where the balls come from | `mast`: violet cells full of grains sit beside the nerve from the first second inside; source 8 says that such cells surround nerves and let histamine out of their grains |
| scratching and balls did not belong together | every stroke makes the cells jerk and burst, each time harder; in the blue half fewer grains each time |
| they vanished at the height of the itch | bursts go on to 11.4 s, the cells stay to the end |
| white cells stood in a ring for 4 s | `hunt`: each cell goes from germ to germ and takes it in; the green gets less while one watches |
| pus like grains of rice on the skin | a red dome of its own under each yellow head (real forms; the skin mesh is too coarse for bumps and paint below .1) |
| 2.5 s with nothing new in the blue half | the cloth leaves 1.1 s earlier, the calm skin is seen |

Rule: a new actor has to be seen at its home before it acts, act at the moment of the cause, and stay in the picture to the end of its effect.

Round 20, v3, the money: laid out frame by frame, the original sends one bill every 3.2 frames for .6 s each, all on one path through the same poses. Sampled every 3 frames it looked like four bills hanging in the air, and round 19 had copied that: slow, few, each different.
Rule: fast repeated things are read at every single frame. Sampling at a step close to their period shows a standing picture that does not exist.

## Film `side`: sleeping on the right or left side (first film with a whole person)

Way of work that saved time: the inside was drawn first and judged by one question (is the difference seen without words at second 5 and 9?), then the outside, then a blind viewer on 16 stills, then the details. The blind viewer told the script's own sentence back ("on the right side the stomach lies above the food pipe, so acid runs down into it") before a single detail was polished.

| what was seen | why | what was done |
|---|---|---|
| first second weak, two equal sleepers | the loop began at rest | the roll starts .5 s before second 0, so the film opens in the middle of a movement |
| 3.3 to 7.8 "the same picture five times" | camera stood still while small things happened | the camera goes to the opening (5 s), back along the tongue (8 s), with the flood to the throat (11 s), then to the sores (14 s) |
| acid ends in a blade | its height grew in a straight line from the tip | root curve at the tip: a round nose |
| level in the stomach did not fall | volume was not carried over | what runs into the gullet is taken from the stomach |
| pain looked like a sulk | mouth and brows alone | the eyes open first (.9 s awake), then squeeze shut |
| the burning gullet looked like a ribbon | bright rim, flat middle | three tubes in one another, bright where they face us, soft at the edge, slowly flickering |
| saw teeth on long flat walls | the wall crossed the rows of the net at a small angle | the rows follow the wall and move with it; neighbours move too, which looks like tissue |
| a fold of the shirt tore at the armpit | bone weights changed too fast there | weights of the shirt smoothed ten times |

Rule: when posture is the difference, keep bed, camera and head on the same side of the picture and turn only the sleeper; the inside picture is then a true mirror, and gravity explains it.

### `side`, second and third version

Judges (each saw only one version): v1 6/10, v2 6.5/10. Faces were the weakest part both times (v2: 4.5).

| what the judge saw | why | what was done |
|---|---|---|
| a man from another maker | a true-to-life body beside caricatures | `toon()`: eyes, nose, mouth, ears blown up round their middle; thick locks, slab brows |
| broken teeth, cuts at the corners of the mouth | the inside of the mouth was painted by guessing from depth | `seen()`: sight lines leave every point of the lower face; where none gets away it is inside. That part is cut out and a real hollow, a row of teeth and a tongue stand there |
| a hard crease between the eyes, a flap at the temple | the two enlarged eye zones crossed the middle, or stopped at a step | every zone fades to nothing at the middle of the face, at the temple and into the depth |
| lids like balls | the zone was as strong in depth as in width | half the strength in depth, flatter eyeball, a thin lash line with short even lashes |
| drops like stickers | big, white, over brows and lids | small, clear, at the temples only |
| the pain only glows | overlay | the glow is light inside the skin and shirt material, the face acts, coughs shake the trunk |
| restless camera, two different pictures | each half had its own move | one slow push, the same frame in both halves, so that burned and clean gullet can be compared |
| the damage stands still under the acid | the acid never left | it drains once and shows the raw wall, comes back, drains again |
| the chest is empty | lungs and pipes only | a beating heart that goes faster when it burns |
| organs over the arm in front of them | they are drawn over everything | `armsOver()`: the arms are drawn once more on top |
| bristles on round edges | half circles start upright, one net cell high | rounder profile (power .74), depth that begins gently |
| muffled sound, 6 accents above 500 Hz | rumbles carried the effects | wet, bright, near sounds, one per event |

Rules: a face is checked at 1100 px, mouth open and shut, before anything is rendered in full. An enlarged zone may never cross the middle line. In a comparison both halves keep one frame.

### `side`, fourth version (after the judge gave version 3 a 7/10 and a blind viewer told the whole story back)

The blind viewer named stomach and gullet with 93 of 100 and gave the script's cause sentence word for word. Both named the same first fault: the face ("more monster than sick man").

| what was seen | real cause | what was done |
|---|---|---|
| swollen pads round the eyes, sharp ridge between them | enlarging bends the skin, and every face shift adds creases | `soft()`: after each change of the face the skin is ironed 26 times; rims of eyes, lips and nostrils are left alone. The single strongest step for a cartoon face |
| brows in the hair, long nose | they were placed on the body before it was enlarged | brows .1 lower, nose tip up, nose zone 1.28 to 1.16 |
| lashes like stitches | many short hairs on a closed lid | closed eye = one dark curved line, a few hairs at the outer corner |
| torn folds down the middle of back and chest | the noise for the folds was multiplied by the sign of x: a step at the middle line | the distance from the middle is used instead, without the sign |
| ragged edge where the arm covers the organs | whole triangles were in or out | a smooth weight per point, cut in the shader |
| "acid gets out here too" on the good side | splashes flew past the ring | they bounce back in front of it; nothing yellow may ever be on the wrong side of the ring |
| acid stood as a slope | the ring stayed open while it drained | the ring shuts, the rest is caught in the gullet: this also tells why it burns on |
| damage came in .6 s | wall and level changed together | the wall reddens first, pits grow while the acid is still there, then it drains |
| a hand cut by the blanket | wrist went straight from pose to pose | the hand is lifted on its way |

Rules: a strange mark along the middle line of a body is a sign error in the formula, not a problem of the mesh. On the good side of a comparison not one drop may do what it does on the bad side.

### `side`, fifth version (judge on version 4: 7.5/10; story 8.5, loop 9, suffering face 6)

| what was seen | real cause | what was done |
|---|---|---|
| "duck or ape" mouth in pain | stretch, frown and lower lip all at nearly full strength add up in width | `narrow` pulls the mouth together; stretch .8 to .2, frown .55 to .4; jaw drops when he coughs, brows and eyes carry the pain |
| inflated body | head too small for the shoulders | head 1.27, chest .86 wide, sharper folds (`fold`), arms near the body |
| straight seams and a dark square on the liver | shading of a vessel was painted where the vessel had already ended; and the noise net shows on large plain faces | shading gets the same limits as the thing itself; `mott()` turns every layer of noise |
| saw teeth on all cut edges | the squares of the net were cut across the edge | each square is cut along the edge that runs through it, chosen new in every frame |
| splash looked like grapes | many equal balls | one tongue of the liquid itself jumps and falls back, a few drops of mixed size |
| the climax left the picture | camera pushed in while the front ran out | hold the push and drift with the front, push in after it |
| food slides into a closed mouth | nothing showed eating | he chews while the food goes down |

Rule: face shifts add up. Look at the strongest second of every feeling at 1000 px, not only at the resting face.

### `side`, sixth version (judge on version 5: 8.4/10; story, camera, loop 9; faces 6 to 8)

| what was seen | real cause | what was done |
|---|---|---|
| the story went backwards at the cut | outside the acid was already in the gullet, inside the gullet started clean | the state on both sides of a cut is the same: same amount, then it drips back |
| splash like pulled cloth | a height above the ground cannot lean over | the level is read at a shifted place, more so the higher it is: the crest leans and breaks |
| food like dead leaves | strong noise on small lumps | noise .1, wide and flat, half sunk |
| hand frozen for 4 s | one pose held | it rubs in small circles, grips at each cough |
| sweat read as sticker tears | two big drops of icon shape | ten small beads with a highlight, a few slide |
| light dotted lines along cut edges | a bright line thinner than one square of the net | colours change over at least three squares |
| stomach as a closed sack | the way out was missing | a piece of bowel goes on behind it |

Rule: before the full film, put the last picture before each cut beside the first one after it and ask what the thing in the story has done in between.

### `side`, seventh version (judge on version 6: 7.8/10, another judge than for version 5: 8.4; marks of two judges differ, so look at the faults, not at the half point)

| what was seen | real cause | what was done |
|---|---|---|
| the inside stalls for 6 s | the acid came to the same place twice | every surge goes further: a third, two thirds, the whole gullet; the redness stays where the acid has been |
| pain read as sleepy | half shut lids and high brows; ready-made face shapes too soft after smoothing | own option `pain`: brow and cheek press on the lid, brows run in and down, folds between them; in between one wide open look |
| sweat in the air | place taken from the face at rest | every drop is pinned to a point of the skin and moves with it |
| the same fin at every splash | narrow bump, same height | flat broad wave that piles up on the wall, another height each time |
| acid in the see-through gullet had another colour | mixed with the shirt behind it | covers fully, same colour, slanted front |

Rule: something that happens three times must go further each time. Rule: pain = squeezed shut, never half shut.


### `side`, eighth version (one judge saw versions 5 and 7 side by side without knowing which was newer: 7 and 7.5; face 5.5 to 7)

| what was seen | real cause | what was done |
|---|---|---|
| on the good side the acid reached the gullet | the wave was made bigger for the look, against the message | the level has a lid below the opening; the liquid rocks from side to side instead |
| a wave out of nothing in three frames | jump upwards without a run-up | it first goes away from the opening, then comes back |
| folds across the nose look like glasses | both lids pressed over the bridge | the press fades out towards the middle of the face |
| holes before there was any burn | the sore spots began at zero | they begin only after a third of the damage |
| the arm shot up straight | lifted far over the blanket | lifted half as far |

Rule: the good side may never show the bad thing, not even nearly. Rule: to compare two versions give both to the same judge under neutral names; marks of different judges cannot be compared.

### Real sounds (film `side`, ninth mix, picture unchanged)

| what was seen | real cause | what was done |
|---|---|---|
| our coughs are one even block of noise in the spectrum | made from noise and sine waves | real recordings, chosen by numbers, played automatically (`SOUND.md`) |
| wet sounds came .3 s after the movement | aligned to the loudest moment of the old, swelling sound | the hit lies on the second of the cue; only passing sounds use the loudest moment |
| wet sounds 15 dB too sharp | matched by energy; the old sound was a low one | matched as the ear hears it (A-weighting), highs above 3.2 kHz cut |
| the second cough began inside the first | a long take came first | short take first when the next cough follows within .6 s |
| "too busy" was kept as an answer | an error stored like a result | errors are never stored |

| 4 of 27 recordings were not clearly recognised by the listening model | chosen by title and numbers | `tools/ear.py` (Earshot) listens before a sound is filed; three replaced, the thud is only "plausible" |

The ear did not recognise our old synthetic cough as a cough in the mix (z 0.1); the recording it does (5.1). Rule: every effect is listened to inside the mix, not only alone. Whether it is beautiful only the user can say.

### `side`, eleventh version (one judge, versions 7 and 10 unlabelled: 6.3 and 6.8; sound 4.5 to 6; marks of this judge are not comparable with those of others)

| what was seen | real cause | what was done |
|---|---|---|
| the key step was missing: a closed ring that gives way | the acid already stood past the ring in the first inside frame | it runs back, the ring shuts and stays shut for .7 s, then it gives way |
| half the screen dead during the pain | the sleeper only breathed | nuzzles into the pillow, smacks the lips, smiles in two steps |
| blunt brow ends with a light speck | the tube of the brow began with an open end | it starts almost at zero thickness |
| the nose grew longer when squeezing | nose wrinkling and lid press pulled the same points | much less nose wrinkling |
| a bared-teeth grin in the loop shot, right after peaceful sleep | chewing opened the mouth | chewing with closed lips, sleepy eyes |
| a gullet torn after one meal | drama above truth | red and swollen with a few sores |

The judge measured the loudness as -19.2 LUFS; two measurements here give -14.2 against -14.1 of the reference. Rule: check a judge's numbers before following them.
