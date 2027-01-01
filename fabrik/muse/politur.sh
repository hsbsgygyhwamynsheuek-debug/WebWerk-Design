#!/bin/bash
# Politur fuer die Posting-Zentrale: volle Aufloesung, leicht nachgeschaerft.
#
# Warum: Am 1.1.2027 lagen in der Zentrale Kopien mit 720x1280 und 1,0 Mbit/s,
# waehrend die Originale 1080x1920 mit 4,8 Mbit/s haben. Richard hat zu Recht
# gesagt, das sehe billig aus. Die Zentrale ist die Datei, die er hochlaedt -
# dort darf nie eine verkleinerte Fassung liegen.
#
# unsharp holt Kanten zurueck (Schnurrbart, Lippen, Naehte), eq hebt Kontrast
# und Farbe leicht an. Nicht staerker drehen: darueber wird es kriselig.
#
# Aufruf: ./fabrik/muse/politur.sh <eingabe.mp4> <ausgabe.mp4>
set -e
[ $# -eq 2 ] || { echo "Aufruf: $0 <eingabe.mp4> <ausgabe.mp4>"; exit 2; }
ffmpeg -v error -y -i "$1" \
  -vf "unsharp=5:5:0.8:3:3:0.4,eq=contrast=1.06:saturation=1.10" \
  -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p \
  -c:a copy -movflags +faststart "$2"
echo "fertig: $2 ($(stat -c%s "$2") Bytes)"
