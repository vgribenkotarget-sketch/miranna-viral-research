"""Трекинг v2: адаптивный шаблон. Левая рука — карточка L, правая — M и R (общий сдвиг, пока R не вытянута)."""
import cv2, numpy as np, json, sys
FR = sys.argv[1]
def load(i): return cv2.imread(f"{FR}/{i:04d}.png", cv2.IMREAD_GRAYSCALE)
def track(quad, f0, f1, R=60, pad=14):
    q = np.array(quad, np.float32); x0, y0 = q.min(0); x1, y1 = q.max(0)
    bx0, by0, bw, bh = int(x0 - pad), int(y0 - pad), int(x1 - x0 + 2*pad), int(y1 - y0 + 2*pad)
    tpl = load(f0)[by0:by0+bh, bx0:bx0+bw]; cx = cy = 0.0; offs = {f0: (0.0, 0.0)}
    for f in range(f0 + 1, f1 + 1):
        g = load(f); sx, sy = int(bx0 + cx - R), int(by0 + cy - R)
        sx0, sy0 = max(sx, 0), max(sy, 0)
        win = g[sy0:sy + bh + 2*R, sx0:sx + bw + 2*R]
        res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(res)
        if mv > 0.45:
            cx, cy = sx0 + ml[0] - bx0, sy0 + ml[1] - by0
            tpl = 0.7 * tpl.astype(np.float32) + 0.3 * g[int(by0+cy):int(by0+cy)+bh, int(bx0+cx):int(bx0+cx)+bw].astype(np.float32)
            tpl = tpl.astype(np.uint8)
        offs[f] = (float(cx), float(cy))
    return offs
A = {"L": [[97,697],[279,680],[292,818],[109,835]],
     "M": [[346,678],[486,655],[516,839],[376,862]],
     "R": [[548,654],[692,699],[637,878],[493,833]]}
C = {"M": [[301,703],[437,684],[457,866],[318,878]],
     "L": [[252,737],[392,722],[404,858],[260,851]]}
out = {"Aq": A, "Cq": C,
       "A": {"L": track(A["L"], 1, 132), "M": track(A["M"], 1, 132), "R": track(A["R"], 1, 132)},
       "C": {"M": track(C["M"], 150, 241)}}
json.dump(out, open("tracks2.json", "w"))
for k in "LMR": print(k, [tuple(round(v) for v in out["A"][k][f]) for f in (1, 60, 96, 110, 120, 126, 132)])
