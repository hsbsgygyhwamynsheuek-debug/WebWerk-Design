#!/usr/bin/env bash
# Schneidet die vier Muse-Szenen von k66 "Ein Klimmzug" zusammen. Aufruf: k66-schnitt.sh <roh-ordner> <ausgabe.mp4>
set -euo pipefail
r="$1"; f=""; n=0; eingaben=()
for s in "1 0 7.3" "2b 0.3 3.0" "2b 4.55 9.8" "3 0 9.5" "4b 0 10"; do
  read -r c a b <<<"$s"; l=$(awk "BEGIN{print $b-$a}"); eingaben+=(-ss "$a" -t "$l" -i "$r/k66-$c.mp4")
  f+="[$n:v]fps=24,setsar=1[v$n];[$n:a]aresample=48000,loudnorm=I=-16:TP=-2,aresample=48000,afade=t=in:d=0.05,afade=t=out:st=$(awk "BEGIN{print $l-0.12}"):d=0.12[a$n];"
  n=$((n+1))
done
for i in $(seq 0 $((n-1))); do f+="[v$i][a$i]"; done
ffmpeg -nostdin -v error -y "${eingaben[@]}" -filter_complex "${f}concat=n=$n:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -crf 14 -c:a aac -b:a 192k "$2"
