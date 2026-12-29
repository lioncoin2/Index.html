# film.json: the whole film as data
Stage 1280x720, origin top left; **a film with `"w":1080,"h":1920` is upright: stage 720x1280, middle 360,640**; origin top left, `x,y` = centre of the thing. Every time (`t at from to partAt hotAt lossAt`) counts from the start of its scene: a number, or a spoken moment: `"l3"` (line starts), `"l3+0.4"`, `"l3.end-0.2"`, `"l3:كلمة"` (that word is said). Use spoken moments: when the real voice arrives everything moves with it.

```json
{"title":"","lang":"ar","digits":"ar","w":1920,"h":1080,"wordsPerSecond":2.2,"start":0.8,
 "lines":[{"id":"l1","text":"","gap":0.35,"tone":"","fact":{"claim":"","source":"https://page-that-was-read"}}],
 "pictures":{"name":{"label":"وصف عربي قصير","ratio":1.2,"prompt":"English prompt","file":"name.png"},"part":{"label":"","ratio":1,"from":"name","file":"part.png"}},
 "rigs":{"hero":{"blink":{"every":4},"parts":[]}},
 "scenes":[{"id":"s1","lines":["l1"],"why":"","world":"flesh","before":0.35,"after":0,"join":{"type":"whip-down","d":0.6},"bg":"css","camera":[{"t":0,"s":1.2},{"t":"l1.end","s":1,"e":"io"}],"shakes":[{"at":1,"px":12}],"sound":[{"kind":"riser","at":2}],"layers":[]}]}
```
`ratio` = height/width, used until the picture exists. `from` = this part is cut out of another ordered picture (no prompt of its own). First scene starts at 0; its first line starts at `start`.
`world` = measured colours from `library/worlds.json`, sets `bg` when none is given.
**joins** (into this scene): cut fade whip-down whip-up whip-left whip-right through iris slant (white leaning line) wipe (straight edge from the left) portal (white ring grows from `at:[x,y]`, new place inside) bolt (zigzag line tears the picture). **camera** `x,y` = the point looked at, `s` zoom, `r` tilt.

## Every layer
`type`, `id`, `x y s r o` (o = opacity), `depth` (0 glued to the screen, .3 far, 1 main plane, 1.6 near), `keys:[{t,x,y,s,r,o,e}]` (e: `way` = the measured curve and the default, `stop` arrives moving, `away` leaves; also io out in lin back soft), `in`/`out` `{type,at,d}` with fade pop rise drop up left right swing zoom grow wide cut, `idle:{x,y,r,s,rate}` (small drift; on by default, measured sway for rigs and images up to 500 px; `0` = off; measured ones by name: `"idle":"hover"` small thing in the air, `"wild"` body in a storm, `"stand"` person on the ground), `hits:[{at,px}]` shake, `blur`, `filter`, `quiet` (no automatic sound), `track:{id,at,rate,dx,dy,s,flip}` = a measured movement from `library/tracks/` in place of keys. Scene or film `"soft":{"at":[x,y]}` = soft finish with its light at x,y (`k` strength, `r` corners, `glow`, `beam`; `softdom.ts`, `ORIGINALS.md` 3); every scene of a drawn film has it.
Order in the list = order on screen, last on top.
For the checks only (never drawn): `cause` = id of the layer that touches this one before it changes, or `"inside: reason"`; `role` = its own name when a second thing of the same kind is something else; `change` = why it looks different here. `film.py motion` and `film.py cast` read them.

