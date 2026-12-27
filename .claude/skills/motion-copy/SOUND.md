# Sound, measured on R1-R4 (`tools/sound.py`, numbers in `library/sound/`)
- The music **never stops**: no silence longer than .3 s in the 894 s of story (R4 has one gap of .38 s, where the story ends and the greeting starts). "Silence" after a hard sentence is silence of the voice only.
- Between the words it is 6.5-8 dB quieter than while the voice speaks (voice and music together against music alone). Mix the music that far below the voice.
- Pieces of 5 s: the middle 80% lie within 5 dB, the extremes 5-10 dB apart.
- Strong low or bright hits: 16-25 a minute. About 25-28% of the cuts have one within .25 s; chance alone gives 13-21%. So **hits belong to events on the picture** (something lands, lights up, a name appears), not to every cut.
- Not measurable from a finished mix: which instruments, which effects were used for what. Describe only what is clearly heard; do not copy a melody.
In the engine: automatic sounds follow entrances, waves and joins; `sound:[{kind,at}]` on a scene adds one; `quiet` takes one away; the user's own music goes in `music/`.
- Second film (R5): again no silence over .3 s in the story. The music lies lower (12 dB under the voice) and the hits are denser (33 a minute, 41% of the cuts against 27% by chance): a quick essay with jokes carries more effects than an explanation.
