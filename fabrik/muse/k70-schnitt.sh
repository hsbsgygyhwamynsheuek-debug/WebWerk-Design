#!/usr/bin/env bash
# k70 "Die stille Ueberraschung" zusammenschneiden. Aufruf: k70-schnitt.sh <roh-ordner> <ausgabe.mp4>
r="$1/k70"; exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0.4-9.2" "$r-2.mp4@0-9.4" "$r-3.mp4@0-10"
