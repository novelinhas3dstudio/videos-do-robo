#!/bin/bash
# bash estudio/monta.sh PASTA  -> PASTA/video.mp4
set -e
D="$1"; E="$(dirname "$0")"; rm -rf "$D/fr"
for i in 0 1 2; do node "$E/render.js" "$D" fr $i 3 & P+=($!); done
for p in "${P[@]}"; do wait $p; done
ffmpeg -v error -y -framerate 30 -i "$D/fr/%05d.jpg" -i "$D/som.wav" -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$D/video.mp4"
rm -rf "$D/fr"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$D/video.mp4"
