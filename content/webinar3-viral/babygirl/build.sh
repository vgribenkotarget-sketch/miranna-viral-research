#!/bin/sh
# Рилс «как у обычного человека»: Вера сверху (1080x960), отрывок снизу (1080x960), текст-плашка на стыке, без бренда.
# Звук — из фильма (нормализован). ./build.sh <вера.mp4> <нарезка-со-звуком.mp4> [выход]; последние 3 с текст меняется на ov-a.png.
set -e
cd "$(dirname "$0")"
VERA=$1; FILM=$2; OUT=${3:-reel-babygirl-vera.mp4}
node snap.mjs
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILM")
SW=$(python3 -c "print(round($T-3,2))")
ffmpeg -loglevel error -y -i "$VERA" -i "$FILM" -loop 1 -i ov-q.png -loop 1 -i ov-a.png \
 -filter_complex "color=c=black:s=1080x1920:r=30:d=$T[bg];\
[0:v]scale=1080:-2,crop=1080:960:0:230,fps=30,setsar=1[v];\
[1:v]crop=1080:960:420:60,fps=30,setsar=1[f];\
[bg][v]overlay=0:0[a];[a][f]overlay=0:960[b];\
[b][2:v]overlay=0:0:enable='lt(t,$SW)'[c];[c][3:v]overlay=0:0:enable='gte(t,$SW)'[o];\
[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[au]" \
 -map "[o]" -map "[au]" -t $T -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT"
echo "$OUT: $T s"
