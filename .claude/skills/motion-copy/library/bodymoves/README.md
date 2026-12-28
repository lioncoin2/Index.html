# Recorded body moves
Layer one is a recorded person (CMU motion capture). Layer two is our drawing: `Figure` from `engine/src/things/figure.tsx`.

## Use in a scene
    import {Moved,moveAt,at,feetOf,lengthOf} from './bodymove';
    <Moved name="walk" t={t} x={110} y={670} k={1.3} yaw={76} id={id+'a'} feel="smile" skin="#c46a42" .../>
- `yaw` 80 walks to the right, -80 to the left, 38 three-quarter, 0 to the camera. All other properties go to `Figure`.
- `speed phase start from to mirror`; `mix={[NAME,0..1]}` blends two moves; `lean` in degrees (minus = back).
- `big` 1.1 to 1.2 makes the move larger; 1.3 lets feet slip a little. `hold` keeps poses on twos.
- `still` keeps the person in place. `depth` turns on perspective.
- Things in the hands: `const m=moveAt(name,t,{yaw}); const q={id,t,...m.fig,...}`, then `<g transform={at(m,x,y,k)}><Figure {...q}/>`, with `gripAt(q,'r')` and `layer="fingers"`. Your own `reach` wins over the recorded arm.
- `feetOf(name)` and `feetOf(name,'hands')` say when and where feet and hands rest: put steps and rungs there. `lengthOf(name)` gives seconds and travel of one round.
- Examples for each of these: `engine/src/things/moved.tsx`.

## Add a move
    tools/mocap.py find WORD..            tools/mocap.py raw TAKE [FROM TO]
    tools/mocap.py add NAME TAKE FROM TO [--loop[=S]]   then `show NAME` and look at the sheet

## Moves (name, take, seconds)
argue CMU 80_48, 2.90-8.30 s · balance CMU 49_18, 2.00-7.50 s · carry CMU 143_11, 6.13-7.17 s (loop) · catch CMU 143_20, 1.20-3.00 s · cheer CMU 13_27, 19.97-21.00 s (loop) · dance CMU 141_12, 4.07-6.77 s (loop) · dig CMU 80_05, 5.07-7.93 s (loop) · drink CMU 13_09, 0.00-6.00 s · duck CMU 77_09, 1.00-5.00 s · fall CMU 90_18, 0.40-2.20 s · getup CMU 113_08, 9.60-14.60 s · hammer CMU 62_10, 9.73-11.30 s (loop) · hello CMU 141_16, 0.00-4.40 s · jump CMU 143_06, 2.10-4.00 s · kneel CMU 23_03, 0.20-3.20 s · ladder CMU 14_34, 2.87-5.30 s (loop) · lift CMU 143_11, 3.50-7.70 s · limp CMU 91_16, 3.90-4.90 s (loop) · macarena CMU 143_35, 2.40-10.40 s · pickup CMU 143_10, 2.00-4.00 s · point CMU 80_14, 1.00-4.00 s · pull CMU 81_08, 5.53-10.20 s (loop) · push CMU 81_05, 5.97-9.23 s (loop) · recoil CMU 120_16, 5.60-9.40 s · rise CMU 23_03, 3.20-5.50 s · run CMU 143_42, 2.90-3.67 s (loop) · shiver CMU 79_73, 3.07-6.30 s (loop) · sitdown CMU 143_18, 1.20-4.40 s · sneak CMU 120_08, 3.50-5.67 s (loop) · stairsdown CMU 14_23, 6.90-8.67 s (loop) · stairsup CMU 14_23, 1.80-3.60 s (loop) · standup CMU 143_18, 4.40-6.60 s · start CMU 143_03, 1.80-4.00 s · stir CMU 79_13, 3.03-4.77 s (loop) · stop CMU 143_02, 0.00-3.20 s · swing CMU 43_03, 1.63-3.83 s (loop) · talk CMU 18_08, 9.90-13.80 s · think CMU 13_05, 4.60-9.60 s · throw CMU 143_20, 7.00-8.90 s · tired CMU 91_13, 5.00-6.87 s (loop) · traffic CMU 13_27, 5.80-11.00 s · walk CMU 143_32, 1.97-3.10 s (loop) · wash CMU 143_26, 2.43-5.70 s (loop) · wave CMU 143_25, 3.00-4.30 s (loop)

## Know before use
- `push` was a low sled: lean -15 to -25 and `reach` to the thing. `pull` goes backwards. `wash` is wiping a wall.
- `wave` looks best at yaw 40 to 80, `hello` (raise, wave, lower) at yaw -20 to -40; elsewhere the hand covers the face.
- Fingers are not recorded: give `hands`. No good shrug was found.

## Source and licence
CMU Graphics Lab Motion Capture Database, BVH conversion by B. Hahne. CMU: "This data is free for use in research and commercial projects worldwide." They ask for this text in the credits:
"The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."
