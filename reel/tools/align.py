"""Anchor sentence boundaries to measured pauses in the voiceover."""
import json, pathlib, sys

FPS = 30
SPEECH_END = float(__import__("os").environ.get("SPEECH_END", "49.39"))  # where the final silence begins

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

def syllables(word: str) -> float:
    w = "".join(c for c in word.lower() if c.isalpha())
    if not w: return 1.0
    groups, prev = 0, False
    for c in w:
        v = c in "aeiouy"
        if v and not prev: groups += 1
        prev = v
    if w.endswith("e") and groups > 1: groups -= 1
    return max(1.0, groups)

def weight(sentence: str) -> float:
    """Speaking cost: syllables, plus a beat for each internal punctuation mark."""
    words = [w for w in sentence.split() if w != "—"]
    return sum(syllables(w) for w in words) + 0.9 * sum(sentence.count(c) for c in ",;—:")

PAUSES_FILE = sys.argv[1] if len(sys.argv) > 1 else "pauses.txt"
OUT_FILE = sys.argv[2] if len(sys.argv) > 2 else "alignment.json"

pauses = []
for line in pathlib.Path(PAUSES_FILE).read_text().splitlines():
    a, b = map(float, line.split())
    if a < SPEECH_END:                   # drop the trailing silence
        pauses.append((a + b) / 2)

weights = [weight(s) for s in SENTENCES]
total = sum(weights)
est, acc = [], 0.0
for w in weights[:-1]:
    acc += w
    est.append(acc / total * SPEECH_END)

# DP: pick a strictly increasing pause for each boundary, least squared error.
N, M = len(est), len(pauses)
INF = float("inf")
cost = [[INF] * M for _ in range(N)]
back = [[-1] * M for _ in range(N)]
for j in range(M):
    cost[0][j] = (est[0] - pauses[j]) ** 2
for i in range(1, N):
    best, bestj = INF, -1
    for j in range(M):
        if j - 1 >= 0 and cost[i - 1][j - 1] < best:
            best, bestj = cost[i - 1][j - 1], j - 1
        if best < INF:
            cost[i][j] = best + (est[i] - pauses[j]) ** 2
            back[i][j] = bestj

j = min(range(M), key=lambda j: cost[N - 1][j])
chosen = [0] * N
for i in range(N - 1, -1, -1):
    chosen[i] = j
    j = back[i][j]

anchors = [pauses[c] for c in chosen]
# Any boundary that lands far from its estimate is a bad anchor — interpolate it.
DRIFT = 0.7
ok = [abs(anchors[i] - est[i]) <= DRIFT for i in range(N)]
final = list(anchors)
for i in range(N):
    if ok[i]: continue
    lo_t, lo_w = 0.0, 0.0
    for k in range(i - 1, -1, -1):
        if ok[k]: lo_t, lo_w = final[k], sum(weights[: k + 1]); break
    hi_t, hi_w = SPEECH_END, total
    for k in range(i + 1, N):
        if ok[k]: hi_t, hi_w = anchors[k], sum(weights[: k + 1]); break
    w_here = sum(weights[: i + 1])
    final[i] = lo_t + (hi_t - lo_t) * (w_here - lo_w) / max(1e-9, hi_w - lo_w)

print(f"{'#':>3} {'est':>6} {'pause':>6} {'used':>6} {'Δ':>6}  anchored  wps  sentence")
bounds = [0.0] + final + [SPEECH_END]
for i, s in enumerate(SENTENCES):
    dur = bounds[i + 1] - bounds[i]
    wps = len([w for w in s.split() if w != "—"]) / dur
    e = f"{est[i]:6.2f}" if i < N else "     -"
    a = f"{anchors[i]:6.2f}" if i < N else "     -"
    u = f"{final[i]:6.2f}" if i < N else f"{SPEECH_END:6.2f}"
    d = f"{final[i]-est[i]:+6.2f}" if i < N else "     -"
    flag = ("yes" if ok[i] else "INTERP") if i < N else "end"
    print(f"{i:>3} {e} {a} {u} {d}  {flag:>8}  {wps:4.1f}  {s[:44]}")

out = [{"start": round(bounds[i] * FPS), "end": round(bounds[i + 1] * FPS)} for i in range(len(SENTENCES))]
pathlib.Path(OUT_FILE).write_text(json.dumps(out, indent=1))
print(f"\nframes: {out[0]['start']}..{out[-1]['end']}  ({out[-1]['end']/FPS:.2f}s)")

# --- consistency check: syllables per second should be near-constant ---
print()
rates = []
for i, s in enumerate(SENTENCES):
    dur = bounds[i + 1] - bounds[i]
    syl = sum(syllables(w) for w in s.split() if w != "—")
    rates.append(syl / dur)
    print(f"  s{i:<2} {dur:5.2f}s  {syl:5.1f} syl  {syl/dur:4.2f} syl/s  {s[:40]}")
mean = sum(rates) / len(rates)
dev = max(abs(r - mean) for r in rates)
print(f"\n  mean {mean:.2f} syl/s, worst deviation {dev:.2f} ({dev/mean*100:.0f}%)")
