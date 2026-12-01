# Убирает красную плашку: inpaint прямоугольника + сильное размытие полосы («замыленная плашка»)
import cv2, numpy as np, os, glob
os.makedirs('clean2', exist_ok=True)
H, W = 1280, 720
mask = np.zeros((H, W), np.uint8); mask[89:194, 5:712] = 255
y0, y1 = 70, 214
alpha = np.zeros((H, W), np.float32); alpha[y0:y1] = 1
alpha = cv2.GaussianBlur(alpha, (0, 0), 6)[..., None]
for p in sorted(glob.glob('clean/*.png')):
    im = cv2.imread(p)
    small = cv2.resize(im, (W // 4, H // 4)); m4 = cv2.resize(mask, (W // 4, H // 4), interpolation=cv2.INTER_NEAREST)
    fill = cv2.resize(cv2.inpaint(small, m4, 5, cv2.INPAINT_TELEA), (W, H))
    im2 = np.where(mask[..., None] > 0, fill, im)
    bl = cv2.GaussianBlur(im2, (0, 0), 22)
    out = (im * (1 - alpha) + bl * alpha).astype(np.uint8)
    cv2.imwrite('clean2/' + os.path.basename(p), out)
