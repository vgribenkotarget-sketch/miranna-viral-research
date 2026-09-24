import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
a = np.array(im.split()[3])
mask = a > 140
lab, n = ndimage.label(mask)
if n > 1:
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    keep = int(np.argmax(sizes)) + 1
    a = np.where(lab == keep, a, 0).astype(np.uint8)
im.putalpha(Image.fromarray(a))
bb = im.split()[3].getbbox()
if bb:
    im = im.crop(bb)
im.save(out)
print(f"{out.split('/')[-1]} {im.size}")
