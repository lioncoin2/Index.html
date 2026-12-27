#!/bin/bash
# beside.sh REF.mp4 OURS.mp4 OUT.mp4 : reference on the right, ours on the left, exact same clock. Sound: ours. For study only, never publish.
set -e
F=$(fc-list | grep -i -m1 "DejaVuSans-Bold.ttf\|Poppins.*Bold\|LiberationSans-Bold" | cut -d: -f1)
ffmpeg -v error -y -i "$2" -i "$1" -filter_complex "[0:v]setsar=1,pad=726:1330:0:50:color=0x15181c[a];[1:v]scale=720:1280,setsar=1,pad=720:1330:0:50:color=0x15181c[b];[a][b]hstack,drawtext=fontfile=$F:text='OURS':x=315:y=12:fontsize=28:fontcolor=white,drawtext=fontfile=$F:text='ORIGINAL':x=1010:y=12:fontsize=28:fontcolor=white,format=yuv420p[v]" -map "[v]" -map 0:a? -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 19 -preset medium -c:a copy -t 24 "$3"
