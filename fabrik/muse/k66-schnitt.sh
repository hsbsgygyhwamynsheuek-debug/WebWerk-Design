#!/usr/bin/env bash
# k66 "Ein Klimmzug" zusammenschneiden. Aufruf: k66-schnitt.sh <roh-ordner> <ausgabe.mp4>
r="$1/k66"; exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-7.3" "$r-2b.mp4@0.3-3.0" "$r-2b.mp4@4.55-9.8" "$r-3.mp4@0-9.5" "$r-4b.mp4@0-10"
