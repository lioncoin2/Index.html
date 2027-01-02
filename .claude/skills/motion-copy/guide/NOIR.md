# Noir: the drawing of the Andrea film, chosen by the user (30 December 2026)
Chosen after a full two-minute film was refused ("neither the same story nor the same drawing"). Kit `engine/src/things/noir.tsx`, models `one1.tsx`, `one2.tsx` (13 scenes, one minute). The older looks stay as they are.
1. The refused film passed every measuring program. **A PASS is no likeness**; `calm` places had become empty places. Judge: a still beside a large studied frame, by eye, before the next scene is drawn.
2. Draw beside frames, never from a written brief; the first scenes of a film are not handed to a helper.
3. `Night` = one hue, bright only round the light, nearly black at the borders; `Vig` last. `Rim` = crisp light on the edge towards the lamp, 2-7 px, never all round (reads as a sticker). `Glow`, `Rays`, `Cone`, `Drift` for the air.
4. Rows of houses with many small windows, a few lit; near row nearly black. One hero in full strong colours. `Person` bends at real joints: walk, sit, arms by wrist place; `Head big` for close faces.
5. People standing in the dark are painted dark (`sink`), never made see-through: windows shine through them.
6. A story given as a recording is told **point by point in its order**, scene borders on its seconds, own wording; no point dropped, none invented. Beside every sentence of ours stands its second in the source.
7. No two officers alike: `COPS[i]` (skin, hair, chin, nose, beard, glasses). Handcuffs are bands across the wrist, not rings on the hand. A giant's hand shows four separate fingers with nails, else it is a lump.

## The narrator tells it as a mystery (asked for by the user)
Same own voice, other direction. Guides for crime narration agree: calm, low, almost detached; 140-160 words a minute; a silence after the line that changes everything; not every sentence dark, or the reveal has nowhere to go. In `eleven_v4` that is written with tags: `[deep voice] [mysteriously]` to open, `[matter of fact]` for the bright middle, `[curious, lowering his voice]` for the question, `[long pause]` before and after the name, `[almost whispering]` for the last line; three dots inside a sentence. Tags hold until the next one.

Result of the first take: 162 words in 68.9 s with its pauses, middle pitch 88 Hz (the calm reading: 108). The music sinks almost to nothing for a second before the two sentences that turn the story; no effect under the last, near-whispered line.

## Traps of the engine found with this minute
- A drawing gets its scene's length only through the layer: `"dur": seconds`. Without it every movement runs on the default of its file and ends before the voice does. The cue seconds go in `"cues"` the same way.
- Rows of houses must reach past the right edge at the END of the camera's drift: look at the last frame of a scene, not only its middle.
- A stamp lies beside the name it denies, never on it.
- **Hands (refused by the user: "looks as if it was not drawn").** `Hand` is `Hand2` (`grasp.tsx`) everywhere: one mass, wide palm, blunt fat fingers, size = chin to brow. Held thing: `part="back"`, thing, `part="front"`. Two people: `Shake`. Cuffs: fifth number of the arm, 0-1; sixth = how open, seventh = bend at the wrist.
- **A thing in the hand (refused by `body-keeper` in five of six scenes: "lies on the wrist").** The arm's numbers are the WRIST; the hand reaches 37 further. Never place a held thing by hand beside the person: give it as eighth value of the arm, `f:[x,y,'torch',-1,0,.8,bend,{el:<thing/>,r,up}]`, drawn round the middle of the hand between palm and fingers. `torch` for what lies in line with the arm, `round` (r = half its width) for cups and balls, `up` = its own angle. Hand that must reach a place: `handAt(place,direction)` gives wrist and bend. A brim that is carried stays at the same point in the hand and the hat turns round it. Far hand at the mouth: 15 in front of the face, else the head hides it; cup 46 wide, other colour than skin. A man who points leans from the hip, his soles stay flat.
- **Arms (refused by the user with red lines: "the whole arm is curved the wrong way, the hand does not know right from left").** The kit bent hanging elbows FORWARD, against `agents/body-drawer.md` and the recorded walk that were already here. Now: a hanging arm takes its angles from the recorded walk (`WU`, `WF` in `noir.tsx`); standing: upper arm 14 degrees back, forearm 17 forward. The forearm is always further forward than the upper arm. A posed arm keeps bend -1.
- **Left or right.** Who looks right shows the right side: near arm = right hand, seen from the BACK, thumb at the front edge (`hang`). Far arm = left hand, palm side, thumb lies across (`rest`). Who looks left is mirrored: near arm = LEFT hand. So a salute or a handshake of somebody who looks left is done with the FAR arm (`f`).
- **Feet:** `walk={x/(92*s*stride)}`, so a planted foot stays on its place; `settle` 0-1 ends a walk. More: "Legs of a walk" at the end.
- **A giant's hands** belong to a body: shoulders are seen first, then sleeve, cuff, back of the hand, fingers; same dark, same rim. The hands lift behind the roofs and come down before them.
- **Nobody judges their own drawing.** The first minute was shown after the drawer's own look only, and the user found the faults. Every film with people goes in strips to `body-keeper` BEFORE the user sees it (first round here: 8 of 9 scenes refused, second 2 of 8).

