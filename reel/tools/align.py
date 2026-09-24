"""Anchor the script's sentence boundaries to pauses measured in a voiceover.

Usage:
    SPEECH_END=48.02 python tools/align.py pauses.txt src/alignment.json

`pauses.txt` holds one "<start> <end>" pair of seconds per line, as produced by
ffmpeg's silencedetect. SPEECH_END is where the final silence begins.

Not every sentence boundary shows up as a detectable pause, and plenty of
detected pauses sit *inside* a sentence (commas, em-dashes). So the solver does
not try to anchor all of them: it chooses which boundaries to anchor and leaves
the rest to be interpolated inside the anchored span. It scores a choice by how
even the resulting speaking rate is, because a misplaced boundary always makes
one sentence implausibly fast and its neighbour implausibly slow.

The printed syllables-per-second table is the check that matters. One speaker
reading one script holds a fairly constant rate, so a wide spread means the
anchors are wrong rather than the delivery uneven.

Read that number together with the anchored count, never alone: interpolated
sentences get their time by syllable share, which produces an identical rate by
construction. Lowering SKIP_PENALTY far enough therefore drives the spread
towards zero while measuring almost nothing. Nine anchors at 16% is a better
alignment than five at 7%.
"""

import json
import os
import pathlib
import sys

FPS = 30
SPEECH_END = float(os.environ.get("SPEECH_END", "49.39"))
# Cost of leaving a boundary un-anchored, in the units of the rate penalty.
# Small enough that a good pause is always taken, large enough that the solver
# does not skip boundaries merely to smooth the numbers.
SKIP_PENALTY = float(os.environ.get("SKIP_PENALTY", "0.08"))
MIN_SPAN = 0.25

SENTENCES = [
    "Jennifer Lopez is 56 — and she still flies across the stage.",
    "Two things explain it.",
    "First: she trains for power, not to get smaller.",
    "Reportedly four to five times a week, strength and cardio built to make her stronger — not lighter.",
    "Second: discipline over motivation.",
    "Her schedule is so packed that her Kirsch circuits — sumo walks, single-leg deadlifts, boxing, Pilates — often land late at night.",
    "Exhausted, she does them anyway.",
    "Late still counts.",
    "Skipped doesn't.",
    "Everything else exists to protect those two.",
    "Whole foods and lean protein — salmon, turkey, chicken.",
    "No alcohol, no coffee, ever — water instead.",
    "Eight to nine hours of sleep, guarded like a rehearsal.",
    "And every session opens with breathing and gratitude, because the head goes first and the body follows.",
]

PAUSES_FILE = sys.argv[1] if len(sys.argv) > 1 else "pauses.txt"
OUT_FILE = sys.argv[2] if len(sys.argv) > 2 else "alignment.json"


def syllables(word: str) -> float:
    w = "".join(c for c in word.lower() if c.isalpha())
    if not w:
        return 1.0
    groups, prev_vowel = 0, False
    for c in w:
        vowel = c in "aeiouy"
        if vowel and not prev_vowel:
            groups += 1
        prev_vowel = vowel
    if w.endswith("e") and groups > 1:
        groups -= 1
    return max(1.0, groups)


def sentence_syllables(sentence: str) -> float:
    return sum(syllables(w) for w in sentence.split() if w != "—")


pauses = []
for line in pathlib.Path(PAUSES_FILE).read_text().splitlines():
    if not line.strip():
        continue
    a, b = map(float, line.split())
    if a < SPEECH_END:
        pauses.append((a + b) / 2)

# A pause at the very top is lead-in silence, not a sentence boundary.
SPEECH_START = 0.0
if pauses and pauses[0] < 1.0:
    SPEECH_START = pauses.pop(0)

SYL = [sentence_syllables(s) for s in SENTENCES]
TARGET = sum(SYL) / (SPEECH_END - SPEECH_START)

N = len(SENTENCES)
M = len(pauses)
INF = float("inf")


def span_cost(first: int, last: int, duration: float) -> float:
    """Penalty for sentences [first..last] sharing `duration` seconds."""
    if duration < MIN_SPAN:
        return INF
    rate = sum(SYL[first : last + 1]) / duration
    skipped = last - first  # boundaries inside this span stay un-anchored
    return ((rate - TARGET) / TARGET) ** 2 * duration + skipped * SKIP_PENALTY


# best[i][j]: sentences 0..i placed, boundary after sentence i anchored at pauses[j].
best = [[INF] * M for _ in range(N - 1)]
back: list[list[tuple[int, int]]] = [[(-1, -1)] * M for _ in range(N - 1)]

for i in range(N - 1):
    for j in range(M):
        c = span_cost(0, i, pauses[j] - SPEECH_START)  # span opens at speech start
        if c < best[i][j]:
            best[i][j], back[i][j] = c, (-1, -1)
        for pi in range(i):                            # or at an earlier anchor
            for pj in range(j):
                if best[pi][pj] == INF:
                    continue
                c = best[pi][pj] + span_cost(pi + 1, i, pauses[j] - pauses[pj])
                if c < best[i][j]:
                    best[i][j], back[i][j] = c, (pi, pj)

# Close out with the span that runs to the end of speech.
total, end_state = INF, None
for i in range(N - 1):
    for j in range(M):
        if best[i][j] == INF:
            continue
        c = best[i][j] + span_cost(i + 1, N - 1, SPEECH_END - pauses[j])
        if c < total:
            total, end_state = c, (i, j)
if end_state is None:
    raise SystemExit("no feasible alignment — check SPEECH_END and the pause list")

anchored: dict[int, float] = {}
i, j = end_state
while i >= 0:
    anchored[i] = pauses[j]
    i, j = back[i][j]

# Interpolate un-anchored boundaries by syllable share inside their span.
bounds: list[float | None] = [SPEECH_START]
bounds += [anchored.get(i) for i in range(N - 1)]
bounds.append(SPEECH_END)

known = [k for k, v in enumerate(bounds) if v is not None]
for a, b in zip(known, known[1:]):
    if b == a + 1:
        continue
    lo, hi = bounds[a], bounds[b]
    weights = SYL[a:b]
    acc = 0.0
    for k in range(a + 1, b):
        acc += weights[k - a - 1]
        bounds[k] = lo + (hi - lo) * acc / sum(weights)

print(f"{'#':>3} {'start':>6} {'end':>6} {'dur':>6} {'syl/s':>6}  anchored  sentence")
rates = []
for i, s in enumerate(SENTENCES):
    dur = bounds[i + 1] - bounds[i]
    rate = SYL[i] / dur
    rates.append(rate)
    flag = "yes" if i in anchored or i == N - 1 else "interp"
    print(
        f"{i:>3} {bounds[i]:6.2f} {bounds[i + 1]:6.2f} {dur:6.2f} {rate:6.2f}"
        f"  {flag:>8}  {s[:46]}"
    )

mean = sum(rates) / len(rates)
worst = max(abs(r - mean) for r in rates)
print(f"\nanchored {len(anchored)}/{N - 1} boundaries")
print(f"mean {mean:.2f} syl/s, worst deviation {worst:.2f} ({worst / mean * 100:.0f}%)")

out = [
    {"start": round(bounds[i] * FPS), "end": round(bounds[i + 1] * FPS)}
    for i in range(N)
]
pathlib.Path(OUT_FILE).write_text(json.dumps(out, indent=1))
print(f"frames {out[0]['start']}..{out[-1]['end']} ({out[-1]['end'] / FPS:.2f}s) -> {OUT_FILE}")
