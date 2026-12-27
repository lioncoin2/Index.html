#!/bin/bash
# shots.sh ID OUT.png t1,t2,.. : a row of our frames (no reference); PW = width of one tile
D=$(mktemp -d); N=$(echo $3 | tr ',' '\n' | awk '{printf "%s%d",(NR>1?",":""),$1*30}'); rm -f $2
node $(dirname $0)/render.js $1 $D $N || exit 1; I=""; c=0; for n in ${N//,/ }; do I="$I -i $D/$(printf %04d $n).jpg"; c=$((c+1)); done
ffmpeg -v error -y $I -filter_complex "hstack=$c,scale=$((c*${PW:-300})):-1" $2
