#!/usr/bin/env bash
# Schneidet Muse-Szenen zu einer Geschichte zusammen (gleiche Lautstaerke, weiche Tonuebergaenge).
# Aufruf: schnitt.sh <ausgabe.mp4> <szene.mp4@von-bis> [<szene.mp4@von-bis> ...]
set -euo pipefail
aus="$1"; shift; f=""; v=""; n=0; eingaben=()
for s in "$@"; do
  zeit="${s##*@}"; a="${zeit%-*}"; b="${zeit#*-}"; l=$(awk "BEGIN{print $b-$a}")
  eingaben+=(-ss "$a" -t "$l" -i "${s%@*}")
  f+="[$n:v]fps=24,setsar=1[v$n];[$n:a]loudnorm=I=-16:TP=-2,aresample=48000,afade=t=in:d=0.05,afade=t=out:st=$(awk "BEGIN{print $l-0.12}"):d=0.12[a$n];"
  v+="[v$n][a$n]"; n=$((n+1))
done
ffmpeg -nostdin -v error -y "${eingaben[@]}" -filter_complex "${f}${v}concat=n=$n:v=1:a=1[v][a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -crf 14 -c:a aac -b:a 192k "$aus"
