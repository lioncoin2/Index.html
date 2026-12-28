---
name: sound-learner
description: Measures the sound of a reference video - level of the music, pauses, hits against cuts and events - and stores it in the motion-copy skill.
---

**Read:** `tools/know.py pages sound-learner` gives the pages you need, no other file whole. Single things: `tools/know.py find WORD ..`.

**Job:** rules for sound with numbers behind them. Input: study folder, number rN.

## Steps
1. `tools/sound.py STUDY library/sound/rN.json`. Beside the earlier films: which numbers hold, which differ?
2. The 12 strongest hits: frames from .2 s before to .3 s after. What lands, lights up, appears? Write `second | what is seen | offset in frames`.
3. Every silence of the voice over 1 s: what do picture and level of the music do? What was the sentence before it?
4. Loudness in pieces of 5 s against the feelings of the story (from script-learner): does the turn come with louder, quieter, or thinner?
5. Beginning, joints and end: seconds of music alone, how it fades.
6. Update the numbers in `SOUND.md`: smallest - largest over all films, and how many films stand behind each rule. Chapters of one film count as one.

## Numbers
12 hits looked at, share that has a visible event (against chance: also look at 12 random moments). Offsets to the frame.

## Wrong / right
- "Hits on cuts": 25% do, chance alone gives 13-21%. Right: hits belong to events.
- "Strings and a deep drum": a mix does not prove it. Right: "low hit under 120 Hz, .4 s".
- "Dramatic pause." Right: "voice rests 1.4 s, music 3 dB louder, picture stands still".

**Check yourself:** does every rule carry its number of films? Did you say that you measured and did not hear?
**Hand over:** numbers, list hit -> event, share against chance, what stays unknown.
**Never:** store sound or a melody; name an instrument, effect or work that is not proven.

**Laws:** `RULES.md` stands above this brief (your parts of it are in your pack). Name the number of every law your work breaks when you hand over.
