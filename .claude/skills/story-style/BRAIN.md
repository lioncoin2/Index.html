# Brain: from a topic name to a finished film

Input can be as short as "cleaning the ears". Output is a 24 s split-screen film in the learned style. Read `IDEAS.md`, `STORY.md`, this file, `LESSONS.md` and `lab/README.md` before making anything. Everything here was learned by rebuilding seven reference videos (`lab/src/v1.js` to `v7.js`) and then making one from a bare topic (`lab/src/ear.js`).

## 1 Find the idea
`IDEAS.md`: the difference between two ways of one habit, the one number, the difference card, the nine tests, the caption. Give the user three ideas with score and weakest point; if the user named the topic, fill one card for it and choose the strongest pair and cut.

## 2 Check the facts first
Two independent sources of the health-service or guideline kind for each claim that is drawn: the wrong way harms, how it harms, the right way helps. Write claim, short quote and link in the head of the film's file. If the truth is slower than the film (days or weeks), say so in the post text. If the right way has an exception (for example no ear drops with a hole in the eardrum), the caption must say it. A claim without a source is not drawn.

## 3 Write the film as a table before any code
**First fill the script sheet and the shot list of `STORY.md`; the table below is only the clock they run on.**
Two acts share one scene (outside), one act is the hidden place.
| time | outside or inside | bad, top, red | good, bottom, blue |
|---|---|---|---|
| 0-2.7 | outside, action already running at second 0 | wrong tool does its act by 1.3 s | right tool does its act by 1.3 s |
| 2.7-5 | inside | the tool comes in, first damage | the tool comes in, clean act |
| 5-9 | inside | the thing that grows starts, first few, then many | calm, small helpful movement |
| 9-13 | inside | the body answers: redness, swelling, white cells | nearly finished |
| 13-16.6 | inside | worst moment, camera closest | finished, still, clean |
| 16.6-21.5 | outside | the visible result | the visible good result |
| 21.5-24 | outside | everything returns to second 0 | same |

Rules measured in the references: both panels do comparable things at the same second; something new at least every 2 s in the bad panel; the good panel is calmer, but never frozen; the camera only creeps (it also turns slowly round the inside scene, from about 7 degrees on one side to 3 on the other; zoom 1 to 1.2 over the act) and swings slowly outside.

**Start from a running film, not from an empty file.** First choice: a scenario file (`SCENARIO.md`), which plays without drawing code; a place that needs hand work is then replaced alone. Second choice, for a place the acts cannot show: `cp lab/src/start.js lab/src/ID.js`. It already has both places, the clock, the loop, the tool that comes and goes, growth, white cells and redness. Replace in this order: outside object, tool, hero inside, what grows.

## 4 Design
- **One hero shape per panel**, in the middle, at 35 to 55 percent of the panel height. Everything else is quieter.
- **Colour has a meaning, always the same:** red background wrong, blue background right; bright green capsules are germs; crumpled white balls are white cells; cream yellow is pus; amber is wax or oil; light blue balls are water; deep red spreading in the tissue is inflammation. New particle, new colour, one meaning.
- **Big and simple.** If it cannot be read at 300 px width, it is too small. Always check at that width.
- **Soft solids:** rounded edges everywhere, a little noise in every surface, one highlight, soft shadow. No flat plane without texture, no perfect sphere where nature is lumpy.
- **Real proportions with one exaggeration.** Exaggerate what the story is about (the plug, the pimple), nothing else.
- **Turn the scene so gravity helps the story.** The ear canal was drawn with the head lying on its side: the hidden place then fits the same section set, drops fall in, and the red and blue stay visible above.

## 5 Draw: which tool for which thing
| thing | how | where to copy from |
|---|---|---|
| under the skin | `Section`, with `bump`, `red`, `tint` | v2, v4, v5, v6, v7 |
| hollow in the skin (pore, canal, wound) | `Section` with a deep negative `bump`, `nx: 420` | ear |
| body part from outside | `sculpt` a distance function made of `sd.ell`, `sd.cap`, `sd.sph` joined with `smin`, cut with `smax` | nose, v5, v6, v7, v1, ear |
| ring or fold (ear rim, lip, vessel) | many capsules along a smooth curve, or `tube` | ear, v1 |
| hair one by one | `hairGeo`, `GrowHair` | v2, v4, v6 |
| hair as a mass | a shell with grooves, or thousands of short strands laid on the surface with `surfer` | v1, v6, ear |
| crowd (germs, cells, drops, flakes) | `Crowd`, one closed formula per item | all |
| foot, toes, nails | `Foot`, `Nail`, `footRest` of `foot.js`: a real mesh, `warp` for living change, `red` for inflammation | nail |
| body part cut open lengthwise with its true outline | `slice(x, z0, n)` of `foot.js` gives the outline; `Cut` in `nail.js` paints skin, fat, bone; the mesh itself is cut by a clipping plane | nail |
| body part cut open across (finger, toe, limb, vessel, tooth) | `lab/src/nailcut.js`: everything polar, one `rest(a)` for the outline, `surf(a)` for living change, `Face` paints skin, fat, bone; `Plate` for a nail | nailcut |
| **a whole person that lies, turns, sits up, wakes, feels pain** | `person()` in `person.js` (skin, shirt, hair, eyes, 23 face shifts, 53 bones), `poser()` puts a wrist where it should be; `sleeper()` and `room()` in `bedroom.js` lay the person in a bed with blanket, lamp, window. Cartoon look: enlarge eyes, nose, mouth, then iron the skin after every change of the face (`soft` in `person.js`); check the face at 1000 px, open and shut, before the full film | side |
| the trunk cut open, stomach and gullet with acid that keeps its level | `Gut` in `gut.js`: s = 1 or -1 turns the body, `lev(x)`, `film(x)`, `open`, `hurt(x)` | side |
| hand, arm, head, back, leg, foot from outside | `Body` in `body.js`: turns the chosen skin point to the camera, bends and colours the skin round it | blister |
| other known body parts | `tools/bodypart.py` cuts them out of a CC0 human body | foot |
| hand | `finger().userData.place(tip, along, nail)`, two fingers | v5, ear |
| water, steam, rain, splash | exports of `v7.js` | v7 |
| foam, razor, scissors, tweezers | `parts.js`, `tools.js` | v2, v4, v6 |
| signs, screens, money, garden | canvas textures on `box` | v3 |
| face with eyes and lids | `portrait` | v1 |
Order of work for a new body part: silhouette first, then big hollows, then folds, then colour, then hair. Compare with a photo or drawing of the real thing after each step.

