#!/bin/bash
# make.sh ID OUT_DIR [check|rough|film|all] : the whole way from src/scenario/ID.json to the finished film, step by step. It stops at the first broken step.
#   check  the rules of the scenario, and the table to read
#   rough  16 stills on one sheet OUT_DIR/ID_rough.png: for your own eye, then for a blind viewer (agents/blind-viewer.md)
#   film   720 pictures, sound list from the stage, mix, loop and flicker check: OUT_DIR/ID_sound.mp4
#   all    everything (default)
# KEEP_CUES=1 leaves a hand-made cues/ID.json alone. SKIP=1 draws only missing pictures.
set -e; cd "$(dirname "$0")/.."; v=$1; o=$(realpath -m "$2"); w=${3:-all}; mkdir -p "$o"
[ -f src/$v.js ] || { echo "src/$v.js is missing: python3 tools/scenario.py new $v \"Title: this or that?\""; exit 1; }
[ -d node_modules/three ] || npm i --silent three@0.170.0 @fontsource/poppins
if [ -f src/scenario/$v.json ]; then python3 tools/scenario.py show $v > "$o/${v}_scenario.md"; python3 tools/scenario.py check $v || { [ -n "$FORCE" ] || exit 1; }; [ -n "$KEEP_CUES" ] || python3 tools/scenario.py cues $v; fi
[ $w = check ] && exit 0
if [ $w = rough ] || [ $w = all ]; then d=$(mktemp -d); t="0.3 1.2 2.4 3.3 4.2 5.4 6.8 8.2 9.4 10.8 12.4 14.4 16.3 17.6 20.5 22.8"; f=$(for x in $t; do awk "BEGIN{printf \"%d,\",$x*30}"; done); i=0; T=""; for x in $t; do T="$T,drawtext=text='$x s':enable='eq(n,$i)':fontsize=34:fontcolor=white:box=1:boxcolor=black:x=6:y=6"; i=$((i+1)); done; node tools/render.js $v $d ${f%,} | grep -v 404 || true
  ffmpeg -v error -y -pattern_type glob -i "$d/*.jpg" -vf "scale=300:-1${T//fontsize=34/fontsize=20},tile=8x2:padding=6" -frames:v 1 "$o/${v}_rough.png"; rm -rf $d; echo "$o/${v}_rough.png"; fi
[ $w = rough ] && exit 0
tools/film.sh $v "$o" | grep -v 404 || true; [ $(ls "$o/$v" | wc -l) = 720 ] || { echo "pictures are missing"; exit 1; }
tools/finish.sh $v "$o"
