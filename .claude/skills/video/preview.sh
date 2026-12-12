#!/usr/bin/env bash
# Vorschau-Kontaktbogen: rendert Einzelbilder zu den Zeiten und legt sie nebeneinander.
# usage: bash preview.sh <scene.html> <sheet.jpg> 1.5,4,8,12,...
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SCENE="$1"; SHEET="$2"; TIMES="$3"
TMP="$(dirname "$SHEET")/prev_$$"; mkdir -p "$TMP"
node "$HERE/render.cjs" "$SCENE" "$TMP" "$TIMES"
N=$(ls "$TMP"/p_*.jpg | wc -l); COLS=$(( N < 5 ? N : 5 )); ROWS=$(( (N + COLS - 1) / COLS ))
ffmpeg -v error -y -pattern_type glob -i "$TMP/p_*.jpg" -vf "scale=360:-1,tile=${COLS}x${ROWS}" "$SHEET"
rm -rf "$TMP"; echo "vorschau: $SHEET"
