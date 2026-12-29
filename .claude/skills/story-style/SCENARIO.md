# Scenario: how the script of such a film comes about, and how it runs by itself

`IDEAS.md` finds the idea, `STORY.md` holds the camera rules and the gates. This file holds the scenario itself: how the seven references are written, second by second, the six patterns behind them, and the file format that turns a written scenario straight into a film.

## 1 The whole way, with the command for each step
Work in `lab/`. ID is a short name such as `blister`.
| step | what | command | done when |
|---|---|---|---|
| 1 | idea: one habit, two ways, one number | `IDEAS.md` sections 2 and 3 | card has 14 of 18 or more |
| 2 | facts: two independent sources per drawn claim; open the page and note the sentence, a search summary is not enough | web | links stand in the scenario, each claim worded as its page words it |
| 3 | pattern: which of the six (section 3) | | the cause fits in one sentence |
| 4 | scenario file | `python3 tools/scenario.py new ID "A or B?" --pattern opening` | every TODO is filled |
| 5 | stage: places, tools, times in the same file | section 5 | |
| 6 | rules | `python3 tools/scenario.py check ID` | "all rules kept" |
| 7 | rough film on one sheet, about 45 s | `tools/make.sh ID OUT rough` | own eye finds no wrong step |
| 8 | stranger | `agents/blind-viewer.md` with that sheet only | tells the same story back |
| 9 | drawing: replace what looks cheap by hand | section 6 | |
| 10 | film, sound, loop and flicker | `tools/make.sh ID OUT film` | loops, 2 jumps (the cuts), -14.1 LUFS |
| 11 | judge | `agents/style-judge.md` | no FAIL |
| 12 | learn | `LESSONS.md`, new acts into `src/play.js` | |
Change the scenario file, never the film by hand, until step 8 is passed. A change of time or place costs one line and 45 seconds there; after step 9 it costs an hour.

## 2 The seven references as scripts (read from one frame per second)
Bad panel | good panel. The letters name the job of the row: **H** hook, **A** act inside, **O** what the act leaves, **T** threat, **X** turn, **B** body answers, **P** proof, **L** loop.

**Nose hair: pluck or cut** (opening)
| s | bad | good |
|---|---|---|
| 0-2.5 H | tweezers hold one hair and pull it out, root on it | scissors cut the same hair, a piece falls |
| 3-4.8 A | skin lifts like a tent round the hair, hair leaves with its white root | scissors cut one hair after another, stumps stay |
| 5-6.5 O | an empty channel fills with blood, a red lid on top | three stumps, nothing else |
| 6.7-9 T | germs fall in and fill the channel from the bottom | the same germs land on the stumps and hang there |
| 9.3-11 X | the channel bursts sideways, the skin rises | nothing changes |
| 11-16.6 B | white cells come along the vessel and close in, blood turns yellow | germs still outside |
| 17-21.5 P | one side of the nose is a red ball with a yellow point | same nose as before |
| 21.5-24 L | the ball shrinks, tweezers return | scissors return |

**Pimple: squeeze or patch** (opening)
| s | bad | good |
|---|---|---|
| 0-2.5 H | two fingers squeeze, content jumps out | a finger lays a round patch on it |
| 3-5.5 A | two nails press from both sides, the lid grows and flies off | patch lies on it like a tent |
| 5.5-6.5 X early | the sac tears **below**, content goes sideways into the tissue | white cells arrive already |
| 6.5-10 T | germs spread through both clouds | cells sit on the sac and eat |
| 9.5-16.6 B | second wave of cells, still fighting at the end | sac shrinks to nothing by 13, the patch lies flat, then goes |
| 17-21.5 P | open sore, then a pit that stays | clean skin |
| 22-24 L | the pit closes, the pimple returns, fingers return | patch returns |

**Shaving: dry or with foam** (regrow)
| s | bad | good |
|---|---|---|
| 0-2.5 H | razor on dry skin, red spots | razor through white foam |
| 3-4.5 A | blade passes, hair is cut below the surface | foam is taken off, hair is cut above |
| 5-7.5 O | a sharp point under the skin grows and comes out | blunt stump grows |
| 7.5-9.5 X | it bends over and stabs back in | grows straight |
| 10-13 B | cells come in two groups, one per hair | longer, straight |
| 13-16.6 | yellow heads | done |
| 17-21.5 P | neck with ten red bumps, curled hairs visible in them | clean neck |

