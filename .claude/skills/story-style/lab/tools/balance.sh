#!/bin/bash
# balance.sh OUT_DIR FILM_SILENT.mp4 CUES.json REF.mp4 [ROUNDS] : render the sound, measure it against the reference (nine octaves and the level of every second), correct, repeat
cd "$(dirname "$0")/.." || exit 1; o=$1; f=$2; c=$3; r=$4; n=${5:-3}; mkdir -p "$o"; m="$o/$(basename "$c" .json).mp4"
for k in $(seq 1 "$n"); do python3 tools/sound.py "$f" "$c" "$m" > /dev/null && python3 tools/tiles.py "$m" "$c" "$r"; done
python3 tools/sound.py "$f" "$c" "$m"; ffmpeg -hide_banner -nostats -i "$m" -af ebur128 -f null - 2>&1 | grep -E 'LRA:|I:' | tail -2
