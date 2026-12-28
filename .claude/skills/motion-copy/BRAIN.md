# Brain: from a topic to a film
**`STYLE.md` first**: it turns each sentence into a scene in the studied style. This file says who does what and when.
The main session is the director. It talks with the user, keeps the plan, starts the agents and decides. Agents do not see the conversation: write every needed fact in their prompt. Start: `Read <skill>/agents/<role>.md and follow it. Film folder: ... Skill folder: ...`
Agents use much of the user's plan. Start only the roles below, and for a film under 60 s do steps 2-4 yourself and use only the critic and the judge.

| step | who | result | gate |
|---|---|---|---|
| 1 topic | director | `NOTES.md`: topic, length, dialect, audience, one-sentence goal, what the user rejected before | - |
| 2 facts | researcher | `RESEARCH.md` | every number has a page that was opened |
| 3 script | scriptwriter | `SCRIPT.md`, second by second | - |
| 4 attack | script-critic (fresh) | `tools/script.py check` first, then verdict and repairs | numbers of the form met, then PASS, or one rewrite and again |
| 5a cast | continuity-keeper | `cast.json`: one look, name and habit for everything that comes back | complete |
| 5a style | art-director | job, recipe, colour world, things and source (engine or picture) for every scene | `recipe.py plan` = PASS, neighbours differ |
| 5b things | takhayyuli, only if store (`parts.py find`) and `OBJECTS.md` lack one | looked up (or compared, if it has no picture), cut to 3-5 signs, put together from pieces beside the studied frame, kept in `library/imagined.json` and `parts.json` | a stranger names it without a word, no certain error, 7 of 10 |
| 5c plan | storyboarder | `film.json` with picture prompts and rigs | `parts.py check`, `film.py check`, `cast` and `motion` = PASS |
| 5d laws | director | `tools/rules.py check F`: stills of all scenes against `RULES.md` (C and H: paint box of the studied films, `ORIGINALS.md`), repairs | PASS |
| 5e faces | face-drawer, if a face is larger than a fifteenth of the picture | own head and feeling per person (`engine/src/things/faces.tsx`) | eye-keeper: E1-E4 yes |
| 5e bodies | body-drawer, if a person shows more than the head | recorded movement first, drawing on top (`engine/src/things/bodies.tsx`) | fresh body-keeper: B1-B7 without a no |
| 5f eyes | eye-keeper (fresh, sees only pictures) | `rules.py look F` -> answers -> `rules.py eyes F answers.txt` | no scene falls |
| 6 moving storyboard | director, then motion-director | `film.py render F draft.mp4 --draft`: whole film with boxes in place of pictures; `film.py motion F draft.mp4` | motion-director PASS, judge, then the user says yes |
| 6a understood | stranger (fresh, sees only pictures, then the spoken lines) | `rules.py seen F draft.mp4` -> part 1 blind -> part 2 -> `rules.py told F answers.txt` | no scene refused |
| 6b bodies in motion | body-keeper (fresh, sees only strips) | `rules.py strips F draft.mp4` -> answers -> `rules.py bodies F answers.txt` | no scene refused |
| 7 order | director | `film.py assets F` -> `ORDER.md`: pictures and voice text, one list | the user makes them |
| 8 pictures and voice arrive | animator | `pics.py`, rigs fitted, `film.py voice` | every picture looked at |
| 8b pictures checked | art-director, continuity-keeper | use / repair / again, per picture | one style, same faces |
| 8c sound | sound-designer | sounds on events, music prompts | levels measured |
| 8d style gate | director | `style.py check F film.mp4` and `lively.py check F film.mp4` (does as much live at once as in the films?), then the seven questions of `STYLE.md` | PASS and seven times yes; rebuilt scenes also `match.py` |
| 8d hand gate | director, then hand-judge (fresh, blind) | `exam.py plan`, `exam.py mix OUT SEED`, `exam.py score` (`HAND.md`) | no lower than the last result |
| 8e movement | motion-director | every scene watched moving, repairs with layer, key, from -> to | PASS |
| 9 film | animator | parts of 30-60 s | film-judge PASS; at most two rounds, then tell the user what stays weak |
| 10 end | director | film, sources, and what is weak | - |