**Grey hair: pull or cut** (repeat, three rounds)
| s | bad | good |
|---|---|---|
| 3-4.5 | pulled | cut |
| 5-7.5 | grows back, a little thinner; pulled again at 7.6 | grows back the same; cut again at 7.5 |
| 8.5-11 X | blood, thinner still, third pull | third cut |
| 11-13 B | inflamed, cells arrive | grows |
| 13-16.6 | scar threads fill the place, cells leave | the hair stands as on day one |
| 17-21.5 P | bald pink spot | one grey hair |

**Shower: hot or cold** (shield, each has its price)
| s | hot | cold |
|---|---|---|
| 0-2.5 H | steam, red back, camera goes from the whole man to the neck | goose bumps, blue tiles |
| 3-7 A | rain falls, the vessels swell | vessels go thin, the small muscle pulls the hair upright |
| 7-10 O | the oil layer melts off in yellow drops and floats away | oil layer gets thicker |
| 10-13 X | water balls escape through the bare surface | water balls gather under the layer |
| 13-16.6 B | surface turns to dry plates, cracks run down | calm |
| 17-21.5 P | red back with dry patches | pale back |

**Sleep: by day or by night** (cleanup, no cut into the body; one push into an opened head)
| s | day | night |
|---|---|---|
| 0-3 H | bed, sun, light falls on the eyes | bed, moon |
| 3-7 A | camera goes into the head; dark lumps on the brain | same lumps |
| 7-11 X | lumps grow and join | blue streams wash over the brain, lumps vanish |
| 11-15.8 | covered | clean |
| 15.8-21.9 P | grey tired face, half closed lids | rosy awake face |

**Mower: full price or clearance** (ledger, an advert)
| s | bad | good |
|---|---|---|
| 0-3 H | the machine, the price, a pile of money with its number | same machine, lower price |
| 3-7.5 A | notes fly off, the counter runs down to 1 | a phone finds the lower price |
| 9-11 O | nothing left to do | small part of the pile is paid |
| 12-16 X | sold to the neighbour for the **same** price, notes come back | same |
| 17-21.5 P | big sign: loss | big sign: profit |

**What all seven share, seen in these tables**
1. Second 0 is already in the middle of the act. No title, no approach.
2. At each second both panels do the **same kind** of thing; only the outcome differs.
3. The act is shown twice: from outside (H) and again from inside (A). The second time it explains the first.
4. The act leaves one **thing** (hole, point, gap, bare surface). Everything bad later uses this thing.
5. The threat visits both panels.
6. The helpers always come late, from below, in groups, and never win inside the 24 s.
7. The proof is one look: a stranger needs one second to see it.
8. The good panel ends early (about second 13) and then rests. The rest is the message.

## 3 The six patterns
Choose by asking: what does the wrong way **leave behind**?
| pattern | it leaves | sentence | running stage | fits for example |
|---|---|---|---|---|
| **position** | where a hollow organ lies against its opening | because it lies above the opening, the content runs in and stays | `side` (own film, `src/gut.js`: no stage) | lying on a side, sitting, bending, head high or low |
| **opening** | a hole or tear | because it opens X, Y gets in | `blister`, `scratch` | pulling, squeezing, piercing, scratching |
| **repeat** | a weaker thing each time | because it is done again and again, X gets less each round | `p_repeat` | pulling, bleaching, rubbing |
| **regrow** | a wrong shape | because it is cut like this, it grows into the wrong place | `p_regrow` | shaving, nails, pruning |
| **shield** | a missing layer | because the layer goes, what was held inside gets out | `p_shield` | hot water, strong soap, cleaning pans |
| **cleanup** | rubbish that stays | because nobody clears it away, it piles up | `p_cleanup` | sleep, flossing, filters, drains |
| **ledger** | a number | because it costs X now, less is left later | `p_ledger` | money, power, water, time |
Look at a pattern: `tools/make.sh p_repeat OUT rough` (add `FORCE=1`: a pattern has no text, so the rules complain). They show structure only; the topic must be your own.

