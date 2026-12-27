#!/bin/bash
# ref.sh REF.mp4 OUT.png t1,t2,.. [scale] : full frames of a reference side by side
D=$(mktemp -d); for t in ${3//,/ }; do n=$(python3 -c "print(round($t*30))"); ffmpeg -v error -y -i $1 -vf "select='eq(n,$n)',scale=${4:-600}:-1" -frames:v 1 $D/$(printf %04d $n).png & done; wait
ffmpeg -v error -y -pattern_type glob -i "$D/*.png" -vf "tile=$(ls $D | wc -l)x1" -frames:v 1 $2; rm -rf $D
