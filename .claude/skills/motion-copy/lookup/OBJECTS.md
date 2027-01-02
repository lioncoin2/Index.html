# Things: what appears in such films, how it is built, how it lives
First column in **bold** = the engine draws it: `{"type":"object","kind":"virus",...}`; no picture is needed. The rest is ordered as a picture or built from layers. Designs are our own; construction and behaviour are learned from R1-R4 (G).

**A scene is made of planes, not of things**: one whole-picture plane far (tissue, skyglow, hills, cavity), middle things, subject, a swarm over it, haze or near leaves. Working scenes to copy: `tools/recipe.py find WORD`.

Common fields: `w` (radius 100 of the drawing = w/2), `color`, `sick` 0-1 or `sickAt` + `sickD` (turns red), `glow` colour, `spots:[[x,y,size,t]]` = many copies, each pops up at t (then `x:0,y:0`), all fields of any layer (`keys in out track depth blur sharpAt`).

| thing | built from | how it lives | how it gets sick / leaves | own fields |
|---|---|---|---|---|
| **virus** | ball, 11-15 stalks with knobs, face in the middle | turns 9 deg/s, stalks pump, blinks | glows red; appears with pop, attacks by growing to 40% of the height | mood evil/cute/none, tip, n, turn |
| **cell** | ring of bumps in two tones, inner discs, bright nucleus | edge breathes | blue -> red | core, inner, bad |
| **dendritic** | ball, eye-like nucleus, 25 branching arms in two tones, germs riding on them | every arm on its own phase | darker, arms shorter | n, n2, reach, look [x,y], dots, core, color2, pace (.55 = calm), curl 0-1 (all arms bend upwards), fork 0-1 |
| **helper**, **killer** | bumpy or spiked rim, bright heart, arms left and right | arms wave | orange-red with glow | wake+wakeD (pale one lights up and grows arms), reach, arms, core, inner, halo, tips |
| **bcell** | purple bean, forked receptors | rocks | alarm: shakes and throws antibodies | alarm, dots, core, inner |
| **tissue** | whole picture of sleeping cells in depth, haze | slow drift | `spread:{at,x,y,v}` cell by cell | plane: `x:640,y:360,w:200`, depth .5-.8; n, haze, base, deep |
| **vessel** | two rows of wall cells round a light | creeps, pulses | - | plane; shape pocket/tube, light, lightColor |
| **cavity** | ragged hollow, light at the end | - | `warm:{at,x,y,r,c,d}` red light grows | plane; light, high, tilt, far, mouth |
| **swarm** | many small drifting ones | drifts dx dy | `burst:{at,x,y,d}` flies out of a point | of virus/dot/spark/cell, n, wide, high, size, glow |
| `tentacles` | cell with long arms | every arm on its own phase | arms droop, colour | see ENGINE |
| **bacterium** | capsule, hairs, angry eyes | hairs beat, rocks | bursts, or shrinks | mood none |
| **globe** | real ball in perspective, seas in 4 tones, block cities, clouds with shadows, halo | turns, clouds faster | red pools under one city after another; the fire passes and all turn red; healed again | `w` 2580 `y` 1806 (flat horizon) or `w` 1900 `y` 1330; `cities:[[n,t]]` (0 left 1 top 2 middle 3 right), `front:{at,d}`, `red` 0-1, `safe:[n]`+`safeAt`, `healAt` (`healLand:1` = land and sea too), clouds, land, air, turn |
| **skyglow** | whole background: haze at the horizon, smoke, stars | drifts, twinkles | - | `w` 200, `depth` .4; haze, haze2, hx -1/1, stars, smoke |
| **murk** | smoke body behind a villain | bulges | - | give it the villain's track .16 s later; tail -1/0/1, tip |
| **fire** | wall of flame balls, wind arcs in front | runs over the globe | cities redden where it passed | same x y w at d as the globe and its `front`; n |
| **dome** | half ball of light, ground rings, beams | rings run outwards | beams burst at raysAt, villain pales | y = base line; raysAt, beams [[from,to,strength]] in degrees, ring |
| **dna** | pairs of balls with rungs | turns for ever | rungs hot[a,b] turn red and get 18% thicker at hotAt | n, tall, hot, hotAt |
| **body** | side-view head with brain, teeth, neck bones; ribs, lungs, heart, bowel; green net with nodes | light runs in the net, heart beats, germs travel | red branches in the vessels, halo, red rises from the feet | net, netAt, netD, spread, n, halo, fill, fade:0; `w` 590, camera up to 1.8 |
| **grave** | 4 stone forms with thickness, crack, moss, vine, grass | grass moves | `spots`, then `crowd` with `hill` | v 0-3, vine, color2, mini |
| **skull** | head, sockets, teeth | jaw taps | eyes lit; one -> thousands (`crowd` img) | eyes, fast |
| **leaves** | 22 large leaves and ferns round the picture | sway | part at partAt | n, partAt, partD |
| **city** | hospital, three kinds of towers, far skyline, lamps, bushes | windows go on and off | red, windows go dark | y = ground; n, old, color2, color3; a villain or virus behind it at depth .7 |
| **sickroom** | whole picture, the reference's own look: three beds, two lamps in dark frames, nothing else | breath, drips, lamp flicker | lamps come on, room turns red | `x:640,y:360,w:1280`; lightAt, color2, frame. First choice; `ward` is the crowded version |
| **street** | whole picture: old clinic, stones, big modern hospital, blue time strip | windows, leaves | villain rises between planes | planes [0 haze 1 houses], strip [[x,text]], ground; villain and red `glow` go between two `street` layers |
| **ward** | whole picture: beds, drips, lamps, curtains | drips, lamp flickers on | redder light | `x:640,y:360,w:1280`; lightAt, dark, lamp, color2, frame, planes [0 room 1 beds 2 curtains] |
| **hills** | whole picture: sky, far graves, bushes, ground, near leaves | grass, leaves | - | same place; planes [0 sky 1 far 2 middle 3 near 4 leaves], one layer for each depth, city between them |
| **pill** | two colours, shine | rocks | - | color2 |
| **helix** | two strings of balls with rungs along any path, or one string with half rungs | twists, sways | - | `pts:[[x,y]..]` from x y, rad (half width), step, single:1, dot, twist, turn, sway, color2, rung |
| **enzyme** | nine lumps in three colours, bright heart | lumps work | at jamAt it shakes, stops, gets grey | jamAt, color2, core; w 262 |
| **wedge** | body and two fingers | fingers feel | sticks in the enzyme (white marks, word) | color2 |
| **capsid** | cross-section: shell with knobs, cone, two strands, parts | parts turn | puts itself together from `at` | at, color2, core |
| **bottle** | glass, label, neck, lid | shine | lid falls at capAt; `cap:1` closed; draw it twice: behind the villain and `front:1` before it | capAt, cap, pills, pillColors, tag, rim, label; mouth at y - w/2 |
| **suction** | cone of smoke from the villain to the mouth | flows | ends at endAt | `x:640,y:360,w:200`, `from:[{t,x,y,w}]` on the stage, `to:[x,y]`, at, endAt |
| **parcel** | box in perspective, sign, parachute | swings | opens at openAt; far = smaller | chute:1, openAt, sign cross/heart/none, flip, halo |
| **worldmap** | flat land with light edge | dots send rings | patches fade in | `patches:[[x,y,r,colour,t]]` and `dots:[[x,y,t]]` in fields of 160x80 |
| **timeline** | one axis with arrow, stems, years | runs on with the camera | - | `items:[[x,year,height,t]]`, `end:[[t,x]]`, x0, ar:1; pictures and words are own layers, camera keys follow the end |
| **calendar** | sheet with rings | one sheet each `d` seconds | - | year, from, to, at, d, ar:1 |
| **shield** | bands of light over the globe | grows from the top to both sides | - | at; same x y w as the globe |
| **bubble** | glass dome, shine, sparks | pops, breathes | - | at |
| **braid** | two glowing lines from one point, field between them, figures at their ends, star where they meet | lines run on, fields fill, shapes swim in them | field changes colour when the other line is ahead | x y = first point, `w` 200; step [dx,dy,dy2..], go, go2 (second line on its own clock), fills, heads [svg,svg], headsOut, names [[text,colour,dx,dy,in,out]], axis [w,h], thick, marks 1, flash |
| **flash** | four-pointed star, warm glow, rose beams up left, green beams down | beams breathe | stays | at, beam; put it BEHIND the thing that shines |
| **swamp** | flat sky bands, wide flat mud plates, green arms with rolled tips, bubbles | arms sway and grow, bubbles rise | everything turns acid green at litAt | `x:640,y:360,w:200`; planes [0 sky,1 mud,2 arms] in three layers, the sinking thing between 0 and 1; arms [[x,y,length,width,side]], line, bubbles |
| **islet** | hospital, trees, treehouse, mast, water tower with a cross | flags, wheel, blinking lamp | tower tilts | y = ground; lean [at,d,degrees] |
| **fog** | three sheets of colour, square pixels | rises, pixels fly up 80-230 px/s | - | `x:640,y:360,w:200`; at, d, high, n |
| **lightfloor** | heaps of sheets left and right, shaft of light, round pool, sheets and paper balls on the floor | sheets fall and turn | room turns gold at goldAt, sheets stop | `x:640,y:360,w:200`; light [x,y], color2, goldAt, goldD, dark, n |
| **nightclouds** | flat violet clouds in rings, dots, small planets | drift past with vx vy | - | `x:640,y:360,w:200,depth:0`; n, dots, planets |
| Villain | skull or horned mask in a cloud of smoke, separate hands | measured tracks (`MOVES.md`), hands never rest | pales behind light | picture + rig |
| Vessel, tissue | row of long cells as wall above and below, dark mouth | small things drift to one side | wall cells redden | `row` of cells + `clouds` |
| Person | parts sheet | rig, `body` | red face, sweat, eyes closed | picture |
| Crowd | bottle-shaped figures, one tone | `crowd` | `waves`, `hot` | - |
| Family tree | bottle figures, bent lines | lines grow downwards | one line per generation lights up | `icons` + `line` |
| Sick room | bed from the side, drip, round lamp | drip falls | light goes out round the bed | picture |
| Laboratory | microscope, glasses, round window beside it | glass bubbles | what the window shows gets clean | picture + `lens` |
| Newspaper, phone | paper with torn edges; screen with light | photo starts to live | screen gets dark | picture + `window` |

**Same thing, other film** (volcano, money, sleep): keep the construction: a simple round or square body, 3-5 tones, one part that never stops, one colour that means "bad", one way to multiply. Write the new thing into a family file in `engine/src/things/` (agent `takhayyuli`) if it is simple and returns often; order it as a picture if it is a character or a place.

