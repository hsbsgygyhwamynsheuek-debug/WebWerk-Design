#!/usr/bin/env bash
# k74 "Keine Zeit, Oma" zusammenschneiden. Aufruf: k74-schnitt.sh <roh-ordner> <ausgabe.mp4>
set -euo pipefail
r="$1/k74"
exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-9" "$r-2.mp4@0-9" "$r-3.mp4@0-8.8" "$r-4.mp4@0-9"
