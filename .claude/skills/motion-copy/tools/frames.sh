#!/bin/bash
# frames.sh VIDEO OUT_DIR [START] [SECONDS] : every frame as OUT_DIR/f_0001.jpg (file number = frame + 1), 854 px wide, 30 fps
mkdir -p "$2" && ffmpeg -v error -y -ss "${3:-0}" -t "${4:-60}" -i "$1" -vf "fps=30,scale=854:-2" -q:v 2 "$2/f_%04d.jpg" && ls "$2" | wc -l