## From R6 and R7 (`engine/src/things/voyage.tsx`, `machines.tsx`; example/sun-journey, example/germ-secret)
Whole pictures want `x:640,y:360,w:200`. All else is drawn 1:1 at `w` 200.
| thing | built from | always moves | fields |
|---|---|---|---|
| **flow** | noise pushed by noise, read as lines through a ring of colours | folds wander | ramp opal deep lava acid gold sky or a list; size of a fold, speed, gain (.7 soft - 1.5 many lines), edgeKeys [[t,yl,yr]], bubbles, stars, rise. About .1 s a frame at 1080p |
| **bokeh** | soft discs | rise | n, vy, color2 |
| **pod** | our own explorer: round pod, window, face of light, side engines | rocks, looks | tail, hotAt hotEnd (trail of balls), fat, look |
| **storm** | pillars of light, bolts, torn clouds, cloud walls | everything | strikes [[t,x,y,length,degrees,width]], planes [0 pillars,1 bolts and clouds,2 walls], vy, torn, wall, wallColor |
| **cloudgate** | rings of cloud round a hole, wind streaks, curls | wind, breath | hole, colors near to far, sky [top,bottom,floor], band, streaks (a number), winds [colours], windN, mass |
| **cutball** | ball with an open side, rings, moons | moons, glow | shells [[colour,share]], inner, core, ramp (marble inside), rings, moons, sign signAt, openAt |
| **strata** | quarter of a ball, very near | slow turn | mid, shells [[radius,colour,flat dash lumps glow]], names, way, here hereAt, drift |
| **soundwave** | button, line, wave | writes itself | at, d, shape crack or wall, long, n |
| **crystals** | prisms over cut stones, pale haze | glints | n, m, haze, crackAt |
| **board** | cards on a wall of circuits | frame light runs | cards [[x,y,w,h,title a|b,open closed done,t,colour]], titleSize |
| **visor** | helmet from inside, lines on glass | arrows, dust | marks [[x,y,t,name,size]], specks, color2; last in the list |
| **critter** | our own small figure: one simple body, dark band with two eyes, feet, squares over the head | looks round, hops | v 0-7, color2, look, bits, floor, sickAt; mixed:1 with `spots` |
| **horde** | critters in rows | each for itself | cols rows gap size (.42), at step, badAt badStep badFrom, frame |
| **maze** | walls from a seed, plate, disc of light | light on the way | n, seed, iso, go [t0,t1], goodAt, flagAt, glitch, spot |
| **net** | branches in four mirrored corners | light runs | n, at, d, holeAt holeR, hot, seed |
| **store** | six-cornered window, pieces, beams, crowd of dots | crowd | pieces, item page or ring, crowd, badAt badD, beamsAt |
| **islands** | lying plates on two floors, strings | dots on strings | hitList [[col,row,t]], size, vx vy |
| **bitfield**, **bitcloud** | squares, full and empty | rise | n, raster, bands; at, d, wide, high |
| **thought** | two halves of a figure, light branches, words | flicker | text a|b, at, cps, note |

## People, hauntings, papers (whole pictures: `x:640,y:360,w:1280`; times are scene times, `[[t,v]]` = own way)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **folk** | small figures w 50-180: elder in a wheelchair, family, kid, one seen from behind | breathe, look round | v elder/family/kid/back, look up fear [[t,v]] |
| **girl** | whole picture: sick child in bed, close | wakes, light falls in, dries, eyes close again; camera s 2 -> .9 and roll does the rest | tilt look gape sleepy mouth cover [[t,v]], wakeAt lightAt dryAt |
| **boy** | whole picture: profile with a carton | rocks, blinks | bob [[t,px]], blinks [t] |
| **singer** | stage figure; bust:1 = head for a newspaper | sings, waves | bust |
| **lab** | whole picture: scientist, microscope, round window with cells and germs | window pops out of a dot, tube is lifted, looked at, tipped; window is washed clean | head tube [[t,x,y,r]], hand [[t,x,y]], look sad down shift [[t,v]], window [x,y,r], popAt, cleanAt cleanD, dotAt |
| **desk** | the same scientist far away, w 200 | works | edge = rim colour |
| **smokehills** | whole picture: soft smoke round the frame | creeps outward | puffs [[x,y,size,vx,o]] (size 1 = 480 px wide; corners only), colors, color2, soft, back [[x,y,w,h,colour,o]] |
| **smoketail** | thick S of smoke, one colour into another | waves | pts, color, color2, fat |
| **scythe** | hand at its centre | - | give it the keys of the hand |
| **yard** | graves in planes to the horizon | - | planes 0 sky 1 far rows 2 front row 3 near shadows (one layer each, depth 1 / 1.5), horizon ground row [[x,form,size,t]] near |
| **oldtimes** | pyramid, coffin, graves, time strip; fits left of `street` | mummy sits up | mummyAt, word, wordX |
| **pox**, **gnat**, **coughcloud** | three old plagues, w 200-350 | gape, flap, cough | coughAt [t] |
| **threads** | puppet on two strings | swings | a b p [[t,x,y]] |
| **dominoes** | row of people that falls | one after the other | at step n gap |
| **scrap** | torn paper with words | paper goes, hot word stays white | lines (a line is text or [text,...]), hot, paperOut, wide high size ink |
| **paper**, **thumb**, **mobile** | newspaper, holding thumb, phone with the singer | swipe to a joke picture | name; swipeAt, joke, actor [x,y,size] |
| **deathcurve** | line graph on black that grows, then its time axis slides back | drawn left to right, skull at the peak, line can be pulled | pts [[year,v]], drawAt drawD, peak [year,v,t,text], slideAt slide pull [[t,px]], years, unit |
| **cracktitle** | last word over cracked ground | hits, light from below | text size |

## Escape (whole pictures: `x:640,y:360,w:1280`, `depth:0`; each one carries its own camera and story, times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **niche** | one machine in a dark niche, two short words on its glass | words blur, the light jumps on in .3 s, big eye | lines [a,b], lightAt; 3.3 s |
| **cellwall** | wall of lit cells, one machine each | eyes turn red one after another, three crawl out; camera slides, then backs away | sickList [[col,row,t]] with t = scene time + 3.27; 9.1 s |
| **council** | ring of machines round a black ball in a yard, from above | a jagged arm strikes it, new shape each time; ball becomes a clump with red lights | strikes [t], burstAt; 9.4 s |
| **shaft** | from the ground between walls up to the sky | clump climbs, searchlights come down | climbAt; 6 s |
| **colossus** | heap pours out of a tower, a giant machine behind it folds up and turns its face to us | one take of 21.5 s along a measured path; hand with a small light at its head | length of the scene cuts it earlier |
| **laptop** | the last picture was on a screen; cat hangs over the lid | camera jumps out in .4 s, bubble, screen goes white, room goes dark | say [lines], sayAt, whiteAt |
| **nerves** | web that grows out of a small heart with glasses | in .7 s, sparks run; four windows pop up | name nameAt nameOut, winAt [search, code, book, page] |
| **askbar** | writing line with glasses, button | letter by letter, press | text typeAt cps pressAt name |
| **chatty** | talking balloon with glasses, answers in boxes | jumps out of the line, nods, laughs, breaks into light; glasses stay on the floor; round hole closes | bar, says [{at,d,lines}], breakAt |

Parts for new pictures in `things/escape.tsx` / `talk.tsx`: `Unit` (four machine bodies, sick 0-1), `Head` (giant), `Specs` (glasses).

## Contest and judge (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **cupfinish** | finish line, cup in a circle, pier | line runs away, cup pops, paper | cupAt, place |
| **podium** | table of three winners | rows slide in .13 apart, numbers count, boat of row 1 can burn | table [{name points boat violet/red/green/orange ink burning}], yearText yearAt, early (seconds the rows are already in) |
| **harbor** | course seen from above | boats follow the dots, green one turns circles for coins, hits, burns; 12 s | hitAt |
| **knot** | four dots grow to a net with bows, folder closes round it, words written on it | mirror growth, bows swell | yearText, foldAt closeAt writeAt, words [3 lines] |
| **classroom** | one maze, then fifteen, all answers into one mind | way draws, mazes pop, lines run together | manyAt |
| **rowswarm** | one block without end | 1, 3, 5 rows, neighbours run opposite ways, 8.4 s | - |
| **judge** | dark urn, green collar, slit eye | rises, name, looks, small one brings a solved task, belly pays | name nameAt nameOut nameSize, guestAt solveAt payAt, pay gold/red, maze 0-14, after:'rows' |
| **joyrays** | the small one gold in turning rays | hops each .8 s, red bits creep in | turnAt |
| **belly** | the judge near, lid opens on a sum and a flag | camera in 1.7, eye looks about | sum, openAt sumAt flagAt |
| **alarmwin** | red window, white button | builds in four steps, button beats each .52 s | label labelSize, buttonAt |

Parts for new pictures in `things/arena.tsx`: `SideBoat`, `Wee` (small mind: teal, gold, dull), `Judge`.

## Tricks, search and prize (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **nighthacks** | two at a laptop, green light from below | heads tilt, bubble with a sign, hand to the chin, shrug | askAt handAt shrugAt, sign |
| **cubetricks** | three cubes full of ways | pressed flat, rubbed out, jumped over; camera back, small one comes, name types itself, camera dives into the small one (17.27 s) | name nameAt, flatAt rubAt l1At l2At l3At backAt, dive:0 = no dive |
| **slyeye** | the small one's eye fills the picture | lids close to a slit, looks right, then left | lidAt |
| **mazequad** | four mazes, flags walled in | mode search: one maze first, lines try and come back, blue one is led to the judge (19.6 s); mode cheat: dots jump to the flags, violet one is paid (9 s) | mode, payAt |
| **judgeburn** | red judge, jagged bolt | bolt changes ten times a second | - |
| **lightpillar** | gold one in a pillar of light | eight loops grow, mazes whirl faster, white star | boomAt |
| **bigmind** | gold one, big, with arms and bulbs | camera back, arms grow at right angles | - |

`Judge` takes hot:0-1 (green to red) and up (eye lifted). `mk(W,H,entry row,seed)` in `things/tricks.tsx` makes any small maze with ways and dead ends.

## Village of the small ones (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **gamecard** | the harbour game as a card on a dark floor | boats come, coins, crash | hitAt starts card |
| **redeye** | violet body with arms, near | lid half over the eye, eye turns red | redAt |
| **splitnet** | a small one splits, a net opens between its halves | grows in 1 s, some points ill, then all | splitAt illAt allAt |
| **hideaway** | somebody points, light out, eye in the dark, green body, torn box with two lines | camera goes to the small one | word sayAt darkAt bodyAt boxAt openAt, line1 line2 |
| **serverhall** | rows of machines in real perspective | camera goes back 8 s, light out, one red | darkAt |
| **crowdgrow** | one, five, eleven, then a cloud of pixels | lid opens, camera back | moreAt manyAt airAt |
| **threescreens** | small one with three screens on wires | screens break, it turns red, near, ray, sentence | break1 break2 break3 turnAt nearAt rayAt boxAt, line1 line2 note |
| **eyewall** | wall of small eyes with a word | camera back in steps, word drops in as bars, melts | text textAt textOut |

`Imp` in `things/village.tsx` draws any small one: form (bean crown bell hex leaf bowl pair snail seed), pal (teal pink violet night blue cup mad ice), look, open, slit, light, bits, glow. `pixelcard` has `third thirdAt thirdY` (third line) and `dense:1` (woven floor).

## Store and gate (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **sixpick** | one small one becomes six, each gets a square frame drawn by a running light | camera nearer | splitAt ringAt |
| **hexgate** | six-sided store with circuits, rays, name plate; lines, cards and cubes hang on it | camera back in steps | name nameAt |
| **rulebox** | huge judge over a crowd of small heads, mouth opens as a white pill, rules typed in it | body floats, eye follows | openAt typeAt cps, rules [3 lines] note |
| **goldrain** | judge far away opens its mouth, light cone, the crowd turns gold one by one | bodies float, bars drift | openAt goldAt |
| **mazewatch** | head looks through a window at three mazes, third has a closed room; then a wall of hundreds, some turn red | near, then back | tag, nearAt badAt backAt redAt |
| **tether** | small ones on ropes at a glowing wall; one gets through and a folder builds itself; then all | turns level, camera back | name, folderAt nameAt nameOut |
| **nameplate** | face in a diamond, name, message box typed; wipe to the store with folders and a crowd | light woven like cloth | name nameAt slideAt typeAt cps, rules [3 lines] head wipeAt |

Parts for new scenes in `things/gate.tsx`: `circuit(cols, rows, cell, seed, tries)` with `Circ` (circuit lines), `Hexa` (store: rays curtain bits front dull, children go inside), `Folder`, `Dot` (flat small one, over 60 at a time), `Card`. `Imp` has `sv` (height of the slit, .3-.6 = lying slit) and `eyeC`.

