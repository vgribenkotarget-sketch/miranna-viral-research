# Reel — vertical video template (Remotion)

Programmatic 1080×1920 reel built from short clips, a voiceover and animated
graphics. Made for the Jennifer Lopez test cut, but the structure is meant to be
reused: swap the media, the script text and the alignment, and the timeline
re-derives itself.

Media is **not** committed (see `.gitignore`) — `public/` holds third-party
footage and a voiceover, so it lives outside the repo.

## Design language

Cut-out subjects with a heavy white contour, kinetic display type with a thick
ink stroke, word-by-word captions, hard cuts punctuated by flash frames, and a
presenter cut-out in the bottom-right corner.

Palette and fonts live in `src/theme.ts`. Fonts (Anton, Montserrat) are loaded
from `public/fonts/` via `@remotion/fonts` so rendering never depends on Google
Fonts being reachable.

## How the timing works

This is the part worth understanding before changing anything.

1. The voiceover is the clock. `src/alignment.json` holds one frame range per
   sentence, **measured** from the audio — not estimated.
2. `src/script.ts` splits each sentence's words across its measured range by
   syllable count, so drift is bounded by the sentence instead of accumulating.
3. `src/Reel.tsx` derives every scene cut from those same sentence boundaries
   via `span()` and `splitSentence()`, so picture and words turn over together.

Change the voiceover → regenerate `alignment.json` → everything re-times.

### Regenerating the alignment for a new voiceover

```bash
# 1. mono 16k for analysis
ffmpeg -i avatar.mov -vn -ac 1 -ar 16000 -c:a pcm_s16le voice16k.wav

# 2. map the pauses; note where the trailing silence starts
ffmpeg -i voice16k.wav -af "silencedetect=noise=-34dB:d=0.28" -f null - 2>&1 \
  | grep -o "silence_[a-z]*: [0-9.]*"

# 3. write "<start> <end>" pairs (seconds, one pause per line) to pauses.txt,
#    then anchor the script's sentences to them
SPEECH_END=48.02 python tools/align.py pauses.txt src/alignment.json
```

Not every sentence boundary is audible as a pause, and plenty of detected
pauses sit inside a sentence (commas, em-dashes). So `align.py` does not try to
anchor all of them: a DP chooses which boundaries to anchor and leaves the rest
to be interpolated by syllable share inside the anchored span. It scores a
choice by how even the resulting speaking rate is, because a misplaced boundary
always makes one sentence implausibly fast and its neighbour implausibly slow.
`SKIP_PENALTY` sets how reluctant it is to leave a boundary un-anchored.

It prints syllables-per-second per sentence. **Check that number together with
the anchored count** — never alone. Interpolated sentences get their time by
syllable share, so they report an identical rate by construction; dropping
`SKIP_PENALTY` low enough drives the spread towards zero while measuring almost
nothing. Nine anchors at 16% beats five at 7%.

An earlier objective — minimising deviation from a syllable-proportional
estimate — scored 23% and then 34% on this material, because a comma pause kept
capturing a boundary that belonged to the next sentence.

If the script text changes, update `SENTENCES` in `tools/align.py` **and**
`BLOCKS` in `src/script.ts` — they must agree, and `script.ts` throws at build
time if the sentence counts diverge.

## The presenter cut-out

`src/overlay.tsx` reads `AVATAR`; set it to `null` to render a placeholder slot
instead. The clip must be a WebM with an alpha channel.

```bash
# frames (crop first if the recording carries player UI or letterboxing)
ffmpeg -ss 4.6 -i avatar.mov -vf "crop=828:1472:0:160,fps=30,scale=560:-2" src/%05d.png

# background removal — u2net_human_seg, not u2net: plain u2net keys out
# light clothing and leaves floating hands
python tools/cutout_batch.py src cut

# alpha WebM
ffmpeg -framerate 30 -i cut/%05d.png -c:v libvpx-vp9 -pix_fmt yuva420p \
  -b:v 0 -crf 32 -row-mt 1 presenter.webm
```

`AVATAR_IN` in `src/script.ts` is the frame where the presenter enters. If the
recording's first seconds are unusable, trim the video there and start the
Sequence at the same offset — both sides then share one clock and lip sync holds.

## Still-image cut-outs

`tools/outline.py` bakes the bold contour used on the hook photo:

```bash
rembg i -m u2net_human_seg still.png cut.png
python tools/clean.py cut.png cut_clean.png     # largest blob only
python tools/outline.py cut_clean.png out.png 18 "#FFFFFF"
```

## Rendering

