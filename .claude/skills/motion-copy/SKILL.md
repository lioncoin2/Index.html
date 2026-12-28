---
name: motion-copy
description: Make animated explainer films from a topic, and learn from films the user sends - both how they move (measured frame by frame) and how their story is written and why. Use when the user sends or links a video to learn from ("تعلم منه", "حلل", "نفس الحركة"), gives a topic or idea for a video from 30 seconds to 16 minutes, sends pictures or voice for a film in progress, or asks what is missing for one. Agents write the script second by second, plan scenes and movement, order the pictures (ChatGPT) and voice (ElevenLabs), then animate and judge.
---

# Motion copy
**`RULES.md` first: the laws. `tools/rules.py` checks them, `film.py render` refuses a film that breaks them.**

| the user... | do |
|---|---|
| sends a film | **Learn**, below |
| gives a topic | `RULES.md`, `STYLE.md`, then `BRAIN.md` from step 1 |
| sends pictures or voice | `BRAIN.md` step 8 |
| comes back later | `film.py status FOLDER`, then `NOTES.md` |

First use on a machine: `tools/setup.sh` (then always `~/.cache/motion-copy/venv/bin/python tools/...`). For parts that bend: `tools/setup.sh deep`.

**Limit:** movement, timing, layout, rhythm, story construction, colour worlds and way of drawing are learned and copied closely. Characters, drawings, logos, music and sentences of a reference are not: the film gets its own. Say it once, briefly.
**Never guess.** Movement is measured on every frame, facts come from opened pages, results are looked at. Tell the user what was measured, what was read by eye, what is weak.

## Files
`tools/cards.py` + `library/cards/` MEASURE CARDS of every studied shot (colours of each form, size, place, bend, light) and `tools/grade.py` the studied colour ladder over a new scene · `tools/parts.py` + `library/parts.json` + `engine/src/things/parts.tsx` THE STORE OF PIECES: drawn beside their studied shots, every new scene is built from them · `STYLE.md` the style brain: sentence -> recipe -> scene, and its three gates · `HAND.md` how the studied studio draws: cut light, people who act, rooms at an angle, one-motif backgrounds · `BRAIN.md` steps and agents · `SCRIPT.md` how to write · `ENGINE.md` film.json, layers, rigs · `MOVES.md` learned moves · `ORIGINALS.md` how the studied films are drawn, first page for every drawer · `LOOK.md` colours and drawing style · `OBJECTS.md` every thing (virus, globe, cell, city...) and how it lives · `LESSONS.md` everything that copying taught (`tools/lessons.py find WORD`) · `SOUND.md` · `PROMPTS.md` picture prompts · `library/recipes.json` 207 scene recipes (178 ready to copy) · `library/script.json` measured numbers of how the studied films talk, used by `tools/script.py check SCRIPT` · `library/imagined.json` things we had never studied, how they were found and what a stranger said (`tools/imagine.py`, `agents/takhayyuli.md`) · `library/sfx/` 78 recorded effects, 29 kinds (table in `SOUND.md`) · `library/style.json` measured ranges · `library/scripts/` studied stories · `library/tracks/` measured movements · `library/shots/` every shot of the eleven films (665): length, camera path, movement each .1 s, what is seen and how it moves; ask it with `tools/shots.py find WORD..` · `library/motion/` every second of the eleven films: each piece that moves, what flows, what pops up (`tools/movers.py list rN T`) · `library/lively.json` how much is alive at once, by kind of shot · `library/bodies.json` measured whole bodies (puppet, floating, tripping), shown by `Drifter` in `things/drift.tsx` · `agents/` 22 briefs, one job each (list by group: `agents/README.md`) (also linked in `.claude/agents/`) · `library/bodymoves/` 44 recorded human moves (layer one under every drawn person) · `library/look_lock.json` colours of 84 approved pictures, checked by `tools/keep.py` at every repair · `tools/` · `engine/` · `example/` first film: exact copy of a shot by hand-written scene, used where the engine is not exact enough; `example/scenes/` nine and `example/last-chapter/` five rebuilt scenes, the standard for richness; `example/germs/` a new subject made from recipes only; `example/dreams/` second film: every step from topic to picture order, copy the folder to continue it; `example/two-powers/` scenes of the essay film; `example/sun-journey/` eight scenes of the journey film; `example/imagined/` five things never studied before (kidney, jet engine, octopus, inflation, fear); `example/short/` six scenes of an upright film (9:16); `example/month/` a WHOLE upright short of 74 s, `example/awake/` four and `example/dry-tap/` eight scenes of two more, the three ways to build a short; `example/germ-secret/` seven scenes of the report film; `example/ai-begins/` a whole film from a topic alone, captions only, no picture ordered.

## Learn from a film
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
   | `track_eye_pair.py` | a face with two bright pupils | instant |
   | `grid.py` | reading by eye where all fail | - |
   Low certainty or a fit error above 4 px is a wrong track, not a track.
4. Same movement with other pictures: `"track":{"id":"r1.villain-rise.head"}` on any layer.
5. Rebuild the richest scenes and pass `tools/match.py` (`BRAIN.md`, "Learned = rebuilt"); `tools/style.py learn VIDEO=rN` after the new seconds are in `library/worlds.json`; every scene form that is new becomes a recipe.
6. Exact copy of a film asked for: build it beside the original, prove it (`verify_eye.py`, or `track_flow.py` on both films and compare), aim under 2 px of 854, send a side-by-side.

## Make a film
```
film/film.json  NOTES.md RESEARCH.md SCRIPT.md ORDER.md  pictures/ voice/ sfx/ music/
film.py check film | motion film [video] | cast film [ch2 ...] | render film draft.mp4 --draft | assets film | voice film | still film s.jpg 1 2 3 | render film out.mp4 [from to]
```
Missing pictures show as named boxes and missing voice as planned timing, so the user watches and corrects the whole film before making one picture.

## Lessons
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
