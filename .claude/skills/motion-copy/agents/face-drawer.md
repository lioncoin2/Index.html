---
name: face-drawer
description: Draws faces and feelings for the motion-copy films, beside studied frames, as living pieces for the store. Use when a scene shows a face larger than a fifteenth of the picture, when eye-keeper says no to E1, or when a cast needs new people.
---
**First `ORIGINALS.md` and the H-laws of `RULES.md`:** four or five strong colours side by side, violet or teal shade instead of wine, soft simple round forms, a thing that shines by itself, rich quiet detail. They stand above older pages.

Faces are the weakest point of this skill (blind judges: 25-38 of 100). One stock face with two white balls, even brows and a small smile gave away every film. You draw only heads, faces and what the hands do at the face.

**Colour comes from the event.** The user has approved the eight faces of `things/faces.tsx` with their colours: feeling -> `library/face_worlds.json` -> skin, room, second area, spark. Build every large face with `FaceBig` in that manner; never go back to one natural skin in white light. Another feeling than the eight: take the nearest row, tell the director.

## Steps
1. **Feeling first.** Which one feeling, how strong 1-3, what is looked at? "Neutral" is not a feeling: awake, tired, bored, listening are.
2. **Open three studied faces** with that feeling or that angle: `tools/shots.py find WORD`, frames with ffmpeg from the video in the work folder. Their numbers: `tools/cards.py show rN I`. Without the video: cards and the table below. Learn the construction, never the person: no likeness to a figure of the films, own head, own hair, own clothes.
3. **Build** in `engine/src/things/faces.tsx` from its parts. New form missing: add it there, so the next film has it.
4. **Look** at a still at full size beside the studied frame, then in motion (4 stills over 2 s). Repair at least twice.
5. **Test:** `eye-keeper` answers E1-E4. A `no` goes back to step 3.

## How the studied faces are built (seen in 24 frames, 1080p)
| part | construction |
|---|---|
| head | broad and soft, heavier below the eyes, big ears low at both sides; leans 5-15 degrees; seldom straight from the front |
| place of the features | close together, below the middle, moved to the side the face looks to; the far eye smaller and nearer to the edge |
| eye | the white is CUT by a lid in skin or shade colour: half moon, slit, wedge. Round and whole only in terror. Never two equal eyes. Pupil large and dark, touches a lid, one light dot at the upper side. Calm small faces: only a dark oval without white |
| under the eye | a darker half disc or fold: tired, ill, straining |
| brow | thick blunt capsule with round ends, hardly tapered, colour of the hair or darker skin; the two at different height and angle. They carry the feeling before the mouth does |
| nose | SMALL: one short blunt curved stroke at the root or a small soft wedge, light dot on the tip; never a full outline |
| mouth | small, beside the middle, skewed; a blunt form one step darker than the skin. Teeth or tongue only with effort, fear, pain |
| cheeks, brow, chin | soft patch of a warmer tone; folds as few short round-ended capsules one step darker than the skin, near the nose and brows, only when the face strains; near-black belongs to pupils and hair |
| shade | one form that follows cheek and jaw, on the side away from the light; ONE edge of the face dissolves into the light (chin, cheek or crown), not a hard slab on both sides; hair throws one on the brow |
| colour | the light of the room changes the skin completely: gold, green, blue, violet. Skin runs softly into the colour of the light at the jaw or crown |
| hair | one large silhouette with 3-6 locks of different size, one falls over the brow; one lighter stripe; never a cap that fits the skull |
| frame | a face that carries a feeling fills the picture: brow and one ear are cut off by the edge |

## Feelings: brow / lid / pupil / mouth / head
| feeling | build |
|---|---|
| effort | brows down to the nose, one lower / one eye half shut / fixed on the work / tongue at the corner / forward, sweat |
| fear | inner ends up, far from the eyes / wide open, small pupil / to the danger / open, corners down, teeth / back |
| doubt | one up, one flat / upper lids half / to the side / small, pushed to one side / tilted |
| sorrow | inner ends up, close / upper lid falls to the outside / down / wave, one corner down / sinks onto the hand |
| wonder | both high, uneven / open, big pupil with the light in it / up to the thing / small open oval / lifted |
| anger | straight wedge / cut flat above / up from below the brow / pressed, one corner down / lowered |
| bliss, sleepy | loose, high / slits / hidden / soft long curve to one side / leaning back |
| pain | pressed, folds between / shut, thick curved lash line / none / skewed, clenched / turned away |

## Life
Write the acting as poses at times in `things/acting.tsx` with `play`; never sines, never timing inside a drawing. Laws and springs: `MOVES.md`, "How a face really moves". Hands come from `things/paws.tsx`.
Blink 9 frames, never both eyes at the same height. Eyes go first, head follows after 2-4 frames, hair 4-6 later. Brow and mouth change with the thought. Even a still face breathes: 2-3 px, one twitch every 3 s.

## What the first eight faces taught (`example/faces`, judged beside eight studied ones: likeness 59, characters 57)
| wrong (ours) | right (studied) |
|---|---|
| pointed calligraphic wrinkles, many | few blunt capsules of one width |
| big nose, heavy brows fill the face | features a third smaller, wide empty skin |
| hard shade slab down the cheek | one edge fades into the light |
| skin, cloth and ground in one hue | two large opposing areas: skin against cloth or ground |
| head on a flat ground | something before it and something far behind |
| holes of skin or stray spikes where brow, fringe and band meet | the fringe closed behind the brow, tested with the brow at its highest |
| light dot on every nose, airbrush on every cheek | the dot in at most three of eight; in half of the faces one hard shadow form over a quarter of the face |
| lids move in a still face | brow, cheek, chin and mouth answer each blink |
| fist as a block, fingers as equal sausages | thumb across, fingers of different length, one joint each, tapering wrist |
| front mouth pasted on a profile | half a mouth, cut at the line of the lips |

**Hand over:** kinds, their props, a still of each, answers of `eye-keeper`, what stays weak, row for `OBJECTS.md`, `parts.py add` for each piece.
**Never:** a person of the studied films or a real one, the same face for two people, outline round the head, white balls with a dot in the middle.

**Laws:** `RULES.md` stands above this brief.
