# Look: the style, measured on R1-R4 (894 s of one film; `tools/look.py`, numbers in `library/look/`)
Colours and light are measured (M). Rules of shape are read from the frames (G). One film = one house style; more films may bring others: then add a second section, do not mix.

## Colour worlds
A scene does not choose colours, it stands in a **world**: `"world":"flesh"` in `film.json` sets the background; `library/worlds.json` holds the measured colours (`ink` text, `good`, `bad`, `extra`), what the world is for, and where it was seen. Worlds: space, dread, blood, void, night, lab-violet, indigo, flesh, deep, clinic, paper, warm, plasma, board, shelf, ember. Ranges of richness, light and movement for each: `library/style.json`.
- 6-8 worlds in a chapter; one lasts 8-30 s, then another one with a clear jump in light or hue (M).
- **Dark by default**: middle light of a second 6-38 of 100 in 77-97% of a chapter; light worlds (58-80) are only 3-23%, in the hopeful last chapter about a third, and mean science, hope or a joke (M).
- One background hue takes 30-85% of the picture, the hot colour mostly 1-10%, more only in `dread` (M). That is why red shouts.
- Edges are half as bright as the middle in dark worlds (mostly .34-.85), but not in light ones (.75-1.2) or over a bright globe (1.1) (M): `shade` at depth 0 in dark worlds only.
- Red = danger, everywhere and only that. Teal/blue-green = healthy, people in general. Yellow = lit up, important. Violet = the body as a subject; the villain is violet + red.
- Getting sick = the same drawing changes from teal to orange-red, the spot under it turns red. Never a new drawing.

- A second film (R5, `library/look/r5.json`) by the same makers: again 7-8 worlds and dark by default (27% of the seconds are light), but more colourful (saturation 52 against 31-39) and with acid green as the enemy, gold as success. Fix the colour of the enemy per film and write it into `cast.json`.

## Shape
- Flat areas, **no outlines**. Volume = 3-5 tones of one colour: base, darker crescent at the lower right, lighter area at the upper left, one small shine.
- Shadows go towards violet-blue, lights towards cream, never towards black or white.
- Round and soft for good, spikes, teeth, claws, thin lines for bad. A joke = bad thing with round face and pink cheeks.
- Three planes: large dark blurred shapes near the camera, sharp subject, pale shapes in the haze.
- Glow only from things with a meaning: eyes, infection, nucleus, rescue. Light = blurred disc behind the thing, not a white rim.
- People: large simple head, dots or small ovals as eyes, thick neckless limbs, one colour for each piece of clothing.
- Sizes tell power: villain 40-60% of the picture height, a person beside it 8-15%.

## Words on the picture
Box, straight corners, 1 px lighter border, white bold round-ish type, 1-3 words, at the top or right under the thing. Colour of the box = the meaning (red bad, teal good, magenta title of a graph). Pill shape = symptom or phase. Speech of small things = plain white words with a short curved line, 2-3 words, always a joke. Notes and sources: small, in the corner.

## Style line for every ordered picture (word for word, only the world changes)
`Flat vector illustration for a 2D animated explainer, no outlines, volume from 3-5 flat tones of the same colour, darker crescent lower right, lighter area upper left, one small highlight, shadows shift toward deep violet, highlights toward cream, rounded simple shapes, saturated accents on a dark [WORLD COLOURS] palette, soft glow only on [WHAT GLOWS]. Original design, not resembling any existing character, logo or channel.`

## What R6 and R7 add (1080p; `library/look/r6.json`, `r7.json`)
| | R1-R4 | R5 | R6 report | R7 journey |
|---|---|---|---|---|
| middle light of a second | 6-38 | - | 13 | 35 |
| middle richness of colour | 31-39 | 52 | 18 (few, burning spots on black) | 38 |
| light seconds | 3-23% | 27% | 7% | 43% |
- **Darkness is a choice per form.** Report: black stage, colour only in the figures and lines. Journey: every stop its own full-screen colour, dark and light in turn.
- **No colour world twice in a journey** unless the place is the same. Order in R7: black, turquoise, blue-violet, violet with bolts, black map, red-orange, honey, white, green dust, marble. The jump is always in hue AND light.
- **White is a climax**: 50 s of nearly white in the middle of a dark film.
- **Marble** (endless folds of all colours, `flow`) = things that become one; soft red-orange blobs without an edge (`flow`, low gain) = hot and thick.
- **Glow with a body** (R6): figure = one simple outline, gradient from its colour to a second one (teal to lime, violet to magenta), a pool of its own colour under it. The floor light says where it stands; no other ground.
- **Thin line on dark plate** (maze, board, net): line 3-5 px, bright, slight glow; the plate has a visible edge.
- Small squares, full and empty, that rise = machine air. Always the same size family, never round.
- Readouts stand in one corner, two or three short lines, in a colour of the world.
- R6 paints the enemy in magenta-red `#ff1d5e`, calm in teal, the store in green; R7 has no enemy, so red only means hot.

## Upright pictures (R8, 1080x1920; `library/look/r8.json`; px of a 540x960 frame)
- **Title:** three lines, middle of the lines at 150, 210, 270 (16-28% of the height), about 47 high, white, inner rim magenta 10 px, outer rim yellow 8 px. Stands from frame 0 and leaves with the first cut.
- **Subject** between 15% and 65% of the height; under 73% nothing important: only ground, water, clouds.
- **Spoken words** at 73% of the height, two or three at a time, 27 high, white with a thin dark edge, no plate, change on the word (`words:[[t,"two words"]]`, part `Cap`).
- **Names** in pills of one full colour, 22-26 high, white or dark ink, with a small pointer; they open from the middle in .25 s and go when the next thing comes.
- Middle light 35, richness of colour 53, the highest of all films; half of the seconds dark. Ten worlds in 71 s: each shot its own full-screen colour.
- A landscape scene does not become upright by cutting its sides. What was beside each other goes above each other (signs over the person, words over and under the hole).
- People are one body in five flat colours without a rim: far arm and leg one tone darker, limbs bend like hoses, head a sixth of the body.
- R9-R11 (`library/look/r9.json` ...): light 48, 47, 40; richness 64, 47, 47. Each film: 8 worlds, the darkest right before hope.
- **Two title forms:** R9 ink red on three rims (white, pink, deep pink), lines tilted 1-3 degrees; R11 white on one wide violet rim, last word twice as big.
- **Names:** R9 rectangles tilted 1-2 degrees, R10 and R11 round pills; one form per film, never both.
- **Section through a body or ground:** full flat colours, one dark outer rim, nothing shaded. **Ground:** thin bright strip of day on top, all the rest dark red.
- **Persons without a body:** sun, clouds, frog, eggs with an eye: two whites, two pupils, brows, short mouth. That is enough for cross, asleep, worried, crying.
- Persons keep one combination through the film: hair, top, trousers, shoes; in a dark world the same person is painted in three tones of violet.
