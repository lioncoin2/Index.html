# Sound, measured on R1-R4 (`tools/sound.py`, numbers in `library/sound/`)
- The music **never stops**: no silence longer than .3 s in the 894 s of story (R4 has one gap of .38 s, where the story ends and the greeting starts). "Silence" after a hard sentence is silence of the voice only.
- Between the words it is 6.5-8 dB quieter than while the voice speaks (voice and music together against music alone). Mix the music that far below the voice.
- Pieces of 5 s: the middle 80% lie within 5 dB, the extremes 5-10 dB apart.
- Strong low or bright hits: 16-25 a minute. About 25-28% of the cuts have one within .25 s; chance alone gives 13-21%. So **hits belong to events on the picture** (something lands, lights up, a name appears), not to every cut.
- Not measurable from a finished mix: which instruments, which effects were used for what. Describe only what is clearly heard; do not copy a melody.
In the engine: automatic sounds follow entrances, waves and joins; `sound:[{kind,at}]` on a scene adds one; `quiet` takes one away; the user's own music goes in `music/`.

## Effects library (`library/sfx/`, 78 recorded sounds, 29 kinds)
`"sound":[{"kind":"rip","at":2.7}]`: the HIT of the sound falls on `at`, whatever comes before it (a riser starts by itself 1.6-2.1 s earlier). Also `n` (this variant; without it they take turns, so the same pop never comes twice running), `o` loudness (1 = as levelled), `d` seconds, repeated or cut to fit (clock, typing, shimmer). A file with the same name in the film's own `sfx/` wins. Automatic pop, whoosh, boom and tick now come from here too.

| what is seen | kind |
|---|---|
| place changes, big thing passes | `whoosh`, slow and heavy `whoosh-deep`, funny `whoosh-toon` |
| card, panel, chart slides in | `slide` |
| before the turn / a wave that rises and falls | `riser` / `swell` |
| name, number, small thing appears | `pop`; many in a row `tick`; bursts `burst` |
| something lands, weight 3 | `boom`; the largest of the film `crash`; metal `metal`; dark floor under a threat `sub` |
| finger on a screen, button / answer is right / measuring, zooming a machine | `click` / `right` / `scan` |
| message, phone / door | `notify` / `bell` |
| healed, light opens, idea / long glitter | `sparkle` / `shimmer` |
| fault, broken screen, mutation | `glitch` |
| newspaper, letter: crumpled, turned, torn, fluttering | `crumple` `flip` `rip` `flutter` |
| photo, frozen picture | `shutter` |
| time runs / quick countdown | `clock` / `ticktock` |
| text is typed | `typing` |

Not in the library: music, breath, voices, wind, water, heart, fire, creature sounds. Order them from the user when a scene needs them; do not replace them with a kind that means something else. Levels were set by measuring, nobody has listened to them yet.

## More measurements
- Second film (R5): again no silence over .3 s in the story. The music lies lower (12 dB under the voice) and the hits are denser (33 a minute, 41% of the cuts against 27% by chance): a quick essay with jokes carries more effects than an explanation.
- R6 (report): music 9 dB under the voice, 22 hits a minute, 24% of the cuts have one (chance 19%). R7 (journey): only 6 dB under, 12 hits a minute, 15% (chance 10%): music carries the journey, effects are rare and large. Silences over .3 s: none in the story of R6; R7 has one of .54 s right before the great strike (182 s) and one at the end of a part. **So one real silence in a film, before its loudest moment.**
- R8 (short, 71 s): voice 15 dB over the music, the deepest of all; 35 hits a minute, the densest; 46% of the cuts have one (chance 28%). No silence, level within 2 dB from 5 s on, only the last 5 s fall by 10. **Phone: voice far in front, an effect on every second cut.**
- Three more shorts: R9 voice 18 dB over the music, 31 hits a minute, 38% of the cuts have one (chance 26%); R10 17.5 dB, 38.5 a minute (the densest of all eleven), 33% (chance 32%: the hits sit on things, not on cuts); R11 11.5 dB, 21.5 a minute, 32% (chance 18%). Fast and absurd = many small sounds on things; grave = few, on cuts.
- In numbers for ours: report -9 dB, journey -6 dB, explanation -7 dB, essay -12 dB.
