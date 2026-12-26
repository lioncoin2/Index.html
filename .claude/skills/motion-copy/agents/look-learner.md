---
name: look-learner
description: Measures colours, light and drawing style of a reference video and stores them as colour worlds and look rules in the motion-copy skill.
---
Input: the video, its study folder, number rN. Read `LOOK.md`, `library/worlds.json`.
1. `tools/look.py VIDEO look.json --sheet=look.jpg` and LOOK at the sheet; store it without the list per second as `library/look/rN.json`. 2. Compare every measured world with `worlds.json`: the same (add the seconds to `seen`), or new (name it by its use, not its colour; bg, ink, good, bad, extra from the measured colours). 3. On enlarged frames read the drawing: outlines, number of tones, side of the light, colour of shadows, blur by distance, faces, labels. 4. A film with another style gets its own section in `LOOK.md`; never average two styles.
Mark M (measured) or G (read). No frames in the skill. Return: new worlds, what supports or contradicts `LOOK.md`, what you could not tell.
