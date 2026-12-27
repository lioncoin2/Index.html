#!/bin/bash
# fast.sh ID WORK_DIR [REF.mp4] : every 5th frame only (6 pictures a second), a 24 s judging copy with sound in a fifth of the time.
# The pictures stay in WORK_DIR/ID, so the full film later draws only the missing ones (SKIP=1). Never deliver this copy.
cd "$(dirname "$0")/.." || exit 1; v=$1; w=$2; r=$3; mkdir -p "$w"
SKIP=1 WORKERS=${W:-4} node tools/render.js "$v" "$w/$v" "$(seq -s, 0 5 719)" || exit 1
l=$(mktemp -d); k=0; for i in $(seq 0 5 719); do ln -s "$(realpath "$w/$v")/$(printf %04d.jpg "$i")" "$l/$(printf %04d.jpg $k)"; k=$((k+1)); done
ffmpeg -v error -y -framerate 6 -i "$l/%04d.jpg" -r 30 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -preset veryfast "$w/${v}_silent.mp4"
python3 tools/sound.py "$w/${v}_silent.mp4" "cues/$v.json" "$w/${v}_fast.mp4"; [ -n "$r" ] && python3 tools/score.py "$r" "$w/${v}_fast.mp4" | head -6; rm -rf "$l"
