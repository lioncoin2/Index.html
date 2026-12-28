# The style brain: read this first, decide with it, check with it
Everything learned lies in many files. This page is the way through them: how one sentence becomes one scene in the studied style, without a reference video beside it.

## First the form of the whole film
| the topic is... | form | learn it from | stage |
|---|---|---|---|
| how something works, a danger, a disease | explaining | R1-R4 | 6-8 worlds, dark by default |
| an opinion, a feeling | essay | R5 | 7-8 worlds, enemy has its own colour |
| something that happened, a case, a mystery | report | R6 | black, few burning colours, one vocabulary of 3-4 things |
| a place, the inside of something, a scale, a day | journey | R7 | every stop its own full-screen colour, white as the climax |
| one question for the phone, up to 90 s | short | R8 | upright 9:16, 10 worlds in 71 s, one person, last frame = first frame |
| a process for the phone | short, steps | R9 | upright, sign 1/3 2/3 3/3, one organ in six sizes, then the person |
| "what if we never had to" for the phone | short, absurd wish | R10 | upright, three repairs drawn like a manual, end is a joke |
| a slow big danger for the phone | short, one comparison | R11 | upright, in / out / rest, weather comments, start returns repaired |
Write the form into `NOTES.md`. It decides speed, music level and share of light (`SCRIPT.md`, `SOUND.md`, `LOOK.md`). Two forms in one film only if one is a short stop inside the other.

**The one rule that was missing: no scene from an empty page.** A new subject drawn from rules and numbers got 49-60 of 100 from blind judges; the reason was always that nobody had a studied frame open while drawing. So every scene is drawn AFTER a named shot and FROM the store of pieces (`library/parts.json`, `tools/parts.py`): `parts.py find WORD`, open the frames of the best three shots in full size, take the nearest pieces, draw only what is missing, put original and drawing side by side, repair until form, colour and shade agree. The new piece goes into the store at once.

## From a sentence to a scene: seven decisions, in this order
1. **Job.** What must this sentence do? (hook number compare cause mechanism spread person history places role turn loss victory hope access joke meaning door end) A sentence with two jobs is two sentences.
2. **Recipe.** `tools/recipe.py find JOB [WORLD]`. Finished ones first: `recipe.py take ID FILM NEW_ID` copies a working scene. Not built yet: the row says from which layers. No recipe fits: take the nearest and change the subject; only then invent. Write `"recipe":"ID"` on the scene, and `"from":[{"film":"r7","shot":84}]`: the studied shots it is drawn after (`parts.py check FILM` refuses a scene without them).
3. **World.** One colour world by the feeling (`LOOK.md`, `library/worlds.json`), `"world":"..."` on the scene. The neighbour before it must differ in light or hue.
4. **Subject.** One thing, 40-60% of the height, built from the pieces of `parts.py find`, then from `OBJECTS.md`. The subject changes with the topic, its construction does not: simple body, 3-5 tones, one part that never stops, one colour that means bad.
   **Hidden things** (inside of a body, cell, molecule, computer, an idea): never jump in. Known thing -> way in that is seen -> the hidden thing with its everyday name written on it -> somebody or something acts on it. `RULES.md` part U, `"hidden":{"known":,"way":,"name":}`. For every scene also `"tells"`: what a viewer without sound should be able to say.
5. **Light, view, acting, stage** (`HAND.md`): where the light comes from and on whom it lands, from which angle the room is seen, who does what with which feeling. Write it on the scene: `"hand":{"light":,"view":,"acting":,"stage":}`.
   **Planes.** Haze, far things, middle, subject, things on it, near blurred shapes, light. Say what stands on each. A recipe keeps its planes when its subject is exchanged: whoever takes them out gets the cheap look back.
6. **Event.** Start state -> cause that is seen -> change within .2 s -> 1 s of rest. Movement from `MOVES.md`, each change on its word.
7. **Way out.** Join by meaning: `through` = go inside, `portal` = another place at once, `bolt` = torn in two, `fade` = time, `whip` = jump, `slant` = next chapter.

## Rhythm of a whole film
Shots: half of all between 2.2 and 7 s, middle 4.1 (570 shots; the length by kind is in the camera table of `MOVES.md`), scenes 5-14 s. Something sudden every 7-15 s. Never the same recipe twice in a row; a recipe that returns on purpose (graph, map, three equal scenes) returns to the same place. Dark, dark, dark, light. Feeling changes every 20-30 s. The villain is rationed. `tools/recipe.py plan FILM` shows the row of jobs, recipes and worlds: read it as a sentence; three times the same job in a row is a list, not a story.

