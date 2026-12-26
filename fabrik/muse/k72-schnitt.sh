#!/usr/bin/env bash
# k72 "Nicht mein Vater" zusammenschneiden. Aufruf: k72-schnitt.sh <roh-ordner> <ausgabe.mp4>
# Szene 1 nur bis 5,5 s: danach waere noch ein anderer Vater zu sehen, der richtige kommt aus 1b.
set -euo pipefail
r="$1/k72"
exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-5.5" "$r-1b.mp4@0-5" "$r-2.mp4@0-9" "$r-3.mp4@0-9" "$r-4.mp4@0-9"