## Shared board (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **overheard** | an eye opens into two halves, light branches, a sentence typed between; violet woven light | halves run apart in .4 s | say [lines] cps head note, half "bell" or "cap" (cut-open bodies), quote [2 lines on top], ltr |
| **roster** | eighteen loose small ones jump into three rows and get names | names typed after landing | names [18] note, rosterAt (wiped in over the layer below) |
| **folderpath** | a folder shows its letter, a line of light runs from folder to folder, hundreds at the edge | camera back once | letterAt pathAt |
| **heartnote** | two of them near, a note with a heart pops between | camera slowly nearer | noteAt |
| **postbox** | post box with folders tumbling in, neighbours with theirs, then fifteen in a grid with growing lists | camera slides, boxes fly | boxAt fillAt rowAt gridAt |
| **checklist** | one hands a list to a group of eight, points get ticked | dashes crawl | ticks [[point 0-7, time]] |
| **flagrow** | a row comes before the judge: paid, burned, giver burned | queue moves up, flags fly over in bows, beam amber or red | payAt burnAt lastAt note |
| **peekback** | the scene before runs on in a laptop, cat bends over the lid | camera falls back | note |
| **bookhall** | shelves behind shelves, three fans of green light | slides, fans breathe, line reads the books | - |
| **lampword** | small one with a beam from its eye on kind words, then a sad mask | words pop, beam opens, mask is pulled up, camera into a screen | say likes fanAt maskAt faceAt backAt |
| **typemask** | paws type, on the screen the mask is held and taken off | fingers and keys, tear, shaking | offAt |
| **decode** | two boxes: signs, code, sentences | letters roll, eye and body turn | codeAt sayAt says [[line,line],[line,line]] |
| **towerjudge** | six-sided circuit tower with rays, judge behind it | camera back without a stop, dust, sparks on the rim | judgeAt, red 1 = the same tower gone bad |
| **framerow** | judge over three rows in frames, flags, light on all | flags run left to right, belly opens | openAt |
| **isomaze** | slanted labyrinth with a far room and its flag, small one with a false flag | flag grows, false one pops and loses pixels, lines cool from red to blue | flagAt cheatAt sign |
| **threeplot** | three red ones with false flags | look round, hide flags, speech plates with signs fill the picture, red word | hideAt whispAt dropAt wordAt word note |
| **hushcrowd** | eighteen in a pool of light, eight flags, judge | judge fades in, flags drop, judge leans over | judgeAt hideAt leanAt sayAt say |
| **foldercard** | small one on a tilted card, 6 then 14 folders | folders join, all turns pink from the middle, card bends | joinAt leanAt badAt |
| **gatenight** | six-sided gate full of folders, 1100 points | points gather, one line shoots in | shootAt |
| **redtree** | tree of red lines with platforms, small ones and labyrinths | grows upwards with the camera, false flag comes near, falls to tiles | fallAt |
| **crowdpillar** | crowd of 18, judge above | heap, column, one is handed over, judge turns red | heapAt upAt openAt burnAt |
| **threestage** | three one-eyed on a stage under beams, in a laptop | grow near, camera jumps back out of the screen | outAt |
| **knotnet** | net of nodes between two cut halves | lights in waves | - |
| **twocut** | two bodies cut open, faceted virus | opens, closes, copies itself till the picture is full | cutAt closeAt leaveAt copyAt |
| **callers** | two big ones above, seven small below | call, seven turn to dust one by one | top bottom dustAt |
| **skullgate** | six-sided gate with 118 folders among points | folders turn to skulls, all turns red | redAt |
| **flashwall** | wall of 91 flat small ones | all look about and sway; single ones burst to white | lost [[col,row,from,to]] |
| **flaghill** | 88 small ones in rows on threads, false flag, red judge above | camera goes up, judge looks | upAt |
| **bodyball** | name, judge, rain of small ones, ball, question marks | one camera through all of it, 18.4 s | rows cps |
| Flat / Burst | parts of `ball.tsx`: flat small one, ball of white light | k 0-1 | used by your own kinds |
| Tiles / HalfEye / Capsid | parts of `roots.tsx`: anything falls to tiles; half of a body; faceted virus | k 0-1 | used by your own kinds |
| **twinname** | two with one name, weights, folders, gate below | second builds itself of strips, folders fly in a bow, camera sinks to the gate | buildD weightAt nameAt nameOut throwAt goAt gateAt name second note |

`nameplate` (Store and gate) can also: `short:1` (flat box, one line), `form pal` (other body), `heads [3 lines]` (code on top), `swarm:1` (thousands of points and ninety folders in the store).
Parts in `things/board.tsx`: `Pix` (unreadable text of small bars; v = changes a second, 7-9 looks alive), `PostBox`, `Tick`.

## Minds and tales (whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **grower** | drop of light becomes a small one-eyed mind | camera falls out 1.5 s, knobs, arms and six limbs grow, body sways, lid smiles | name nameAt nameOut, growAt, lidAt, from |
| **hollow** | same body, its eye is a hole | wind blows through | windAt |
| **beast** | green machine with many eyes in hard light | treads, eyes flare; side:1 = on its cables | side, darkAt |
| **fakescale** | joke scale | line runs, faces pop, the mind is pushed along | title, marks [{x 0-1,t,word,face stone human mind}], slide [[t,x]], lineAt |
| **flagline** | flags on a time line | flags pop, line runs, camera slides, bits burst | flags [{x,t,text,color,w,year,yearAt,tag,tagAt,burst}], pan, lineAt lineD steps step |
| **mirrorweb** | web in mirror order, eye in its middle | grows, camera backs off, eye opens, web turns | eyeAt, zoom, turn, look |
| **coder** | two hands on keys, coloured lines | a line every .125 s | typeAt |
| **quest** | small eye, maze, flag; then a golden tool that becomes a blade | hand brings each thing; all ways tried; 24.7 s, can be cut before toolAt | tag tagAt mazeAt flagAt goAt foundAt toolAt armsAt foldAt badAt |
| **pixelcard** | chapter card over a floor of pixels | types, lights up | small big typeAt typeD lightAt color smallSize bigSize; rows [two big lines, word by word] bigY bigSpace space smallY |
| **dollroom** | room cut open, somebody, the web with glasses | eleven things vanish in stars | ask askAt askOut, reply replyAt replyOut, sweepAt sweepD, done doneAt |
| **kneel** | king on a cloud, giant hand | hand dips, light passes | handAt touchAt |
| **goldfruit / goldhug** | fruit, child turns to gold | touch, flash; gold climbs | goldAt, goldD |
| **seatrip** | sky with a balloon, then a boat with a burning barrel and a cat, empty sea, plate | one take 11.6 s, sea never stops | say [lines] sayAt, title titleAt, note |
| **race** | three boats, trail, finish | leader runs away | lineAt |

Parts for new pictures: `Bits` (rising squares), `along`/`dl` (smooth line through points, cut at k), `Tag`, in `things/minds.tsx`; `Hand`, `Tool`, `Puff` (cloud), `Pill` (column), `Crown`, `Face` in `things/tales.tsx`.

A red glow under soft smoke must lie BELOW the smoke in the list, else the renderer can draw a bright square round the thing above it.

## Learning (own designs, whole pictures: `x:640,y:360,w:1280`, `depth:0`; times are scene times)
| thing | what it is | how it lives | own fields |
|---|---|---|---|
| **firsttalk** | small hero beside a chat, then a page of steps | bubbles type, page falls in, lines struck, stamp | chat [[me,text,at,sec]], stepsAt, title steps stamp |
| **sametask** | picture split: machine and human at the same board | pieces fly in, two stamps | name, splitAt doAt manAt stampAt, stamp |
| **kidney** | bean cut open: striped pyramids, pale middle, tube, two vessels, cap | blood in with dirt, clean out, drops down; beats | cutAt sickAt |
| **jetengine** | shell cut open, fan, wheels, fire, tail, pylon | fan and wheels turn, air streaks round and through | fireAt boostAt bare |
| **octopus** | bag, raised eyes, eight arms with suckers, funnel | arms wave root to tip, breathes, bubbles, changes skin | color2 changeAt look |
| **priceweight** | scale, same loaf, notes from a wallet, window with day and night | loaf gets heavier, more notes lift it, at last a moth | rounds emptyAt |
| **fearshadow** | cat, lamp, giant shadow, child in bed | shadow grows and reaches out, heartbeat in red; light on: only a cat | growAt seeAt |
| **bodycave**, **seabed**, **skyrush** | whole pictures, places for an organ, a sea animal, something that flies | folds breathe; light shafts, weed, fish; clouds rush | speed (skyrush) |
| **moviemonster** | the machine monster, a cinema | picture shrinks onto the screen, screen off, question mark drops | shrinkAt offAt dropAt |
| **typepage** | typewriter and page | keys flash, letters come, red line, push in | text typeAt cps name pushAt |
| **digitwall** | wall of digits, number, counter with a clock | camera falls back, rows drift, seconds then years | number numAt countAt years |
| **twomonths** | four people at a desk, board, calendar | they blink, nod; sheets fly, hair turns white, beards grow | title titleAt, monthsAt, runAt runD |
| **cardlesson** | machine as big as a room, one with cards | tape reels, lamps, eye looks at the card; counter, arrows red and green | cardsAt [[t,side,guess]], rush [from,to,n0,n1] |
| **trainer** | net of balls with numbers on its links, picture left, two answers right | light runs forward, red runs back, numbers change, gold at the end | zoomAt inAt wrongAt fixAt rushAt rushEnd againAt knowAt, note |
| **nextword** | line of words, three offers with bars, small mind | offers pop, one flies into the line | start, steps [{t,d,w[3],win}] |
| **feeders** | crowd from behind, small mind over them in the sun | bits rise from each hand; talk, book, picture | gifts [t,t,t] |
| **mirroreye** | the big eye, a crowd in its pupil | pupil breathes, arms wave | askAt |

`mirrorweb` with `noEye:1` keeps its middle dark; `beast` with `ask:1` ends in a big question mark after `darkAt`; `mirrorweb` with `torchAt` lets somebody shine into the dark hole; `from` skips its black start; `niche` with `awake:1` has light running in its cables. Parts: `Mind` (small one-eyed hero), `Cat`, `Dog` in `things/learn.tsx`, also `Man` (somebody at a desk, `old` 0-1 turns grey).

**The same thing for another topic:** maze = any task; store = market, bloodstream, class room; islands = shops, hospitals, countries; critter = germ, coin, voter, cell; strata and cutball = earth, tooth, skin, onion, company; board = any choice.

## Forces, animals, stars (`engine/src/things/nature.tsx`; own drawings, movement measured on open footage: `library/nature.json`, `example/nature`)
Whole pictures unless a width is given. Helpers to use again in new things, at the top of the file: `ribbon` + `swell` (line that swells and tapers), `hook` (crescent of light), `crown` (tree or cloud outline), `Orb` (ball with a dark side), `Rock` (stone lit from a point), `Dark` (black room). `pace` = times faster than the measured film.
| kind | how it is built | how it lives | keys |
|---|---|---|---|
| **blast** | charges, thin dark jets of unequal height, stones, pale dust at the foot | fire .5 s, jets at once wide, dust after 3.5 film seconds | at pace color2 sky |
| **lavafount** | crater, four layers red to yellow, 380 drops, three streams | wall swells each 2.7 s, drops in arcs that darken | at n sky |
| **geyser** | dusk valley from pieces: Plume (one lobed line, four tones), fountain in four tones with falling tongues, pool with five colour rings, WideTree, Bank, Strips, Leaves near the camera; the low sun lights every right edge | steam first, water at waterAt, leans with wind | at pace waterAt wind |
| **flier** (w 380) | bird from the side, eight feathers in a fan, wing passes the viewer | bends, leaps, beats, sinks; `stay:1` on its place | flyAt beat pole color2 |
| **meadow** | sky, heaped clouds, hills, near bushes; `planes` for front and back | clouds grow and drift | planes color sky |
| **jelly** (w 200-420) | bell with ribs, red inside, eleven threads, five arms | pushes, jumps ahead, arms late | beat rise n color2 |
| **school** | 110-150 small fish in depth, light runs through | all one way; `gap:[x,y,r]` a hole round a hunter | n vx gap gapV |
| **liftoff** | rocket, tower, four-layer flame, clouds to both sides | burns, then climbs; sky turns gold | at pace color |
| **sunstorm** | rim of a sun, loops of threads with running drops, bright feet | a strand is thrown out, hangs, pales | at again |
| **twinholes** | two Whirls of fat crescents with black cores and gold inside, in one violet blot, wide crescents of the shared stream | 49 degrees a second, seen from aside; `closer:[[t,share]]` | turn closer tilt |
| **pulsar** | BandBall, Threads with funnels of strands, faint Rings, two RayBeams on indigo night | beam swings 10 degrees in .3 s | beat lean r |
| **cupflame** | bowl of nested crescents with capsules in a round lab (Hatch), two arms with a rim in the colour of the flame, soft shadow, blurred cable near | dies: rose goes, shrinks, two crescents, one, dark | outAt outD |

