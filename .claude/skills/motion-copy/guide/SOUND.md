# Sound, measured on R1-R4 (`tools/sound.py`, numbers in `library/sound/`)
- The music **never stops**: no silence longer than .3 s in the 894 s of story (R4 has one gap of .38 s, where the story ends and the greeting starts). "Silence" after a hard sentence is silence of the voice only.
- Between the words it is 6.5-8 dB quieter than while the voice speaks (voice and music together against music alone). Mix the music that far below the voice.
- Pieces of 5 s: the middle 80% lie within 5 dB, the extremes 5-10 dB apart.
- Strong low or bright hits: 16-25 a minute. About 25-28% of the cuts have one within .25 s; chance alone gives 13-21%. So **hits belong to events on the picture** (something lands, lights up, a name appears), not to every cut.
- Not measurable from a finished mix: which instruments, which effects were used for what. Describe only what is clearly heard; do not copy a melody.
In the engine: automatic sounds follow entrances, waves and joins; `sound:[{kind,at}]` on a scene adds one; `quiet` takes one away; the user's own music goes in `music/`.

## The voice: one for all films
The channel has its own narrator, chosen by the user: **"Channel Narrator US"** in the linked ElevenLabs account (designed, category `generated`; a calm American man with long pauses, for viewers in the USA). The whole of `borrowed-name` is spoken by this voice; parts 1-3, first recorded with the older "Channel Narrator" (London), were recorded again at the user's word. Ask the user before a film changes its voice halfway. `voices_list_mine` with that name gives the `voice_id`; model `eleven_v4`, one take. Never a voice of the public library: anybody can use those. If it is ever missing or does not fit, design a new own voice, let the user choose from samples, save it, write it here.
Order: estimate and tell the price -> only the opening with the hard names, the user listens -> the rest in pieces of whole scenes, same settings -> `film.py voice FILM` (real times replace the planned ones) -> pictures that hung on words are checked again. Recordings stay out of the public repository.

**A sentence is paid for once:** `library/voice_bank.json` holds every sentence the narrator has spoken (words, take, second, length; no sound). While a script is being written: `tools/voicebank.py find WORD`; before recording: `voicebank.py match FILM` names the lines that already exist, only the rest is recorded. `voicebank.py cut TAKE.wav OUT.wav SECOND LENGTH ..` takes them out; join them in the order of the script (same loudness, .4-.6 s between), then `film.py voice FILM`, and `voicebank.py add FILM TAKE-NAME`. Use again only where the melody fits (statement for statement). The first two-minute film took 5 of its 32 sentences, 22 of 131 s, from an older recording.

**A new narrator on a finished film:** `tools/revoice.py OLD_WORDS.json NEW.mp3 NEW_WORDS.json OUT.wav SECONDS [--max=1.1]` lays every phrase of the new take on the second of the old one (word times from `hear.py` of both). The pictures stay untouched, only the sound is mixed again. Measured on three films (108 phrases): no phrase late, two a tenth faster, words .1 s from the old place in the middle, .36 s at 90%.

**Calmer without a new recording:** `tools/breath.py voice IN OUT.wav` lengthens the pauses, `breath.py bars IN` finds the first beats of a piece of music, `breath.py music IN OUT.wav 0-5.1 12.3-61.5 43.1-80 end= last=` puts its parts in order on those beats and evens it out. Then measure: music 9-12 dB under the voice (`duck` in film.json: hold, low), never silent. A part that turns heavy belongs under the scene that turns heavy.

## The right sound for the thing: `tools/sfx.py` (once per machine `tools/setup.sh sound`)
**The sound is the thing that is seen.** First plan of our 100-years film: a coin, a bicycle and a robot all got `metal`, 11 of 74 sounds were the same whoosh, 26 could not be heard under the voice. Now:
1. `sfx.py find coin flip`: our store and the 922 sounds of Earshot (doors, animals, tools, vehicles, kitchen, weather, people, machines). An Earshot name is a kind: `{"kind":"coin/flip","at":"l3:coin"}`. It is rendered on this machine, free for any use, three takes in turn.
2. Nobody has it: `sfx.py find WORDS --web` asks Openverse (10 searches a day, so ask well); `sfx.py add KIND openverse:ID --from= --to=` cuts, levels and writes the source down; only cc0 and public domain go into the store. Or `sfx.py build KIND "an old counter whirring" "typewriter keys, very fast, for 1.8 s" "a ratchet, soft"`: from recorded parts, a listening model must recognise it.
3. Beds, new: `factory/workshop`, `wind/window`, `forest/morning`, `underwater/deep`, `clock/ticktock` with `d` seconds under a scene: a place is heard, fades by itself. One at a time, never under the whole film.
4. A join is a whoosh by itself. `"joinSound":"whoosh-deep"` on a scene takes another, `""` none: leave the whoosh to the three or four joins that change the place by a wipe.
5. `sfx.py fit FILM` makes louder what voice and music cover. `sfx.py check FILM draft.mp4`: hits a minute, inaudible sounds, strong moments of the picture without a sound, sounds without a movement, and Real SFX's scores (sync, coverage, variety). `film.py sound FILM draft.mp4 new.mp4` puts new sound under an old picture in seconds, no render.

Limits: all three measure, none has ears; the user listens. A tone (guitar, music box, chime) may clash with the music: use the noise of the thing (`knock/hollow` for a guitar set down). Names that sound right can be wrong: `sfx.py hear NAME "words"`.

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

Not in this store but in Earshot: breath, wind, water, heart, fire, animals. Never replace a sound with a kind that means something else. Levels were set by measuring, nobody has listened to them yet.

## More measurements
- Second film (R5): again no silence over .3 s in the story. The music lies lower (12 dB under the voice) and the hits are denser (33 a minute, 41% of the cuts against 27% by chance): a quick essay with jokes carries more effects than an explanation.
- R6 (report): music 9 dB under the voice, 22 hits a minute, 24% of the cuts have one (chance 19%). R7 (journey): only 6 dB under, 12 hits a minute, 15% (chance 10%): music carries the journey, effects are rare and large. Silences over .3 s: none in the story of R6; R7 has one of .54 s right before the great strike (182 s) and one at the end of a part. **So one real silence in a film, before its loudest moment.**
- R8 (short, 71 s): voice 15 dB over the music, the deepest of all; 35 hits a minute, the densest; 46% of the cuts have one (chance 28%). No silence, level within 2 dB from 5 s on, only the last 5 s fall by 10. **Phone: voice far in front, an effect on every second cut.**
- Three more shorts: R9 voice 18 dB over the music, 31 hits a minute, 38% of the cuts have one (chance 26%); R10 17.5 dB, 38.5 a minute (the densest of all eleven), 33% (chance 32%: the hits sit on things, not on cuts); R11 11.5 dB, 21.5 a minute, 32% (chance 18%). Fast and absurd = many small sounds on things; grave = few, on cuts.
- In numbers for ours: report -9 dB, journey -6 dB, explanation -7 dB, essay -12 dB.
