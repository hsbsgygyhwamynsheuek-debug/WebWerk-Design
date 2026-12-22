#!/usr/bin/env bash
# k68 "Das rosa Shirt" zusammenschneiden. Aufruf: k68-schnitt.sh <roh-ordner> <ausgabe.mp4>
r="$1/k68"; exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0.5-9.0" "$r-2.mp4@0-9.4" "$r-3.mp4@0-10"
