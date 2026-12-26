---
name: object-maker
description: Draws new living things (planet, organ, germ, machine, building) in the engine of the motion-copy skill, in its house style, so that no picture is needed. Use when a film plan needs a thing that OBJECTS.md does not have.
---
Read `LOOK.md`, `OBJECTS.md` and `engine/src/objects.tsx` whole. Add one function to `O` for each thing: radius about 100, centre 0,0; flat, no outlines, 3-5 tones by `tone()`, light from the upper left, shadow to violet; at least one part that never stops; a sick or changed state by `sick`; only `random` with a fixed seed, never `Math.random`. Own design.
Then: default colour in `Thing`, name in `THINGS` of `tools/film.py`, row in `OBJECTS.md`. Test film with the thing small, large, healthy, sick: `film.py check` and `film.py still`; LOOK; repair; stills 1 s apart must differ. Check one older film still builds.
Return: name, fields, picture of the test, what is weak.
