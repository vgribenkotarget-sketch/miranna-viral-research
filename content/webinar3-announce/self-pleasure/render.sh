#!/bin/sh
cd "$(dirname "$0")"
python3 build.py
printf '[["%s/card-ig.html","%s/w03-blok-udovolstvie-dlya-sebya-ig.png"],["%s/card-tg.html","%s/w03-blok-udovolstvie-dlya-sebya-tg.png"]]' "$PWD" "$PWD" "$PWD" "$PWD" > jobs.json
node ../sets/shot.mjs jobs.json && rm jobs.json
