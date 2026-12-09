"""Original music bed for the Mama Fest photo-dump cut (8 bars): upbeat house, 120 BPM, A major.
Synthesised from scratch (sines, saws, noise, envelopes), so it contains no
third-party recording or sample. One bar = 2 s = 60 frames at 30 fps.

Structure (bars): 0 intro (pad, filtered hats) | 1-5 groove | 6 break + riser |
7-9 drop with lead | 10-11 breakdown (no drums) | 12-13 outro (pad, no drums, fade)."""
import numpy as np, soundfile as sf, sys
SR = 48000; BPM = 120; beat = 60 / BPM; bar = 4 * beat
BARS = 8; DUR = BARS * bar + 0.5
N = int(DUR * SR); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(11)

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan=0.0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i >= N or j <= i: return
    s = sig[: j - i] * gain
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)); R[i:j] += s * np.sqrt(0.5 * (1 + pan))
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, a):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y
def saw(f, n):
    t = np.arange(n) / SR; return 2 * ((f * t) % 1) - 1

# drums
kn = int(0.32 * SR); tk = np.arange(kn) / SR
kick = np.sin(2 * np.pi * (48 * tk + 140 / 30 * (1 - np.exp(-tk * 30)))) * np.exp(-tk * 8)
clap = lp(rng.standard_normal(int(0.2 * SR)), 0.45) * env(int(0.2 * SR), 0.001, 0.06)
hat = np.diff(rng.standard_normal(int(0.06 * SR) + 1)) * env(int(0.06 * SR), 0.0005, 0.014)
ohat = np.diff(rng.standard_normal(int(0.2 * SR) + 1)) * env(int(0.2 * SR), 0.001, 0.06)

# harmony: A  F#m  D  E  (I vi IV V)
prog = [(57, [69, 73, 76]), (54, [66, 69, 73]), (50, [62, 66, 69]), (52, [64, 68, 71])]
lead_line = [76, 78, 81, 78, 76, 73, 76, 78,  73, 76, 78, 76, 73, 71, 69, 71]

def stab(notes, dur, cutoff):
    n = int(dur * SR); s = sum(saw(hz(m), n) + 0.6 * saw(hz(m) * 1.004, n) for m in notes)
    return lp(s, cutoff) * env(n, 0.003, dur * 0.45)

for b in range(BARS):
    t0 = b * bar; root, ch = prog[b % 4]
    intro, brk, outro = False, False, b >= 7
    drop = 1 <= b <= 6
    soft = False
    # pad on every bar
    n = int(bar * SR)
    pad = sum(lp(saw(hz(m), n) + saw(hz(m) * 1.006, n), 0.04) for m in ch)
    pad *= np.minimum(1, np.arange(n) / (0.3 * SR))
    add(pad, t0, 0, 0.06 if not drop else 0.045)
    for k in range(4):
        tb = t0 + k * beat
        if not (intro or brk or outro or soft):
            add(kick, tb, 0, 1.0)
            if k in (1, 3): add(clap, tb, 0.1, 0.45)
            add(ohat, tb + beat / 2, -0.25, 0.22)                # offbeat open hat
            for q in (0.25, 0.75): add(hat, tb + q * beat, 0.3, 0.12)
            # offbeat bass (house)
            bn = int(beat * 0.45 * SR)
            add(lp(saw(hz(root - 12), bn), 0.08) * env(bn, 0.003, 0.12), tb + beat / 2, 0, 0.55)
        elif intro or outro or soft:
            for q in (0.5,): add(hat, tb + q * beat, 0.3, 0.06)
    # chord stabs on the "and" of 2 and 4
    if not (intro or outro):
        for k in (1, 3):
            add(stab(ch, beat * 0.4, 0.18 if drop else 0.1), t0 + k * beat + beat / 2, 0.2, 0.05)
    # lead in the drop: plucky 8ths
    if drop or soft:
        for i in range(8):
            m = lead_line[(b * 8 + i) % len(lead_line)]
            pn = int(beat * 0.45 * SR); tt = np.arange(pn) / SR
            pl = (np.sin(2 * np.pi * hz(m) * tt) + 0.4 * np.sin(2 * np.pi * hz(m) * 2 * tt)) * env(pn, 0.002, 0.14)
            add(pl, t0 + i * beat / 2, -0.3 if i % 2 else 0.3, 0.11 if drop else 0.07)
    # break: riser (filtered noise sweep + snare roll) into the drop
    if brk:
        n = int(bar * SR); sweep = rng.standard_normal(n)
        y = np.empty(n); acc = 0.0
        for i in range(n):
            a = 0.01 + 0.5 * (i / n) ** 2; acc += a * (sweep[i] - acc); y[i] = acc
        add(y * np.linspace(0.1, 1, n), t0, 0, 0.35)
        for i in range(16):
            add(clap, t0 + i * bar / 16, 0, 0.12 + 0.3 * i / 16)
# crash on the drop
cn = int(1.5 * SR); add(np.diff(rng.standard_normal(cn + 1)) * env(cn, 0.001, 0.5), 1 * bar, 0, 0.25)

mix = np.stack([L, R], 1)
mix[: int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR))[:, None]
fade = int(1.6 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix /= np.max(np.abs(mix)) * 1.1
sf.write(sys.argv[1], mix.astype(np.float32), SR)
print("ok", DUR)
