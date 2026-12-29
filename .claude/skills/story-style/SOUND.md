# Real sounds: find, file, cast

The bed (music, drum) is made in code. The effects a viewer knows from life (cough, gasp, water, gulp, wet tissue, scissors) come from real recordings. Everything below runs in `lab/`.

## Every film, in this order
1. `python3 tools/scenario.py cues ID` writes the sound list with `"cast": true`. `tools/sound.py` then lets the recordings in `sounds/` play the effects named in `sounds/CAST.json`. Nothing else has to be done for: cough, gasp, breath, squish, slosh, water, drip, pop, plop, sizzle, whoosh, thud, snip.
2. Read the shot list. For each visible event ask: does the viewer know this sound from life, and is it on the shelf (`python3 tools/find_sound.py list`)? If it is missing, search:
   `python3 tools/find_sound.py search "zipper" --max 8 --long 6`
3. Choose by the numbers, because Claude cannot hear: one clear hit for one event, `floor` under -40 (little room noise), `clipped` False, the length of the picture's movement, `high` under 60 unless it should be sharp. The title says what it is; two takes of the same thing are better than one.
4. File it: `python3 tools/find_sound.py keep zip_a FILE --from 0.2 --to 1.1`. Licence, author and page go to `sounds/CREDITS.json` by themselves.
5. Use it once: `["real:zip_a", 6.4, 0.6]` in the cues or in the scenario's `"sound"`. Use it always: add a line to `sounds/CAST.json`. Change one part for one film: `"cast": {"cough": {"use": ["cough_two"]}}`; `{"pop": null}` gives the part back to our own sound.
6. Mix, then measure: the hit lies on the frame of the event (within .05 s), -14.1 LUFS, loop check, `python3 tools/find_sound.py check` says 0 faults.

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

## Two other tools
- **Earshot** (github.com/Leonxlnx/earshot; makes sounds in code, and compares a sound with a description in words). Not installed here. The package `earshot` on PyPI is a different project (voice detection): do not install that one. Until it is here, nobody has listened to a mix: say so when delivering.
- **Real SFX** (github.com/Clipwing/skills, skills/real-sfx; places recordings from a library on the frames of a film). Not installed here, and guides say its repository has no licence file, so its files must not be copied into this one. Placing, matching and checking are done by `find_sound.py`, `CAST.json` and `sound.py`, written here from scratch.
