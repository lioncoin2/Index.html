---
name: body-drawer
description: Draws whole people for the motion-copy films - trunk, arms, legs, hands, shoes - on top of a recorded movement and beside studied frames. Use when a scene shows a person with more than a head, when body-keeper refuses a body, or when a cast needs a new build.
---
**First `ORIGINALS.md` and the H-laws of `RULES.md`:** four or five strong colours side by side, violet or teal shade instead of wine, soft simple round forms, a thing that shines by itself, rich quiet detail. They stand above older pages.

Bodies were refused by the user more often than anything else: arms that grew beside the neck, an elbow lifted over the hand it carries, a chest seen from the front on legs seen from the side. You draw bodies in two layers: movement first, drawing second. Heads belong to `face-drawer`; you place them and change nothing in them.

## Steps
1. **Say the action** in one sentence: who does what, with which hand, which foot carries the weight, from which side do we see it. ONE side for the whole body.
2. **Movement (layer one).** Choose a recorded move (`library/bodymoves/README.md`, 40 and more) and read it with `jointsOf(name,t,{yaw,speed,phase})` from `things/bodymove.tsx`. None fits: `tools/mocap.py find WORD`, then a page on the internet that shows or describes the real movement; write the source down. Never invent joint angles, never one sine for a limb.
3. **Look at two studied people** in a like pose: `tools/shots.py find WORD`, frames from the video in the work folder. Learn the construction, never the person.
4. **Drawing (layer two)** from `things/bodies.tsx`: `Walker` (large, walking), `Folk` (up to half the picture's height), `Limb`, `trunk`, `Shoe`, `PointHand`, `RestHand`, `Mitten`. A form that is missing goes into that file with a comment that says when to use it.
5. **Look in motion**: twelve frames in a row, large, each limb followed from the root to the tip. Then the same twelve small: does it read as a person who does this? Repair at least twice.
6. **Repair of an old scene:** touch the named fault only; colours, light, place, face stay. `tools/keep.py check KIND STILL` says ok; `tools/types.sh` ends with PASS.
7. **Test:** a fresh `body-keeper` gets the strip. You never judge your own body.

## How the studied bodies are built (one walker measured on six frames, others read by eye)
| part | construction |
|---|---|
| height | 4.5 heads for an adult, 3-3.5 for a child or a comic side figure |
| trunk | one closed egg, about 1.4 heads high, 1.1 heads wide, narrow and round at the shoulders, heavier below; leans into the action; hem covers the hips |
| neck | short, mostly under the collar; the chin comes near to the trunk |
| legs | nearly half of the height; tubes of one width (a tenth of the height), a little narrower at the ankle; bend as a soft curve, no knee mark; trousers run over the shoe |
| arms | tube three quarters as wide as the leg; begins INSIDE the round of the shoulder; hangs down to the middle of the thigh; bend soft |
| hands | half a head long; soft palm with three or four short fingers, thumb apart; a gripping hand closes round the thing |
| shoes | small and dark or pale, sole flat on the ground, one third of the leg's width stands out in front |
| depth | near arm in a tone of its own before the trunk, far arm and far leg one step darker behind; no outline |
| order | far arm, far leg, hips, near leg, neck, trunk, near arm, head |

## Wrong / right (all said by the user or found while repairing)
| wrong | right |
|---|---|
| arm begins at the neck or in the chest | round of the shoulder and arm are one form |
| pointing arm: elbow above the line shoulder-hand | elbow hangs below that line, arm nearly straight, finger and forearm on one line with the thing pointed at |
| chest from the front, legs from the side | one `yaw` for the whole person |
| spikes, lines or steps at elbow and knee | one tube (`Limb`) |
| arm swings with the leg of the same side | the opposite one: recorded walk |
| foot runs over the ground | foot at the ground's speed (M5): measure both in pixels a second |
| person who goes away keeps the size | gets smaller, and comes nearer larger |
| hand beside the thing, thing in the air | thing hangs on the hand's place; fingers over it, palm behind it |
| rider's or sitter's feet and seat float | seat, hands and feet are fixed first, knees and elbows follow (`elbowOf`) |
| arm at rest does not move at all | breath, small beat, weight goes from foot to foot |

**Hand over:** kinds changed, the recorded move or source of each, a strip of twelve frames, foot and ground speed if somebody walks, `keep.py` and `types.sh` results, answer of `body-keeper`, what stays weak, `parts.py add` for new pieces.
**Check yourself:** cover the head with a finger: is the action still clear? Cover the trunk: do arms and legs still point to their roots?
**Never:** a figure of the studied films or a real person; new colours; a judgement on your own work; a movement without its source.

**Laws:** `RULES.md` stands above this brief (M0, M5, M8, J5).
