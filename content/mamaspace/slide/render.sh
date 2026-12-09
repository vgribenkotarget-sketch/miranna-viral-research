#!/bin/sh
# Render the Mama Fest slide to PNG (1920x1080) and PDF.
cd "$(dirname "$0")"
/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --window-size=1920,1080 --virtual-time-budget=3000 --screenshot="$PWD/miranna-mamafest-slide.png" "file://$PWD/slide.html" 2>/dev/null
/opt/pw-browsers/chromium-1194/chrome-linux/chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --no-pdf-header-footer --virtual-time-budget=3000 --print-to-pdf="$PWD/miranna-mamafest-slide.pdf" "file://$PWD/slide.html" 2>/dev/null
