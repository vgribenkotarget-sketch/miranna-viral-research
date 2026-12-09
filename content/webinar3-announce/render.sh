#!/bin/sh
# Сборка и рендер 8 карточек карусели анонса вебинара 03 (1080x1350).
cd "$(dirname "$0")"
python3 build.py
for i in 1 2 3 4 5 6 7 8; do
  /opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1350 --virtual-time-budget=3000 --screenshot="$PWD/card-$i.png" "file://$PWD/card-$i.html" 2>/dev/null
done
ls card-*.png