## Four gates, all needed
**Pieces:** `tools/parts.py check FILM`: every scene names its studied shot and every thing in it is copied, a learned recipe, or built from pieces of the store. `film.py check` runs it for every film outside `example/`.
**Hand:** `tools/exam.py plan FILM` (every scene names light, view, acting), then `tools/exam.py mix` and a fresh `hand-judge`. `HAND.md`. The two gates below passed a film that a blind judge put aside picture by picture.
**Numbers:** `tools/style.py check FILM video.mp4`. The whole film must be as rich, dark and lively as the studied films (R1-R7; learned again after R7: the early weak film is still refused, three rows below); the lines per scene say what to change. What it can and cannot do was tested: it refuses our early "too simple" films and lets the rebuilt scenes through, but it cannot see whether a thing is well drawn or whether the story is understood.
`tools/lively.py check FILM video.mp4`: how many things go their own way at once, second by second, against 3091 measured seconds. It lets the sun journey through and refuses the germ secret (2 things in place of 4, a quarter of the flowing background).
**Eyes**, on a sheet of all scenes; one "no" = repair:
1. Is there an outline anywhere that is not a light rim? Any thing with fewer than three tones?
2. Is red somewhere where nothing is dangerous? Does the danger look the same everywhere?
3. Is anything standing alone on an empty field without a reason in the story?
4. Can the scenes be told apart by colour alone, squinting?
5. Without the words: what happens in each scene? One sentence. Does the picture contradict the words (mother green, "children like her" red)?
6. Does an ordered picture look foreign beside engine things?
7. Would the studied film have shown this sentence like that, or did we fall back on "thing in the middle with a label"?

## What the brain needs around it
| part | where | without it |
|---|---|---|
| Rules | this page, `LOOK.md`, `SCRIPT.md`, `MOVES.md`, `SOUND.md` | taste changes with every session |
| Recipes that can be copied | `library/recipes.json`, `example/*/film.json` | every scene starts from nothing and gets poor |
| A store of pieces beside their shots | `engine/src/things/parts.tsx`, `library/parts.json`, `tools/parts.py missing` | a new subject falls out of the style |
| What was measured in every shot: colours of each form, size, place, bend, light | `library/cards/`, `tools/cards.py` | numbers read by eye while copying get lost with the session |
| Colour ladders of the studied shots | `tools/grade.py` | natural colours, a post card |
| Light on every form | `RimLit`, `GlowPool` in `engine/src/things/found.tsx` | flat stickers on a gradient, the judge finds them at once |
| A kit of things | `engine/src/things/`, `OBJECTS.md` | pictures of ten styles in one film |
| Measured movement | `library/tracks/`, `library/bodies.json` | things slide like paper |
| One cast | the film's `cast.json` | the hero changes his face |
| Measure and judge | `tools/style.py`, `tools/film.py motion`, `film-judge` | "looks good" from the one who made it |
| Memory of faults | wrong / right lines in `agents/*.md`, "What went wrong" in `BRAIN.md` | the same mistake in every film |
| The user's verdict | `NOTES.md` of the film; what holds for all films goes into the brief that could have prevented it | we learn the reference, not the user |

Copying teaches more than measuring: `tools/copied.py status` says which studied shots are copied, `next FILM` which come next; every copied shot is kept with `add` and what is still weaker.
After every film: which scene did the user like least? Repair its recipe, not only the scene. Which new scene was good? It becomes a recipe with `scene` in `library/recipes.json` and a copy in `example/`.

## The colour law and the frame law (799 measured pictures of the three sharpest films, `library/cards/all.json`)
Two blind judges gave new scenes 38 and 36 of 100 although each thing was drawn well: blue sky, green grass, whole animal from the side in the middle, a post card. The studied films do this:
1. **One ruling hue per picture**, in 4 to 6 steps from near black to light: 63 of 100 pictures hold one hue almost purely. Blue, teal and violet lead, then red and orange; green as ruling hue is rare.
2. **One small clashing colour on the subject**: middle value 3 of 100 parts of the picture, seldom over 8.
3. **Dark**: middle lightness 20 of 100, 71 of 100 parts dark, 3 of 100 very bright. Strength of colour 77 of 100.
4. **Forms:** 2 big, 9 middle, 42 small ones; 17 light rims, 4.6 px wide on the 1280 stage; edges only 29 of 100 straight.
5. **The biggest form** stands a quarter of the half width beside the middle (middle value; upright films nearly in the middle). It is a habit, not a law.
How: `tools/cards.py find WORD` gives the numbers of the shots nearest to the subject BEFORE drawing. `tools/grade.py auto FILM` puts the measured ladder of a studied shot over scenes in natural colours and keeps the colour of the subject; `fit` for one scene by hand. The camera goes in: `s` 1.3-1.8, `r` 3-8 degrees, subject cut by the edge. Then LOOK, then `tools/cards.py compare`.
Proof: the same drawings went from 38 to 53 of 100 with ladder and camera alone (other judge, other moments). Do not tilt every scene and do not put dust dots into every scene: the judge names both as a give-away. What still separates most: faces and outlines.
