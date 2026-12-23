#!/usr/bin/env bash
# k69 "Rente fuer den Hausmeister" zusammenschneiden. Aufruf: k69-schnitt.sh <roh-ordner> <ausgabe.mp4>
r="$1/k69"; exec bash "$(dirname "$0")/schnitt.sh" "$2" "$r-1.mp4@0.2-9.0" "$r-2.mp4@0-9.6" "$r-3.mp4@0-10"
