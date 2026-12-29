# Lab: the 3D film engine

three.js scenes rendered frame by frame in headless Chromium. No generation credits. About 0.2 to 0.3 s per frame on 4 cores with 3 workers, so 2.5 to 4 minutes for 24 s.

**Set up once:** node, Playwright with Chromium, ffmpeg, python3 with numpy. Then in this folder: `npm i three@0.170.0 @fontsource/poppins` (both open source; not stored here).

## Make a film from a scenario file
```bash
python3 tools/scenario.py new ID "A or B?" --pattern opening   # or repeat, regrow, shield, cleanup, ledger; see ../SCENARIO.md
python3 tools/scenario.py check ID                      # the rules; show ID prints the table; cues ID writes the sound list
tools/make.sh ID OUT rough                               # 16 stills on one sheet, about 45 s
tools/make.sh ID OUT film                                # all pictures, sound, loop and flicker check
```
## Make a film by hand
```bash
node --check src/ID.js                                   # copy to .mjs first if node complains about import
tools/shots.sh ID sheet.png 0.5,2.2,4,7,10,14,18,23      # quick look, PW=300 tile width, WORKERS=3
tools/film.sh ID OUT                                     # all frames and OUT/ID.mp4 (SKIP=1 continues, SEC=24)
tools/get_ear.sh; python3 tools/ear.py film A.mp4 cues/ID.json B.mp4   # listens: is every effect recognised inside the mix?
python3 tools/find_sound.py search "cough"               # real recordings with an open licence: search, keep, list, check (../SOUND.md)
python3 tools/sound.py OUT/ID.mp4 cues/ID.json OUT/ID_sound.mp4
```
## Learn from a reference
```bash
tools/ref.sh REF.mp4 out.png 0.5,2,4                     # frames of the reference
tools/pairs.sh REF.mp4 ID out.png 0.5,2,4                # reference above, ours below
tools/cmp.sh REF.mp4 ID 0.5,2,4 out.png                  # the same, larger tiles (W=420): the sheet for every correction round
tools/big.sh REF.mp4 ID out.png 16.8                    # one moment, full size: use it for every new object
python3 tools/ab.py REF.mp4 ID SECOND out.png CROP       # one moment, big
tools/beside.sh REF.mp4 OURS.mp4 out.mp4                 # film: ours left, original right. Study only, never publish
python3 tools/score.py REF.mp4 OURS.mp4                  # colour and shape distance, the eight worst moments
python3 tools/blind.py mix OUT SEED REF_DIR NEW_DIR ID...   # mixing exam: pictures of both, unnamed, for a judge who knows nothing; then: blind.py score OUT 'F01=o,F02=c,...'
python3 tools/tone.py REF.mp4 OURS.mp4                   # sound: octave levels, stereo width, hush; copy the balance into the cue file as "eq"
python3 tools/fit.py REF.mp4 OUT/ID.mp4 cues/ID.json     # sound: finds the "eq" by itself; order: fit, level, fit, strikes
python3 tools/level.py REF.mp4 OURS.mp4 cues/ID.json     # sound: rise and fall per second as in the reference (mix once without "level" first)
python3 tools/strikes.py REF.mp4 OURS.mp4                # sound: how many sudden hits; the references have 1 to 10
python3 tools/onset.py REF.mp4 OURS.mp4                 # sound: restlessness in three bands (on..), swing in dB, bass and treble share; compare the numbers, not the notes
python3 tools/bands.py REF.mp4 OURS.mp4                  # sound: share per band and level
python3 tools/pitch.py OURS.mp4 REF.mp4                 # sound: strongest tone in every fifth of a second; shows missing glides and held notes ("hold" in the cues)
python3 tools/tiles.py OURS.mp4 cues/ID.json REF.mp4...  # sound: level of nine octaves in every second, written into the cues; repeat mix and tiles 3 times (replaces fit, level, bands)
python3 tools/tilt.py FILM.mp4 [FROM TO]                   # how the camera turns round the inside scene, second by second; measure it before drawing
python3 tools/align.py REF.mp4 OURS.mp4                  # is the picture only shifted, too large or too dark? run it before touching any part
tools/quick.sh ID OUT.mp4                                # test film from 48 pictures, one each half second, under a minute; good enough for score and align
tools/fit_all.sh REF.mp4 ID 2.7,16.6 WORK_DIR            # writes src/fit/ID.json: smooth zoom and shift per act (cuts as in the film, "" for none). Last step, after all drawing
tools/fast.sh ID WORK_DIR [REF.mp4]                    # judging copy: every 5th picture, sound and score, a fifth of the time. Correct on this, then draw the full film once
tools/balance.sh OUT_DIR SILENT.mp4 cues/ID.json REF.mp4  # sound: mix, measure, correct, three rounds; run several films at the same time
python3 tools/fine.py OURS.mp4 cues/ID.json REF.mp4  # after balance.sh: four layers in every fifth of a second; mix and fine three times, mix once more
tools/cmpt.sh ID REF.mp4 1,7,18 OUT.png                  # drawing: ours and the reference at the same seconds, full size, side by side
python3 tools/region.py PAIR.png tissue,100,300,300,420  # drawing: colour and fine contrast of one box, ours against the reference (PAIR.png from one second)
python3 tools/holes.py REF.mp4 OURS.mp4 [cues/ID.json]    # sound: moments in which one layer drops out; with the cue file it writes "fill" and the next mix has no holes
python3 tools/trim.py REF.mp4 OURS_sound.mp4 cues/ID.json  # sound: the opposite, cuts what is more than 7 dB louder than the reference
python3 tools/camtrack.py VIDEO FROM TO [good|bad] [ZOOM_AT_FROM] # camera of any film as numbers (zoom and shift), ready for glide()
tools/finish.sh ID OUT [REF.mp4]                         # sound, side by side, loop and flicker checks in one go
```

