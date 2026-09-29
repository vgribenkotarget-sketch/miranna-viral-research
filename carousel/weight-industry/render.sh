#!/usr/bin/env bash
# Renders every card to out/cardNN.png plus out/overview.png
set -e
cd "$(dirname "$0")"
for i in $(seq -f "%02g" 1 9); do
  npx remotion still "Card$i" "out/card$i.png" ${BROWSER:+--browser-executable="$BROWSER"}
done
npx remotion still Overview out/overview.png ${BROWSER:+--browser-executable="$BROWSER"}
