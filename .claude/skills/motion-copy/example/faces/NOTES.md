# Eight faces, eight feelings
Eight scenes of 3 s, each one large face with the small thing that causes the feeling. Drawn with `FaceBig` in `engine/src/things/faces.tsx`: `faceeffort` screw, `facefear` claws in the door gap, `facedoubt` blue mushroom, `facesorrow` wilted flower, `facewonder` seedling, `faceanger` mosquito, `facebliss` warm cup, `facepain` crab. Own people; from the studied shots only the construction is taken.

## What the comparison taught
- Folds and mouth lines that run out to a point look like bought clip art. The studied ones are few, short, fat, of one width with round ends: `Fold` is a blunt capsule.
- An even ring round the eye turns into goggles. The socket is a second form, pushed down and to one side; under a tired eye it is a half disc.
- A nose that begins with a straight cut looks glued on. It has to run out of the skin at the root (`NoseBig`), and may never lie half transparent over the white of the far eye.
- Skin in the colour of the shade reads as a goblin. In light from below the shade stays in the hue of the skin and only the field takes the other hue; the white of the eye takes the light too.
- Hard forms alone look flat beside the studied frame: there the light floods hair, face and hand together. `Flood` lies over all, dark shapes in front of the light are drawn after it.
- Brows stand on the hair, in a lighter tone than it, else they are lost.
- The same under-eye line, round cheek and ear in each face give away one hand. Each person gets only some of them.
- Hair that falls straight down on both sides is a hood. It needs ends that swing out and an uneven fringe.
- A cause has to be alive or readable at once: a hit thumb was neither, a crab on the finger is.

- One edge of the head runs out into the light of the room (`fade` of `FaceBig`), the shade on the other side is soft. The source stands in the picture or clearly at one side: lamp, door gap, sun, window, seedling, low sun, morning sun, the glow of the bite.
- Skin against cloth or ground in an opposing colour: teal cloth to brown skin, plum to blue, blue-black hair and teal to red, indigo cloth to pink, hot pink ground to violet.
- One cropped dark thing before the head and one far thing behind it give depth. A far thing next to a hand grows out of the fingers: keep them apart.
- A profile gets half a mouth, cut by the outline of the head (`clipPath` hd), teeth smaller to the back.

## How a face is moved
All timing stands in `act_effort` .. `act_pain` at the top of `faces.tsx`; the drawings hold no time. Every field can also be set from the film for a test: `"act": {"turn": -1}` in the layer. Fields:
- `turn`, `nod` -1..1 (safe to 1.5): parts move by `DEPTH`, far eye narrower, far ear behind the head. `tilt` degrees, `sq` height of the head, `lag` degrees of the hair, `move` [x,y].
- `look` [x,y], `shutL/R` 0..1, `openL/R` height of the eye (.65..1.25), `browL/R` [x,y,degrees], `mouth` 0..1.
- `off` {eyes, brows, mouth, nose, cheeks, folds, hair, ears: [x,y]}: px a part travels besides the turn.
- `body`, `hand`, `thing`, `near`, `far` [x,y,degrees]. `x`: numbers of this one face, listed above each function.

## Still weak
- Hands: a fist as a block, fingers as equal sausages; they are exchanged for `paws.tsx`.
- The profile of `facepain` turns only a little: nose and mouth belong to the outline.
- The outline of the head keeps its form in a turn; only the parts travel.
- The timing is still the first one, carried over; the acting has to be written new.
