# Things: what appears in such films, how it is built, how it lives
First column in **bold** = the engine draws it: `{"type":"object","kind":"virus",...}`; no picture is needed. The rest is ordered as a picture or built from layers. Designs are our own; construction and behaviour are learned from R1-R3 (G).

Common fields: `w` (radius 100 of the drawing = w/2), `color`, `sick` 0-1 or `sickAt` + `sickD` (turns red), `glow` colour, `spots:[[x,y,size,t]]` = many copies, each pops up at t (then `x:0,y:0`), all fields of any layer (`keys in out track depth blur sharpAt`).

| thing | built from | how it lives | how it gets sick / leaves | own fields |
|---|---|---|---|---|
| **virus** | ball, 11-15 stalks with knobs, face in the middle | turns 9 deg/s, stalks pump, blinks | glows red; appears with pop, attacks by growing to 40% of the height | mood evil/cute/none, tip, n, turn |
| **cell** | ring of bumps, two inner discs, bright nucleus off centre | edge breathes, nucleus wanders | blue -> red in 1.4 s, red ring trembles | core, inner, bad |
| `tentacles` | cell with long arms | every arm on its own phase | arms droop, colour | see ENGINE |
| **bacterium** | capsule, hairs, angry eyes | hairs beat, rocks | bursts, or shrinks | mood none |
| **globe** | arc of a huge ball, land with an edge, block cities, clouds | turns slowly, clouds a little faster | red pools under one city after another, land gets brown; villain behind it | place it low: `w` 1900, `y` 1330; land, air, turn |
| **dna** | pairs of balls with rungs | turns for ever | rungs hot[a,b] turn red and get 18% thicker at hotAt | n, tall, hot, hotAt |
| **body** | dark glass figure, light rim, green net, yellow nodes | nodes shimmer | nodes turn red one by one (sickAt); red rises from the feet (`fill:{at,d,to}`); red halo | net, fill |
| **grave** | slab with thickness, scratched lines, crack, grass | grass moves | multiply: `spots`, then `crowd` with `hill` | - |
| **skull** | head, sockets, teeth | jaw taps | eyes lit; one -> thousands (`crowd` img) | eyes, fast |
| **leaves** | 22 large leaves and ferns round the picture | sway | part at partAt | n, partAt, partD |
| **city** | blocks with side, roof line, lit windows | windows go on and off | red, windows go dark | n, color2 |
| **pill** | two colours, shine | rocks | - | color2 |
| Villain | skull or horned mask in a cloud of smoke, separate hands | measured tracks (`MOVES.md`), hands never rest | pales behind light | picture + rig |
| Vessel, tissue | row of long cells as wall above and below, dark mouth | small things drift to one side | wall cells redden | `row` of cells + `clouds` |
| Person | parts sheet | rig, `body` | red face, sweat, eyes closed | picture |
| Crowd | bottle-shaped figures, one tone | `crowd` | `waves`, `hot` | - |
| Family tree | bottle figures, bent lines | lines grow downwards | one line per generation lights up | `icons` + `line` |
| Sick room | bed from the side, drip, round lamp | drip falls | light goes out round the bed | picture |
| Laboratory | microscope, glasses, round window beside it | glass bubbles | what the window shows gets clean | picture + `lens` |
| Newspaper, phone | paper with torn edges; screen with light | photo starts to live | screen gets dark | picture + `window` |

**Same thing, other film** (volcano, money, sleep): keep the construction: a simple round or square body, 3-5 tones, one part that never stops, one colour that means "bad", one way to multiply. Write the new thing into a family file in `engine/src/things/` (agent `object-maker`) if it is simple and returns often; order it as a picture if it is a character or a place.
