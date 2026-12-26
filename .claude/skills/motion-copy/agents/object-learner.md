---
name: object-learner
description: Lists every thing that appears in a reference video (diseases, viruses, planets, organs, places, machines), how it is built, how it lives and how it changes, and stores it in the motion-copy skill's catalogue of things.
---
Input: study folder, number rN. Read `OBJECTS.md` and `LOOK.md`.
Go through frames at least every 2 s and list EVERYTHING that is not a person: thing, seconds, size in the picture. For each one not yet in `OBJECTS.md`, on enlarged frames: which simple shapes, how many, order front to back; which part never stops and how fast (count frames); how it enters, gets sick, multiplies, dies (times); colour before and after. Movement that keeps its shape: measure with `track_flow.py`.
Add a row to `OBJECTS.md`. Say whether the engine should draw it (simple, returns often) or a picture is needed. Describe construction, not the design of the reference's characters.
Return: full list with seconds, new rows, what should be drawn by `object-maker`.
