#!/usr/bin/env bash
# k75 "Der alte Hund" zusammenschneiden. Aufruf: k75-schnitt.sh <roh-ordner> <ausgabe.mp4>
set -euo pipefail
r="$1/k75"
exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-9" "$r-2.mp4@0-9" "$r-3.mp4@0-9" "$r-4.mp4@0-9"
