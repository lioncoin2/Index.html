# People who do something
Six scenes with one jointed body (`PoseOne`, `HeadOne` in `engine/src/things/doers.tsx`): a kick, swimming, a boxing match, a hammer, an old person with a stick and a dog, three dancers. Not studied shots: the way of drawing follows the films, the poses the real movement. FrontOne is replaced by it wherever a person stood in `example/found`.
Learned while drawing them:
1. A movement is a list of poses in time (`poseAt`): wind up slow, hit within .2 s, follow through, settle. Same list, other build and head = another person.
2. An arm or a leg is ONE outline that bends at the joint; the sleeve is a part of the same outline, 3 px wider. Two rods with a round joint look like a paper doll, and the judge names it first.
3. Five skulls, seven kinds of hair, four builds, four kinds of shirt: never two people with the same three in one picture.
4. The rim of light fades where the form turns away and the far side carries one hard-edged shadow shape: `RimLit` does both by itself. An even rim round everything is a sticker.
5. A tool lies in the line of the forearm; a stick stays upright whatever the arm does: `hold` may be a function of the angle of the forearm.
