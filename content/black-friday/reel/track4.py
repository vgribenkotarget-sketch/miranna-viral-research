"""Трекинг v4: покадровая ECC-гомография (кадр к предыдущему кадру) с маской текущего положения карточки,
минус перекрывающие её карточки спереди. Порядок спереди назад: R, M, L."""
import cv2, numpy as np, json, sys
FR = sys.argv[1]
_c = {}
def img(i):
    if i not in _c:
        im = cv2.imread(f"{FR}/{i:04d}.png", cv2.IMREAD_GRAYSCALE).astype(np.float32)
        _c[i] = cv2.GaussianBlur(im, (5, 5), 0)
    return _c[i]
def poly(q, dil=0, shape=(1280, 716)):
    m = np.zeros(shape, np.uint8); cv2.fillConvexPoly(m, np.int32(q), 255)
    if dil > 0: m = cv2.dilate(m, np.ones((2*dil+1, 2*dil+1), np.uint8))
    if dil < 0: m = cv2.erode(m, np.ones((-2*dil+1, -2*dil+1), np.uint8))
    return m
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5)
def run(init, order, f0, f1):
    Q = {k: np.float32(v) for k, v in init.items()}; out = {k: {f0: Q[k].tolist()} for k in Q}
    for f in range(f0 + 1, f1 + 1):
        a, b = img(f - 1), img(f); newQ = {}
        for idx, k in enumerate(order):
            m = poly(Q[k], 8)
            for front in order[:idx]: m[poly(Q[front], 4) > 0] = 0
            if (m > 0).sum() < 1500:
                newQ[k] = Q[k]; continue
            rigid = (k == "L" and f > 88) or (k == "R" and f > 114)
            try:
                if rigid:  # частично перекрыта или деформируется — держим форму (сдвиг + поворот)
                    _, W2 = cv2.findTransformECC(a, b, np.eye(2, 3, dtype=np.float32), cv2.MOTION_TRANSLATION if k == "L" else cv2.MOTION_EUCLIDEAN, crit, m, 1)
                    nq = cv2.transform(Q[k][None], W2)[0]
                else:
                    _, Wp = cv2.findTransformECC(a, b, np.eye(3, dtype=np.float32), cv2.MOTION_HOMOGRAPHY, crit, m, 1)
                    # ECC: b(W x) ≈ a(x) → точки кадра a переходят в W·x
                    nq = cv2.perspectiveTransform(Q[k][None], Wp)[0]
                if np.abs(nq - Q[k]).max() > 40: nq = Q[k]
            except cv2.error:
                nq = Q[k]
            newQ[k] = nq
        Q = newQ
        for k in Q: out[k][f] = Q[k].tolist()
    return out
A = {"L": [[97,697],[279,680],[292,818],[109,835]],
     "M": [[346,678],[486,655],[516,839],[376,862]],
     "R": [[548,654],[692,699],[637,878],[493,833]]}
C = {"M": [[301,703],[437,684],[457,866],[318,878]]}
res = {"A": run(A, ["R", "M", "L"], 1, 128), "C": run(C, ["M"], 160, 241)}
json.dump(res, open("tracks4.json", "w")); print("ok")