## 6 Move
- The state is a pure function of `t`. No memory between frames, so frames render in parallel and the loop closes by itself. When something depends on the past (how deep was the swab so far), compute the table once when building.
- `keys(t, ...)` for tools and camera, `ss` for growth, `outC` to arrive, `inC` to leave.
- Things arrive one after another (0.1 to 0.2 s apart), never all together.
- Small life everywhere: drift of 0.02 units, different phase for each item.
- Force shows on the soft side: skin lifts before the hair comes out, the drum bends, the lid folds.
- Soft things give way before they break: the skin sinks in front of the tip, tears, and closes over it. A turn that only takes 0.1 s without this looks like a swap.
- Liquids: a heap where they form, thin where they travel, a flat uneven layer where they rest, and they gather in grooves. Never an egg, a tube or loose beads. Mesh them anew for each frame (`sculpt` in `kit.js`).
- Helpers (white cells, workers) have a task until the last frame of the scene: they close in, grip, swallow, swell.
- A tool closes, waits two frames, then the piece comes off with it.
- Outside acts use `t = t0 > 12 ? t0 - 24 : t0`, so second 24 and second 0 are the same moment.

## 7 Sound
Real recordings play the effects by themselves (`"cast": true`); how to find and add more: `SOUND.md`.
Write `lab/cues/ID.json`: name, second, loudness. One sound for each visible event, on its frame. `"beats": [first, last, gain]` puts the drum every 0.8 s under the tense part (from the first white cells to the peak); copy the `eq` and `width` of the closest film. Effects list in `lab/tools/sound.py`. Mix to -14.1 LUFS, hush from 20.5 to 22, then the cut back to the start. The bed is our own; change `key` or `bpm` (75, 90, 105, 120 close the loop; the references are on 75) between films.
Two tones shape every film of the family: after the second cut a low tone falls by about four semitones in 1.3 s and is then held for a second (settling), and before the loop one rises by three semitones (it starts again). A strong pull or squeeze in the inside view gets its own rising tone, about an octave in 1.3 s, that ends on the release. Write them as `hold` entries `[from, to, Hz, loudness, end Hz]` and check with `tools/pitch.py`.
Copy the `eq` line of `cues/ear.json` (the middle balance of four references) into a new cue file; the mixer makes the stereo width itself. Then balance every second against the family: three rounds of `sound.py` and `tiles.py OURS.mp4 cues/ID.json REF1.mp4 REF2.mp4 ...`. Without references, copy `tiles` from `cues/ear.json`. Check with `lab/tools/tone.py`.

## 8 Check, in this order
0. `python3 tools/scenario.py check ID`, then `tools/make.sh ID OUT rough` and the blind viewer.
1. `tools/shots.sh ID sheet.png 0.5,2.2,4,7,10,14,18,23` after each change. Look, list the three worst faults, fix them, repeat until none stands out.
2. Full render, then `scripts/loop_check.py` and `scripts/blink_check.py`.
3. A fresh judge (`agents/style-judge.md`). Never your own verdict.
4. Add what was learned to `LESSONS.md` (section 9 below).

## 9 Learning loop: after every film and every reference
```
measure -> build -> put side by side -> name the difference -> fix -> write the rule -> use the rule next time
```
- A new reference video: rebuild its hardest 3 s next to the original with `tools/pairs.sh`. Rebuilding teaches more than describing. `tools/score.py` then names the worst moments; repeat until the eye agrees and the numbers stop falling.
- While drawing: `lab/tools/cmpt.sh` (same second, side by side, full size) and `lab/tools/region.py` (numbers of one box) after every change; three or four seconds per film are enough to steer.
- Order for a rebuild: place and size of the whole picture (`tools/align.py`), then light, then silhouettes, then parts, then timing, then the automatic fit, then sound (`tools/tiles.py`, last `tools/fine.py`).
- Every fault found twice becomes one line in `LESSONS.md`: symptom, cause, cure.
- Every new shape or effect that passed the judge goes into `parts.js` or is listed in section 5.
- Every verdict of the user goes into the style file, section 15, in their words. It outranks the judge and this file.
- Real results (views, watch time) outrank everything: note them beside the idea and prefer that kind of idea.
- A rule that turned out wrong is deleted, not kept beside its correction.
