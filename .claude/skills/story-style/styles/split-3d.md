# split-3d: silent 3D comparison, wrong way above, right way below
Status: draft | References: 7 vertical videos sent by the user, called v1-v7 (1 sleeping by day / by night, 2 nose hair plucked / cut, 3 lawn mower at full price / on clearance, 4 grey hair plucked / cut, 5 pimple squeezed / patched, 6 shaving dry / with foam, 7 hot / cold shower) | Analysed: 2026-12-27

Core = v2, v4, v5, v6, v7 (same clock and same scenes). v1 has other cut times. v3 is an advert (it shows "#ad") with text and no cuts. Where they differ it is said.

## 1 Specs
[measured] All seven: 720x1280, 30 fps, 720 frames = 24.0 s, H.264. Loudness -14.1 LUFS in every one, true peak -0.8 to -1.4 dB.

## 2 Drawing
[read] Simplified 3D, like a clean anatomy model: smooth plastic or clay surfaces, soft highlight, fine bump texture on skin, no outlines. Built from basic solids: capsules (bacteria), spheres (pus, water), lumpy balls (white cells), tubes (vessels, hairs). Solids pass through each other and some edges are faceted. Not photoreal, no film grain.

## 3 Characters
[read] Body parts, not people with a story: nose, neck, scalp, back, fingers. A whole face only in v1 (cartoon features, big eyes, tired against fresh). Nobody speaks.

## 4 Shapes and places
[read] The same **cross-section set** in v2, v4, v5, v6 (v7: plus an oily top layer, blood loops, small muscles): empty air on top, thin wavy cream layer, thick pink layer, wavy red tube, wavy blue tube, yellow fat with a brown net. Hair roots sit in a see-through sleeve. Every process happens in the middle of this set.
Fixed cast: bright green capsules = germs; white lumpy balls = defence cells, they arrive along the vessels; cream balls = pus; red glow = inflammation.

## 5 Colours
- [read] Top panel background red, bottom panel blue: the only sign for wrong and right. v1: warm day above, blue night below. v3: same garden twice, red "LOSS" and green "PROFIT".
- [measured] Dark red #66261D to #72261C, blue #174C74 to #24598A, tissue pink about #DC9A8A, skin #E1A98F to #EBC2A6, vessels red #C74142 and blue #3D6CA7 (cluster averages, so highlights are lighter).
- [read] Backgrounds are a radial gradient, lighter in the middle, dark in the corners. Green appears only on germs.

## 6 Light and camera
- [read] One key light from the upper left, soft visible shadows, some fill.
- [read] The two panels share camera, model and light. Only the action differs, so each difference is the message.
- [measured] Slow push-in in the cross-section: roughly 10-15% larger from second 4 to 12, then almost still in three of the four measured (feature matching, approximate).

## 7 Animation
- [measured] Real 30 fps: almost no repeated frames (1% or less).
- [read] Both panels start their action at the same moment. Particles arrive in waves and cling one by one, each turned differently. Swelling, colour and tissue shape grow slowly and together. Tools enter, act, leave. Nothing bounces like a cartoon.
- [read] The calm panel keeps a little life (floating dust, slow growth) but clearly less than the top one.

## 8 Editing
[measured] Core videos: hard cuts at 2.7 s and 16.6 s, nothing else. v1: 15.8 s and 21.9 s. v3: none.
[read] A thin dark line splits the frame exactly in half. **No text** in the core and v1.

| time | act | what is seen |
|---|---|---|
| 0-2.7 | outside | the action is already running in frame 1; both ways at once |
| 2.7-16.6 | inside | cross-section: cause, invasion, defence, damage above; calm or healing below |
| 16.6-about 22 | outside again | the visible result, both side by side, held long |
| about 22-24 | reset | damage shrinks away, the tool returns, the picture becomes frame 1 again |

[measured] The loop is hidden: last against first frame differs about as much as two neighbouring frames, in all seven.

## 9 Narration
None. No reliable speech in any of the seven. (The speech detector marked short bits in v1, v2 and v4 and Whisper then wrote "I'll see you next time" or "subscribe" over music: known inventions on speechless audio.) Not listened to by a human ear: ask the user.

## 10 Mystery and structure
| time | learned | held back | open question |
|---|---|---|---|
| 0-2.7 | two ways to do the same everyday thing | which one harms, and how | what is the difference? |
| 2.7-16.6 | what happens where nobody can see | how it will look outside | how bad does it get? |
| 16.6-22 | the result | - | - |
| 22-24 | - | - | the start is back before the viewer notices |

