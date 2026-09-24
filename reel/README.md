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
SPEECH_END=49.39 python tools/align.py pauses.txt src/alignment.json
```

`align.py` estimates each sentence's length in syllables, matches boundaries to
detected pauses with a DP that minimises squared error, and interpolates any
boundary that lands further than `DRIFT` seconds from its estimate — a pause
inside a sentence would otherwise capture a boundary that belongs elsewhere.

It prints syllables-per-second per sentence. **Check that number.** A near-constant
rate (one speaker) means the anchors are right; a wide spread means some
boundary latched onto the wrong pause. On the current cut it is 3.82 syl/s with
a worst deviation of 12%; an earlier attempt sat at 31% and was visibly wrong.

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
