# The borrowed name (true story, 19.6 min, 68 scenes, look `rich`)
Plan with words, facts, light and cue words: `film.json`. Scenes: `engine/src/things/andrea1-35.tsx`, people in `andreacast.tsx`. One idea carries every scene: a name is a thing you can wear.

## Learned while making it
- Camera moves that look fine in stills rush in the film: a travel over a crowded picture needs .7-1 s or more and should start before the word, not on it; 30 of 68 scenes had one that was too fast in the first draft.
- A picture that is on the word but under .7 s long is not seen: names, pages, signs and doors in a row get .6 s each at least, or fewer of them.
- A thing must not appear in one frame: let it fall in, walk out from behind something or grow; safe, police and desk had popped up.
- A light that switches in one frame flashes over the whole picture: a ramp of .1-.2 s, and only the thing itself becomes bright.
- When one picture stays longer than 3 s, show the second half of the sentence in it ("come by later": the hands of a small clock run from sun to moon beside the cheese).
- Pages that turn or nights that pass quickly strobe: two soft ones say the same as eight.
- Something loose that hangs behind a head (a hat in a wall portrait) reads as part of the person: take it away or move it.
- A cue word that also stands inside another word (out in about, two in ninety-two) fires too early: `film.py check` names it; write a longer phrase.
- A group that turns `data-flat` in mid-scene went see-through until the finish forgot its old light (mended in `softdom.ts`).
- All 68 scenes were drawn before one was measured beside the studied films: light 66 instead of 19-49, 4 % dark instead of 29-78. The user saw it at once. Measure five scenes, then draw (`tools/light.py`, law H14).
- Darkening a finished picture works shape by shape, not as a veil: large far shapes one deep hue, people and pages untouched. A page or person that was not marked `data-fg` sinks into the wall.
- Yellow and orange walls pulled down in light turn to olive mud: large ones take the ruling hue, small ones go to amber (`deep.ts`). Sand keeps its yellow only when the scene stays light (`k` .15).
- After the voice arrives the times change: pulse of the plan no longer counts; calm the travelling scenes (s05 s09 s19 s24 s37 s51 s52 s63 s65) and give s66 a beat at 7.4 s only then, on real times.
- The user saw 12 studied pictures beside 12 of ours: not the same style. Cause was in our own laws: H10 asked for 15-30 small things, Deep light forbade green and yellow, and "something new every 3 s" was answered with a camera that never stops. Laws H10, H15, H16, H17 changed.
- A filter over a finished picture cannot make it calm; leaving out the place's small things can (four scenes, `things/calm.tsx`), and it takes less code than the crowded place did.
- Calm trial counted on 12 stills (s09 s20 s50 s63), before > after, limit: middle forms 41 > 26 (20.5), small 118 > 106 (76), rims 41 > 43 (26.5), hard edges .27 > .18 (.143). Better, not there: the small forms and rims that are left sit on the heroes and props (car, coins, wings, globe). Next: fewer shine lines on props.
- The user: "most faces are black". Counted by eye on the middle still of 68 scenes: the boss as a black shadow in about 17. Trial `"bossface":"lit"` (orchid) or `"warm"` in film.json, drawn in `andreacast.tsx` (`BossLit`); without it the old shadow. The choice is the user's. Scene code that walks the tree of a figure (`BareBoss`) breaks when a piece is wrapped in a new component: call it as a function.
- Joins counted with `shots.py measure` on 9 minutes of the draft beside the seven wide studied films: a cut every 2.1 s against 4.1 (middle values), 26 against 11 a minute (one or two of twelve looked at were no real cuts), soft joins 23 against 41 of 100. No scene of ours has a `join` in film.json. So the film feels fast by its cuts as well as by its camera.
- Narrator of the opening beside six studied ones: same height (110 Hz) and melody; faster than the long report (2.8 words a second against 2.4), fewer long pauses (6 a minute over .6 s against 8-9). Loudness cannot be compared: theirs has music under it. Feeling was not judged by an ear.
- A blind viewer saw only pictures: wanted for 30 years, borrowed name, police near = understood; that he is a CRIMINAL rests on the word WANTED alone, he reads as a likeable mystery man. Not understood: s14 s15 s23 s45 s61. Missing pictures: what he did, the moment he vanishes, him slipping away as police arrive. The spoken opening says "missing", not that he runs from the police.
