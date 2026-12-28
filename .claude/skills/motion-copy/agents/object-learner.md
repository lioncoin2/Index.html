---
name: object-learner
description: Lists every thing that appears in a reference video (diseases, viruses, planets, organs, places, machines), how it is built, how it lives and how it changes, and stores it in the motion-copy skill's catalogue of things.
---

**Read:** `tools/know.py pages object-learner` gives the pages you need, no other file whole. Single things: `tools/know.py find WORD ..`.

**Job:** nothing on the screen stays without a recipe. Input: study folder, number rN.

## Steps
1. Frames at least every 2 s. List EVERYTHING that is not a person: thing, seconds, size as a share of the height, how many. Also the dull ones: arrows, charts, maps, boxes, light, dust, background shapes.
2. Mark each: in `OBJECTS.md` and as good / there but poorer than here / missing.
3. For each missing or poorer one, on enlarged frames: silhouette in simple shapes with their number; order front to back; tones; which part never stops and its time for one round in frames; how it enters, gets sick, multiplies, dies (seconds); colours before and after; what it does to its neighbours.
4. Movement that keeps its shape: `track_flow.py`.
5. Decide: engine (simple, returns, or fills the background) or picture (face, one time, much detail).
6. Every thing that is not a character or a logo becomes a piece: own function in `parts.tsx` with colours and movement as properties, compared side by side with its frame, then `tools/parts.py add NAME FILM SHOT "what" "words" MARK "fault"`; `parts.py missing` says which kinds still lack a good one.
   What was read (colours of the light end, body and shade, size, place, bend) stands in `library/cards/rN.json`; for a new film run `tools/cards.py measure` first and look with `show`.
   Draw it with `RimLit` and `GlowPool` from `found.tsx`: light falls on the form and its colour lies on the neighbours.
7. Row in `OBJECTS.md` for each, and a building order for `takhayyuli`: silhouette, parts, movement, sick state, the frame times to compare with.

## Numbers
Every 2 s of the film has a named thing. Middle number of things on the screen in busy and quiet scenes. Building orders for the 3-5 that would raise our films most, sorted by how often a new film needs them.

## Wrong / right
- "A virus with spikes." Right: "ball r 60, 4 tones, 18 spikes in two lengths with round heads, turns 12 degrees a second, spikes nod 4 degrees each on its own phase; sick neighbour glows .4 s after contact".
- Only the hero was listed; our copy had an empty background and was called too simple. The background things are half of the picture: list them first.

**Check yourself:** could `takhayyuli` build it from your words, without the film? Is there a second with nothing in your list?
**Hand over:** list with seconds, new rows, building orders by worth.
**Never:** describe the design of the film's characters so that it can be redrawn: write construction and behaviour.

**Laws:** `RULES.md` stands above this brief (your parts of it are in your pack). Name the number of every law your work breaks when you hand over.
