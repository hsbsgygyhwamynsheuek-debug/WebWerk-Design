#!/usr/bin/env bash
# Muse-Rohvideo -> postfertig: hochskalieren, Wort-Untertitel, komprimieren, Kontaktbogen.
# Aufruf: fabrik/muse/fertig.sh roh.mp4 name ["Hook-Text oben"]   (Ergebnis: fabrik/fertig/970-<name>.mp4)
set -euo pipefail
roh="$1"; name="$2"; hook="${3:-}"; d=$(mktemp -d)
ffmpeg -loglevel error -y -i "$roh" -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -crf 16 -c:a copy "$d/hd.mp4"
k=""; [ -f fabrik/muse/korrektur.json ] && k="--korrektur fabrik/muse/korrektur.json"
# Einzelkorrektur fuer genau dieses Video (ersetzt die allgemeine)
[ -f "fabrik/muse/korrektur-$name.json" ] && k="--korrektur fabrik/muse/korrektur-$name.json"
if [ -n "$hook" ]; then python3 fabrik/wortuntertitel.py "$d/hd.mp4" "$d/ut.mp4" $k --hook "$hook" --titel "$hook"; else python3 fabrik/wortuntertitel.py "$d/hd.mp4" "$d/ut.mp4" $k; fi
ffmpeg -loglevel error -y -i "$d/ut.mp4" -c:v libx264 -preset slow -crf 23 -maxrate 3.5M -bufsize 7M \
  -pix_fmt yuv420p -c:a copy -movflags +faststart "fabrik/fertig/970-$name.mp4"
ffmpeg -loglevel error -y -i "fabrik/fertig/970-$name.mp4" -vf "fps=1/2,scale=270:-1,tile=5x1" -frames:v 1 "$d/bogen.jpg"
cp "$d/bogen.jpg" "fabrik/muse/bogen-$name.jpg"
echo "fertig: fabrik/fertig/970-$name.mp4  Kontaktbogen: fabrik/muse/bogen-$name.jpg"
