#!/usr/bin/env bash
# Paper grain for the collage reel: dark speckles in the alpha channel, drawn
# over the newsprint with normal blending (a blend mode costs far more).
set -euo pipefail
ffmpeg -loglevel error -y -f lavfi -i color=c=0x3a3024:s=540x960 -f lavfi -i "color=c=0x1c1c1c:s=540x960" \
  -filter_complex "[1]format=gray,noise=alls=38:allf=u:all_seed=5[a];[0]format=rgba[c];[c][a]alphamerge,scale=1080:1920" \
  -frames:v 1 public/grainA0.png