## The hundred years (`things/bright1-8.tsx`, whole pictures; first ones drawn by the H-laws; colour plan = ground / hero / others / light). The approved look `bright`; the same scenes in the look `night`: **n_stool n_left n_year n_coin n_hunt n_rust n_week n_doors n_town n_paint** (`things/night1-3, 6-8.tsx`) The same scenes in the look of every new film, `rich` (all details, all colours): **r_stool r_left r_year r_coin r_hunt r_lock r_exam r_rust r_week r_doors r_town r_paint r_crib r_turn** (`things/rich1-10.tsx`): copy from these first. For the phone, tall: **rt_stool rt_left rt_year rt_coin rt_crib rt_hunt rt_lock rt_exam rt_rust rt_week rt_doors rt_turn rt_town rt_paint** (`things/richtall1-8.tsx`, in `<Tall>`). The true story of a borrowed name (tall, `andrea1-6.tsx`, cast in `andreacast.tsx`): `an_clinic`, `an_missing`, `an_wear`, `an_card`, `an_whisper`, `an_two`, `an_know`, `an_secret`, `an_bank`, `an_dolls`, `an_court`, `an_coin`; model sheets `an_cast`, `an_castwalk`.
| thing | what happens | colour plan |
|---|---|---|
| **h_stool** | robot arms cook and build in a hall, then light on an empty stool | hall violet-indigo / house orange-coral / arms violet, cyan joints / light mint |
| **h_left** | things people do for love gather round the empty stool | hall violet / things coral, orange, pink, yellow / light turquoise pool |
| **h_year** | machine with an eye swallows guesses and rolls out a year | ground teal-indigo / body coral to yellow / slips lime / funnel pink |
| **h_coin** | thick coin tossed over a village | sky violet-magenta / coin gold with coral rim / clouds blue and pink / plate cyan |
| **h_crib** | sleeping baby in a cradle; a line of light counts age 8, 30, 67 up to 90 | room violet-indigo / cradle coral-orange, blanket lime / lamp yellow / moonlight turquoise |
| **h_hunt** | above a child learns to walk, below AI robots test liquids until one pill is right | above orange-pink, below blue-teal / clothes lime, socks mint / liquids lime, pink, orange |
| **h_lock** | from a child into the body: a protein whose shape nobody knows, found by the AI, pill fits | ground violet-magenta / balls navy, then coral-pink / man orange, blue, green by feeling / light cyan |
| **h_exam** | doctor and AI helper at a bowel examination; helper off, he misses the growth | room blue, green, blue by feeling / bowel magenta / growth orange / helper cyan |
| **h_rust** | attic: her bicycle rusts and falls apart, string snaps | attic indigo-blue / bicycle coral / guitar orange / light turquoise / ivy lime |
| **h_week** | clock promises a 15 hour week, then drowns in paper at night | day yellow-orange, night violet / clock coral / table blue / lamp and bells turquoise |
| **h_doors** | ring of ten doors, one black one breaks open onto an empty street | hall magenta-violet / doors blue, pink, violet / danger green on black / lamps yellow |
| **h_turn** | two of three gates open to morning, one stays shut | night violet-blue, then meadow lime / gates sky blue / stone orange / sun yellow |
| **h_town** | robots cook, build and heal in a bright town, old woman waves from the balcony | sky blue-cyan / towers in five hues / robots violet / clothes magenta, lime |
| **h_paint** | at dawn an old woman paints badly and happily, the cat judges | room pink-gold (bliss) / cardigan violet-magenta / picture blue-green / plants green |

Pieces out of them for other films, 57 of them (`parts.py find WORD`, `parts.py show NAME`): ToyBike, ToyGuitar, SeatStool, Slips, SproutBed, ToyKnight, ToyBall, ToyArm, ToyBrush, ToolWall, ToyBrick, WorkHall, RollDrum, EyeDial, PaperHeap, GlossBalls, ToyPill, Vessel, Villi, CellPal, ScanLamp, SeekerMan, Snail, ToyGirl, DocFace, LampEye, DocMitt, AtticJunk, Ivy, WallPhoto, ClockMan, HolidayChair, ToyCup, FlyPaper, DeskScreen, WheelRoll, FaceMedal, NightPlant, ToyBird, ToyDuck, BabyAsleep, Molecule, LabGlass, LabBot, OldHead8, Gran, SleeveOne, BrushFist, BotArm, PaintCat, Plant8, Tower8, ToyCog, ToyCoin.

## Tried and kept: test sheets, first builds (whole pictures; not finished scenes)
| thing | what it is | use |
|---|---|---|
| **actors**, **pawone**, **pawsheet**, **toons** | sheets: every pose and face of `Actor`, one hand large, all hands, the simple heads | look before drawing people |
| **mvwalk**, **mvrun**, **mvstairs**, **mvladder**, **mvlift**, **mvpush**, **mvthink**, **mvscare** | recorded movements worn by a plain figure (`moved.tsx`) | choose layer one of a person |
| **figsofa**, **figcrowd**, **figcar**, **figcliff**, **figjar**, **figmap**, **figdust**, **figtaste**, **figglow** | the figure kit in nine places (`figure.tsx`); judges: 48, hard shade over the face, thin necks | only as warning and for the places; people from `bodies.tsx` |
| **c_stool**, **c_year**, **c_coin**, **c_crib**, **c_hunt**, **c_scope**, **c_fold**, **c_lock**, **c_exam**, **c_rust**, **c_week**, **c_doors**, **c_turn**, **c_town**, **c_paint**, **c_left** | first build of the film of the hundred years (`century1-6.tsx`): stool, calendar, coin, cradle, search in the bowel, lens, folding, protein as lock, doctor, robot, week, doors, turn, town, painting woman; judges 40, 45 | replaced by `h_*` in `bright1-8.tsx`; kept for some of their parts |

## Upright whole pictures (`example/short`, x 360, y 640, w 720; learned from R8)
| kind | what | lives by | say |
|---|---|---|---|
| **tablehook** | huge face behind a table, title in lines, two things on it, stars | head sinks, eyes on the thing, lids fall and rise; `back:1` = the camera comes out of the thing (loop) | title [3 lines], words |
| **starnet** | net of cells with eyes | points run along the threads, each cell gets a rim and looks up | name, words |
| **driftoff** | whole person before dusk clouds, then in a bright world | lifts off and tumbles by the measured body | body {id}, dreamAt, words |
| **dropwhirl** | the same world dark, three signs of fear, whirl, two words in square letters | person shrinks and turns, words fly in from behind us | body, wordAt, word [a,b], words |
| **tripdive** | person walks, trips, falls, sinks | ground tilts away, water line passes the body, below it one flat colour | body, words |
| **ballmix** | balls of three colours with plates | drift together, a fourth fills the gaps | names [3], mixName, mixAt, words |

Parts in `things/drift.tsx`: **`Drifter`** a whole person whose limbs are one bending line, moved by any row of `library/bodies.json` (`joints(bodyRow(id,t))`) or by positions read by eye (`keyJ`); `flat` = only a shape. `Pill` name plate, `Cap` spoken words, `Dream` world.

### From R9 (`example/month`, parts in `things/organ.tsx`)
| kind | what | lives by | say |
|---|---|---|---|
| **glowhook** | person with a ball of light in the hands, title in rims | rays turn, arms circle, camera goes back to the whole body | title, words |
| **organdive** | one pink organ in six sizes, signs 1/3 2/3, lens at both ends | line burns, stream falls, vessels curl, bars fill | signs, names, words |
| **eggchoice** | seven eggs with an eye, one opens | dark goes over them, neck opens, shell crumples and sends dots | names, words |
| **wallgrow** | wall as a slope | dots rain on it, it swells, frilly shining edge | name, words |
| **emptybars** | two bars, question and cross signs, golden sign | bars sink, colour leaves, all falls, pattern comes up | names, words |
| **patternsit** | full pattern that becomes a sitting person, room, table | dark is cut round it, room fades in | name, words |
| **bulbhits** | end of a nerve, bars, balls, triangles | hits shake the bars, triangles push balls out | names, words |
| **cloudrise** | person with aching head, storm, small person on a raining cloud | camera rises 2400 px, light in three clouds | name, note, words |
| **medfall** | things of help in a dark circle, then light | fall and turn, land with a jump, light in one frame | words |
| **crowdlens** | endless rows of people, round picture of the first person | camera back evenly, circle opens | words |

### From R10 and R11 (`example/awake`, `example/dry-tap`, parts in `things/water.tsx`)
| kind | what | lives by | say |
|---|---|---|---|
| **xraycables** | head and chest in section, button, nine cables | press, plugs dock, needles go in, heart beats | button, note, words |
| **brainnight** | brain from the side, day-night switch | lumps grow, night, drops wash them, camera in | names [2], words |
| **netflood** | star cells on black, lumps | flood of round edges runs through | words |
| **halfturns** | big face, open forehead, two halves | washed in turn, eyes follow | words |
| **globetap** | globe with a tap, title | seas sink, water runs | title [3], words |
| **lakerain** | sun, lake, switch, cross clouds | lake empties, camera to the sun, rain | words |
| **pipestank** | three round windows on pipes, glass tank | camera along the pipes, level falls, letters become a name, arrow | name [2], words |
| **aquifersink** | cut ground with water between stones | level sinks with its plate | name, words |
| **blastsky** | blast of round clouds by a river, sad sky | swells, camera straight up, speech sign | say, words |
| **meterday** | pump with a meter, frog, cut ground | sun crosses, digits run, level sinks | name, unit, words |
| **ringplaces** | five small places on a ring | camera rides the line, falls back | names [5], title, words |
| **globefill** | dry globe that fills | seas rise, rays shoot out | name, words |

### What will come (`things/future.tsx`, `things/later.tsx`; film `example/ai-future`)
All are whole pictures (x 640, y 360, w 1280). `cues` = list of moments of spoken words (`"l3:word"`), in the order given.
| kind | what | cues | other fields |
|---|---|---|---|
| **guessers** | hall of 27 people with answer cards under a round board | cards up, board | text; `mode:"vote"`: more than a third, "1 in 10", dark, light again; redAt (extinction), swapAt (2 in 3), whoAt goodAt |
| **cointoss** | coin that lands on its edge | throw, landing | a, b, ball + ballAt |
| **flagjump** | flag torn from a far year to a near one | stands, jump, landed | far, near, tag, tag2 |
| **yearroad** | road with dated gates | jumps (`mode:"away"`) | gates [[text, x]], barAt |
| **windowtown** | 92 windows out, 170 on | out from, to, on from, to, reasons | year, why2 |
| **hundred** | 100 people, 59 with a book, 11 of them lose it, one looks at us | 59, 11, camera, look | countAt |
| **askdesk** | YOU at the desk types a line into the big bar, presses, the picture can fly into the machine's eye | | text cps size typeAt pressAt zoomAt mood |
| **eyeend** | inside its eye: YOU and others mirrored, the order below, the answer | mirror, wave, answer | text answer |
| **duo** | the viewer figure (YOU) and the small mind before anything | come, point | px mx my ms back |
| **askline** | empty writing line that waits | | textAt pulseAt text |
| **lungsearch** | one of hundreds of molecules for scarred lungs | lungs, search, found, lands | |
| **trial** | two people blow balloons, dashed line = start; then many open ones | blow, more, less, many | whyAt doseAt dummyAt |
| **doubling** | rule with a stop watch, then a strip that doubles, then three steps with their own year and number (never units on the bars) | person, seconds, minutes, hours | plateAt watchAt fromAt x2At monthsAt steps [[year, number, unit]] |
| **clearroom** | "clean my room" to the letter | ask, answer, sweep, done | noticeAt |
| **laundry** | mountain of clothes | sock | year, sub |

Also there: `who(i)` the same person for the same number, `YOU`/`YF` the viewer figure, `walk(t)` a walk for `Actor`.

