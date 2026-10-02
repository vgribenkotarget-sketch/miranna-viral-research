#!/bin/sh
# Render flyers to PDF (clickable links) and PNG previews.
cd "$(dirname "$0")"
python3 build.py
CH=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
HS=/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell
for f in flyer-a-promo40 flyer-a2-app-promo40 flyer-b-certificate-0417 flyer-b-certificate-0418 flyer-b-certificate-0419; do
  $CH --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files --no-pdf-header-footer --virtual-time-budget=3000 --print-to-pdf="$PWD/$f.pdf" "file://$PWD/$f.html" 2>/dev/null
  $HS --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 --window-size=560,794 --virtual-time-budget=3000 --screenshot="$PWD/$f-preview.png" "file://$PWD/$f.html" 2>/dev/null
done
ls -la *.pdf *.png
