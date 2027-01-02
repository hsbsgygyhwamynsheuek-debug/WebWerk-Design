#!/usr/bin/env bash
# k71 "Zwanzig Cent" zusammenschneiden. Aufruf: k71-schnitt.sh <roh-ordner> <ausgabe.mp4>
# Ab 7,0 s naeher ans Gesicht: verdeckt einen Handschuh, der nur in dieser Einstellung auftaucht.
set -euo pipefail
r="$1/k71"
ffmpeg -nostdin -v error -y -i "$r-1.mp4" -filter_complex \
 "[0:v]trim=0:7,setpts=PTS-STARTPTS[a];[0:v]trim=7:10,setpts=PTS-STARTPTS,crop=534:950:100:20,scale=720:1280:flags=lanczos,setsar=1[b];[a][b]concat=n=2:v=1[v]" \
 -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 12 -c:a aac -b:a 192k "$r-1z.mp4"
exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1z.mp4@0-8.8" "$r-2.mp4@0-9.2" "$r-3.mp4@0-15"