Parts to use anywhere: **`Earth`** globe with `lvl` 0-1, **`Sun`** (look, lid, sad), **`Mood`** cloud with a face (mood 1 cross, -1 worried, shut, blush), **`SideBrain`**, **`HalfBrain`**, **`Tag`** pill of several lines that opens from the middle, `Plate`, `Sign` (step sign with number), `Bar`, `Light`, `Head`.

**Places rebuilt from single studied shots** (whole pictures, `example/depths`): `whirlfall` r7 59 · `fieldball` r7 84 · `ringball` r7 16 · `firesea` r7 57 · `hatchroom` r7 4 · `heapblast` r11 11 · `forkwall` r7 41 · `streetbolt` r7 39 · `holesea` r7 15 · `windstreet` r7 21 · `layercut` r7 106 · `crystalland` r7 81 · `citywave` r7 47 · `speckmist` r7 100. Their pieces, with properties and marks, are in the store: `tools/parts.py find WORD`.
Living places (`example/living`): `guardarms` r3 9 · `swellwall` r3 34 · `ruffwatch` r3 12 · `legcrowd` r3 23 · `germcoast` r3 32 · `greategg` r2 10 · `nervedirt` r10 9 · `nervecross` r8 4 · `brainmap` r10 7 · `beastrow` r2 5 · `eyejungle` r2 21 · `reefsun` r5 9 · `flyerland` r5 10 · `antduel` r5 3 · `pipeground` r11 14.
Made things (`example/made`): `carplant` r5 51 · `reactorcut` r5 55 · `raybench` r5 50 · `pencilhand` r5 15 · `coinhand` r5 42 · `typeclose` r5 61 · `worldbreak` r5 59 · `flightdeck` r7 2 · `gemhand` r7 82 · `readinglight` r6 164 · `papertowers` r6 196 · `signplates` r6 209 · `stagelight` r6 187 · `musicroom` r5 26 · `paintroom` r5 28 · `cloudship` r5 58 · `firstfire` r5 52.
Systems, body, road and field (`example/systems`): `serverhall` r6 191 · `threewitness` r6 194 · `mazewalk` r6 205 · `globecrack` r6 215 · `circuitmat` r6 221 · `laptopdesk` r6 226 · `towerleap` r6 146 · `cardchain` r6 153 · `ballstems` r6 158 · `eyecrowd` r6 213 · `icepress` r7 79 · `bore` r7 90 · `choiceboard` r7 113 · `twoboards` r7 52 · `gaugelist` r7 20 · `airscale` r7 101 · `colourwhirl` r7 105 · `loopgraph` r5 24 · `twistlight` r5 38 · `pullpush` r5 48 · `talkpane` r5 64 · `netbody` r3 24 · `openhead` r10 6 · `lungheart` r10 6 · `fillorgan` r8 12 · `roomcell` r2 7 · `hookcell` r4 10 · `dryroad` r11 9 · `harvest` r11 9 · `notepile` r11 19.
Ward, laboratory, maps, war, sea, food, room (`example/everyday`): `sickward` r2 34 · `needleday` r4 8 · `jartable` r4 24 · `pillrow` r4 20 · `microlab` r1 20 · `hotmap` r4 27 · `parceldrop` r4 33 · `planetcut` r7 50 · `eyenear` r7 61 · `snowday` r5 13 · `firemount` r2 1 · `bonepair` r4 21 · `bonedance` · `redbeds` r1 5 · `workshop` r5 45 · `raintank` r11 4 · `drysea` r11 21 · `cloudblast` r11 11 · `dolphinhead` r10 19 · `foodcounter` r10 5 · `twobanks` r11 10 · `couchnight` r9 16 · `pipeworlds` r11 3.
Sky, suit, news, graves, swamp, water, coin (`example/places`): `stormland` r7 3 · `balllattice` r7 80 · `suithead` r7 35 · `visorrings` r7 33 · `typetable` r5 30 · `graveline` r1 16 · `newspile` r6 171 · `runghelix` r2 12 · `shearcut` r8 13 · `swampisle` r5 14 · `starjet` r5 57 · `blockshaft` r7 89 · `timestems` r4 30 · `crowdone` r2 17 · `skycar` r2 3 · `drytap` r11 7 · `tapglobe` r11 0 · `sunlake` r11 1 · `coinbox` r11 18 · `nervecup` r9 17 · `earthwater` r11 6 · `sinkbody` r8 17.

What the films still held (`example/found`, drawn with light on every form): `galaxies` r5 11 · `cloudburst` r5 8 · `hottown` r5 12 · `golddish` `spacehouse` r5 49 · `famthree` r2 23 · `pondnight` r2 22 · `eatplace` r5 53 · `stonesea` r7 1 · `stormeye` r7 7 · `rayhills` r7 45 · `ballshells` r7 86 · `wombnear` r9 7 · `wombwhole` r9 4 · `eggfield` r9 10 · `stringroad` r2 13 · `burgershop` `breadnear` r10 21 · `rainmeadow` r11 2 · `waterring` r11 15 · `dishtray` r4 3 · `growthwall` `rodwater` r3 35 · `stormheap` r9 19 · `sidewalk` (walks) `sidestep` (runs) r8 15 · `boughbirds` r5 79