## 4 Writing it: eight rows, always the same
`scenario.py new` writes these rows with their seconds. Fill them **in this order**, not from top to bottom:
1. **Proof** (16.6-21.5). What does one look show at the end? Above and below.
2. **Turn** (about 9.2). The one quick moment after which it cannot go back.
3. **The thing left behind** (4.6-6.4). What does the turn need to exist?
4. **Act** inside and outside (2.7-4.6 and 0-2.7). Which touch makes this thing? The same touch in both places, the same tool, the same direction.
5. **Threat** (6.4-9). Who uses the thing? The same visitor in the good panel, and what stops it there.
6. **Body answers** (9-16.6). What grows, what comes to help, what gathers.
7. **Loop** (21.5-24). What must shrink, close or return so that second 24 is second 0?
8. Read it from the top as "because ... therefore ...". Each row must be the reason for the next one. Then write the caption from it; if the caption needs a fact that no row shows, the row is missing.
Two tests before drawing: cover the lower panel, is the upper story whole? Cover the clock and put the rows in a wrong order, does somebody notice?

## 5 The stage: acts that play by themselves
In `src/scenario/ID.json`, part `stage`: `inside` and `outside`, each with `both`, `bad`, `good`: lists of acts. Any value may be a number or keys `[second, value, second, value, ...]`. Inside: x -3.6 to 3.6, y -3.2 to 3.2, skin at `y0` (0.1 to 0.6), vessels at -2.3, seconds 2.7 to 16.6. Outside: the chosen spot of the body is 0,0, z goes out of the skin, seconds run from -7.4 (= 16.6) over 0 to 2.7; a result starts at -7.4 and must be gone by -2. The result has to be readable on its first frame, only its last detail grows. Light outside: `key` (lamp with shadow, 1.9; `scratch` uses 3.0), `soft` (lamp without shadow, 1.7; `scratch` uses .6), `light` (direction): more key and less soft gives the skin more form.
| inside | values |
|---|---|
| `swell` | **x**, w, **h** (h minus = dent, for a finger that presses) |
| `red` | x, y, r, **k** 0 to 1.2 |
| `tint` | x, y, r, ry, color, **k**; or wave [seconds between two rings, how far, thickness]: rings that run out from x, y (cold, heat); or front (keys: the height down to which the colour has sunk) with press (0 to 1, light on its lower edge): calmer than rings, use it for cold |
| `chill` | small ice cubes that sink into the flesh: n, w (half width), front (keys: how deep they get, same as in `tint`), **k**, per (seconds for one way down), color |
| `itch` | small violet balls (histamine) that leave the vessel, rise to the ends of the nerve and burst there: x, low (as in `nerve`), n, **k** (how many are on the way), pace (how fast), per, color |
| `mast` | mast cells beside the nerve (clear violet balls full of grains = histamine); **burst** [[t, strength], …]: they jerk and grains fly to the ends of the nerve; at [[x, y], …], low (as in `nerve`), leak (how long they go on after a burst), n (grains per cell at strength 1) |
| `hole` | x, w, depth, **open** 0 to 1, color |
| `pocket` | room under the skin: x, w, **h**, **fill** 1 to 0, **mend** 0 to 1 (new skin creeps from both edges to the middle; 2 = healed and gone), color |
| `hair` | x, lean, **len** above the skin, **lift**, **curl** 0 to 1, side, **tip** (.1 = sharp), cuts [seconds], color `white`, thick, root, sleeve |
| `plug` | blood in a root channel: x, **k**, **wide**, **tan** 0 to 1 |
| `cap` | flat yellow drop of pus on top of an opening: x, r [half width, half height], y above the rim, lean, **k**, crust 1 = dark, rough scab instead of pus; dry 0 to 1 = the crust closes from the rim inwards |
| `germs` `balls` `flakes` | n, from, spread, to, r [x, y], t [first, last], travel, via [x, y] (through an opening), on `"skin"` or on `"sheet"` (they lie on the plaster and leave with it), flat (.4 = pressed flat), die [first, last], keep (share that stays), arc, color, size, seed; germs also **under** [from, to, half width] (hidden while a cloth lies on them) |
| `jet` | liquid that shoots out of an opening, falls at once and lies flat and wet on the skin: x, y (over the skin), t [first, last], up (speed), g, out (half width of the landing), n, color, small (.5 = half as big drops). For every liquid that leaves a wound: balls that float are read as bubbles |
| `cells` | n, to, r [in, out], sy, t, side (-1 left, 1 right), leave [first, last]; clump 5 = they come in groups of five; stream [x0, x1] = born on the vessel at a point that runs from x0 to x1, climbing as a chain (as in the references), mix |
| `hunt` | white cells that climb out of the vessel (**stream** [x0, x1]) and then take in germs one by one, each swelling for a moment; needs germs with `"prey": 1` written before it; t, to, r, sy as in `cells`; pause (seconds per germ), leave (share that is never caught), until |
| `blob` | x, y, r [x, y, z], **k**, color, on, lump (.4 = uneven lump, not a smooth ball) |
| `sheet` `layer` | plaster, gel, foam, oil on the skin: x, w, **th**, **up**, **dx**, color, opacity, gloss, hold (1 = lifted at its edges by fingers: sags in the middle) |
| `flow` | path [[x, y], ...], w, **k** 0 to 1, color |
| `nerve` | the nerve that feels, branches right under the skin, light runs along it: x, **k** 0 calm to 1.2 blazing; stop [from, to, until]: one branch after the other falls silent |
| `scrape` | a tool scrapes a layer off: x0, x1, depth (this stroke), **k** 0 to 1 how far it has come, **heal**. Several strokes add up; make each one narrower and deeper |
| `pool` | x, w (half width looked at), rim (where the rim is measured), top (how far below the rim), **dome** (height of the arch), to + **mix** 0 to 1 (second colour, for example blood that turns into pus) or to + **rise** 0 to 1 (the second colour climbs from the bottom with a soft edge), **k** 0 to 1, color, opacity: blood or pus that fills an opening from the bottom, level on top; soft 0 to 1 = the side walls soak into the flesh |
| `ice` | ice cubes that lie on the `sheet` written before it and leave with it: at [[x, z, turn], ...], size, **k** 1 to 0 melting; a cloth hugs them, **sag** 1.16 to 1 = it settles when it lands |
| `fibres` | scar: x, w, y0, y1, **k** |
| `tool` | kind needle, swab, tweezers, scissors, razor, finger, nail (one finger from the side, edge of the nail at the point, germs under it; `germs` 0 and deg 33 = a clean finger that presses something down; two of them at deg 78, the second with `flip` 1, pinch and lift something); path [second, x, y, ...]; **deg**, **open**, on `"skin"` |

