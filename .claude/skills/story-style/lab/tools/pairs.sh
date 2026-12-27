#!/bin/bash
# pairs.sh REF.mp4 ID OUT.png t1,t2,...  : reference (top row) above our render (bottom row) at the same times
set -e; REF=$1; ID=$2; OUT=$3; T=$4; D=$(mktemp -d); H=$(dirname "$0"); FR=$(python3 -c "print(','.join(str(round(float(x)*30)) for x in '$T'.split(',')))")
rm -f $OUT; node $H/render.js $ID $D/o $FR
i=0; for n in ${FR//,/ }; do ffmpeg -v error -y -i $REF -vf "select='eq(n,$n)'" -frames:v 1 $D/r_$(printf %04d $n).png & done; wait
ffmpeg -v error -y -pattern_type glob -i "$D/r_*.png" -vf "scale=${PW:-420}:-1,tile=$(echo $FR | tr ',' '\n' | wc -l)x1" -frames:v 1 $D/a.png
ffmpeg -v error -y -pattern_type glob -i "$D/o/*.jpg" -vf "scale=${PW:-420}:-1,tile=$(echo $FR | tr ',' '\n' | wc -l)x1" -frames:v 1 $D/b.png
ffmpeg -v error -y -i $D/a.png -i $D/b.png -filter_complex vstack=2 $OUT; rm -rf $D
