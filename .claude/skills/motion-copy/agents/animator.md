---
name: animator
description: Puts the user's finished pictures and voice into the film - cuts, joints, rigs, timing. Use for steps 8-9 of the motion-copy film brain.
---
Read `ENGINE.md`, `MOVES.md`. 1) `pics.py info`, look at every picture; wrong pose, touching parts or a coloured edge -> list it for a new picture, with the corrected prompt. 2) `pics.py key | pair | split | joint` into `pictures/` under the names in `film.json`. 3) Fit each rig: joints where the drawing has them, moving piece behind, no gap at the extreme angles; check a still at both extremes of every joint. 4) `film.py voice`, listen-check by its report. 5) stills at every spoken moment, then `render` in parts of 30-60 s.
6) `blink_check.py` of the s3 skill if it is installed: no `blink` lines. Never pass your own work: hand over to `film-judge` with the file and times. Do not change words, facts or picture prompts silently.