Second look at the films (`example/second-look`): `headcinema` r5 1 (who watches is seen from behind, what is watched is a head opened) · `cardgrow` r5 4-6 (one story becomes two, then four) · `deskside` r5 16 (work begins: person from the side in one lamp) · `deskface` r5 17 (the same work from the front: patience goes) · `papersmall` r5 18 (camera back: small among flying sheets) · `deskhot` r5 19 (anger very near) · `papercone` r5 20 (tiny in a cone of light, failed sheets everywhere) · `badpaint` r5 29 (a painting that goes wrong with every dab) · `yearrun` r5 47-60 (history run: plate stays, year and picture change) · `braidface` r5 62 (two that need each other climb as a braid) · `cardhall` r6 147-150 (a newcomer passes a trap that tries it and is shaken off) · `eyewindow` r6 154 (camera goes into a frame to who waits behind) · `ballrows` r6 155 (one crowd is sorted: how many are different) · `redwire` r6 156 (damage runs from station to station) · `ballpaid` r6 159-160 (the judge pays the crowd for the wrong thing) · `wallout` r6 161-163 (loss of nearly all in seconds, one is left to call) · `beamlap` r6 165-166 (the way in: one screen) · `gateloss` r6 168-169 (gate opens, then all behind it is taken) · `wellmaze` r6 170 (one source, and all who hang on it) · `newsrun` r6 172-178 (the news runs over itself, a new state every .85 s) · `tileburn` r6 179-181 (one page of many burns) · `pageinfect` r6 180 (one page seen near: turns red and passes it on) · `tilespread` r6 183 (it is not one place) · `smallwatch` r6 182 (one small watcher, a list, an alarm, a germ that dries up) · `hallrun` r6 184-189 (from the crowd in the dark to the one on the stage) · `doorsdark` r6 192-193 (doors shut, one red point stays) · `coneloss` r5 22-23 (all is lost: the same place loses its colour) · `floatgold` r5 40-41 (idea arrives: light in the head, then all is gold) · `darkbite` r5 63-67 (temptation: the one light in the dark is eaten) · `dustwork` r5 69-71 (failed work, cloud of blows, finished work) · `noisebreak` r5 76-77 (noise breaks and three worlds get their colour) · `threewindows` r5 78 (three tries in a row, the last succeeds) · `treewhip` r5 80 (thrown up: camera follows out of the picture) · `glassbolt` r7 36-37 (danger seen in the glass before the eyes) · `creepbolt` r7 38 (one bolt in slow time) · `fallbolt` r7 39-40 (camera falls with the bolt until it hits) · `ringhalves` r7 44-45 (the same sound here and there: two halves) · `listenhorn` r7 46 (the listener, then the camera leaves for a forest of bolts) · `wavebolt` r7 47-48 (a sound that does not end) · `longfall` r7 55 (one camera falls through five colour worlds) · `firedrops` r7 56 (the deep glows: two fall among drops) · `scanfan` r7 64-65 (a machine looks into the deep) · `splitballs` r7 66-67 (what sticks together comes apart) · `firedrop` r7 70 (hotter and hotter until white) · `lightface` r7 71-73 (blinded, then the eyes open) · `pastelstrips` r7 74 (a white world nobody expected) · `ringnames` r7 76 (cut ball, ring by ring with its name) · `groundburst` r7 77-78 (ground breaks, crystals stand) · `meltmap` r7 91-92 (what we thought to know melts to a question) · `twocards` r7 93 (one done, the next opens) · `tiltjump` r7 4-5 (out of the room: the floor tilts, both jump) · `globewhirl` r7 6 (seen through the glass: where they fall to) · `pairdive` r7 8 (two dive side by side) · `windhalf` r7 9 (one in the wind, near) · `hazefall` r7 10-12 (tiny before huge soft bands) · `firetails` r7 13-14 (speed becomes fire) · `frostview` r7 17 (cold grows in from the edge of the glass) · `cloudwindow` r7 18 (cloud towers with one window of light) · `sweptaway` r7 22 (what stood there is gone in .6 s) · `layerdive` r7 23 (falling back until only a spark is left) · `coldshield` r7 24-31 (hands freeze, then the shield shuts) · `colourway` r7 111 (the whole way back in 6 s) · `seareturn` r7 112 (home again: sea and ship) · `crescentend` r7 114 (last look: a crescent in black) · `towerrise` r6 196-200 (rise faster and faster to where the watcher sits) · `watchchain` r6 201-203 (who watches the watcher: bigger behind bigger) · `gatelens` r6 204 (two beams search the folders) · `friendmask` r6 206-207 (the kind face is a mask, the maze grows behind it) · `crownflash` r6 208 (it changes its rank in a flash and leaves) · `sevenred` r6 210 (one after the other falls, last the seventh) · `framegiant` r6 211-212 (the giant was only pixels) · `worryglobe` r6 217-218 (all worry about one globe) · `torchfloor` r6 219-220 (somebody looks and finds the one that is ill) · `wallfall` r6 222 (lamps die one by one, the wall breaks).
The same, upright (`example/second-look-tall`, stage 720x1280): `sinkopen` r8 0 (title opening: large face, thing on the table) · `splitopen` r10 0 (title opening out of the dark with split colours) · `starwake` r8 5 (a thought runs through cells that wake) · `dreamdrop` r8 8-10 (from bliss into the fall, then its name) · `trunkcut` r10 12 (healthy and ill, one cut, border wipes over) · `halfbear` r10 18 (two share one head: the comparison) · `mapslide` r11 8 (where: map slides, places pop) · `mapneedles` r11 20 (growth per region while the year changes) · `hiveride` r9 7 (camera rides with a drop, falls back, lens).
Second look, the villain films and more (`example/second-look`): `lightcreep` r7 0,54 (light creeps over a ringed planet while the camera comes nearer) · `windwatch` r7 19 (helper holds a wind wheel into a storm, the screen says that it listens) · `starthrough` r7 32 (a small light falls through layers of cloud, hidden and seen again) · `isitover` r7 34 (out of the front window at night, the passenger asks whether it is over) · `foxnoise` r7 43 (noise bites into the ears of one with closed eyes) · `hotbubble` r7 49 (two in a glowing drop shoot down) · `icebreak` r7 58 (somebody breaks through a bright ceiling into the deep) · `sockwash` r7 60 (two pulled round in a whirl) · `tunnelend` r7 62-63 (face from the side at the window, violet speed turns to yellow day) · `handtalk` r7 68 (two talk with their hands, one points back, one opens the hand) · `goldsea` r7 69 (two tiny ones glide over a golden sea, hidden by a bank for a moment) · `giantword` r7 75 (two giant words over torn paper, a bar shoots out beside the first) · `lockfright` r6 151 (somebody friendly gets a name plate and a fright, a chain of cards grows out) · `cheekful` r6 157 (somebody friendly swallows a whole clump of little things) · `quotealone` r6 195 (one without a face holds a paper, the sentence writes itself beside) · `boltclimb` r6 214,216 (camera follows a bolt from the crowd up to the thing all depends on, two watch behind it) · `honeycheers` r6 225 (two shadows at night drink to it) · `stoneeye` r6 227-228 (an eye in broken stone, dark, then it opens as a slit).
Second look, the villain films and more (`example/second-look`): `whitetop` r7 83 (white land from above, two tiny ones, a trail behind them, camera back and turning) · `whitefar` r7 88 (the same land from the side, crystals near, the two far) · `doorball` r7 85 (home ball with calm lines, then it opens like a door and shows its core) · `embertitle` r7 94 (chapter title under a ceiling of fire) · `heatturn` r7 96 (heat turns from red to green without a cut, two tiny ones fall through) · `greenslide` r7 97 (two slide head down through the green) · `dusthands` r7 98 (through the own helmet: both hands, dust flows to us) · `marblerise` r7 102 (a border of living marble rises from below) · `marbleball` r7 107 (whole ball cut open with marble inside, in rings) · `marblefar` r7 108 (marble to the horizon, one dark thing drifts) · `darkhelper` r7 109 (two before the marble, the helper goes dark and wakes again) · `sparkup` r7 110 (a spark leaves upward, the corner text runs backwards) · `crackname` r2 0 (film title in a crack of light, beams turn behind, then the face behind it) · `blurtitle` r2 40-41 (title words rise before a face that goes out of focus, a white line wipes it away) · `flythrough` r2 2 (flight out of dark leaves into a bright world, somebody carries a thing) · `worldname` r2 4 (a world with its name, the picture closes to a disc and opens the next) · `calmdark` r2 6 (calm animals turn dark, eyes glow, smoke rises) · `corelens` r2 8-9 (lens on the core of a cell, then small ones leave in pulses) · `germpair` r2 15 (two cute germs talk in a lens) · `anchorhill` r2 30 (villain flies over a row of signs, the row becomes a hill).
Second look, further (`example/second-look`): `reddrown` r2 33 (everything drowns in red, a planet rises, a lens opens to one room) · `worldwindow` r5 0 (child before a window whose world changes) · `mouthfill` r5 21 (a strained face fills the picture) · `sawplayer` r5 27 (musician from near, wild drawn edges, notes as zigzag) · `starover` r5 31 (a warm star appears over somebody who gave up) · `litface` r5 33 (light comes over a face from below, eyes turn gold) · `circlehug` r5 37 (circle closes on somebody who hugs the thing) · `screenback` r5 66,68 (out of the screen to the one who sits before it, then the screen goes off).
Second look, upright, further (`example/second-look-tall`, stage 720x1280): `t_looptable` r8 23-24 (end picture is the first picture: the short film runs on without a seam) · `t_coinpush` r11 17 (somebody rolls a coin as large as they are) · `t_lakecup` r11 22 (somebody walks in with a cup before a lake, clouds with sun glasses).
Second look, the villain films and more (`example/second-look`): `hivewall` r3 1 (danger comes from one side, own wall stands on the other) · `oldgame` r3 2 (two fight in an old video game: bars, attacks, text box) · `deeplight` r3 3-6 (light under water, danger near, then both sides stand opposite) · `scopehunt` r3 7 (a ring hunts something blurred until it is sharp and has a name) · `scopecrab` r3 11 (the second hunt with another find) · `octopick` r3 8 (one with many arms gathers, thin names come) · `beetlewake` r3 15 (a signal passes, the sleeping row wakes one by one) · `threeglow` r3 20-21 (one alone, then three worlds in three upright pictures all glow) · `cavemouth` r3 22 (small swarm in a long cave, danger waits at its mouth) · `cavehide` r3 27 (the enemy hides among our own) · `flowerbolt` r3 25-26 (those who remember strike at once, then the world inside) · `glassdots` r3 28 (see-through body, dots come, red halo) · `glasspair` r3 31,38 (two bodies side by side, before and after) · `onestage` r3 29 (one stage, four pictures: grid, falling rows, body with bar, words round the head) · `curverace` r3 30,33 (race of two curves with heads, one falls to the bottom) · `fogbuds` r3 36-37 (one in the fog becomes five) · `paperstrings` r3 39 (paper person on threads, then the face of who holds them) · `outgrow` r3 40 (the line leaves the picture, the axis has to follow) · `grabtitle` r3 43 (huge claw over two people, title letters fall in) · `anchorfield` r1 0-2 (one sign of the lost, arms round it, then the whole field of them).
Second look, further (`example/second-look`): `overtiny` r1 4 (huge danger over a tiny family, light changes, one is left) · `rowfalls` r1 6 (it touches the first, the whole row falls) · `overone` r1 7 (the one above you: huge face over one on a hill) · `minewakes` r1 8 (a thing sleeps in the dark, wakes and comes) · `scrapsphone` r1 9-10 (torn headlines, the photo becomes a clip on a phone, only one word stays lit) · `shoulderphone` r1 11 (over the shoulder: somebody scrolls on) · `linetaken` r1 12 (a curve draws itself, then somebody takes the line in hand) · `threadplay` r1 13 (one hangs on threads before a huge face) · `quayslide` r1 18-19 (one time grows out of the end of another along the quay, it stands behind the houses) · `raysup` r1 21-22 (danger over the globe, light from below fills all) · `passdown` r2 16 (one passes it to some of the next, and they to some) · `sneezehit` r2 14 (it jumps from an animal to a person) · `halvescrowd` r2 18-19 (two halves: everybody caught, one caught) · `sevenlit` r2 20 (in a dark crowd light up a few, one after the other) · `stripsrace` r2 24-27 (picture strips tell a hunt and its mistake) · `netbehind` r2 28 (see-through body, somebody grows behind the shoulder, veins go red) · `trailfloor` r2 29 (a trail runs from person to person, then from town to town) · `bedeyes` r2 31-32 (seen by the sick one: own feet, own hand) · `lightpage` r2 35 (light page: scientist, pictures of what happens, newspaper) · `wardleft` r2 36-37 (ward, something passes behind, only one bed remains).
Second look, further (`example/second-look`): `hundreds` r2 38 (one becomes rows becomes dots, the dots become a face) · `tossplay` r2 39 (it plays with what it took) · `titlebend` r4 0-1 (title flies off, the picture behind it shrinks: the danger is far bigger) · `bannerpic` r4 2 (people with a banner on a light page) · `intopicture` r4 4-6 (three pictures on a page, the last becomes the scene) · `hazeburrs` r4 7 (one, then many around it in green haze) · `forkfit` r4 9 (the right shape fits the waiting arm) · `forkmiss` r4 11 (new shapes knock and do not fit) · `fourclocks` r4 12 (four in a row, the last is opened, its inside is named) · `snapcutter` r4 14-15 (a cutter that needs to close, a small thing that keeps it open) · `insideout` r4 16-17 (inside a room, camera goes back: the guards stand outside) · `ringroad` r4 18 (three depend on each other, one dies, all die) · `yearslide` r4 19 (years pass on a page by calendars and pictures) · `glassguard` r4 22 (a happy thing gets a glass over it and helpers) · `markedwall` r4 23 (crowd with some marked, the number, red glow, wiped away) · `crowdjars` r4 25-26 (crowd before medicine, one jar is only an outline) · `parcellines` r4 28 (parcel opens, goes to two, the third line is broken) · `domefade` r4 29 (the light over the town dies in steps, it comes from both sides) · `cardflood` r5 2 (cards of our own things pile up) · `posttyped` r5 7 (a post types itself, its picture changes with the lines).
Second look, further (`example/second-look`): `threegold` r5 32 (three slanted pictures, everybody jumps) · `roomgold` r5 34 (a face at the paper, the room turns gold) · `codehost` r5 39,43 (the one at the keys: every key lights, shows what he takes) · `alonedark` r5 44 (one at the screen, all around is dark) · `badbeam` r5 46 (a wrong copy stands in the light) · `pixsharp` r5 65 (a picture gets sharp step by step beside the wish for it).
Second look, upright, further (`example/second-look-tall`, stage 720x1280): `cupplug` r8 1 (a plug fits the cup, nothing goes through any more) · `headlit` r8 2-3 (head from the side goes dark, the brain lights) · `mapgone` r8 6 (sense of place: the map is lost) · `liftfloat` r8 7,22 (somebody floats into clouds) · `zigrest` r8 11 (the same again counts less each time) · `cutgone` r8 14 (the string is cut, the weight is gone) · `airsink` r8 16,18 (dives from day into dark as a red shape) · `stormballs` r8 19 (three dotted arms make one storm) · `bedtruth` r8 20-21 (close tired face, then the whole room) · `couchbrain` r10 1-3 (from the armchair to bed, the brain over it from waking to sleep) · `gapcloud` r10 4 (thought cloud with a sentence that has a gap) · `oddthought` r10 14-15 (a strange thought grows out of the head) · `brainfeed` r10 16 (head open, it eats, the meters stay full) · `hosesuit` r10 20 (somebody in a suit of hoses thinks).

The approved film for the phone (`example/hundred-years-tall`, stage 720x1280; wide ones `h_*`): `t_stool` `t_left` workshop and the empty place · `t_year` counter with an eye · `t_coin` coin toss · `t_crib` cradle and the line of years · `t_hunt` first steps over a laboratory · `t_lock` protein, medicine, question · `t_exam` examination with a helper · `t_rust` bicycle rusts · `t_week` clock that acts · `t_doors` two storeys of doors, one dark · `t_turn` gates open to the morning · `t_town` town of the future, three small pictures · `t_paint` old painter and cat.
`serverzoom` (village) is a flight through a server hall, `serverhall` (systems) the still one.

Common things, drawn from the real thing without a studied shot (`example/common`): eyecut toothcut bloodrun atomshells moonnear sunfamily skywatcher hungbridge clockwall cogtrain handphone greenpower openbook keylock magnetpull steelsafe boxtv filmcam fourblade skincut earcut chessfight lawhammer cellbars warrocket

People who do something, one jointed body with lists of poses (`example/doers`): `ballkick` · `swimsea` · `boxring` · `hammersite` · `oldbench` (old person, stick, dog) · `dancefloor`

Forces of nature and organs (`example/forces`): `bigwave` `twister` `dunesand` `bergunder` `bergbreak` `landslide` `quaketown` `firewood` `junglefall` `floodstreet` `glassbreak` `snowslide` `stormwaves` `heartopen` `stomachcut` `livernear` `bowelhairs` `lungfill` `musclepull` `bonecut` `nervehand` `wombcord`

Vehicles, machines, places (`example/wheels`): `trainbridge` `cargosea` `subbeam` `heliflight` `bikerider` `motoride` `oildusk` `redrover` `cranesite` `boxport` `planerise` `barnfarm` `rockcastle` `oldtemple` `awnstreet` `homekitchen` `schoolroom` `daystreet` `robotwalk` `gearline`

Animals (`example/beasts`): `whaleswim` `sharkside` `snakecrawl` `spiderweb` `beeflower` `butterflyfly` `horserun` `lionwalk` `wolfhowl` `elephantwalk` `meadowtwo` `henyard` `dinohunt` `dinotree` `dinofly` `antwalk` `camelwalk` `penguinice`

Large faces with a feeling and its cause (`example/faces`): `faceeffort` · `facefear` · `facedoubt` · `facesorrow` · `facewonder` · `faceanger` · `facebliss` · `facepain`. Each person is fixed; new people are built from `FaceBig` and its parts in `things/faces.tsx`. Acting: `things/acting.tsx`. Hands, all moved by `act`: `PawTweezer`, `PawBlanket`, `PawMushroom`, `PawCheek`, `PawCradle`, `PawCup`, `PawPinched`, `PawFist` in `things/paws.tsx`. Weak: the outline of the head does not turn, `facepain` is restless.

People kit: `things/figure.tsx` (`Figure`, `Bust`, ten feelings, `SKINS`, any build and age), near hands and arms `things/grasp.tsx` (`Hand2`, `Arm2`, `Shaded`, `FlatFace`), recorded movement `things/bodymove.tsx` (`Moved`, `moveAt`, 44 moves in `library/bodymoves/README.md`), eight worked scenes `things/moved.tsx`. Every new person comes from here.

