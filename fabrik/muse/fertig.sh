#!/usr/bin/env bash
# Muse-Rohvideo -> postfertig: hochskalieren, Wort-Untertitel, komprimieren, Kontaktbogen.
# Aufruf: fabrik/muse/fertig.sh roh.mp4 name ["Hook-Text oben"] ["Frage am Ende"] [weitere Optionen, z. B. --marke "TAG 1@2.5-4"]
#   START=0.8 davor schneidet einen ruhigen Anfang weg (Wörter werden am Original erkannt, Zeiten wandern mit).
#   (Ergebnis: fabrik/fertig/970-<name>.mp4)
set -euo pipefail
roh="$1"; name="$2"; hook="${3:-}"; frage="${4:-}"; d=$(mktemp -d)
start="${START:-0}"; ton=(-c:a copy)
[ "$start" != 0 ] && ton=(-af "afade=t=in:d=0.04" -c:a aac -b:a 192k)
ffmpeg -loglevel error -y -ss "$start" -i "$roh" -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -preset veryfast -crf 14 "${ton[@]}" "$d/hd.mp4"
k=""; [ -f fabrik/muse/korrektur.json ] && k="--korrektur fabrik/muse/korrektur.json"
# Einzelkorrektur fuer genau dieses Video (ersetzt die allgemeine)
[ -f "fabrik/muse/korrektur-$name.json" ] && k="--korrektur fabrik/muse/korrektur-$name.json"
args=(); [ -n "$hook" ] && args+=(--hook "$hook" --titel "$hook"); [ -n "$frage" ] && args+=(--frage "$frage")
python3 fabrik/wortuntertitel.py "$d/hd.mp4" "$d/ut.mp4" $k "${args[@]}" --ton "$roh" --versatz "$start" "${@:5}"
ffmpeg -loglevel error -y -i "$d/ut.mp4" -c:v libx264 -preset slow -crf 23 -maxrate 3.5M -bufsize 7M \
  -pix_fmt yuv420p -c:a copy -movflags +faststart "fabrik/fertig/970-$name.mp4"
ffmpeg -loglevel error -y -i "fabrik/fertig/970-$name.mp4" -vf "fps=1/2,scale=270:-1,tile=5x1" -frames:v 1 "$d/bogen.jpg"
cp "$d/bogen.jpg" "fabrik/muse/bogen-$name.jpg"
echo "fertig: fabrik/fertig/970-$name.mp4  Kontaktbogen: fabrik/muse/bogen-$name.jpg"