## How a film file looks
`export default { dur: 24, acts: [{ from, to, share, build }] }`. `build(side)` gets `'bad'` (top) or `'good'` (bottom) and returns `{ scene, camera, update(t), over? }`. Acts with the same `share` use one scene. `over(ctx, y0, t)` draws flat text.
One unit is 100 px of the panel at z = 0. The panel is 720 x 637, so x runs from -3.6 to 3.6 and y from -3.2 to 3.2.

## Parts
| file | gives |
|---|---|
| `src/kit.js` | numbers (`glide` for cameras, `keys` for things that stop, `ss lin outC inC rng noise fbm`), `sculpt paint warp sd smin smax`, `tube lumpy Crowd`, `germs cells pus`, `bg lights cam mat skinMat`, textures |
| `src/section.js` | `Section` (skin cut open; `update({bump, red, tint, topTint, side})`), hair with root and sleeve |
| `src/fit/ID.json` | zoom and shift of the finished picture over time, `[second, zoom, dx, dy]` per act and side; read by `page.html`, may be missing (the page then prints a harmless 404) |
| `src/parts.js` | `surfer` (find the surface), `GrowHair`, `March` (white cells), `stream` (cells born at one point that runs along the vessel), razor, foam, rounded box |
| `src/footmesh.js`, `src/foot.js` | real right foot (CC0), smoothed, with nails, folds, veins, joints; `Nail` with any free edge; `slice` |
| `tools/bodypart.py` | cuts another body part out of the same CC0 body |
| `src/tools.js`, `src/face.js`, `src/nose.js` | scissors, tweezers, finger with nail, nose seen from below |
| `src/play.js` | plays `src/scenario/ID.json` as a film: all acts for inside and outside, table in `../SCENARIO.md` section 5 |
| `src/person.js`, `src/body/person.js` | a whole CC0 person that can be posed, dressed in a T-shirt, with hair and face; data made by `tools/person.py` from the MakeHuman body in the `anny` package (only its CC0 part) |
| `person()` returns | `face()` (mouth has teeth and tongue), `U.mood` (blush, sick), `U.glow` (burning gullet from inside), `armsOver(order)` (arms once more above see-through organs) |
| `src/bedroom.js` | `room` (night bedroom) and `sleeper` (on the back, on a side, sitting up; blanket follows; a clear stomach with level liquid `fill`, `slx`, `slz`, acid in the gullet `acid`, `bites` that go down) |
| `src/gut.js` | `Gut`: trunk of a lying person cut open, acid with a real level |
| `src/body.js`, `src/body/` | `Body`: hand, arm, head, back, leg, foot (CC0 meshes) with a spot that can swell, redden, open |
| `src/start.js` | a small running film to copy for each new topic |
| `src/v7.js` | `voro Steam Rain Splash` |
| `src/ear.js` | ear, swab, dropper, canal with eardrum and small bones, oil, sound rings |
| `src/v1.js` | bedroom, window, curtains, head in profile with open skull, portrait with lids and mouth |
| `src/v3.js` | house, garden, signs, banknotes, phone screen, counter |

`v1` to `v7` are rebuilds made to learn. Do not publish them: their topics and framing belong to the references. New films use the parts, not these scenes.

## Drawing only what changed

When a correction touches only a few seconds, delete just those frames from the film's picture folder (`films/ID/0123.jpg`) and run `tools/film.sh` again: `render.js` keeps the frames that exist. Outside acts run over the loop point, so a change there touches the first and the last seconds. Finish with the full check (720 frames, loop, loudness, score) every time.