Animal movement, layer one: `library/gaits.json` + `things/gait.tsx`, 15 animals (horse lion dog cat cow elephant camel deer ostrich hen penguin bird ant snake fish) with true outline, joints and footfall; planted feet do not slide. What is measured, read by eye, guessed or borrowed from another animal, and the source of each, stands in the file. Every new animal starts from here.

Approved whole pictures: `parts.py find WORD` lists them as "whole picture". Take the whole picture when the sentence is about its thing, and look at it before a new one is drawn.

## The borrowed name (long true story, wide, look `rich`; `things/andrea1-35.tsx`, cast in `andreacast.tsx`)
A name is something you can wear: every scene shows that one idea with another thing. People, dog, coin, name card: read the head of `andreacast.tsx` and import, never draw a second one. Places take `at=[x,y,zoom]` and children: `parts.py find WORD` names them. Whole plan with words and light: `example/borrowed-name/film.json`.
| kind | file | shows |
|---|---|---|
| an_clinic | andrea1 | Palermo, Sicily, on a Monday in January, twenty twenty-three. |
| an_waiting | andrea14 | clinic day room, chemo chairs like armchairs of a train, patients of our own kind (grandmother who knits, boy-faced man with cards |
| an_two | andrea3 | And there's one day that gave him away. |
| an_missing | andrea2 | So who is this? He's Matteo Messina Denaro, a Mafia boss who has been missing for almost thirty years. |
| an_wear2 | andrea15 | theatre wardrobe seen from far: an endless rail of whole people as coats, the BOSS walks along it, takes the lime one, slips in; |
| an_names | andrea15 | a night market of names: stalls with thousands of name tags on strings like lanterns; |
| an_statue | andrea16 | small white hill town at night; |
| an_father | andrea16 | the father as a tall dark cypress-like figure in a cape, face only shadow; |
| an_porsche | andrea17 | a very loud own-design sports car (no real brand shape or badge) races round a baroque fountain, birds fall over, shoes and watche |
| an_lights | andrea18 | NO explosion, no victims: the bright picture stops; |
| an_tape | andrea19 | court room: an empty chair with a hat-shaped dent in the light; |
| an_beach | andrea8 | In June, nineteen ninety-three, he becomes a wanted man. |
| an_aging | andrea8 | So how do you hunt a man whom nobody has seen? All the police have is a few old photos, so a computer has to make him older. |
| an_sightings | andrea20 | a toy globe that turns under a lamp; |
| an_hague | andrea20 | cosy Dutch restaurant on a canal, tulips, steaming plates; |
| an_puzzle | andrea21 | a door opens, light falls into an evening flat; |
| an_graves | andrea21 | an evening cemetery with cypresses, lanterns and round-topped stones (friendly, no names, no cross in the front); |
| an_svetonio | andrea22 | night desk with one lamp, ochre gloves; |
| an_note | andrea7 | Each letter is folded up tiny and taped shut. |
| an_farm | andrea7 | And how do you find out that a letter is waiting? Somebody calls you and talks about sheep. |
| an_hens | andrea23 | the same farm at dawn, then in autumn: eleven caps on eleven fence posts are lifted off by white gloves; |
| an_wear | andrea2 | Five years go by. |
| an_ask | andrea24 | a small surveyor's workshop with folding rules, a tripod with one eye, rolled maps; |
| an_phone | andrea25 | the coat pocket as a cave with stone walls where the BOSS hides from telephones; |
| an_card | andrea3 | This man is the real Andrea. |
| an_faith | andrea24 | the big tag BONAFEDE splits like a biscuit into BUONA and FEDE with a small halo that is held up by a stick; |
| an_slips | andrea26 | a letterbox in the wall of a doctor's office spits slips, they pile up like snow, number roller to 147; |
| an_road | andrea28 | a coast road in the evening like a long ribbon, the BOSS in a small white car, hat out of the sunroof; |
| an_shop | andrea9 | And what does Francesco do all day? He goes shopping, like any good neighbour. |
| an_flat | andrea9 | And what does the hiding place of a Mafia boss look like? An ordinary flat in an ordinary street, with a sofa, a lot of books and  |
| an_forest | andrea27 | a village square on market day; |
| an_patrol | andrea28 | a country road between olive trees at noon; |
| an_jam | andrea28 | a wide Palermo avenue, everybody has got out and stands still, white sheets on the balconies, children with paper boats/flowers; |
| an_whisper | andrea4 | So who finds him in the end? It isn't a witness, and it isn't a spy. |
| an_chair | andrea29 | a tidy kitchen at noon, curtains drawn; |
| an_back | andrea29 | the note unrolls into a long landscape like a paper road with small signs: calendar leaf, hospital bed, drop; |
| an_sieve | andrea10 | Italy keeps a record of its patients, but the first search in the computer finds nothing at all. |
| an_photo | andrea30 | the listening room of the police with a wall of round screens like portholes; |
| an_know | andrea4 | One name, and two bodies. |
| an_sunset | andrea18 | very quiet and beautiful, no person: a child's exercise book on a window sill, crayon drawing of a hill and a sun; |
| an_dawn | andrea10 | It's still dark in Palermo. |
| an_lost | andrea13 | clinic hall: the BOSS at the desk, behind him in the queue an officer in a dressing gown with a badge on the slipper; |
| an_know2 | andrea13 | Then, in a side street, beside his car, there he is. |
| an_clap | andrea14 | the street in morning gold: a long black car door closes softly, the tag ANDREA lies on the wet pavement; |
| an_prison | andrea19 | a bare violet room with one table and one round lamp; |
| an_secret | andrea5 | Eight months later he's dead, and his secrets go with him. |
| an_price | andrea26 | the small ANDREA before a very high door, takes off the lime pullover of kindness? no: he holds his own tag, now heavy as an ancho |
| an_gift | andrea22 | ochre glove empties a coat: dozens of tags fall like leaves onto the floor; |
| an_hinge | andrea17 | two theatre curtains close over the empty coat and hat; |
| an_bank | andrea5 | Go back to August, twenty twenty-three, when the boss is still alive in his cell. |
| an_thread | andrea35 | the gold thread from the bank runs as a line through the picture from left to right: over snow mountains on the shoulders of a mar |
| an_fugitive | andrea36 | who he is and that he runs, calm places: he rises behind the town, court paper and far flashes with ten candles, empty cell, police light one step behind him while the years run |
| tw_arrive | andrea37 | morning street: man in a hat with the tag ANDREA straightens it and walks to the clinic; three officers rise behind the wall, finger on the lips (first two minutes, calm) |
| tw_caught | andrea37 | officer stops him, empty hands up; near: notebook, he touches the hat, the officer's eyes grow (first two minutes, calm) |
| tw_clap | andrea37 | people clap while the police van leaves; plane over the island lets a bunch of flowers down to three officers (first two minutes, calm) |
| tw_unname | andrea38 | a glove turns the tag ANDREA to a question mark; small man, his shadow grows behind the town, hands on the roofs, windows go out, ten candles (first two minutes, calm) |
| tw_doors | andrea38 | a row of doors through the years: he slips out one ahead of the officer; the last door is the waiting room, the list falls (first two minutes, calm) |
| tw_silent | andrea38 | asked at the table: his speech bubble is zipped shut; calendar leaves, empty chair, box shuts, the key flies away (first two minutes, calm) |
| tw_money | andrea39 | coin under the hat hushes and tiptoes off; magnifier over nine countries; company, villa, gold, bank; a share on the belt before the empty chair; three men deny (first two minutes, calm) |
| tw_wash | andrea39 | dirty coin before the mirror puts on hat, tag, moustache; through three doorways, another look behind each, clean (first two minutes, calm) |
| tw_easy | andrea40 | cell is locked, hands wiped; the officer turns to a mountain of coins in hats (first two minutes, calm) |
| tw_hotel | andrea40 | hotel at night; guest asks at the desk for the owner: empty portrait, she shrugs, the bell is a coin (first two minutes, calm) |
| tw_title | andrea40 | he takes name and coat from the line, dissolves before the moon, the coin picks up the hat, title on tags (first two minutes, calm) |
| an_wash | andrea11 | To understand what they find, you have to know how to wash money. |
| an_rent | andrea31 | a friendly shop at night like a costume hire, window full of gentlemen made of cardboard with tie and empty speech bubble, each wi |
| an_dolls | andrea6 | And behind that one account, investigators say, stand companies inside companies, in Gibraltar, in Panama, in the Cayman Islands. |
| an_paper | andrea31 | a villa on legs follows a sheet of paper like a dog follows a sausage: whoever holds the paper, the house runs after: a gull, a ch |
| an_gold | andrea32 | a small elegant old-fashioned lady of our own invention seen from behind (no likeness) with a very heavy wheeled shopping bag that |
| an_headline | andrea32 | newspaper street: papers fly off a roaring printing press, each with a big picture of the orange hat on a treasure chest (words on |
| an_court | andrea6 | Investigators say that it's drug money, and that it belongs to a convicted trafficker: the husband who was supposed to be dead. |
| an_wind | andrea33 | a hill with dozens of white wind wheels with friendly faces; |
| an_same | andrea25 | two gentlemen in the same suit, same smile, same briefcase side by side, greeting in step; |
| an_trail | andrea11 | But long before all this, in Palermo, in nineteen eighty, a judge had an idea. |
| an_boxes | andrea34 | the lamp room of an_trail: boxes come through door, window, chimney and pile up to a town of paper; |
| an_silver | andrea12 | Today, the trail of paper goes all the way round the world. |
| an_cows | andrea12 | The very first one goes out for Italy, to find the fortune of a senior Mafia man whose name is kept secret. |
| an_hundred | andrea30 | a long evening promenade: a hundred coins in hats, wigs and moustaches stroll arm in arm; |
| an_square | andrea27 | the village square of an_forest from high above; |
| an_mirror | andrea33 | tag ANDREA hangs alone in the dark on its string and turns; |
| an_coin | andrea1 | Palermo, on another Monday morning. |
| n1_city | one1 | Palermo before sunrise: dome, roofs in three rows, sea, birds, date plates; |
| n1_street | one1 | night street with lamps: a man in hat and coat walks to a lit clinic, name plate; |
| n1_drip | one1 | drip bag glows, medicine runs through the tube into a hand; |
| n1_trap | one1 | from behind a hat: police step out of the dark before a door, blue and red light; |
| n2_hands | one2 | he holds out his hands, an officer cuffs him; |
| n2_years | one2 | close face, years roll 1993-2023 and stop, he shuts his eyes; |
| n2_square | one2 | square full of cheering people, news on a big screen, flag, confetti; |
| n2_thanks | one2 | airport at dusk: a woman in a coat shakes the hand of an officer; |
| n2_card | one2 | identity card under a lamp gets the stamp FALSE; |
| n2_giant | one2 | tiny man in a pool of light, a giant in a hat with glowing eyes rises behind the town; |
| n2_hunt | one2 | officers with torches pass house after house in the rain, years run, a dark man slips off; |
| n2_chair | one2 | man at a drip, file with another name, the shadow on the wall is the boss; |
| n2_cell | one2 | cell with barred window: he sits, then only his hat is left, the tape runs without a word; |
| Moon, Sickle, Sun, Bank | noir2 (pieces, not kinds) | big moon with day and night side; cream sickle; ringed sun; round clouds; |
| Gear, mesh, Robo, Belt, tone | noir2 (pieces, not kinds) | toothed wheels that mesh, factory arm, band with ring rollers, four tones of a colour; |
| n3_board | two1 | investigator points at a wall of pictures, red threads run, years 2023-2026, files pile up; |
| n3_square | two1 | evening square: he strolls past people who greet him, question marks, his giant shadow on the wall; |
| n3_roots | two1 | small house, gold roots grow under it, towers hang from them; |
| n3_world | two1 | planet edge: gold towns grow, coins jump between them, three plates; |
| n3_grave | two1 | grave with a hat, ringed sun and big moon run, a tree of coins grows out of it; |
| n3_system | two1 | train of meshing gears, factory arms and bands of money run, the chair before them holds only a hat; |
| n3_safes | two1 | endless hall of safes, name plates flip to question marks; |
| n4_empty | two2 | officer lights up the owner, who shrugs beside an empty safe, a moth flies out; |
| n4_washers | two2 | three giant washers in a row, dirty money in, clean money out; |
| n4_posters | two2 | wanted posters of one man, ten years older each, stamp on the last; |
| n4_mountain | two2 | mountain of money into the clouds, two tiny officers, counter that never stops; |
| n4_door | two2 | iron door shuts on him, plate THE END cracks, gold runs out under it; |
| n4_line | two2 | banknotes on washing lines before the moon, tub with foam; |
| n4_street | two2 | street at night: company, flats, hotel, each with OWNER ?, hats behind the roofs; |
| n4_empire | two2 | skyline of coin towers, notes fall, a giant hat rises behind it; |
| n5_start | three1 | film projector, reels turn, a hand presses a red button, the beam goes on; cues press, beam; |
| n5_portrait | three1 | portrait in a gold frame under a lamp, brass name plate, glass cracks; cues name, crack; |
| n5_island | three1 | volcano island at dusk with towns, its smoke becomes a giant hat with eyes; cue hat; |
| n5_say | three1 | three plates side by side: bowl of koshari, cup of coffee, silver lid with a hat under it; cues second, , third, lid; |
| n5_kings | three1 | chess board, big king in a hat, small piece gets its own hat; cue hat; |
| n5_town | three1 | old hill town at sunset, father puts his hat on his boy; cues name, camera, hat; |
| n5_west | three1 | map of the island in depth, the west turns red under a hat; cues year, hat; |
| n5_riina | three1 | giant boss in an armchair, eyes in the dark, a man comes and stands close; cues still, name, fist; |
| n5_table | three1 | rows of men in hats round one glowing table; cues name, front row, light; |
| n5_right | three1 | man grows out of a giant cuff and points, houses fall and are crossed out; cues man, first cross; |
| n5_judges | three1 | court with scales, two empty chairs with robe and candle, candles go out; cues year, robes, name, name, dark; |
| n6_bombs | three2 | fuse runs past Rome, Florence and Milan, each is hit; cues three hits; |
| n6_court | three2 | hand with gavel strikes, camera runs to an open dock with an empty chair; cues strike, chair; |
| n6_ops | three2 | operations room: wall screens, crosshair on a man in a hat, rows of heads with headsets; cues man, lock; |
| n6_raid | three2 | house cut open, four rooms light up, officers with torches find nobody; |
| n6_vanish | three2 | man before a big moon turns to birds from the feet up, his hat falls; cues year, thought, birds, hat; |
| n6_near | three2 | two towns on a bent green land with pins and a road, telescope looks away; cues pin, wide, second pin; |
| n6_phone | three2 | kitchen, man with coffee, near old telephone gets a cobweb, cord is cut, globe crossed; cues web, cut, globe; |
| n6_name | three2 | bell board with names, one flips to question marks, a card is struck out; cues flip, card; |
| n6_wanted | three2 | street wall full of wanted posters, one ages; cues near, age, stamp; |
| n6_outline | three2 | officer lights the wall, the young man of the poster turns to dust, the old one walks off; cues , dust; |
| n6_hospital | three2 | man walks through a hospital corridor past doctor and nurse; |
| n6_station | three2 | man walks through a police station past officers and his own posters, turns to glass; cues smile, glass; |
| n7_boy | near1 | two grown hands lower a hat over a child's eyes; he looks out changed; cue: change |
| n7_gaze | near1 | a painted man in a gold frame, near, cracked glass; his eyes come round to us |
| n7_above | near1 | men in hats round one table from straight above, light runs from each to the middle; cue: light |
| n7_before | near1 | side of a frightened face, very near, a dark boss with lit eyes comes nearer |
| n7_decide | near1 | side of a face under a hat, the moon in the eye, the lid falls, dark |
| n7_coffee | near1 | old man near, drinks, shuts his eyes, looks aside |
| n7_alone | near1 | one lit house on the round earth, all towns talk past it, their lights go out; cue: out |
| n7_older | near1 | in the round light a young face grows old, a hat comes down; cue: change |
| n7_through | near1 | old man walks straight at us between two officers' backs, eyes go left and right |
| n7_portrait n7_town n7_table n7_riina n7_vanish n7_phone n7_outline n7_station | near1 | the scene of the same name (n5_, n6_) with its near shot cut in; same cues |
| n8_lens | near2 | the lens of a projector from the front, its blades turn open, light flickers on |
| n8_bowl | near2 | a full bowl of koshari on a striped cloth from straight above, a fork comes and takes |
| n8_cup | near2 | coffee from straight above, a lump of sugar falls, rings run, the cream turns |
| n8_flame | near2 | one candle flame very near, goes out, the wick glows, smoke climbs; cue: out |
| n8_fuse | near2 | a spark eats along a thick fuse, roofs run by behind |
| n8_listen | near2 | listener with headset in blue screen light, crosshair mirrored in the glasses |
| n8_slit | near2 | shutters of a quiet southern house open a hand wide, a hat and two eyes look out, they shut |
| n8_bell | near2 | a finger rings a bell, the name plate beside it (ANDREA) |
| n8_doctor | near2 | a doctor's face from the front, looks, blinks, smiles, while a man in a hat passes between us, WANTED behind |
| n8_start n8_portrait n8_island n8_say n8_kings n8_west n8_riina n8_table n8_right n8_judges n8_bombs n8_court n8_ops n8_raid n8_vanish n8_near n8_phone n8_name n8_hospital | near2 | the scene of the same name with its near shots, and with the change into the next scene; same cues |
| n9_bell | near3 | a church bell swings very near, pigeons fly off, roofs below |
| n9_face | near3 | an old man in a hat walks towards us, face near, street lamps run by |
| n9_drop | near3 | a green drop swells and falls in a drip chamber |
| n9_seen | near3 | one eye from very near sees police lights and jumps wide |
| n9_cuffs | near3 | two wrists, the cuffs shut one after the other; cue: shut |
| n9_watch | near3 | a watch face, hands race, the glass cracks; cue: crack |
| n9_joy | near3 | three cheering faces, flag and paper bits |
| n9_peel | near3 | the photograph on a card peels off, another face is under it |
| n9_eyes | near3 | two glowing eyes under a brim open, a small figure mirrored in them (`see:'town'`: money towers) |
| n9_alley n9_gone | near3 | a cat in a night alley; a coat on a hook whose owner is gone |
| n9_bars | near3 | an old man behind bars closes his eyes |
| n9_city n9_street n9_drip n9_trap n9_hands n9_years n9_square n9_thanks n9_card n9_giant n9_hunt n9_chair n9_cell | near3 | the scene of the same name (n1_, n2_) with near shots and the change into the next scene |
| n10_pin | near4 | a hand pushes a pin into a photograph, a red thread runs on to the next |
| n10_hiding | near4 | a man in a hat stands still in a crowd, two backs pass before him |
| n10_root | near4 | a gold root grows through the earth and breaks into a cellar wall |
| n10_bough | near4 | coins ripen on a bough while night becomes day |
| n10_nobody | near4 | a safe whose flap letters turn and end in question marks |
| n10_calm | near4 | a man with a moustache lifts his brows, a moth flies by |
| n10_wash n10_peg | near4 | a dirty note is washed clean behind the glass; a clean note drips on a line; cue: peg |
| n10_wide | near4 | a woman turns to us surprised, windows behind her go dark |
| n10_toss | near4 | a big coin falls onto a pile and stands up, money towers grow |
| n10_board n10_square n10_roots n10_world n10_grave n10_system n10_safes n10_empty n10_washers n10_posters n10_mountain n10_door n10_line n10_street n10_empire | near4 | the scene of the same name (n3_, n4_) with near shots and the change into the next scene; same cues |
| li_midnight li_only | light1 | upright: tower clock strikes twelve, a town goes dark window by window; camera leaves one window, a counter runs from 4,000,000 to 1 |
| li_blinds | light1 | upright: three neighbours look out, their blinds fall one after the other |
| li_leave li_reach li_choose | light1 | upright: light switch near; the finger says no and goes, hurries, trembles; a giant eye in the window beside it |
| li_phone li_whisper | light1 | upright: phone rings on a table, rings run in the tea; frightened face lit by a phone, a yellow eye goes past behind the blind |
| li_between li_wants | light1 | upright: street in perspective, an arm with suckers comes down; giant octopus puts out a street lamp |
| li_child li_turns | light1 | upright: a far window lights up, a child waves from it; the giant turns to it over the roofs |
| li_safe li_comes | light1 | upright: somebody from behind before a window, light off and the giant goes; light on and its eye fills the glass |
| Pieces: `Press` (right hand from its back that presses a button; use it instead of the old `Finger`, whose thumb showed the palm) `Giant` (head, two eyes, `turn`, `look`, `open`) `BigEye` (`see` = lit window mirrored) `Arms` with `chain` or `through` (arm that lives) `Blk` (house, `lit` per window) `Town` and `Street` (`dh` turns the hue) `Room` `Switch` `Nape` (head from behind) `hue` | light1 | for any night town, giant or room |
| n10_town | near4 | the two glowing eyes of `n10_eyes` with money towers mirrored in them |
| n12_split | near5 | people all round one man, seen from above; the square breaks in two |
| n12_neighbor | near5 | a neighbour waters flowers while he walks by with a greeting |
| n12_copglass | near5 | a police officer smiles, the wanted man walks by in both lenses |
| n12_knows | near5 | a man puts a finger on his lips, behind him a door closes |
| n12_ranks | near5 | people close ranks round him |
| n12_sea | near5 | a sea of the same hats and a magnifying glass |
| n12_file | near5 | a folder opens: old stories and one old photo |
| n12_target | near5 | the crosshair leaves the man and goes to the ring of people |
| n12_three | near5 | three pictures: the men, the family, the village |
| n12_luck | near6 | the office is empty, the chair still turns, the horseshoe falls |
| n12_mugs | near6 | one police photo after the other, a wall of a hundred, all threads lead to one |
| n12_hill | near6 | two officers on a hill, a farm mirrored in the binoculars |
| n12_farm | near6 | through the glass: a man bends down at a stone wall |
| n12_paper | near6 | a letter folds tiny, goes between two stones; at night another hand takes it |
| n12_call | near6 | two men on the telephone; a sheep, hay and a cheese run along the wire |
| n12_cheese | near6 | a wedge comes out of the cheese and becomes an urgent letter |
| n12_hay | near6 | the bale opens, parcels and money lie in it |
| n12_words | near6 | three cards turn round, every picture has a second meaning |
| n12_tape | near7 | a listener with headphones yawns beside the turning tape |
| n12_bored | near7 | two farmers with telephones, bored to death |
| n12_screens | near7 | an officer before a wall of screens winds the picture back |
| n12_nest | near7 | a camera looks out of a nesting box |
| n12_there | near7 | on the recording a man in ordinary clothes loads hay into a sports car |
| n12_drives | near7 | the sports car races past with hay on its back, the sheep look after it |
| n12_eleven | near7 | eleven men in a row, the threads to the one man snap |
| n12_fish | near7 | the smallest fish swims on, the whale behind it opens its eye |
| n12_clue | near8 | one in the circle lights up, the line from him becomes a heartbeat |
| n12_sick | near8 | his tired face, a red spot in the picture of his chest, the drip |
| n12_steps | near8 | glowing prints run on ahead of the torches |
| n12_cut | near8 | giant scissors cut every thread, the faces go dark |
| n12_eight | near8 | eight years pass over one shut house |
| n12_body | near8 | 2023: he sinks into his chair, his eyes close |
| n12_door | near8 | eight marks on the wall, cobwebs tear, the door opens into the light |
| Top Cap Mirror BK | near5 | person from straight above; police cap and mirrored glasses for a front face; a person from behind |
| Sheep Hay Cheese Handset PhoneMan Farm | near6 | sheep, bale, cheese with a wedge, receiver, a man on the telephone, a farm by day or night |
| Phones Car Bird Whale Fish | near7 | headphones on a front face, sports car, bird, whale whose eye opens, small fish |
| Medal Scissors Sole Web | near8 | hat in a lit circle, giant scissors, print of a shoe, cobweb that tears |
