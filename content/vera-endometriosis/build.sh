#!/bin/sh
# Сборка рилса: ./build.sh <видео Веры> <старт, с> <референс со звуком> [длина куска, с]
# Экран 1 — 4,1 с (Вера + overlay1.png), экран 2 — до конца звука референса (screen2.png).
set -e
cd "$(dirname "$0")"
FF=${FFMPEG:-ffmpeg}
SRC=$1; SS=$2; REF=$3; LEN=$4
T1=4.1; T2=5.17
node snap.mjs
$FF -loglevel error -y -ss "$SS" -t ${LEN:-$T1} -i "$SRC" -i overlay1.png -loop 1 -t $T2 -i screen2.png -i "$REF" \
  -filter_complex "[0:v]crop=626:1113:47:160,scale=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=1[v];[v][1:v]overlay=0:0,trim=duration=$T1,format=yuv420p[a];[2:v]scale=1080:1920,fps=30,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[out]" \
  -map "[out]" -map 3:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart vera-endometriosis-sound.mp4
