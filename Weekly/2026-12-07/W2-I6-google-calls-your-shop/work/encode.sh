#!/usr/bin/env bash
# Encode the rendered frames + score into the Reel (9:16) and the LinkedIn cut (4:5), about 5 Mbps (under 30 MB for 40 s).
# Usage (Git Bash, from the video folder): bash encode.sh <seconds> <name> [audio.wav]
set -euo pipefail
SEC="$1"; NAME="$2"; AUDIO="${3:-score_vo.wav}"
for spec in "${NAME}-9x16.mp4|null" "${NAME}-4x5-linkedin.mp4|crop=1080:1350:0:285"; do
  out="${spec%%|*}"; vf="${spec##*|}"
  for pass in 1 2; do
    target=$([ $pass = 1 ] && echo NUL || echo "$out")
    ffmpeg -loglevel error -y -framerate 30 -i frames/f_%04d.png -i "$AUDIO" -map 0:v -map 1:a -vf "$vf" \
      -c:v libx264 -pix_fmt yuv420p -b:v 5200k -maxrate 6500k -bufsize 13M -preset slow -profile:v high \
      -c:a aac -b:a 192k -t "$SEC" -movflags +faststart -pass $pass -passlogfile "p_${out}" -f mp4 "$target"
  done
done
rm -f p_*
COVER=$([ -f cover.png ] && echo cover.png || echo frames/f_0000.png)
ffmpeg -loglevel error -y -i "$COVER" -q:v 2 "${NAME}-cover.jpg"
ls -la "${NAME}"-*
