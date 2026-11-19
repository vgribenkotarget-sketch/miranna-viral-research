"""Трекинг v3: для каждой карточки — ECC (евклидово: сдвиг+поворот) по градиентам с маской,
от предыдущего кадра; если не сошлось или скачок — сдвиг по matchTemplate от фиксированного шаблона.
Пишет tracks3.json: углы карточки (исходник 716x1280) на каждый кадр."""
import cv2, numpy as np, json, sys
FR = sys.argv[1]
_cache = {}
def grad(i):
    if i not in _cache:
        im = cv2.imread(f"{FR}/{i:04d}.png", cv2.IMREAD_GRAYSCALE).astype(np.float32)
        im = cv2.GaussianBlur(im, (7, 7), 0)
        gx = cv2.Sobel(im, cv2.CV_32F, 1, 0); gy = cv2.Sobel(im, cv2.CV_32F, 0, 1)
        _cache[i] = (cv2.magnitude(gx, gy), im)
    return _cache[i]
def run(quad, f0, f1, dil=14):
    q = np.float32(quad); G0, I0 = grad(f0)
    mask = np.zeros(G0.shape, np.uint8); cv2.fillConvexPoly(mask, np.int32(q), 255)
    mask = cv2.dilate(mask, np.ones((2*dil+1, 2*dil+1), np.uint8))
    x, y, w, h = cv2.boundingRect(mask); tpl = I0[y:y+h, x:x+w]
    Wp = np.eye(2, 3, dtype=np.float32); out = {f0: q.tolist()}
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-4)
    prevc = q.mean(0)
    for f in range(f0 + 1, f1 + 1):
        G, I = grad(f); ok = False
        try:
            cc, Wn = cv2.findTransformECC(G0, G, Wp.copy(), cv2.MOTION_EUCLIDEAN, crit, mask, 1)
            c = cv2.transform(q[None], Wn)[0].mean(0)
            if cc > 0.6 and np.linalg.norm(c - prevc) < 25: Wp, ok = Wn, True
        except cv2.error:
            pass
        if not ok:  # запасной вариант — сдвиг по шаблону
            R = 50; cx, cy = Wp[0, 2], Wp[1, 2]
            sx, sy = int(x + cx - R), int(y + cy - R); sx0, sy0 = max(sx, 0), max(sy, 0)
            win = I[sy0:sy + h + 2*R, sx0:sx + w + 2*R]
            res = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(res)
            if mv > 0.5:
                Wp = Wp.copy(); Wp[0, 2] += (sx0 + ml[0] - x) - cx; Wp[1, 2] += (sy0 + ml[1] - y) - cy
        qq = cv2.transform(q[None], Wp)[0]; prevc = qq.mean(0); out[f] = qq.tolist()
    return out
A = {"L": [[97,697],[279,680],[292,818],[109,835]],
     "M": [[346,678],[486,655],[516,839],[376,862]],
     "R": [[548,654],[692,699],[637,878],[493,833]]}
C = {"M": [[301,703],[437,684],[457,866],[318,878]]}
res = {"A": {k: run(v, 1, 128) for k, v in A.items()}, "C": {"M": run(C["M"], 160, 241)}}
json.dump(res, open("tracks3.json", "w"))
for k in "LMR": print(k, [[round(c) for c in res["A"][k][f][0]] for f in (1, 40, 80, 96, 110, 120, 128)])
print("C", [[round(c) for c in res["C"]["M"][f][0]] for f in (160, 200, 241)])
