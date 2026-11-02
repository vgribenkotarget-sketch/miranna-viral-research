#!/bin/sh
# Концовка «намёком»: безопасная часть 0–11,5 с + очень короткие вспышки общего плана (с мелким
# замаскированным словом на размытом экране) и крупного плана лица, затем затемнение.
# Звук: 0–12,6 с оригинала (тихий фон), дальше затухание — без звуков из финального крупного плана.
# ./cut_hint.sh [вход] [выход]
set -e
cd "$(dirname "$0")"
IN=${1:-babygirl-narezka-short-sound.mp4}; OUT=${2:-babygirl-narezka-hint.mp4}
ffmpeg -loglevel error -y -i "$IN" -loop 1 -i hint-word.png -filter_complex "\
[0:v]split=6[v0][v1][v2][v3][v4][v5];\
[v0]trim=0:11.5,setpts=PTS-STARTPTS[a];\
[v1]trim=11.5:12.2,setpts=PTS-STARTPTS[b0];\
[v2]trim=13.0:13.35,setpts=PTS-STARTPTS[c];\
[v3]trim=12.2:12.6,setpts=PTS-STARTPTS[d0];\
[v4]trim=13.4:13.75,setpts=PTS-STARTPTS[e];\
[v5]trim=13.75:14.4,setpts=PTS-STARTPTS,fade=t=out:st=0.25:d=0.4[f];\
[1:v]split=2[w1][w2];\
[b0][w1]overlay=x=1240:y='630-34*t':shortest=1[b];\
[d0][w2]overlay=x=1232:y='608-30*t':shortest=1[d];\
[a][b][c][d][e][f]concat=n=6:v=1:a=0,fps=30[v];\
[0:a]atrim=0:12.6,asetpts=PTS-STARTPTS,apad=whole_dur=13.95,afade=t=out:st=12.0:d=1.9[au]" \
 -map "[v]" -map "[au]" -t 13.95 -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k "$OUT"
echo "$OUT"
