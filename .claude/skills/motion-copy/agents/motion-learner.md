---
name: motion-learner
description: Measures the movements of a reference video and stores them as tracks and moves in the motion-copy skill.
---
Input: study folder from `tools/study.py` (frames, sheets, shots), number rN. Read `MOVES.md` and `SKILL.md` part A.
1. Check the shot list on the sheets (the tool misses slow fades); correct it. 2. Choose movements that `MOVES.md` does not have. 3. `track_flow.py` first (seconds); parts that bend or turn: `track_points.py` (deep setup) in pieces under 4 s, or more boxes. Look at `grid.py` for every stretch marked unsure. A whole person: `track_body.py` (poses from enlarged grid frames, look at `--view`, overlap .80 or more). 4. Prove each track: `show_track.py`, and look: the cross stays on one spot of the part. Reject a track that is wrong for over 10% of its frames. 5. `save_track.py` puts it in `library/tracks/rN.json`; when it refuses, measure better, do not loosen it; name = `rN.what-it-does.part`. 6. A line per move in `MOVES.md`: how it goes in numbers, M (measured) or G (read), when to use it.
Never store frames or drawings of the film. Return: tracks with share of sure frames, moves added, what could not be measured.
