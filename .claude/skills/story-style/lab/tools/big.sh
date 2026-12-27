#!/bin/bash
# big.sh REF.mp4 ID OUT.png SECOND : one moment at full size, reference left, ours right. Thumbnails hide faults of shape: look at this for every new object.
D=$(mktemp -d); n=$(python3 -c "print(round($4*30))"); rm -f $3; node $(dirname $0)/render.js $2 $D $n || exit 1
ffmpeg -v error -y -i $1 -vf "select='eq(n,$n)'" -frames:v 1 $D/r.png; ffmpeg -v error -y -i $D/r.png -i $D/$(printf %04d $n).jpg -filter_complex hstack $3
