#!/bin/bash
# film.sh ID OUT_DIR : all frames, then a silent film OUT_DIR/ID.mp4 (SKIP=1 keeps frames that exist)
set -e; H=$(dirname "$0"); mkdir -p $2; node $H/render.js $1 $2/$1 "0-$((${SEC:-24}*30-1))"
ffmpeg -v error -y -framerate 30 -i $2/$1/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p $2/$1.mp4
