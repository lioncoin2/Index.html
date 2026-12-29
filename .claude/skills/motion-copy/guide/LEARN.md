# Learning from a film the user sends
For the director and the five learners.

## Steps
1. `tools/study.py VIDEO STUDY_DIR LANG`: frames, words with times, shots, sheets, numbers. Look at every sheet. Then every single shot: `tools/shots.py measure VIDEO rN OUT --frames=study/frames`, look at each row, write a note per shot, `shots.py save` (it refuses while one shot has no note). Its shot list is better than the one of `study.py`, which misses slow fades and takes big camera moves for cuts. After `shots.py save` always `tools/cards.py measure VIDEO rN`: what is not stored as a number is lost. At the end `tools/rules.py learned rN` must be clean.
2. Story: `agents/script-learner.md`. Movement: `agents/motion-learner.md`. Colours: `agents/look-learner.md` (`tools/look.py`). Things: `agents/object-learner.md`. Sound: `agents/sound-learner.md` (`tools/sound.py`). They may run together; all five for every film.
3. Trackers, all free for commercial use:
   | tool | for | speed here (4 cores, no GPU) |
   |---|---|---|
   | `movers.py measure VIDEO rN library/motion/rN.json`, then `again` | EVERYTHING that moves in every shot, no boxes by hand; first, for every film; `show` and LOOK | about 1.5 s for 1 s of film |
   | `track_flow.py` | parts that keep their shape: heads, objects, camera | 1 s for 1 s of film |
   | `track_points.py` | parts that turn, bend or are partly hidden | about 0.5 s per frame |
   | `track_body.py` | a whole person, ten joints, on a one-coloured body or a person in several flat colours (`parts`, `--soft` for limbs without joints); you give a pose every .3-.4 s | about 15 s for 1 s of film |
   | `track_color.py` | parts that change their shape: brow, lid, mouth, bolt, flame, in flat drawings; found by colour in each frame, where trackers fail | 1 s for 1 s of film |
   | `track_shape.py` | the outline of things that grow, burst, pulse or beat (blast, geyser, flame, jellyfish, wing); rise, peak and beat; also for open footage of real things | 1 s for 1 s of film |
   | `chain.py` | no tool of its own: `track_flow.py` and `track_points.py` use it to hand one part from box to box without a jump | - |
   | `frames.sh VIDEO OUT [START] [SECONDS]` | every frame as a picture, for looking and for `track_color.py` | instant |
   | `track_eye_pair.py` | a face with two bright pupils | instant |
   | `grid.py` | reading by eye where all fail | - |
   Low certainty or a fit error above 4 px is a wrong track, not a track.
4. Same movement with other pictures: `"track":{"id":"r1.villain-rise.head"}` on any layer.
5. Rebuild the richest scenes and pass `tools/match.py` (`BRAIN.md`, "Learned = rebuilt"); `tools/style.py learn VIDEO=rN` after the new seconds are in `library/worlds.json`; every scene form that is new becomes a recipe.
6. Exact copy of a film asked for: build it beside the original, prove it (`verify_eye.py`, or `track_flow.py` on both films and compare), aim under 2 px of 854, send a side-by-side.

## Who writes where
One film: `tools/study.py VIDEO study LANG`, then every shot with `tools/shots.py measure / save` -> `library/shots/rN.json`, then every second with `tools/movers.py measure / again` -> `library/motion/rN.json` and `tools/lively.py learn` -> `script-learner` writes `library/scripts/rN.md`; `motion-learner` writes `library/tracks/rN.json` and adds to `MOVES.md`; `look-learner` -> `LOOK.md`, `library/worlds.json`; `object-learner` -> `OBJECTS.md` (everything that is not a person), then `takhayyuli` draws what is missing; `sound-learner` -> `SOUND.md`. All five are done for every film: nothing on the screen or in the sound stays without an owner. One session can do them one after the other instead of starting agents. Then the director compares: what does this film do that no earlier one did? Only that is added to `SCRIPT.md`. A rule seen in one film is a habit of that film; from three on it is a rule.
**Learned = rebuilt.** Reading a film is not enough: the first result after three films was "too simple" to the user, and `tools/match.py` showed why (detail 38%, movement 16% of the reference). So for every new film:
1. Choose the 2-3 scenes with the most in them that we cannot make yet.
2. One `takhayyuli` per scene (own file in `engine/src/things/`, own test film) rebuilds it: same construction, density, light, layout, movement; own drawings.
3. Gate: `match.py REF R0 R1 OURS O0 O1 side.jpg` (its nine numbers: `tools/measure.py`): every row ok, or the reason is written down; then a fresh `film-judge` compares the pictures by eye.
   Then `tools/beats.py PRACTICE_FILM VIDEO` measures when something new happens in each new kind (`library/kind_events.json`), so that `film.py check` knows it.
