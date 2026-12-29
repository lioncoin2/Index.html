# Real sounds: find, file, cast

The bed (music, drum) is made in code. The effects a viewer knows from life (cough, gasp, water, gulp, wet tissue, scissors) come from real recordings. Everything below runs in `lab/`.

## Every film, in this order
1. `python3 tools/scenario.py cues ID` writes the sound list with `"cast": true`. `tools/sound.py` then lets the recordings in `sounds/` play the effects named in `sounds/CAST.json`. Nothing else has to be done for: cough, gasp, breath, squish, slosh, water, drip, pop, plop, sizzle, whoosh, thud, snip.
2. Read the shot list. For each visible event ask: does the viewer know this sound from life, and is it on the shelf (`python3 tools/find_sound.py list`)? If it is missing, search:
   `python3 tools/find_sound.py search "zipper" --max 8 --long 6`
3. Let the ear choose: `python3 tools/ear.py pick "a zipper closing" $SOUND_CACHE/zipper/*.wav` sorts the candidates; take one over z 3 ("strong"). Then the numbers: one clear hit for one event, `floor` under -40 (little room noise), `clipped` False, as long as the movement in the picture. Two takes of the same thing are better than one.
4. File it: `python3 tools/find_sound.py keep zip_a FILE --from 0.2 --to 1.1 --says "a zipper closing"`. Licence, author and page go to `sounds/CREDITS.json` by themselves.
5. Use it once: `["real:zip_a", 6.4, 0.6]` in the cues or in the scenario's `"sound"`. Use it always: add a line to `sounds/CAST.json`. Change one part for one film: `"cast": {"cough": {"use": ["cough_two"]}}`; `{"pop": null}` gives the part back to our own sound.
6. Mix, then measure: the hit lies on the frame of the event (within .05 s), -14.1 LUFS, loop check, `python3 tools/find_sound.py check` says 0 faults.
7. Listen: `python3 tools/ear.py film NEW.mp4 cues/ID.json OLD.mp4`. An effect near 0 is not recognised in the mix: louder, cleaner or another take. `python3 tools/ear.py shelf` must show no weak sound.

New machine: `tools/get_ear.sh` once (about 2.6 GB). Without it everything but step 3 and 7 works; then say that nobody listened. Mix one film at a time.

## Where the sounds come from
| `--source` | what | limit |
|---|---|---|
| `fsd` (default) | FSD50K: 51,197 Freesound recordings, labels checked by people, licence per recording. https://zenodo.org/records/4060432 | none; the lists (31 MB) come once |
| `openverse` | the largest search. https://api.openverse.org/v1/ | without a key 10 searches a day for the whole address (measured), so it can be used up by others; with `OPENVERSE_CLIENT_ID` and `OPENVERSE_CLIENT_SECRET` more |
| `commons` | Wikimedia Commons | often busy |

Licences: only CC0 and public domain. `--by` also allows CC BY, and then the author has to be named wherever the film is shown. NC, ND, SA are never taken. A licence is what the uploader stated; nobody has verified it.

## Rules of placing
- The hit lies on the event, not the beginning of the file. Passing sounds (whoosh) have their loudest moment on the cut.
- Loudness is matched the way an ear takes it (A-weighting). Matched by plain energy, a wet click came out 15 dB sharper than the thump it replaced.
- Small recordings lack body: `under` keeps some of our own low sound below them.
- Never the same take twice in a row; the caster changes takes and pitch by itself.
- One event, one sound. A new recording replaces something, it is not added on top.

## The three tools the user named
- **Openverse**: a search service, built into `find_sound.py` (`--source openverse`).
- **Earshot** (github.com/Leonxlnx/earshot, MIT): the ear. `tools/get_ear.sh` installs the version whose code was read; `tools/ear.py` uses it. The package `earshot` on PyPI is a different project: do not install it. It can also make sounds: `$EAR_HOME/env/bin/earshot make "wooden door creak" -o door.wav`; test those with `ear.py pick` against a recording before using them. Its `critique` compares with product launch films, which is another style: ignore its score here. Its `llm` command uploads the sound to Google: never without the user's yes.
- **Real SFX** (github.com/Clipwing/skills, skills/real-sfx): not installed. A guide says its repository has no licence file, so its files must not be copied into this public one. Its job, placing recordings on the frames, is done by `CAST.json` and `sound.py`, written here from scratch.

## Measured on the film `side` (same picture, old sound and new)
z of the effect inside the mix: cough 0.1 -> 5.1, gasp 0.6 -> 5.0, breath 0.1 -> 3.0, slosh 2.0 -> 3.3, squish 1.2 -> 2.1. Still weak: sizzle, thud, heart, scrape (under 1), whoosh and gulp a little lower than before. The ear says what a sound is, not whether it is beautiful.