| outside | values |
|---|---|
| place | `part` foot, hand, arm, head, back, leg (real shapes, CC0); `at` + `dir`: the skin point nearest to `at` seen from `dir`; `scale`; `rings` 4 (four times finer skin for fine marks) with `crop` 6.4 (throws away what lies farther than that); `camera` {**zoom**, **az**, **elev**, look} |
| `bump` `dome` | x, y, w, **h** (dome: a full blister) |
| `red` `paint` | x, y, r, **k**, color |
| `blob` `drops` | x, y, r, **k** / n, t, color; blob also z, lump, seed, opacity, drape (1 = lies along the curve of the skin, for crusts), fade (1 to 0: goes pale at full size, better than shrinking), soft (colour of the spots in it; its rim then thins out, `rim` .3 firm to .72 wide), edge (colour its rim takes from the flesh round it: wounds, pus; lift it by z .03), deg (turned), rough (.45 = dry shine, crusts), dull (1 = no gloss). A blob in a hole must be smaller than the hole, otherwise its walls cut it flat |
| `scab` | dried crust that lies on the skin: r [half length, half width], deg, h (thickness), wet (0 to 1, shine), **k** how much of it, fade, color, dark, seed; fall [from, to] = it lifts and drops off |
| `trickle` | wet trace that runs down over the skin: path [[x, y], ...], **k** 0 to 1, w, color, opacity, **fade** |
| `plaster` | w, h, deg, t [on, off], **up**, **dx**, **dy** |
| `scratch` | red lines that nails leave: lines [[x0, y0, x1, y1], ...], w, **k** 0 to 1 drawn, **fade** 1 to 0, raw (colour of the line), opacity: light scratches and deep ones are two acts; broken 1 = grazes with gaps |
| `fuzz` | the short hairs of an arm or leg: n, deg (along the limb), len, area [x, y], **free** (radius without hairs round the spot), under [from, to, x, y, half width, half height] (hidden while something lies on them) |
| `pack` | ice in a folded cloth held by a hand (hand = its size): t [on, off], **up**, **dx**, **dy** |
| `mosquito` | lands, stings, leaves: t [seen from, stands from, leaves at, gone at], x, y, deg, size, from, to |
| `tool` kind `claw` | a hand that scratches, seen from the back: path as for `tool`, deg = towards the hand, **open** 0 to 1 = the fingers curl one after another; roll = degrees the hand leans, + lowers the finger nearest the thumb |
| `tool` kind `nail` | one finger from the side; face = how far the nail turns to the viewer (.75 edge, 2.2 broad), flip = the same finger from the other side |
| `outside` gloss | 0 to 1: wet shine of the skin (.5 for a close view, .7 burns out); may be a key list |
| `scratch` welt | half width of the red paint round a line (.035 narrow, .06 soft) |
| `crumbs` | dry skin that flies up behind nails: runs [[t0, t1, x0, y0, x1, y1], …], n (per run), spread, color |
| `tool` | path [second, x, y, z, ...], **deg**, **tilt**, scale; `hold` 2.2 puts two fingers on it at that distance from the tip, `grip` where the coloured handle of the needle begins |
| `relief` (beside `part`) | bones, tendons, creases the plain body lacks: [{x, y, wx, wy, deg, h}], h minus = groove, `lines` n = fine creases. `wall` false: no shadow on the background. `sky` .8 = soft light from all sides, less = stronger forms. `nails` with `face: 'y'` for a nail that looks upwards (x and y are then x and z) |
**Ledger films** have no inside and outside. Their stage is one part, `ledger` (yard with a pile of notes, a counter, two signs, one thing; `p_ledger.json` is a full example, the numbers at the top of `src/v3.js` are the mower film):
| ledger | values |
|---|---|
| for both | `start` amount, `shop` (top line of the price sign), `thing` mower, cup or carton (`text`, `color`), `stays` true if it is not taken away at 15.7, `back_label`, `demo` and `note` (small line below: where the numbers come from) |
| `bad`, `good` | `sign` (left board), `label`, `price`, `moves` [[first second, last second, amount], ...] with minus for paying and plus for money that comes back, `end` [word, amount] |
| `phone` (optional, 2.6 to 9.2) | title, sub, ask, typed, button, hits [...], tag, name, where, was, now, foot [two lines] |
`check` counts the pile and compares it with the last sign. Another thing: one function in `THING` of `src/v3.js`.

Bold values may have keys. Colours by name: germ pus water clear blood wax oil flake new dirt sugar plaster gel steel, or `#rrggbb`. `inside.focus` [x, y] is where the camera goes at the turn.
Sounds come from the acts by themselves and are played by real recordings (`SOUND.md`) (`scenario.py cues`: needle pops, germs tick, drops drip, drum after the turn). Add or change one with `"sound": [["squish", 4.8, 0.4]]`; names in `tools/sound.py`.
**Missing act?** Add it to `IN` or `OUTS` in `src/play.js` (five to ten lines, a pure function of the second) and to this table. Each film leaves the box richer.

## 6 From rough to finished
The player gives shape, place and time of everything. What the judge calls cheap is drawn by hand, one place at a time: `await play('ID', { inside: side => mine(side) })` keeps the other place running. Take shapes from the finished scenes (`BRAIN.md` section 5). Body parts that carry the story from outside (nose, ear, mouth) always need this step; skin cut open usually does not.

## 7 A filled example
`python3 tools/scenario.py show blister` prints a complete one: "Blister: pop it or cover it?", pattern opening, 8 rows, 5 sources, caption, 34 sounds. It went from empty file to rough film without one line of drawing code.
