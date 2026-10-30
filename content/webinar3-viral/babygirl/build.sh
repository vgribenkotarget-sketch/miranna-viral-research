#!/bin/sh
# Рилс «Плохая девочка» + реакция Веры, без звука фильма. ./build.sh <вера.mp4> <нарезка-без-звука.mp4> [выход]
# Вера сверху (1080x860), текст-вопрос посередине (ov-q.png), отрывок снизу (1080x540, без чёрных полос);
# последние 3,5 с — текст сменяется на ov-a.png («Ответ врача-сексолога — завтра»).
set -e
cd "$(dirname "$0")"
VERA=$1; FILM=$2; OUT=${3:-reel-babygirl-vera.mp4}
node snap.mjs
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$FILM")
T=$(python3 -c "print(round($D+2.5,2))")
SW=$(python3 -c "print(round($T-3.5,2))")
ffmpeg -loglevel error -y -i "$VERA" -i "$FILM" -loop 1 -i ov-q.png -loop 1 -i ov-a.png \
 -filter_complex "color=c=#14151C:s=1080x1920:r=30:d=$T[bg];\
[0:v]scale=1080:-2,crop=1080:940:0:220,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=30[v];\
[1:v]crop=1920:960:0:60,scale=1080:540,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=5[f];\
[bg][v]overlay=0:0:shortest=0[a];[a][f]overlay=0:1130[b];\
[b][2:v]overlay=0:0:enable='lt(t,$SW)'[c];[c][3:v]overlay=0:0:enable='gte(t,$SW)'[o]" \
 -map "[o]" -t $T -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -movflags +faststart "$OUT"
echo "$OUT: $T s"
