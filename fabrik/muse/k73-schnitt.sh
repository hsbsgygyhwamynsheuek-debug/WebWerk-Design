#!/usr/bin/env bash
# k73 "Wisch das weg" zusammenschneiden. Aufruf: k73-schnitt.sh <roh-ordner> <ausgabe.mp4>
set -euo pipefail
r="$1/k73"
exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-8.7" "$r-2.mp4@0.2-8.6" "$r-3.mp4@0-9" "$r-4.mp4@0-9"
