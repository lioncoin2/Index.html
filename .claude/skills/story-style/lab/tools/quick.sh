#!/bin/bash
# quick.sh ID OUT.mp4 : one picture every half second (48 instead of 720), as a film that score.py and align.py can read. About one minute.
H=$(dirname "$0"); D=$(mktemp -d); node $H/render.js $1 $D $(seq -s, 0 15 719) && ffmpeg -v error -y -framerate 2 -pattern_type glob -i "$D/*.jpg" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,fps=30:start_time=0:round=down" -color_range tv -colorspace bt709 -c:v libx264 -crf 14 $2; rm -rf $D
