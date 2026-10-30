#!/bin/sh
cd "$(dirname "$0")"
python3 build.py
for v in a b; do
  /opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1350 --virtual-time-budget=3000 --screenshot="$PWD/w03-threads-meme-21-00-$v.png" "file://$PWD/meme-$v.html" 2>/dev/null
done
ls *.png