4. Only then the kinds enter `OBJECTS.md`, with their weak points; the recipes enter `library/recipes.json`; what the comparison taught goes into the piece's `NOTES.md` under "What the comparison taught", then `tools/lessons.py write` brings it into `LESSONS.md`, which every agent reads.
At most three agents at once, each with one file; the director changes the engine and the documents.

What is still not rebuilt: `tools/copied.py status`, `next rN` (state: `library/copied.json`); after a rebuild `copied.py add`. Many studied shots repeat or live only from a figure of their own: those are left, and said so. Things nobody can draw yet: `tools/parts.py missing` (`library/needs.json`).

Do not store the film, its frames, its full words or its drawings in the skill.

## What went wrong while learning
- Single things on an empty background look cheap, however well drawn. Studied scenes have 5-7 planes: haze, far things, middle things, subject, things on the subject, near blurred shapes, light. Empty fields .1-.2 of the picture in busy worlds, .65 only in `lab-violet`.
- A track measures the lean from the FIRST box on. Give an upright frame first, or `save_track.py --tilt=`. Two tracks of R1 were 18-21 degrees wrong until R2 showed it; both are corrected.
- First compare a new video's words and length with `library/scripts/`: the same film can arrive twice in another quality.
- Poses read by eye covered the filmed body by only .58; after `track_body.py` .85. Never put eye-read poses into the library. The tool needs a body that stands out by colour; a person in five flat colours before a busy picture works since R8 when every colour is named (`parts`): .81 and .84. Give each limb its own tone, near and far differ.
- An upright film (9:16) needs no switch: `shots.py`, `movers.py`, `look.py`, `match.py` and `track_body.py` see it and turn their stage to 720x1280; `film.json` with w 1080, h 1920 does the same for ours. `study.py` still makes landscape sheets: cut the frames with ffmpeg.
- Videos attached in the phone app arrived at 25-26 MB each, whatever their length: 130 s in 720p, 209-319 s in 540p, 386 s in 360p. So length costs sharpness: ask for a cloud link (Drive tested: a public link of a 139 MB film came through in full 1080p with `curl -L "https://drive.usercontent.google.com/download?id=FILE_ID&export=download&confirm=t"`) or pieces under 2 minutes. Below 540p learn story, colour, rhythm and sound only.
- Ask for 720p or more. A thin clawed hand that was lost at 480p was followed at 720p (2 s of film, checked with `show_track.py`), though its certainty stayed under .5: for hands look at the cross, not only at the number.
- Still pictures twice a second are not enough to copy movement; the result looks wrong at once.
- Clouds, smoke and bodies follow the head 4-9 frames late. A character that arrives all at once looks like paper.
- Moving pieces lie under the fixed piece, with overlap. Eyes open and shut need the same head in the same place.
- One render per 40+ frames range, `--concurrency=1`, up to 4 at once on 4 cores.
- CoTracker3 tracks as well but its licence forbids commercial use; it is not used.
- A thing is tested in a real scene and measured before it gets its row in `OBJECTS.md`. The first `cloudgate` met 2 of 9 rows of `match.py` although it looked fine alone; it lacked the wind, the curls and the flat banks.
- Leave shop and sponsor parts of a film out of all numbers and out of `seen`.
- A living marble is drawn on a canvas inside the svg (`flow`); svg filters gave cut edges and ripples.
- Most films are about things, not people (the user, 28 December 2026): look for measured movement of the THING first (`library/nature.json`, `MOVES.md` last chapter). Missing one? Open footage: images.nasa.gov (API without key), archive.org with a public domain licence (`licenseurl:*publicdomain*`), commons.wikimedia.org (refuses many downloads in a row: one file, then wait). Keep numbers, page, maker and licence; never the film.
