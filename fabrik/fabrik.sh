#!/bin/bash
# Content-Fabrik: Ideen -> Skript -> Animation/Schnitt -> Pruefer -> fertig/
set -e; cd "$(dirname "$0")"
python3 ideen.py >/dev/null && python3 skript.py && python3 schnitt.py && python3 pruefer.py
