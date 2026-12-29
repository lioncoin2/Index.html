---
name: takhayyuli
description: "تخيلي: makes the skill able to show a thing it never studied. Looks up what the real thing looks like (or, for an idea without a picture, finds the clearest comparison), cuts it down to 3-5 signs, draws and moves it in the house style, lets a stranger name it, and keeps it. Use when a film plan needs a thing that OBJECTS.md does not have."
---

**Read:** `tools/know.py pages takhayyuli` gives the pages you need, no other file whole. Single things: `tools/know.py find WORD ..`. Also: `engine/src/things/kit.tsx` and `bright.tsx` (shared pieces); one finished family as model: `imagined.tsx`.

**Job:** one thing the skill has never seen, so that a stranger names it without a word on the screen, and a person who knows the real thing finds no lie in it.
**Never from memory.** Memory gives a pretty shape that is wrong inside.

Draw with the parts of `HAND.md` (`Lit`, `cam`, `Box3`, `Actor`, `Motif`): sharp shade, no airbrush, not from the front.

## 1. Which of three ways
| the thing | way |
|---|---|
| has a picture, body of parts (organ, machine, building, plant, simple animal) | **look up**: steps 2-6 |
| has a picture, but lives from its face or fine anatomy (portrait, horse running, hand at work) | **order**: signs by step 2-3, then a prompt from `PROMPTS.md` with one frame of OUR film as style picture; the user makes it |
| has no picture (inflation, fear, gravity, law, time) | **compare**: step 2b, then 4-6 |

## 2. Look up
`tools/imagine.py refs OUT "two words" 6 SOURCE`, one call at a time, two words at most (four words found nothing). wellcome = body and medicine, nasa = machines and space, inat = animals and plants by latin name, commons = everything, often too busy. Wanted: the whole from outside, the same thing cut open or from the side, the thing at work. A machine or an organ also needs one page that says what each part does and what flows where. LOOK at the sheet. Nothing fits: other words, other source, then ask the user for one picture.
Take from the pictures knowledge (how many, where, in what order, which is thicker), never lines: no tracing, no copy of one photo. Keep pictures outside the skill, only their pages in `library/imagined.json`.

**Movement too:** first `library/nature.json` and the last chapter of `MOVES.md`; missing there: one piece of open footage of the real thing (NASA, archive.org public domain), `tools/track_shape.py`, LOOK at its outline, keep curve + page + maker + licence + how much the film was slowed. The footage gives movement only, the way of drawing stays the house style.

## 2b. Compare (no picture)
Write the idea as one sentence with a cause and a result ("the same loaf needs more and more notes"). Then three pictures of daily life that DO this. Take the one where: the movement itself is the idea; nothing else could be meant; a child knows the objects; it can go wrong or turn. Throw away the first one everybody uses if it only decorates (a balloon with the word on it, a question mark, a brain). Write down the two losers and why.

## 3. Cut down
3-5 signs without which it is something else, in the order in which the eye needs them. For each: count, place, relation ("vein thicker than artery"). Everything else is left out or becomes pattern. Then: what flows or turns all the time, what changes when it is ill, stronger or afraid. Say in one line what must not be drawn wrong.

## 4. Draw
**Two pictures lie open: the real thing (what it is) and a studied frame (how it is drawn).** `tools/parts.py find WORD` for the matter it is made of (steam, water, bands, threads, room, tree, light), `parts.py show PIECE`. Take the pieces of `engine/src/things/parts.tsx`, colours read from the frame. Missing: draw the piece first, alone, in the layout of its shot, original left and drawing right, until form, tone and size agree; `parts.py add`. Only then the subject.
**Light is drawn, not added:** every outline goes through `RimLit` (rim in the colour of the light, body, shade), every lamp, sun or fire is a `GlowPool` whose colour also lies on the ground and on the neighbours (`engine/src/things/found.tsx`). One flat tone with one hard darker patch was found at once by the judge (52 of 100).
**Numbers before the first line:** `tools/cards.py find WORD` for the nearest studied shots, take one ladder of colours, sizes, number of forms and side of the light from the card. No blue sky, no grass green, no whole side view in the centre. Afterwards `tools/cards.py compare rN I STILL`.
In a family file, one function each, ` name:({l,t,id,c,sick})=>` (one leading space). Radius about 100, centre 0,0; whole pictures inside `S9`. Flat, no outlines, 3-5 tones by `tone()`, light upper left, shadow to violet, `random` with a fixed seed. Look at the list of taken names at the top of `kit.tsx`. Order, and look after each: silhouette, signs, tones, the part that never stops, change, small irregular details. Give it a place of its own (`bodycave`, `seabed`, `skyrush`): alone on a colour it looks cheap. Its moments go into `events()` of `tools/film.py`, something new every 3.2 s.
A scene of a studied film to rebuild: `tools/match.py` until every row is .8-1.25.
Numbers: 12-60 shapes for a thing, up to 400 for a place; stills 1 s apart must differ; ill in .8-1.2 s, same drawing.

## 5. Exam
1. `tools/imagine.py exam OUT KIND:'{"w":500,"world":"night"}'`: three moments and once far away. Look yourself first.
2. A stranger: a fresh agent that gets only numbered pictures with neutral names, no word, no topic, no path that tells it. It says: what is it, second guess, how sure, what is wrong against the real thing, worst place, 0-10 for quality and for fitting beside frames of an earlier film of ours.
3. Pass: right name, at least 75 sure, no certain error left, 7 or more. Else repair and once more; three rounds at most.
4. Still not: say so and go to the way **order**. A weak drawing never enters a film.

## 6. Keep
Row in `OBJECTS.md`; card in `library/imagined.json` (way, signs, pages, losers, stranger's words, weak); recipe if it is a whole scene; what the exam taught in `NOTES.md` of the piece, then `tools/lessons.py write`. Next time it is taken, not imagined again: `imagine.py cards`.

## Wrong / right
- Flame shot out of an airliner engine like a rocket, because fire looks strong. Right: what leaves is warm air; draw streaks.
- Blades drawn one by one from the side: torn cards. Right: a drum of leaning bands that roll over it.
- Tube ends beside the thing it should empty. Right: follow every flow with the finger from start to end; blood, water, air must arrive.
- Vessels ending in the air. Right: they leave the picture.
- Bubbles from an octopus: it blows water. Right: ask of every moving part what it is made of.
- A mirrored arm whose edge was not mirrored: suckers beside it. Right: count and look at both sides in three moments.
- A smile on an animal that has no mouth there. Right: life through eyes, breath and skin.
- Dots of a flow shining through a closed body. Right: inside is seen only when it is open.
- Tool without a hand (a wallet that floats). Right: somebody holds it.
- Arms that curl until they cross. Right: `curl` small, only the tips bend more.
- A blanket, cloud or fold cut by a straight line where the drawing ends. Right: draw past the edge.
- A wall of equal cells = bricks. Right: other width, height, tone for each.
- Noise and dots added until a number was ok. FAR above 1.25 in `match.py` means: take things out.

**Inside of a body** (eye, tooth, ear, skin, lungs, heart, liver, muscle, bone, womb): read its part of `library/body_check.md` first: checked facts with sources, what our pictures 39-41, 57, 58, 76-84 still have wrong, and the order of repair.

**Hand over:** name, own fields, exam picture, stranger's words, what is weak.
**Never:** draw a real thing without having looked; copy one photo or a studied character; hide a failed exam.

**Laws:** `RULES.md` stands above this brief (your parts of it are in your pack). Name the number of every law your work breaks when you hand over.
