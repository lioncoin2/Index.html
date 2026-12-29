---
name: story-style
description: Learns the visual and storytelling style of reference videos (drawing, colours, shapes, animation, sound, mystery) and makes new, original videos in that same style. The first learned style is the silent 3D split-screen comparison: wrong way on red above, right way on blue below, with a look inside the body. Use when the user sends a video whose style they want to reuse, asks for a new story or mystery video in a saved style, gives only a topic name and wants the film made, or says "نفس الأسلوب", "نفس ستايل الفيديو", "حلل أسلوب الفيديو", "سوي قصة جديدة", "فيديو مقارنة", "الشاشة المقسومة". Not for ads that sell a product (use s3 for those).
---
# Story style

Reference video -> measured style recipe -> rebuild side by side -> original video from a topic name -> independent judge -> lessons.
Reply in the user's language. Everything technical is done by Claude, not handed to the user.

**Start:** read `styles/README.md`, `IDEAS.md`, `SCENARIO.md`, `STORY.md`, `BRAIN.md`, `SOUND.md` and `LESSONS.md`. If no style has status `approved`, do job 1 and then job 2 before any full video.

| the user says | do |
|---|---|
| a topic name, "make one about ..." | `SCENARIO.md` section 1: scenario file, check, rough film, stranger, film |
| "how is it made?", "write me the script" | `SCENARIO.md` sections 2 to 4, then show the table of `scenario.py show ID` |
| "give me ideas", "invent" | `IDEAS.md`, three ideas with sources, wait for the pick |
| "the sound is weak", a sound is missing | `SOUND.md`: search, keep, cast, mix |
| sends a video | job 1, then rebuild its hardest seconds (job 2) |
| "it is not the same", a correction | fix, then write the lesson in `LESSONS.md` and their words in the style file |

**What is where:** `IDEAS.md` what the films are about, how to invent one, the caption. `SCENARIO.md` the whole way step by step with commands, the seven references as scripts, six patterns, and the scenario file that plays by itself as a film. `STORY.md` camera, and the gates every film passes before details are drawn. `BRAIN.md` how to invent, design, draw, move and check. `SOUND.md` real recorded sounds: find, file, cast, place. `LESSONS.md` faults and cures. `lab/` the 3D engine, its parts and finished scenes (`lab/README.md`). `styles/` one file per style. `scripts/` measuring. `agents/` the judge.

## Rules
- **Do not guess.** Tag each fact in a style file `[measured]` (a script), `[read]` (seen in frames, heard, or transcribed) or `[unknown]`. A production rule enters a style file only from the reference or from a test the user accepted.
- **Style, not content.** Reuse palette, line, shape language, pacing, structure and tone. Never reuse the reference's characters, story, script, logo, channel name or footage, and never clone its narrator's voice.
- **Each story is new.** The style stays; story, scenes and script change. YouTube can remove monetization from a whole channel for templated, mass-produced videos: https://support.google.com/youtube/answer/1311392 (re-check when publishing there).
- **Facts need sources.** Check every health or how-it-works claim before drawing it, and keep the links with the video. Do not show harm that no source supports. A story that is not true is presented as fiction.
- **Ask before spending.** Get a cost estimate and a yes before generating images, voice or video, and before uploading the reference to an outside service. Local analysis is free.
- A downloaded video goes in its own empty folder, away from the scripts.

## Job 1: learn a style
Best input: 2-3 videos of the same channel. One video cannot show what is style and what is chance; with only one, say so in the file.

```bash
python3 -I scripts/analyze.py VIDEO OUT                  # sheets, cuts, pauses, audio
python3 -I scripts/style_profile.py VIDEO OUT            # palette, motion, loudness; max 180 s per pass (--transcribe adds words/s)
VENV/bin/python -I scripts/transcribe.py OUT/audio.f32   # words with times (setup in the file)
```
Needs ffmpeg, numpy, opencv-python-headless and pillow. If the video is longer than 180 s, cut out the opening, a middle part and the reveal, and profile each.

Whisper invents sentences ("subscribe", "see you next time") over music. Before writing down any narration, check that there is speech at all.

Look at every sheet. Stills do not show how things move: extract consecutive frames around at least five movements and step through them. Then copy `styles/_template.md` to `styles/<name>.md`, fill **every** section, and add a line to the index.

## Job 2: prove it with 15 seconds
1. **Pick the route** by what the reference is, per element: flat shapes, text, maps, diagrams -> code (Remotion); simple 3D solids, cross-sections, particles -> code (three.js), no credits; drawn characters and places -> generated images, animated by image-to-video or as cut-out layers in code.
2. **Look:** make 3-4 stills, put them beside reference frames, and fix until they match. Write the prompt that worked into the style file.
3. **Characters:** a sheet for each (front, side, back, face, expressions), used as reference in every later image.
4. **Voice, only if the style has one:** see `references/voiceover.md`. Voice before animation, so scenes are cut to it.
5. For a code-made style, rebuild the reference itself in `lab/`: exact frames beside ours with `tools/pairs.sh`, then the whole film with `tools/beside.sh` (ours left, original right). Rebuilds are for study and are never published. Otherwise build 15 s.
6. Run the judge (`agents/style-judge.md`). Fix and judge again until no part is FAIL and the user has what they asked for.
7. Show the user reference and test side by side. Status becomes `approved` only when the user says so. Record what they rejected and why.

## Job 3: new video in an approved style
0. For the split-screen 3D style: follow the table in `SCENARIO.md` section 1. `lab/tools/scenario.py` writes and tests the scenario, `lab/tools/make.sh` turns it into the rough film (about 45 s) and into the finished film with sound. The steps below are the frame for other styles.
1. **Three ideas**, clearly different, one line each plus the question that holds the viewer and a source that supports it. The user picks one, unless they brought their own idea.
2. **Script** on the style's own structure (sections 8 to 10 of the style file); for a silent style this is the action of each panel, second by second. Show it before spending.
3. **Shot list**: time | words | picture | movement | sound. Every line gets a picture that shows it.
4. **Cost estimate -> yes.**
5. Voice, if any -> transcribe for word times -> stills -> animation -> edit -> music and effects (`SOUND.md`: real recordings for every sound the viewer knows from life).
6. **Checks:** `scripts/blink_check.py`, `scripts/loop_check.py` if the style loops, one sheet of all scenes, spelling of on-screen Arabic, words against pictures, same face in every scene.
7. **Judge**, fix, deliver the MP4 with what is unverified or still weak. Nothing is published by Claude, and publishing is not a goal unless the user says so.
8. **Learn** (`BRAIN.md` section 9): new faults to `LESSONS.md`, new shapes to the parts list, the user's verdict to the style file. A film is not finished before this step.

## Agents
Three, because the maker must not pass its own work. Run each as a fresh agent and do not tell it your opinion.
- `agents/idea-critic.md`: scores difference cards before anything is drawn.
- `agents/blind-viewer.md`: knows nothing about the topic and must be able to tell the story back, on the rough version and again on the film.
- `agents/style-judge.md`: compares drawing, movement and sound with the style.