**House style:** unless the user asks for another, every film uses `LOOK.md` + `library/worlds.json` (colours), `OBJECTS.md` (things), `MOVES.md` (movement), `SCRIPT.md` + `library/scripts/` (story) and `SOUND.md`: the films must look, move and tell like the studied ones, with our own drawings and words.

Long film: one folder per chapter (`ch1/ ch2/ ...`), one `cast.json` above them, shared pictures and rigs copied from the first; steps 5-9 per chapter; after each chapter continuity-keeper runs `film.py cast ch1 ch2 ...` and writes how everything ends; join at the end. At most two agents that render at once on 4 cores.
The user is asked only for: yes to script and storyboard, pictures, voice. Everything else is decided here and reported.
`NOTES.md` is the memory between sessions: after every step write what is done, what was decided and why, what is next. Begin every session with `film.py status F`.

## Learning from films the user sends
One film: `tools/study.py VIDEO study LANG`, then every shot with `tools/shots.py measure / save` -> `library/shots/rN.json`, then every second with `tools/movers.py measure / again` -> `library/motion/rN.json` and `tools/lively.py learn` -> `script-learner` writes `library/scripts/rN.md`; `motion-learner` writes `library/tracks/rN.json` and adds to `MOVES.md`; `look-learner` -> `LOOK.md`, `library/worlds.json`; `object-learner` -> `OBJECTS.md` (everything that is not a person), then `takhayyuli` draws what is missing; `sound-learner` -> `SOUND.md`. All five are done for every film: nothing on the screen or in the sound stays without an owner. One session can do them one after the other instead of starting agents. Then the director compares: what does this film do that no earlier one did? Only that is added to `SCRIPT.md`. A rule seen in one film is a habit of that film; from three on it is a rule.
**Learned = rebuilt.** Reading a film is not enough: the first result after three films was "too simple" to the user, and `tools/match.py` showed why (detail 38%, movement 16% of the reference). So for every new film:
1. Choose the 2-3 scenes with the most in them that we cannot make yet.
2. One `takhayyuli` per scene (own file in `engine/src/things/`, own test film) rebuilds it: same construction, density, light, layout, movement; own drawings.
3. Gate: `match.py REF R0 R1 OURS O0 O1 side.jpg`: every row ok, or the reason is written down; then a fresh `film-judge` compares the pictures by eye.
4. Only then the kinds enter `OBJECTS.md`, with their weak points; the recipes enter `library/recipes.json`; what the comparison taught goes into the piece's `NOTES.md` under "What the comparison taught", then `tools/lessons.py write` brings it into `LESSONS.md`, which every agent reads.
At most three agents at once, each with one file; the director changes the engine and the documents.

Do not store the film, its frames, its full words or its drawings in the skill.

## What went wrong in the first full test (check these before the judge does)
- Script said more than the source: "patients deny" where 8 of 289 did. Keep the size of the group in the words.
- A side story that ended in "nobody knows" sat between proof and answer. Cut.
- The picture claimed a cause that the words denied. Pictures are claims too.
- Labels appeared two seconds before their word. Hang them on the word.
- Camera moved to the new thing and cut off the old one still needed for comparison (`check` now finds this).
- Cause and effect apart: bell and waking, poke and jump, camera and photo. Contact must be visible, the effect within .2 s.
- A thing that leaves must leave completely; stopping at the edge or shrinking to a dot reads as a mistake.
- Jokes and silent pictures need 1.2 s or more.
- Stills passed, movement failed: always watch dense frames around every entrance and join.

**Every brief has the same parts:** job, steps, numbers to reach, wrong / right, check yourself, hand over, never. Work that comes back without its numbers or its self-check goes back once, before anybody else builds on it. When a film shows a new fault, write it as one wrong / right line into the brief of the agent that could have stopped it; replace the weakest line instead of letting the brief grow.

Before step 9 the motion-director and the film-judge check every scene against `LESSONS.md`, first of all the staging lessons (`scenes`).
