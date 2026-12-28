#!/bin/bash
# cmpt.sh ID REF.mp4 t1,t2,.. OUT.png : for every second our picture (left) and the reference (right), 720 wide each.
# CROP=crop=w:h:x:y cuts a detail out of the finished row. For drawing work this is the main tool; `region.py` gives the numbers.
D=$(mktemp -d); N=$(echo $3 | tr ',' '\n' | awk '{printf "%s%d",(NR>1?",":""),$1*30}')
node $(dirname $0)/render.js $1 $D $N > $D/log || { cat $D/log; exit 1; }; I=""; c=0; F=""; L=""
for n in ${N//,/ }; do ffmpeg -v error -y -i $2 -vf "select=eq(n\,$n)" -frames:v 1 $D/r$n.png; I="$I -i $D/$(printf %04d $n).jpg -i $D/r$n.png"; for k in 0 1; do F="$F[$((c+k))]scale=720:1280[s$((c+k))];"; L="$L[s$((c+k))]"; done; c=$((c+2)); done
ffmpeg -v error -y $I -filter_complex "$F${L}hstack=$c${CROP:+,$CROP}" $4
