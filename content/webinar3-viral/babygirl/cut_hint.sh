#!/bin/sh
# Концовка «намёком»: безопасная часть 0–11,5 с + общий план (🌽 на размытом экране) 0,7 с →
# лицо 0,6 с в момент кульминации (14,3–14,9: глаза закрыты) → общий план 0,7 с с затемнением.
# Звук: 0–12,6 с оригинала (тихий фон), дальше затухание — без звуков из финального крупного плана.
# ./cut_hint.sh [вход] [выход]
set -e
cd "$(dirname "$0")"
IN=${1:-babygirl-narezka-short-sound.mp4}; OUT=${2:-babygirl-narezka-hint.mp4}
# STICKER=none — лицо открыто; STICKER=mouth — маленький 🫣 только на рот
STICKER=${STICKER:-none}
if [ "$STICKER" = mouth ]; then FACE="[c0][2:v]overlay=x=855:y=555:shortest=1[c]"; else FACE="[c0]null[c]"; fi
ffmpeg -loglevel error -y -i "$IN" -loop 1 -i hint-corn.png -loop 1 -i hint-mouth-sticker.png -filter_complex "\
[0:v]split=4[v0][v1][v2][v3];\
[v0]trim=0:11.5,setpts=PTS-STARTPTS[a];\
[v1]trim=11.5:12.2,setpts=PTS-STARTPTS[b0];\
[v2]trim=14.3:14.9,setpts=PTS-STARTPTS[c0];\
[v3]trim=12.2:12.9,setpts=PTS-STARTPTS[d0];\
[1:v]split=2[w1][w2];\
[b0][w1]overlay=x=1283:y='640-34*t':shortest=1[b];\
$FACE;\
[d0][w2]overlay=x=1280:y='616-40*t':shortest=1,fade=t=out:st=0.3:d=0.4[d];\
[a][b][c][d]concat=n=4:v=1:a=0,fps=30[v];\
[0:a]atrim=0:12.6,asetpts=PTS-STARTPTS,apad=whole_dur=13.5,afade=t=out:st=12.0:d=1.5[au]" \
 -map "[v]" -map "[au]" -t 13.5 -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k "$OUT"
echo "$OUT"
