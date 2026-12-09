#!/bin/sh
# Рендер сторис в PNG 1080x1920.
cd "$(dirname "$0")"
python3 build.py
python3 build_day2.py
for i in 1 2 3 4 5 6 7 8 9 10; do
  /opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/story-$i.png" "file://$PWD/story-$i.html" 2>/dev/null
done
ls story-*.png
