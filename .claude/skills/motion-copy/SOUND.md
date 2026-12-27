# Sound, measured on R1-R4 (`tools/sound.py`, numbers in `library/sound/`)
- The music **never stops**: no silence longer than .3 s in the 894 s of story (R4 has one gap of .38 s, where the story ends and the greeting starts). "Silence" after a hard sentence is silence of the voice only.
- Between the words it is 6.5-8 dB quieter than while the voice speaks (voice and music together against music alone). Mix the music that far below the voice.
- Pieces of 5 s: the middle 80% lie within 5 dB, the extremes 5-10 dB apart.
- Strong low or bright hits: 16-25 a minute. About 25-28% of the cuts have one within .25 s; chance alone gives 13-21%. So **hits belong to events on the picture** (something lands, lights up, a name appears), not to every cut.
- Not measurable from a finished mix: which instruments, which effects were used for what. Describe only what is clearly heard; do not copy a melody.
In the engine: automatic sounds follow entrances, waves and joins; `sound:[{kind,at}]` on a scene adds one; `quiet` takes one away; the user's own music goes in `music/`.
- Second film (R5): again no silence over .3 s in the story. The music lies lower (12 dB under the voice) and the hits are denser (33 a minute, 41% of the cuts against 27% by chance): a quick essay with jokes carries more effects than an explanation.
- R6 (report): music 9 dB under the voice, 22 hits a minute, 24% of the cuts have one (chance 19%). R7 (journey): only 6 dB under, 12 hits a minute, 15% (chance 10%): music carries the journey, effects are rare and large. Silences over .3 s: none in the story of R6; R7 has one of .54 s right before the great strike (182 s) and one at the end of a part. **So one real silence in a film, before its loudest moment.**
- In numbers for ours: report -9 dB, journey -6 dB, explanation -7 dB, essay -12 dB.