## Second part (`two1.tsx`, `two2.tsx`, 15 scenes, 92 s): an idea without a person needs one picture
| said | drawn | kind |
|---|---|---|
| an empire grew while he hid | gold roots under his small house carry towers | `n3_roots` |
| the money works after his death | tree of coins out of the grave, days run | `n3_grave` |
| the system runs without him | gears and belts, a hat on an empty chair | `n3_system` |
| nobody knows the owner | hall of safes, plates flip to `?` | `n3_safes` |
| the owner is found, nothing to take | he shrugs, the safe is empty, a moth | `n4_empty` |
| laundering | dirty into three washers, clean out; notes on a line | `n4_washers` `n4_line` |
| the end is the beginning | iron door, THE END cracks, gold runs out under it | `n4_door` |
- Pieces for any money story, exported by `two1.tsx`: `Coin` (q = turned), `Stack`, `Bundle`, `HAT`, `Stars`, `Cam`, `T1`, colours `AU`, `GN`.
- Faults met: rows of coins in a grid read as wallpaper (every coin needs its own place, tilt, squash, size); straight gold lines read as sticks (use an s-curve and small side roots); round blobs are no continents (coast with bays, light inner land); what grows must be absent before its start, or its base line shows; falling notes cross the eyes of the hero (keep them to the sides); the light cone goes BEHIND paper on a wall.
- Refused by `body-keeper` and repaired: a raised sleeve ends in a round sausage on the coat (give `pit={0..1}`, a short round fold under the arm; a long one hangs like a spike); the far hand looked like another skin (now between the two tones of the near hand); two people without a gesture are statues (each needs one: point, hand to the cap, greet); a man who only shrinks into a corridor walks on a treadmill (move him sideways, `walk` = way / (92*s)).

## Legs of a walk (refused by the user: "the feet have a problem, not the colour, only the movement")
- What was wrong: one bent line for the whole leg, a shoe that was always flat, both feet pushed back and forth like posts, and 0.75 steps a second: slow motion.
- Now `Person` takes ankle, height, pitch of the shoe and pitch of the toe cap from the recorded walk (`LX LY LP LT` in `noir.tsx`, 24 steps, same take as the arms). Order in every turn: heel lands with the toe up, sole flat, heel lifts while the toe cap stays on the ground, push off, knee swings through, heel lands. `Limb` = thigh and shin with a real knee, `Shoe` bends at the ball.
- **A knee points to where the person looks** (`ik(..,1)`). It was -1 from the first day, hidden by the single curve; `body-keeper` saw it in the first strip with a real knee, the drawer had looked at the same sheet twice and called it good. Check on people WITHOUT a long coat.
- A walk that stops ends at an even number + .22 (near foot under the body, far foot in the air); `settle` then sets the far foot down going forward.
- **Cadence:** 1.1-1.8 steps a second. First the way and the time of the scene, then `stride` (.62 stroll, .8 normal, 1 brisk), then `walk={way/(92*s*stride)}`. Arms, bob and lift of the foot shrink with `stride` by themselves.
- At the end of a walk the two feet come to rest one after the other, lifted, never both sliding.

## Sky and machines (`noir2.tsx`; refused by the user: "moon and sun are not like the original", "the turning mechanics are not like the original")
A white disc with two grey spots and a glow is nobody's moon. What the studied frames do:
| thing | signs |
|---|---|
| `Moon` big | lilac day side, violet night side behind ONE hard bowed edge, ring craters only on the day side, flat pills lying level, thin blue light on the far rim, small violet glow |
| `Sickle` over a street | flat cream sickle, no marks, purple halo close to its edge |
| `Sun` | cream disc in 3-4 flat rings with HARD edges, stronger colour outward; never a glow alone. Low sun: `Bank` of round clouds before its foot |
| `Gear` `Robo` `Belt` | the studied films show no toothed wheels; taken from their factory arm: 3-4 tones of one colour, disc in disc with a dark hole, fat round corners, balls as bolts, white pill lights, ring rollers in a violet band, the same machines behind in ONE tone |
- White lights and the hard shade of a wheel stay where the light is; only teeth, slots and bolts turn. Wheels mesh: distance = (n1+n2)*m, angle by `mesh`.
- A `Sun` of rings alone on a dark sky reads as a target: clouds in front, the outer ring touching the next.
- A hat before a wheel of its own colour disappears: the wheel behind it gets another colour.

