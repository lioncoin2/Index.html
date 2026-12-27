#!/bin/bash
# finish.sh ID OUT_DIR [REF.mp4] : sound under OUT_DIR/ID.mp4, then the side-by-side film, then the loop and blink checks
H=$(dirname "$0"); python3 $H/sound.py $2/$1.mp4 $H/../cues/$1.json $2/$1_sound.mp4; [ -n "$3" ] && $H/beside.sh $3 $2/$1_sound.mp4 $2/$1_beside.mp4
python3 -I $H/../../scripts/loop_check.py $2/$1_sound.mp4; python3 -I $H/../../scripts/blink_check.py $2/$1_sound.mp4 | tail -4
