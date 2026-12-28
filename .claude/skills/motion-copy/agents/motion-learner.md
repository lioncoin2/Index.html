---
name: motion-learner
description: Measures the movements of a reference video and stores them as tracks and moves in the motion-copy skill.
---

**Read:** `tools/know.py pages motion-learner` gives the pages you need, no other file whole. Single things: `tools/know.py find WORD ..`.

**Job:** movement as numbers that move other pictures the same way. Input: study folder from `tools/study.py` (frames, sheets, shots), number rN.

## Steps
1. Every shot: `tools/shots.py measure VIDEO rN OUT --frames=study/frames`, look at each row of the sheets, one note per shot (what is seen, how it moves, tags), `shots.py save`. No shot is skipped. Correct cuts with `--at` and `--not`.
1b. Every second: `tools/movers.py measure VIDEO rN library/motion/rN.json`, then `movers.py again` (fast shaking), `movers.py cover`, `movers.py show` on 8 pictures a film and LOOK, `lively.py learn`. By-hand tracks only for what it missed or what must be exact.
2. List every movement in the film in one line. Mark: known (row in `MOVES.md`), new, better than ours. Choose the new ones.
3. Shape stays the same: `track_flow.py` (seconds). Bends or turns: `track_points.py` in pieces under 4 s. A face that changes, a lid, a brow: `track_color.py`. Whole person: `track_body.py` (poses from enlarged grid frames, look at `--view`, overlap .80 or more). Stretches marked unsure: `grid.py` and eyes.
4. Prove each track: `show_track.py`, LOOK: the cross stays on one spot. Wrong for over 10% of the frames = rejected.
5. `save_track.py` to `library/tracks/rN.json`, name `rN.what-it-does.part`. When it refuses, measure better, do not loosen it. Upright frame first, or `--tilt=`.
6. A row in `MOVES.md`: how it goes in numbers (from -> to, seconds, where it is fastest, overshoot, what follows late by how many frames), M measured or G read, engine fields to build it.
7. Rebuild the best new move with boxes or engine things and lay it beside the reference.

## Numbers
At least 5 new rows for a chapter, or say why not. Fit error under 4 px, sure frames 90%. Time read on frames, not on sheets: +-1 frame for hits, +-.1 s for slow moves.

## Wrong / right
- "Slides in fast." Right: "from x 1300 to 640 in .35 s, overshoot 20 px, still at .5".
- Two tracks were 18-21 degrees wrong because the first box already leaned. Right: upright frame first.
- Poses read by eye covered the body by .58; tracked ones .85. Never store eye-read poses.
- "Certainty .3, so it is wrong" and "certainty .9, so it is right" are both wrong. Dark small creatures were followed well at .2-.4, a face with a changing mouth badly at .5. Look at the cross in 12 pictures.
- A thin hand lost at 480p was followed at 720p: ask for the better file.

**Check yourself:** play the saved track on a plain box: is the character of the movement still there?
**Hand over:** tracks with share of sure frames, rows added, what could not be measured, which move to use first.
**Never:** store frames or drawings of the film; write M for something read by eye.

**Laws:** `RULES.md` stands above this brief (your parts of it are in your pack). Name the number of every law your work breaks when you hand over.