## Nearness (measured against r5, r6, r7 after the first cut of the third part)
The first cut had good colours and light (likeness by eye 7.5 of 10) but weak movement and camera (5 of 10): nearly every shot stood at the same distance with a whole person from the side. Measured share of the picture that moves by itself: ours 2.5-5.7 %, studied films 3.0-13.8 %; edges (busyness of the background) ours 4.9-6.4 %, studied 2.6-5.4 %.
- **Every scene longer than 5 s with a person gets a second distance**: a face or an eye that fills the picture, or the place from straight above or from very far. No two scenes in a row at the same distance. Cut on the word that matters.
- Faces near: `FaceFront` and `Side` in `near.tsx` (lid, look, brow, smile, age, sweat, hat). Skin follows the event (`feel(p,'fear'|'sorrow'|'anger',k)`, the approved face worlds); a jump of colour takes .13 s, a slow one goes through grey.
- What the eye sees stands beside it in the same picture, and is mirrored in it.
- **Change instead of cut** where the sentence is about change: the young face grows old, the hat comes down over the eyes and other eyes come out.
- A wall behind a person is quiet: joints one tone darker than the stones (`"hush":true` on the layer), not black.
- A hat hides all hair above its brim. A cup stops at the lip and tips: then its bottom shows, never the coffee. Fingers under a brim are drawn before the hat, the thumb after it.
- **The music follows the story** (`score.py` of the film): the bed stays, each part gets its own layer in the same key: music box for the child, slow steps for the boss, clock and bass for the hunt, only air for the dead, warm plucks for the quiet life.
- A wall of posters or pictures never hangs dead: gusts pass from one to the next, moths at the lamp, the camera creeps on after it has arrived. `freezedetect` over .7 s = refused.
- Same person, same clothes and hat in the wide and in the near shot; look at both side by side before rendering.
- **One scene becomes the next** (`bridge(kind, in, out)` in `near2.tsx`): in the last .36 s a round thing of this scene (lamp, eye, moon, hat) grows over the picture, in the first .5 s of the next it shrinks into a thing of the same shape there (light -> lamp over the portrait, glowing eye -> sun, hat -> hat of the king, moon -> sun). Three flat rings, light to deep. At most every second cut; the other cuts stay hard.
- **Near shot of an old scene** (`zoom(set,kind,from,to,k0,k1)`): only where its drawing carries it. Nearness shows old faults: a fingertip that never touched the button, a gavel beside its block, a wrist lying on its cuff. Look at the moment of contact in both distances.
- A hand that holds a stick from the side: back of the hand, then the handle right through with its end showing behind, then four fingers over it, thumb on top, sleeve LAST so that the wrist goes into it. The kit pose `grip` alone looks like a skewer when large.
- A head from behind: hair cut round at the nape, both ears, neck, collar; never a bare oval.
- Films carry **no burnt-in subtitles** (order of the user); place names, dates and labels stay.
- Joined parts take their sound from the approved mixes only, never from the rendered picture files; compare likeness and loudness before delivery.
- People in the back of a crowd are seen from behind or half lost in the evening colour. A light face without eyes looks like a mistake.
- A bar, a pole or a head that passes in front never stops over an eye.
Models: `near1.tsx` (`W` plays the old scene and cuts into the near shot), `near2.tsx` (`zoom`, `bridge`, `drift`: a scene that would stand still comes slowly nearer), `near3.tsx`, `near4.tsx` (one near shot for each of 28 scenes), `near5.tsx` to `near8.tsx` (33 scenes drawn near and changing from the first line on, no old scene under them).

## The first short of our own (`light1.tsx`, upright, 14 scenes, 46 s, `example/only-light`)
- **One town in four hues** (`dh`): violet, green street, blue night, red for the worst moment. The first cut had 100 of 100 pictures in blue and violet and the giant disappeared in it; purple on green stands out at once. The hue changes with the story, not by chance.
- Dark windows in a near tone of the wall, only lit ones bright: then one lit window is found at once (before: every window was a black hole and the picture flickered).
- **A thing that is not done must be shown as not done**: a finger that touches the switch and goes reads as "pressed". It stops before it, wags, goes; the other windows go dark behind it. (Found by the stranger.)
- A window, a pole or a tower exactly above a head from behind reads as an aerial growing out of it.
- An arm with a tight curl: the inner edge may not pass the centre of its bend (`Arms` holds it back), else it gets teeth. Two eyes of a giant need a street wide enough for both.
- The whisper of danger before it is seen: an arm in the corner, a shadow on the table, an eye behind the blind, one per scene.
- The music goes out with the light and comes back with it.
- **Pressing hand:** seen from its back (nail of the long finger to us, thumb on its own side, knuckles on the other): `Press`. With the thumb across the folded fingers the palm is seen, and nobody knows left from right (refused by `body-keeper`).
- **Waving hand:** right arm, palm to us: thumb toward the head. The sleeve begins at the shoulder, goes to an elbow (may hide under the sill), the cuff is drawn AFTER the hand.
- Two renders side by side that need the same new sound disturb each other: build the sound once (`film.py sound`) before starting the parts.
