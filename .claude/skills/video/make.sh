#!/usr/bin/env bash
# Rendert scene.html komplett zu einer MP4 (1080x1920, 30 fps, mit Musik).
# usage: bash make.sh <scene.html> <ausgabe.mp4> [arbeitsordner]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SCENE="$1"; OUT="$2"; WORK="${3:-$(dirname "$SCENE")/work}"
rm -rf "$WORK/frames"; mkdir -p "$WORK/frames" "$(dirname "$OUT")"
node "$HERE/render.cjs" "$SCENE" "$WORK/frames"
python3 "$HERE/music.py" "$WORK/music.wav" "$WORK/frames/meta.json"
ffmpeg -v error -y -framerate 30 -i "$WORK/frames/f_%05d.jpg" -i "$WORK/music.wav" \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT"
rm -rf "$WORK/frames"
echo "fertig: $OUT"
