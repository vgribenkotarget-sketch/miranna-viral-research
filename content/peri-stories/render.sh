#!/bin/sh
cd "$(dirname "$0")"
python3 build.py
for s in a b; do for i in 1 2 3 4 5 6 7; do
  /opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1920 --virtual-time-budget=3000 --screenshot="$PWD/$s-$i.png" "file://$PWD/$s-$i.html" 2>/dev/null
done; done
