# The laws
Short, numbered, each with a proof and a check. They stand above every other page of the skill: where another page says something else, this one counts. A law without a check is only a wish, so the machine checks what can be counted, and eyes get a list for the rest.

**A new law** needs one of three proofs: measured in the studied films, named by a blind judge twice, or said by the user. Write it here with its proof and its check. A law is taken out only when a measurement speaks against it.

## L Learning (`tools/rules.py learned`)
| law | check |
|---|---|
| L1 A film is learned only when shots, movement, cards, colours, sound and script are all stored | machine |
| L2 Every shot has a note of what is seen and how it moves | machine |
| L3 Every shot has a card: colours of each form, size, place, bend, light. What was only seen is lost with the session | machine |
| L5 What a piece of work taught is in its place in the skill the same day (table in `BRAIN.md`, "Nothing learned is lost"); every drawn kind has a row; every page lies in its folder; no agent's pack costs over 11000 tokens | `tools/know.py check`; the last render refuses without it |
| L4 What was not rebuilt beside the original is called "measured", never "learned" | the count stands beside each film |

## P Plan (before drawing)
| law | proof | check |
|---|---|---|
| P1 No scene from an empty page: each names its studied shot (`from`) and is built from pieces of the store | new things drawn from rules alone got 49-60 of 100 | machine |
| P2 Every scene has a reason (`why`): what is understood or felt here | studied scripts | machine |
| P3 At most one scene in three is tilted | judge named it a give-away | machine |
| P4 Never the same main thing in two scenes running | judge: repeated stock parts | machine, objects only |
| P5 No fact without an opened page | user must be able to trust the film | machine (`film.py check`) |

## C Colour and form (one still of every scene; limits in `library/rules.json`)
Limits = where the middle 80 of 100 stretches of nine shots of the eleven studied films lie. A film may break as many as the worst studied film does, and that is one.
Honest limit of the check: all eleven whole films pass, but of 196 short stretches (nine shots) cut out of them only 72 of 100 do. So with a film under ten scenes a FAIL by one law is a reason to look, and an exception with its reason is allowed.
| law | limit |
|---|---|
| C1 one ruling hue in each picture | purity over .62 |
| C2 the clashing colour is a small spot | under 14 of 100 |
| C3 strong colour | over 56 of 100 |
| C4 little grey | under 18 of 100 |
| C5 lightness | 12 to 61 |
| C6 few middle forms | under 21 |
| C7 small stuff does not cover everything | under 76 |
| C8 rims only where the light falls | under 27 |
| C9 neighbours differ in hue or light | over 44 of 100 joins |

## H Hand of the studied films (`tools/hues.py`, limits in `library/hues.json`; how to draw it: `ORIGINALS.md`)
Proof: two blind judges found all 24 of 24 pictures of the film `hundred-years` twice (likeness 40 and 45) while every C-law was kept; both named the same reasons. Then measured on 7 wide studied films: our wine-brown shade 13 % (theirs middle 3), green and mint 0 %, hard edges .164 (theirs .100). The user: "use four or five colours together, fill in details, draw the shapes like the originals, and write it down as a law for the agents."
| law | limit | check |
|---|---|---|
| H1 four or five strong colour families in one picture; one rules the ground, each other one has a thing of its own | middle of the film at least 4 | machine |
| H2 shade turns to violet, indigo or deep teal, never to brown or wine | under 10.3 % of the picture | machine |
| H3 green, mint or cyan somewhere | at least 25 of 100 scenes, half is usual | machine |
| H4 no cream over everything | under 3.3 % | machine |
| H11 a form is flat with ONE opaque shade cut along its outline (`Cut`); runs of colour only in sky, ground, light and at most one big round hero; no gloss | `ORIGINALS.md` 2 | eyes, blind judge |
| H5 few cut facets, rich small stuff in NEAR tones of the ground | hard edges under .143 | machine |
| H6 the fourth colour is a thing, no speck | over 2.8 % of all strong colour | machine |
| H7a Large faces (over a fifteenth of the picture) are drawn like the eight approved ones (`things/faces.tsx`, `FaceBig`) and the FEELING OF THE EVENT gives the colour of skin, room and light: `library/face_worlds.json`. The scene says it: `"face":"fear"` | said by the user on seeing the eight: "I like the colours of the faces for each event, we adopt them" | machine (`face` is one of the eight), eyes |
| H7b Small people are simple and round: one head form, dark eyes, blunt brows, arm as one soft sausage, mitten hands; they take the same colours | `ORIGINALS.md` 1 | eyes |
| H8 no ruler edge longer than a third of the picture except floor, table, screen; corners round, legs and beams swell or taper | `ORIGINALS.md` 2 | eyes |
| H12 **only for the look `night`** (see `guide/ORIGINALS.md`, "Three looks"): 30-55 % of the picture nearly black in the ground's hue, one light with sharp borders, what it misses is repainted dark; at most two bright day scenes in a film | `ORIGINALS.md` 3; `rules.py picture`, `exam.py each` |
| H13 round and soft: forms from circles, capsules and long arcs, no zigzag, chip or thin stick; heads are balls with big eyes, a tiny nose and at most two face lines; in the look `night` also `"soft"` with its light in `soft.at`; in `bright` no soft finish | `ORIGINALS.md` 3; `engine/src/things/softdom.ts`, `exam.py each` |
| H14 as deep as the studied films: middle light 18-50, 29-78 % dark, 5-32 % very bright; one hue rules each scene; measured on the first five scenes | `ORIGINALS.md`, "Deep light" | `light.py`, `rules.py check` |
| H15 the ruling hue changes through the film: green, cyan, red, yellow grounds between the violet and blue ones | blue, violet and magenta together rule at most 79 of 100 pictures (studied 55-79, our first long film 95) | `light.py check`, `rules.py check` |
| H16 one large thing and a calm place: two to four large silhouettes, near tones, only what the sentence needs; nobody and nothing that does no work | middle forms: studied frames 5 (middle value), ours were 36; small forms 24 against 109 | `rules.py picture`, `ORIGINALS.md`, "Calm places" |
| H17 the camera rests: it moves to a place and stays; a journey through the whole scene at most in one scene of ten | change from frame to frame, middle value of a scene, under 3.3 (studied 1.3, nine of ten under 3.2; ours 2.5 with 10 of 68 over 5) | `draft.py pulse`, `film.py check` |
| H9 in every scene one thing SHINES by itself: white heart, coloured air, its colour on the neighbours | `ORIGINALS.md` 3 | eyes |
| H10 no hero alone on an empty ground: the place is there as large quiet silhouettes (H16), four to eight small things that belong to it, sunk into the ground's colour, one with a joke. The rich detail sits ON the hero. (Was 15-30 things: that made our pictures crowded) | `ORIGINALS.md` 4, "Calm places" | eyes |
A scene with `face` is not counted for H2 and H4: the approved colours of effort, doubt and bliss go over them, and the user's yes stands above a measurement. One H-law may be broken by a film. C1 and C2 stand: one hue still rules, the others are clothes, things and light.