| type | own fields |
|---|---|
| image | img, w, flip |
| rig | rig, do:[{act,from,to}], pose:{part:[{t,x,y,r,s}]} |
| row | img or imgs, n, w, gap, at, step, jitter: many copies popping up |
| label | text, color, ink, border, size, point 1 = pointed ends (box; in.type `wide`) |
| text | text, color, size, w |
| count | from, to (plain numbers), at, d, dec, pre, post, size: a running number |
| icons | n, cols, gap, hot, hotAt, step, color, hotColor: people, some change colour |
| bar | w, h, value (0-1), loss (0-1), lossAt |
| chart | points [[x,y]], x0 x1 y0 y1, xTicks, yTicks, w, h, at, d: line drawn with a moving dot |
| line | pts [[x,y]] on the stage: pointer line, drawn by `in`, leaves by `out`; dash (number of dashes), glow (colour, 0 = none) |
| ring | w, flat, color, core: pulsing ring | 
| glow | w, flat, color | 
| shade | css over the whole picture; `blend` works with `depth:0` | 
| specks, clouds | n, color; clouds part at `partAt` |
| lens | w, color, border (0 = none), layers: round window with its own layers, 0,0 = its centre |
| window | w, h, round, border, color, layers: the same, rectangular |
| svg | w, box [0,0,w,h], draw: SVG shapes as text, for small flat things that need no picture (page, bell, film strip) |
| crowd | cols, rows, gap, size, tall, stagger, color; hot [[col,row,t]] from the middle; waves [{at,d,R}] first one recolours (waveColor, waveBg), the others are rings; step = appears from the middle outwards; img = pictures in place of people; hill 1 = rises to the right |
| ribbon | pts [[x,y]] on the stage, at, d, w, len (tail as part of the way), color, color2, leave (tail follows out), light 0 = no glow: a snake of colour |
| lines | w, h, series:[{color, points [[x,0-1]], go:[{t,x}] how far the line has come, head = svg text of the figure at its end, label, labelAt}], view:[{t,x1}] = where the time axis ends (larger = pressed together), marks:[{x,tx,text,at,line:0}] |
| speech | text, tail -1/1, size: a small thing says 1-3 words |
| object | kind: every bold name in `OBJECTS.md`; w, color, sick or sickAt+sickD, glow, spots [[x,y,size,t]]; own fields in `OBJECTS.md`: drawn and living, no picture |
| tentacles | n, core, len, w, colors, ring, eye, open:[{t,o}] 0 = rolled up, 1 = open: round cell with living arms |
| rays | n, len, spread, color, at, d: light beams from x,y |

`crowd` also has `sweep:{at,d,color}`: colour runs from one corner to the other. `blur` with `sharpAt`: the thing gets sharp at that time. `bright:[{t,o}]` = brightness over time (1 = as drawn, .2 = a shape in the dark, 1.4 = burning out); works on every layer, also with `filter`.

## Rigs: one character, any movement
`parts:[{id,img,w,on,x,y,ax,ay,r,z,flip,act}]`. A part hangs `on` another; `x,y` = its joint measured from the parent's joint; `ax,ay` (0-1) = the point of the picture that sits on the joint (upper arm: .5,.08). `z<0` = behind the parent.
`act`: `lag` frames behind the body · `sway` deg · `breathe` .02 · `blink` open|shut · `jaw` px · `talkSwap` open|shut · `claw` 1|-1 · `walk` deg + `phase` (legs 0 and .5, arms opposite) · `bob` px · `wave` deg · `nod` deg · `spin` deg a second (`spinOn`: only during that act).
A part may carry a `layer` instead of or on top of its picture (lamp, glow, svg): it moves with the part. `pose` with `s:0` hides a part, so a fist can change into an open hand. An act with `from:0` is on from the first frame.
`act.plumb` deg: the part always hangs or stands at this angle, whatever its parent does (string, lamp, medal).
**Measured whole body**: `"body":{"id":"r3.puppet-on-strings","at":0,"rate":1,"loop":"back"}` on a rig whose parts are called torso head upL loL upR loR thL shL thR shR (other names: `map:{part:column}`; `flip` mirrors). All limbs drawn hanging straight down, head and torso upright; upper arms, thighs and head hang on the torso. `loop:"back"` runs forth and back without a jump. It moves the joints only: the way over the ground needs `keys`. See `python3 -c "import json;print(json.load(open('library/bodies.json'))['bodies'].keys())"`.
`do` acts: talk walk wave nod roar sleep. Walking also needs `keys` that move x (about 120 px/s at height 400).

Keys: a field holds its first given value before that key. A thing that only fades out at the end needs `o:1` in its first key, else it is hidden from the start (`check` reports it).

## Light, view, acting
| in film.json | does |
|---|---|
| scene `"light":{"x":640,"y":200,"r":820,"c":"#ffd27a","sh":"#2a1a80","k":.6,"l":.2,"keys":[...]}` | last layer: far from x,y everything sinks into `sh`; captions stay clear |
| object layer `"lit":{"to":[-.7,-.7],"c":"#ffb43c","sh":"#2a0a6e","w":3,"s":14,"k":.5}` | cut shade and rim on any thing |
| scene `"hand":{"light":,"view":,"acting":,"stage":}` | said in words, read by `tools/exam.py plan` |
`MUTE=1` before any `film.py` command leaves captions and writing out (for the blind exam). Drawing kit for own scenes: `engine/src/things/hand.tsx`, rules in `HAND.md`.

**Types and lost things:** `tools/types.sh [WORD]` after every change of the engine; it must end with PASS. It also fails when a film uses a thing that is gone. Before writing a new file in `things/` look whether the name is taken: `places.tsx` was once written over an older file and two scenes were lost for a day (now `rooms.tsx`).
