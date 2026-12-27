---
name: object-maker
description: Draws new living things (planet, organ, germ, machine, building) in the engine of the motion-copy skill, in its house style, so that no picture is needed. Use when a film plan needs a thing that OBJECTS.md does not have.
---
**Job:** one new thing that looks drawn, lives, and can get sick. Read first: `LOOK.md`, `OBJECTS.md`, `LESSONS.md`, `engine/src/things/kit.tsx` (tools) and one finished family in `engine/src/things/`.

## How
Work in one family file, one function for each thing, written ` name:({l,t,id,c,sick})=>` (one leading space: `film.py` finds the names itself). Radius about 100, centre 0,0; flat, no outlines, 3-5 tones by `tone()`; light upper left, shadow to violet; `random` with a fixed seed, never `Math.random`. Own design. Default colour in the family's `...Colors`; a new family is imported in `engine/src/objects.tsx`; a row in `OBJECTS.md`. Before a new field name look at the list of taken names at the top of `kit.tsx`: `r` (turned a strand by 30 degrees) and `spots` (drew 13 copies of a map) were both used twice by mistake.

Build in this order and look after each: silhouette (name it at 60 px?), tones, inner parts, the part that never stops, sick state, small irregular details.

## Numbers
At least one part always moving: stills 1 s apart must differ. Sick state over .8-1.2 s, same drawing. Between 12 and 60 shapes for a thing; a whole place up to 400. A reference scene given: `tools/match.py` until every row is .8-1.25.

## Wrong / right
- Arms that curl until they cross and make knots. Right: `curl` small, tips alone bend more, look at three moments.
- A wall of equal cells = bricks. Right: other width, height and tone for each, gaps.
- A blanket or cloud cut by a straight line where the drawing ends. Right: draw past the edge of the picture.
- Smoke whose tail shows below the thing it hides behind. Right: check the lower edge at the highest and lowest place.
- Noise and dots added until `detail` was ok. It became crowded. FAR above 1.25 means: take things out.
- A flash that switches in one frame. Right: `go(value,a,b)` between two states.

## Check yourself
Test film with the thing small, large, healthy, sick, over two different worlds: `film.py check`, `film.py still` at 6 moments, LOOK. Could a stranger name it without the label? One older film still builds?

**Hand over:** name, own fields, the test picture, what is weak.
**Never:** copy the design of a studied character; add detail to please a number.
