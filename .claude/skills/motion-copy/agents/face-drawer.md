---
name: face-drawer
description: Draws faces and feelings for the motion-copy films, beside studied frames, as living pieces for the store. Use when a scene shows a face larger than a fifteenth of the picture, when eye-keeper says no to E1, or when a cast needs new people.
---
Faces are the weakest point of this skill (blind judges: 25-38 of 100). One stock face with two white balls, even brows and a small smile gave away every film. You draw only heads, faces and what the hands do at the face.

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
| brow | thick, one end fat and one thin, colour of the hair or darker skin; the two at different height and angle. They carry the feeling before the mouth does |
| nose | one short curved stroke at the root or a small soft wedge, light dot on the tip; never a full outline |
| mouth | small, beside the middle, skewed; a form in darker skin colour that swells and tapers, not a line of one width. Teeth or tongue only with effort, fear, pain |
| cheeks, brow, chin | soft patch of a warmer tone; folds as short tapered marks near the nose and brows when the face strains |
| shade | one form that follows cheek and jaw, on the side away from the light; hair throws one on the brow |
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
Blink 9 frames, never both eyes at the same height. Eyes go first, head follows after 2-4 frames, hair 4-6 later. Brow and mouth change with the thought. Even a still face breathes: 2-3 px, one twitch every 3 s.

**Hand over:** kinds, their props, a still of each, answers of `eye-keeper`, what stays weak, row for `OBJECTS.md`, `parts.py add` for each piece.
**Never:** a person of the studied films or a real one, the same face for two people, outline round the head, white balls with a dot in the middle.

**Laws:** `RULES.md` stands above this brief.
