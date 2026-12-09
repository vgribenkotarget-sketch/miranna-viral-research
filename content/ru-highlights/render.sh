#!/bin/sh
# Рендер обложек хайлайтс в PNG 1080x1920.
cd "$(dirname "$0")"
python3 build.py
for n in klub gaidy my; do
  /opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1080,1920 --virtual-time-budget=2000 --screenshot="$PWD/highlight-$n.png" "file://$PWD/$n.html" 2>/dev/null
done
ls highlight-*.png
