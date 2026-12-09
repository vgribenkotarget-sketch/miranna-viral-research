"""Слайд 34: фото экрана (img/s34-0.jpg) -> только сам слайд, перспектива выпрямлена -> img/s34-flat.png.
Обрезаны потолок, подставка экрана и панель Zoom внизу, курсор мыши закрашен."""
import pathlib
import cv2, numpy as np
D = pathlib.Path(__file__).parent
im = cv2.imread(str(D / 'img/s34-0.jpg'))
src = np.float32([[102, 306], [946, 298], [958, 776], [82, 784]])     # углы проецируемого слайда
W, H = 1600, 900
M = cv2.getPerspectiveTransform(src, np.float32([[0, 0], [W, 0], [W, H], [0, H]]))
out = cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_CUBIC)[22:-46, 12:-22]
# курсор мыши на слайде — закрашиваем по окружению
mask = np.zeros(out.shape[:2], np.uint8)
cv2.rectangle(mask, (1128, 560), (1176, 612), 255, -1)
out = cv2.inpaint(out, mask, 9, cv2.INPAINT_TELEA)
cv2.imwrite(str(D / 'img/s34-flat.png'), out)
