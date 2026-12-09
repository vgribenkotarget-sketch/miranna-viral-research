"""Слайд 14: фото экрана (img/s14-0.jpg) -> выпрямление перспективы + уровни -> img/s14-flat.png"""
import pathlib
import cv2, numpy as np
D = pathlib.Path(__file__).parent
im = cv2.imread(str(D / 'img/s14-0.jpg'))
src = np.float32([[88, 150], [1187, 116], [1179, 796], [61, 786]])     # углы проецируемого слайда
W, H = 1600, 900
M = cv2.getPerspectiveTransform(src, np.float32([[0, 0], [W, 0], [W, H], [0, H]]))
out = cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_CUBIC)[8:-10, 8:-8]
# неравномерная подсветка проектора: делим на сглаженный фон (закрытие + размытие), затем уровни
bg = cv2.GaussianBlur(cv2.morphologyEx(out, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)), (0, 0), 25)
f = out.astype(np.float32) / np.maximum(bg.astype(np.float32), 1) * 245
f = np.clip((f - 25) / (245 - 25) * 255, 0, 255)
cv2.imwrite(str(D / 'img/s14-flat.png'), f.astype(np.uint8))
