"""Трекинг трёх карточек (сегмент A) и двух оставшихся (сегмент C) шаблонным сопоставлением. Пишет tracks.json."""
import cv2, numpy as np, json, sys
FR = sys.argv[1]  # папка с кадрами 0001.png...
def load(i): return cv2.imread(f"{FR}/{i:04d}.png", cv2.IMREAD_GRAYSCALE)
def track(quad, f0, f1, inset=0.18):
    q = np.array(quad, np.float32)
    x0, y0 = q.min(0); x1, y1 = q.max(0)
    w, h = x1 - x0, y1 - y0
    # шаблон — центральная часть карточки с краями (края дают текстуру)
    bx0, by0, bx1, by1 = int(x0 - 12), int(y0 - 12), int(x1 + 12), int(y1 + 12)
    g = load(f0); tpl = g[by0:by1, bx0:bx1]
    offs = {f0: (0.0, 0.0)}; cx, cy = 0.0, 0.0
    for f in range(f0 + 1, f1 + 1):
        g = load(f); R = 45
        sx0, sy0 = int(bx0 + cx - R), int(by0 + cy - R)
        win = g[max(sy0,0):sy0 + tpl.shape[0] + 2*R, max(sx0,0):sx0 + tpl.shape[1] + 2*R]
        res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(res)
        nx, ny = max(sx0,0) + ml[0] - bx0, max(sy0,0) + ml[1] - by0
        if mv > 0.5:
            cx, cy = 0.6*nx + 0.4*cx, 0.6*ny + 0.4*cy
        offs[f] = (float(cx), float(cy))
    return offs
if __name__ == "__main__":
    A = {"L": [[97,697],[279,680],[292,818],[109,835]],
         "M": [[346,678],[486,655],[516,839],[376,862]],
         "R": [[548,654],[692,699],[637,878],[493,833]]}
    C = {"F": [[301,703],[437,684],[457,866],[318,878]]}
    out = {"A": {k: track(v, 1, 96) for k, v in A.items()}, "Aquads": A,
           "C": {k: track(v, 150, 241) for k, v in C.items()}, "Cquads": C}
    json.dump(out, open("tracks.json", "w"))
    for k in A: print(k, [tuple(round(x) for x in out["A"][k][f]) for f in (1, 24, 48, 72, 84, 96)])