[read] The pull comes from an ordinary habit, the hidden inside, and slightly disgusting growth. No words, so any language can watch.

## 11 Sound
- [measured] The audio of the seven is closely related with no offset (correlation 0.36-0.61; at most 5 ms apart): the **same music bed** in all, with other effects on top. It drops about 6-8 dB at second 21 and returns at 22, together with the visual reset. Low, dark sound: mostly under 200 Hz in v2-v6.
- [read from the measurements] Effects follow the action: broadband noise in v7 (water), high bursts in v6 (razor).
- [unknown] Track name, licence, instruments. Do not reuse it: choose or make another with the same shape.

## 12 How it was made
Guess, not confirmed: 3D built and rendered by code, in the manner of three.js; Blender is possible. Reasons: basic solids passing through each other, real-time style shadows, exact same model in both panels, exact same clock and loudness everywhere. AI video generation is unlikely: too exact between panels and over time.
Our route: three.js scene (one function per panel, same camera) rendered frame by frame. No generation credits. References for the route: https://dev.to/infoinlet1/how-we-make-25-second-blocky-3d-shorts-with-threejs-and-remotion-no-3d-software-3mhl and https://genflick.com/blog/blender-vs-threejs-for-video (not specific to this look).

## 13 Take / never copy
Take: split screen, red and blue, clock, cross-section idea, particles with fixed meaning, silence, hidden loop.
Never: their topics as they are, their music, v3's brands and signs, their exact framing and models.
Be better than them: put sources behind each claim. The references exaggerate (v1 shows lumps growing on a brain).

## 14 Working recipe
Found by rebuilding all seven (`lab/src/v1.js` to `v7.js`) and one new topic (`lab/src/ear.js`).
1. Engine: `lab/`, three.js, 720x1280, 30 fps, 720 frames, one function of time per panel.
2. Shared set for the inside: `Section`: cream layer about 0.6 units thick, pink tissue, red vessel above blue, yellow cells at the bottom. The same set in five of seven films; only what lives in it changes.
3. Grade: whole picture at 89 percent of the engine's saturation. Backgrounds `bg('red')`, `bg('blue')`: lightest behind the edge of the skin, darker to the corners.
4. Light: one large soft key from upper left or right, warm white, soft shadow falling on the skin; sky light strong enough that no shadow is black.
5. Skin outside: sculpted solid, colour noise 5 to 9 percent, one broad highlight, roughness about .42.
6. Hair: single bent cones for a beard, tapered tubes with a bulb for the inside, a cap with grooves for a head.
7. Particles: germs 34 to 120, white cells 16 to 34, arriving one after another along the vessel and out of it.
8. Clock: outside 0 to 2.7, inside to 16.6, outside to 24. The tool acts between 0.5 and 2.3. The result is held from 17 to 21. It shrinks away by 21.5, the tool is back by 23.8.
9. Sound: `tools/sound.py`, bed at 75 beats a minute (one beat = 0.8 s, measured), drum hits only in the tense part (`"beats"` in the cues, about second 8 to 15) plus one at the start, every other sound swells in, one effect for each visible event, hush 20.5 to 22, -14.1 LUFS.
10. Order of checks: `pairs.sh`, `score.py`, `finish.sh`, then the judge.

## 15 User's verdicts
2026-12-28, on the first own film (toenail): the toe and the nail must look like a human foot; the film must show in detail how and why it happened; the idea was not understood; no proper script, camera or angle. Answer: `STORY.md`.
2026-12-28, with screenshots of five reference captions: the idea was the difference between the two ways; read the captions, change the skill, teach it to invent films. Answer: `IDEAS.md`.

## 16 Captions and further films
[read] Five captions share one form (`IDEAS.md` section 4). The account promises one everyday habit, sliced open, every day. Further films seen as one still each: armpit hair with razor or trimmer; nosebleed with head back or forward (see-through head: brain, eyes, tongue, spine, blood path); big toenail rounded or straight. The toenail still is cut **across** the toe: ivory nail as a thick arch over the pink bed, oval bone with a red net, yellow fat, a vessel pair on each side; above, the nail edge stands deep in the side skin with germs and blood round it; below, it ends free above the fold.

## 17 Unknown
View counts, whether these really perform, the music, the tool used.