```bash
npm install
npx remotion studio
npx remotion render Reel out/reel.mp4 --codec=h264 --crf=20
```

On a machine that cannot reach `remotion.media` for Chrome Headless Shell, set
`REMOTION_BROWSER_EXECUTABLE` to a local Chromium; `remotion.config.ts` then
also switches the GL renderer to `swangle`.

## Gotchas hit while building this

- `loop` on `@remotion/media`'s `<Audio>` failed the render with a `MediaError`.
  Build a bed of the exact length instead.
- `loudnorm` can emit 96 kHz AAC, which Chromium refuses to decode. Force
  `-ar 48000`.
- `maxWidth` on `IconRow` is border-box, so it must include the row's side
  padding — otherwise a four-badge grid silently collapses to one column.
- Shots only a few frames long have no room for a spring; `Sticker` takes
  `instant` for those.

## Reel 01 — paper collage (`src/collage/`)

Webinar warm-up reel: how millennials tried to lose weight, 2005 → 2026, in a
stop-motion newspaper-collage style. Composition `Reel01`, ~101 s, no audio —
the voice is recorded to picture afterwards.

- `kit.tsx` — newsprint page, ransom-note letters, captions, strips, stamps,
  halftone paper fills, the hand-placed `drop` motion (held on twos).
- `girl.tsx` — the heroine as a jointed paper puppet: poses are joint lists.
- `Map.tsx` — the board-game route with all ten years; the hook is pasted over it.
- `eras.tsx`, `Era2007.tsx` — one newspaper page per era.
- `Reel01.tsx` — timeline: hook → iris into each era → hop along the map →
  outro on the full map → final card. `LENS` holds each era's length in frames
  (sized from syllables at 3.9/s); change it to re-time to a recorded voice.

Assets expected in `public/` (git-ignored): `fonts/oldstandardtt-*`,
`fonts/oswald-*`, `fonts/ptserif-*`, `fonts/rubikmonoone-*` (`-cyrillic` and
`-latin` woff2 from Google Fonts), `fonts/golos.woff2`, and `grainA0.png`
(1080x1920 alpha noise; see `tools/bake-grain.sh`).

Render speed: the software rasteriser is the bottleneck. SVG blur filters on
every cut-out and a full-frame `feTurbulence` grain made it ~4 s/frame; hard
offset shadows drawn as path copies plus one static grain PNG bring it to ~1 s.

## Helen Mirren reel (`src/mirren/`)

Same grammar as the JLo cut: one outlined photo up front, then her own
footage (muted, trimmed to shots with her in frame) alternating with graphic
cards, avatar presenter in the corner, word-by-word captions. Composition
`Mirren`, ~48 s.

- Captions are timed from a word-level transcript of the avatar's voice
  (`tools/asr_words.py`, sherpa-onnx zipformer-en) instead of pause
  alignment; `script.ts` maps each caption word to the transcript words it
  covers, so every badge and cut can be pinned to its spoken word.
- Music is `tools/music.py`: an original I–V–vi–IV bed synthesised from
  sines and noise, so it carries no third-party licence.
- Assets expected in `public/mirren/` (git-ignored): `m01..m18.mp4` clips,
  `hook.png`, `presenter.webm`, `bed.wav`, `impact.wav`; voice in
  `public/voice-mirren.m4a`.

## Carousel: «Осенняя прогулка по маминым фразам» (`src/carousel/Autumn.tsx`)

Walking-through-slides carousel in the Miranna feed style (cream ground,
royal blue `#2F4FEB`, Golos caps with the consequence in blue italic). One
7560×1350 still (`Autumn`), cut into seven 1080×1350 slides:

```bash
npx remotion still Autumn out/pano.png --image-format=png
for i in 0 1 2 3 4 5 6; do ffmpeg -i out/pano.png -vf "crop=1080:1350:$((i*1080)):0" -q:v 2 out/slide-$((i+1)).jpg; done
```

The walker is seven strides cut out of a stock clip (rembg `u2net_human_seg`,
matte cleaned to the largest solid component) in `public/autumn/g1..g7.png`.

Video version (`AutumnSlide`, one clip per slide, `--props='{"slide":N}'`):
the walker crosses each slide left to right in ~4.5 s, so swiping hands her
on to the next card. Her walk is a profile clip cut out frame by frame and
stabilised on her feet (`tools/stabilise_walk.py`), looped on a 38-frame
stride pair, and moved at the speed measured from her planted foot so it
does not skate. Frames go in `public/autumn/walk/0001..0102.png`.
