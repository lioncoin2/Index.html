---
name: motion-copy
description: Learn the exact motion of a reference video (camera, characters, hands, data panels, transitions, timing) by measuring it frame by frame, then animate the user's own pictures and voice with that same motion in Remotion. Use when the user sends a video and wants "the same movement", or wants a new video (up to 16 min) built from an idea with pictures and voice they make themselves.
---

# Motion copy

The user sends a reference video; you measure its motion; they make pictures (ChatGPT) and voice (ElevenLabs) from your prompts; you put the measured motion on their pictures.

**Limit:** motion, timing, layout and rhythm are copied exactly. Characters, drawings, logos, music and script of the reference are not: the pictures are original designs. Say this once, briefly.
**Never** guess motion from stills at 2 fps. It looks wrong at once. Measure every frame.

## Part A: learn a reference
1. `tools/frames.sh VIDEO frames START SECONDS`: work in parts of 30-60 s.
2. Look at `tools/grid.py` sheets (every 12 frames; every 5 in fast parts). List shots, transitions, and what moves in each shot.
3. Track what a tool can follow:
   - face with two bright eyes: `tools/track_eye_pair.py frames eyes.json` (position, size, tilt)
   - any object, or the camera through a fixed object: `tools/track_box.py`
   Where a tool loses it (blink, blur, strong tilt) read keys from the grid.
4. Read hands and other soft shapes from the grid every 0.4 s: x, y, and the direction the fingers point.
5. Write one `motion.json`, one row per frame, in the reference's own pixels: `example/build_motion.py` (Catmull-Rom without overshoot, light smoothing, separate per shot, jumps dropped).
6. Add new moves with their measured times to `MOVES.md`.

## Part B: ask for pictures and voice
Prompts are in `PROMPTS.md`. One picture per moving part, flat green background (magenta if the thing is green or turquoise), all in one ChatGPT chat. Ask for everything a part of the film needs in one list, numbered.
Voice: write the script in the user's dialect, ~2 words per second. Facts need a source; tell the user which are unverified.

## Part C: build
1. `example/key_pictures.py`: cut out the background, remove the green edge, keep open/closed versions of a head in the same crop.
2. `example/cut_joints.py`: cut fingers at their joints and the jaw at the lip. The moving piece lies under the fixed one with ~14 px overlap, so no gap shows.
3. Scene in the reference's units, one scale to the output size (`example/src/v3.tsx`): `Head` sits on the track, `Body` follows 4 and 9 frames late, claws bend with speed, jaw, blinks on the measured frames.
4. Voice: find pauses with silencedetect, start each phrase where the reference's sentence starts. If the user wants no gaps, move the picture's times to the voice instead.
5. Compare stills beside the reference at 12+ times, fix, repeat. Then render in 4 frame ranges at once (`--concurrency=1` each) from one `remotion bundle`, and join.

## Part D: prove it
- `tools/verify_eye.py` tracks the finished render and compares with the reference. Aim: mean under 2 px of 854. First film: 0.89 px over 609 frames.
- s3 skill's `blink_check.py`: no `blink` lines.
- Send the film and a side-by-side video. State what was measured and what was read by eye.

## Long films (up to 16 min)
1. From the idea: script, then a scene table (time, words, picture, moves from `MOVES.md`, facts and sources). The user approves it first.
2. One numbered list of all pictures; reuse characters and places.
3. Build and show in parts of 30-60 s. Fix a part before the next. Join at the end.
4. A move that is not in `MOVES.md` needs a reference video: ask for one instead of inventing it.

## The example
`example/` is the first film (30 s). It needs the owner's pictures in `public/` (not stored here). Run `npm install`, put pictures in `public/`, then `npx remotion studio src/v3.tsx`.
