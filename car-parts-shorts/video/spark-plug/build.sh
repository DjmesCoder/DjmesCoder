#!/bin/bash
# Rebuilds the video from scene.html + voice-mine/
set -e; cd "$(dirname "$0")"; W=$(mktemp -d); python3 timing.py; python3 audio.py; OUT=$W node render.js
D=$(python3 -c "from timing import NEW;print(*NEW[:-1])"); I="";F="";M="";i=0
for d in $D; do i=$((i+1)); ms=$(python3 -c "print(round($d*1000))"); I="$I -i voice-mine/$(printf %02d $i).flac"; F="$F[$((i+1)):a]aresample=44100,adelay=$ms[v$i];"; M="$M[v$i]"; done
ffmpeg -v error -y -framerate 30 -i $W/%05d.jpg -i sfx.wav $I -filter_complex "$F${M}amix=inputs=10:normalize=0[vo];[vo][1:a]amix=inputs=2:normalize=0,volume=3.5dB,alimiter=limit=0.84:level=false,aresample=44100[a]" -map 0:v -map "[a]" -t $(python3 -c "from timing import END;print(END)") -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart spark-plug-short-my-voice-v2.mp4
rm -rf "$W"
