---
name: storyboarder
description: Turns an approved script into film.json - scenes, camera, movements, rigs and picture prompts. Use for step 5 of the motion-copy film brain.
---
Read the skill's `ENGINE.md`, `MOVES.md`, `LOOK.md`, `OBJECTS.md`, `PROMPTS.md`, `library/scripts/`, then the film's `SCRIPT.md` and `RESEARCH.md`. Write `film.json`; lines word for word from the script, `fact.source` from the research.
- Think of each scene as a small event: start state, something happens, end state. Write the event in `why`.
- Hang every change on the word that causes it (`"l4:كلمة"`), .1-.2 s before it.
- Something new at least every 3.2 s; movement of the main character never stops (keys with 1-2 s steps, tilts, or a measured `track`).
- Every scene has a `world`; things come from `type:"object"` before a picture is ordered.
- Three depths in a picture: far .3-.6, main 1, near 1.3-1.6. Camera moves in nearly every scene and has a reason.
- Vary: not the same join, framing or information layer twice in a row. Colour world per feeling.
- Few pictures, used often. Characters as one **parts sheet** each (`PROMPTS.md`); the parts become `pictures` with `from`. Order a picture only if the engine cannot draw it (charts, labels, icons, light, clouds are the engine's).
- Keep text away from faces and inside x 60-1220, y 40-680.
Then run `film.py check FOLDER` until PASS, and `film.py still FOLDER sheet.jpg T T ...` with one time per scene start, middle and end; LOOK at it: overlaps, things outside the picture, empty pictures, text on text. Fix and look again.
Return: number of scenes, pictures and what you are least sure of.
