---
name: motion-copy
description: Make animated explainer films from a topic, and learn from films the user sends - both how they move (measured frame by frame) and how their story is written and why. Use when the user sends or links a video to learn from ("تعلم منه", "حلل", "نفس الحركة"), gives a topic or idea for a video from 30 seconds to 16 minutes, sends pictures or voice for a film in progress, or asks what is missing for one. Agents write the script second by second, plan scenes and movement, order the pictures (ChatGPT) and voice (ElevenLabs), then animate and judge.
---

# Motion copy
**`RULES.md` first: the laws. `tools/rules.py` checks them, `film.py render` refuses a film that breaks them.**
**Never read a whole folder.** Ask: `tools/know.py pack director` (what the main session needs), `know.py pack ROLE` (what an agent needs), `know.py find WORD ..` (single rows out of everything, scenes to copy and pieces to draw with; first step for every subject).

| the user... | do |
|---|---|
| sends a film | `guide/LEARN.md` |
| gives a topic | `know.py pack director`, then `guide/BRAIN.md` from step 1 |
| sends pictures or voice | `guide/BRAIN.md` step 8 |
| comes back later | `film.py status FOLDER`, then `NOTES.md` |

First use on a machine: `tools/setup.sh` (then always `~/.cache/motion-copy/venv/bin/python tools/...`). For parts that bend: `tools/setup.sh deep`. For sounds: `tools/setup.sh sound`, then only `tools/sfx.py`.

**Limit:** movement, timing, layout, rhythm, story construction, colour worlds and way of drawing are learned and copied closely. Characters, drawings, logos, music and sentences of a reference are not: the film gets its own. Say it once, briefly.
**Never guess.** Movement is measured on every frame, facts come from opened pages, results are looked at. Tell the user what was measured, what was read by eye, what is weak.

## Where things are
| place | what | how to use it |
|---|---|---|
| `RULES.md` | the laws | whole, or the parts in a pack |
| `guide/` | BRAIN (steps, who does what, where new knowledge goes), STYLE (sentence -> scene), ORIGINALS (how the studied films draw), HAND (our drawing tools), SCRIPT, ENGINE (film.json), SOUND, PROMPTS, LEARN, DRAW-TASK (sheet for drawers), CALM (second round of every drawing) | short pages, read what the pack gives |
| `lookup/` | OBJECTS (every thing), MOVES (every movement), LESSONS (from copying), LOOK (colour worlds) | never whole: `know.py find` |
| `agents/` | one brief per job (`agents/README.md`), linked in `.claude/agents/` | `know.py pack ROLE` |
| `library/` | data: `parts.json` store of pieces, `copied.json` which studied shots are rebuilt, `needs.json` what cannot be drawn yet, `library/body_check.md` checked facts about organs, `recipes.json` scenes to copy, `worlds.json`, `face_worlds.json`, `look_lock.json`, `cards/ shots/ motion/ tracks/ bodymoves/ scripts/ sfx/` measurements | only through tools: `parts.py`, `copied.py`, `recipe.py`, `shots.py`, `cards.py`, `movers.py`, `keep.py` |
| `engine/` | the drawing engine, `src/things/` one file per family | `parts.py show NAME` gives the file |
| `tools/` | one job each; without arguments a tool explains itself | |
| `example/` | films and rebuilt scenes to copy from; standard for look and richness: `hundred-years-rich`, for the phone `hundred-years-rich-tall`; older: `scenes`, `last-chapter`, `hundred-years`, tall: `hundred-years-tall`; `second-look`, `second-look-tall` = many short studied shots, one drawing each; `src/` + `build_motion.py` = one shot copied exactly by hand, for where the engine is not exact enough | `recipe.py take` |
| `history/` | results of the blind exams | director only |

## Make a film
```
film/film.json  NOTES.md RESEARCH.md SCRIPT.md ORDER.md  pictures/ voice/ sfx/ music/
film.py check film | motion film [video] | cast film [ch2 ...] | render film draft.mp4 --draft | assets film | voice film | still film s.jpg 1 2 3 | render film out.mp4 [from to]
```
Tall film for Shorts and Reels: draw it tall (`guide/DRAW-TASK.md`, "Tall film"; example `hundred-years-rich-tall`), `SIZE=1920 film.py render F raw.mp4 --draft`, then `tools/short.py F raw.mp4 out.mp4` lays heads and captions on. Only a wide film there and no time: `SIZE=2560 film.py render F wide.mp4 --draft` and `short.py` cuts it, the drawing then fills half the height.
Channel picture and banner in the same look: `example/channel/make.sh` (measures in `art.tsx`).
Look of every film: `rich` with **Deep light** (H14, `guide/ORIGINALS.md`; `tools/light.py check` after the first five scenes) (details of the dark look in many strong colours; the user's choice). `bright` («ألوان أكثر») and `night` («ألوان أغمق») only when named: `guide/ORIGINALS.md`.
Missing pictures show as named boxes and missing voice as planned timing, so the user watches and corrects the whole film before making one picture.

**At the end of every piece of work:** `guide/BRAIN.md`, "Nothing learned is lost", then `tools/know.py check`.
