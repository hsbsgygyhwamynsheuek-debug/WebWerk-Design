#!/usr/bin/env bash
# k67 "Die Neue" zusammenschneiden. Aufruf: k67-schnitt.sh <roh-ordner> <ausgabe.mp4>
r="$1/k67"; exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0-8.8" "$r-2.mp4@0-9.2" "$r-3.mp4@0-10"