## E Eyes (the machine cannot see these; keeper: `agents/eye-keeper.md`)
`rules.py look FILM` puts out one picture of every scene, a fresh `eye-keeper` answers, `rules.py eyes FILM answers.txt` stores it. A scene falls with a `no` in E1 or with two other `no`. The keeper never repairs. Faces are drawn by `face-drawer`.
Test of the keeper (28 mixed pictures, blind, `rules.py measure_eyes`): it refused 0 of 14 studied pictures and 8 of 14 of ours. It said no to E1 for 0 of 5 studied faces and 3 of 5 of ours, to E2 for 0 of 10 and 7 of 10. E4 does not tell the two apart (.20 and .23): one no there weighs little. A second round with faces only refused 0 of 8 of ours and 1 of 8 studied ones, wrongly: it took the blunt capsules of the studied faces for a fault of E2; the brief says so now. One keeper each time: test again when the brief changes.
1. Does each person have a head, face and feeling of their own? 
2. Do the outlines of bodies and big things swell and taper, or are they ruler and circle? (Folds and brows are blunt capsules.) No seams at the joints.
3. Is each shadow drawn after its own form, on the side away from the light? No equal strip on everything.
4. Does the light come from a thing in the picture, and does it colour what it hits?
5. Is somebody or something DOING something? No neutral stand from the side.
6. Is any part repeated unchanged (tree, window, dust)?

## B Bodies (a still cannot show it; keeper: `agents/body-keeper.md`)
Proof: the user refused every person of three scenes, and two of them a second time after the drawer had called them clean. `rules.py strips FILM DRAFT.mp4` puts out twelve frames of every scene, a fresh `body-keeper` answers, `rules.py bodies FILM answers.txt` stores it, and the last render waits for it. ONE `no` refuses a scene. The keeper never repairs; people are drawn by `body-drawer`, who never judges.
Test of the keeper (21 strips, two fresh keepers, blind): refused 0 of 8 studied, 3 of 3 the user had refused, 0 of 3 of their repairs (the user has not judged those yet), 3 of 7 others of ours. Studied strips were tall films and ours wide, so only half blind. Its weak spot is B3.
| law | in short |
|---|---|
| B1 roots | arms come out of the shoulder, legs out of the hip |
| B2 joints | elbow, knee, wrist bend like a person's |
| B3 one view | trunk, hips, legs, feet seen from one side |
| B4 sizes | hand about half a head, both arms equal, short neck, legs nearly half of the height |
| B5 one body | no seams, spikes, loose parts; one skin |
| B6 contact | hands hold, feet stand, riders sit |
| B7 life | recorded movement, opposite arm and leg, nothing frozen, nothing jumps |

