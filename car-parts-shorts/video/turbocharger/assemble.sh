#!/bin/bash
# Cuts the Higgsfield clips to the voiceover, adds captions and sound. Output: turbocharger-short.mp4
set -e; cd "$(dirname "$0")"; W=$(mktemp -d)
# output_name clip start_in_clip seconds_used seconds_on_screen
seg(){ r=$(python3 -c "print($5/$4)"); fr=$(python3 -c "print(round($5*30))")
 ffmpeg -v error -y -ss $3 -t $4 -i clips/$2.mp4 -an -vf "$6setpts=(PTS-STARTPTS)*$r,framerate=fps=30:interp_start=0:interp_end=255:scene=100,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p" -frames:v $fr -c:v libx264 -preset veryfast -crf 12 $W/$1.mp4; }
source ./cuts.sh
for f in $ORDER; do echo "file '$W/$f.mp4'"; done > $W/list
ffmpeg -v error -y -f concat -safe 0 -i $W/list -i voiceover.mp3 -i sfx.wav -filter_complex "[0:v]ass=captions.ass[v];[1:a]aresample=44100,apad,asplit[vo][k];[2:a][k]sidechaincompress=threshold=0.05:ratio=3:attack=10:release=250[s];[vo][s]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]" -map "[v]" -map "[a]" -t 50.47 -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart turbocharger-short.mp4
rm -rf "$W"
