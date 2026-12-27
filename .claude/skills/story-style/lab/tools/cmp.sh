#!/bin/bash
# cmp.sh REF.mp4 ID t1,t2,.. OUT.png : frames of the reference (top rows) over the same seconds of our current source (bottom rows). W=420 tile width; at least two times.
set -e
ref=$1; id=$2; T=$3; out=$4; W=${W:-420}; n=$(echo $T | tr ',' '\n' | wc -l); d=$(mktemp -d)
PW=$W WORKERS=1 "$(dirname "$0")/shots.sh" $id $d/s.png $T
e=$(echo $T | tr ',' '\n' | awk '{printf "%seq(n\\,%d)",(NR>1?"+":""),$1*30}')
ffmpeg -v error -y -i "$ref" -filter_complex "[0]select='$e',scale=$W:-1,tile=${n}x1" -frames:v 1 $d/r.png
ffmpeg -v error -y -i $d/r.png -i $d/s.png -filter_complex vstack "$out"; rm -r $d