## U Understood (keeper: `agents/stranger.md`)
Proof: the user watched two scenes running (a protein; a ride through a bowel) and said "I did not understand what this drawing is, it should be made clear". Drawer, eye-keeper and director had called both clean: they knew the script. Nobody asked a person who does not.
Something **hidden** is everything no eye has seen: inside of a body, cell, virus, molecule, atom, a computer's inside, an idea. For it:
| law | proof | check |
|---|---|---|
| U1 Known thing first: person, organ, room, machine, in the first second or in the scene before | notes of the studied films: at least 18 of 28 visits to the hidden world begin so | machine wants `hidden.known` |
| U2 A way in that is seen: lens growing out of the organ, body cut open, camera into the head, window beside a microscope | r9 2-9, r10 6-8, r3 24, r1 20 | machine wants `hidden.way` |
| U3 Its everyday name is WRITTEN on it, with a line, on the spoken word | 9 of 9 sheets opened for this law carry a name; in the notes at least 17 of 28 visits | machine wants `hidden.name` |
| U4 At most three roles in the picture, each with one job; nothing that could be taken for a fourth | sheets as above | stranger |
| U5 Every scene says in the plan what a viewer without sound should be able to tell: `"tells":"..."`, one sentence with somebody or something DOING | user | machine wants it, stranger proves it |
| U6 What cannot be recognised even so gets a comparison from daily life (lock and key, beads on a string) and says by its plate what it stands for | r8 1-2 | stranger |
In film.json: `"tells":"...", "hidden":{"known":"...","way":"...","name":"..."}` on the scene. After the draft: `rules.py seen FILM DRAFT.mp4`, a fresh `stranger` writes part 1 blind, gets `told_lines.txt`, writes part 2, `rules.py told FILM answers.txt`. The last render waits for it.
Test of the keeper: `agents/stranger.md`, "Your record". It refused one of the two scenes the user had not understood; the machine check on `hidden` stopped both. So the plan check comes first, the stranger second, the user last.

## M Movement, S Story, T Sound
| law | check |
|---|---|
| M1 movement comes from a measured track or a row of `MOVES.md` | motion-director |
| M0 people move by a recorded body (`library/bodymoves`), animals by measured gaits (`library/gaits.json`); the drawing is the second layer | body-keeper (people), motion-director |
| M2 cause is seen, effect within .2 s | `film.py motion` and eyes |
| M5 a planted foot, wheel or floor goes at the speed of the ground; if the ground stands, the body travels | `gait.tsx` numbers, frames in a row |
| M6 no turn or place jumps between two frames without a cause; two moves of one thing never overlap by adding | `tools/jumps.py`, then the two frames |
| M7 what falls keeps falling, what is thrown comes down, what burns gets faster; nothing stops in the air | frames in a row |
| M8 a body is a few continuous shapes: one trunk with round shoulders; every arm and leg ONE smooth tube that begins inside the trunk and has no mark at elbow or knee; short neck under the chin; the same skin on both hands. An arm that leaves the trunk is drawn BEHIND it in the trunk's colour, an arm before the chest begins at the edge of the shoulder. Small people behind too. Trunk, hips, legs and arms are seen from ONE side; the elbow of a pointing arm hangs below the line from shoulder to hand | pieces of `engine/src/things/bodies.tsx`; look at every person large, one by one |
| M3 as much is alive at once as in the studied films | `lively.py check` |
| S1 script meets the numbers of its form | `script.py check` |
| S2 first 5 seconds: danger, contradiction or a strange picture, no greeting | script-critic |
| T1 the music never stops; every effect belongs to an event | sound-designer |
| T2 a thing sounds like itself (a coin like a coin, `sfx.py find`), one kind does not fill the film, and every sound can be heard over voice and music | `sfx.py check`, the last render refuses |

## J Judge and user
J1 No last render before a blind judge has sorted it (`exam.py mix`, fresh `hand-judge`): WHOLE films only, one picture per scene. For single scenes, or old against new, `exam.py each` with two judges; hidden studied pictures must get over 90, else the judge is changed.
J2 Goal 65 of 100 (one studied film against two others got 78, so 65 is reachable and 78 the ceiling; results: `history/EXAMS.md`). Below it: repair, or show the user the number and write down their yes (`rules.py user`). Never write that yes without their words.
J3 Tell the user the defects first, with the number.
J5 A repair touches the named fault only: `tools/keep.py check KIND STILL` says ok and the old picture lies beside the new one before anybody shows it. Another colour only at the user's wish (`keep.py allow KIND "why"`). The user's eye outranks the judge.
J4 Never the channel's characters, faces, logo, music or sentences.

## How they work
1. Learn: `rules.py learned` must be clean, then `rules.py learn` sets the limits anew.
2. Plan: P-laws. 3. Stills: `rules.py check FILM` names the broken law, the worst scenes and the repair. 4. Repair, check again. 5. `eye-keeper` on every scene; faces that fall go to `face-drawer`, the rest to the one who drew them; then `body-keeper` on the strips of the draft, bodies that fall go to `body-drawer`. 6. Blind judge, `rules.py judge`. 7. `film.py render` refuses the last render until all this is kept; `--draft` is always free.
An exception stands in the scene with its reason: `"law":{"C2":"the flag of the enemy fills the picture"}`.
**What the laws cannot do:** a film can keep every C-law and still be drawn badly. They stop known faults; E and J decide about beauty.
