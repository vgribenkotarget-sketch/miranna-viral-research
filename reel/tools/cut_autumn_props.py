"""Cut the stock photos into transparent props (crop, rembg, keep the main object, trim)."""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from scipy import ndimage
from rembg import new_session, remove

SRC = sys.argv[1]; DST = sys.argv[2]; os.makedirs(DST, exist_ok=True)
# name: (file, crop x0,y0,x1,y1 as fractions, keep components >= this share of the largest)
JOBS = {
    "pigeon": ("pexels-borishamer-13599913.jpg", (0.08, 0.2, 0.72, 0.92), 1.0),
    "tv": ("pexels-halil-fatih-cetin-460308764-20476896.jpg", (0.2, 0.2, 0.9, 0.92), 1.0),
    "books": ("pexels-ian-panelo-5009158.jpg", (0.0, 0.0, 0.3, 1.0), 1.0),
    "lamp": ("pexels-minan1398-1638503.jpg", (0.45, 0.0, 0.92, 0.75), 1.0),
    "sandwich": ("pexels-nadin-sh-78971847-14458909.jpg", (0.0, 0.0, 1.0, 1.0), 1.0),
    "bench": ("pexels-pealdesign-13767110.jpg", (0.08, 0.55, 0.78, 0.9), 1.0),
    "soup": ("pexels-pixabay-209540.jpg", (0.0, 0.0, 0.97, 0.97), 1.0),
    "leaf1": ("pexels-kelly-2559932.jpg", (0.0, 0.0, 1.0, 1.0), 1.0),
    "leaf2": ("pexels-suki-lee-110686949-14292744.jpg", (0.0, 0.0, 1.0, 1.0), 1.0),
    "leaf3": ("pexels-suki-lee-110686949-14427358.jpg", (0.0, 0.0, 1.0, 1.0), 1.0),
    "leaf4": ("pexels-quan-doan-419901558-18827286.jpg", (0.0, 0.15, 1.0, 0.7), 1.0),
    "leaf5": ("pexels-siempre3e-10150420.jpg", (0.25, 0.0, 0.72, 0.75), 1.0),
}
only = sys.argv[3:] or list(JOBS)
sess = new_session("isnet-general-use")
for name in only:
    f, (x0, y0, x1, y1), keep = JOBS[name]
    im = ImageOps.exif_transpose(Image.open(f"{SRC}/{f}")).convert("RGB")
    W, H = im.size
    im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    im.thumbnail((1800, 1800), Image.LANCZOS)
    out = remove(im, session=sess)
    a = np.array(out.split()[3])
    m = a > 110
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        big = sizes.max()
        ok = [i + 1 for i, s in enumerate(sizes) if s >= keep * big]
        a = np.where(np.isin(lab, ok), a, 0).astype(np.uint8)
    out.putalpha(Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.7)))
    bb = Image.fromarray(a).getbbox()
    out = out.crop(bb)
    out.save(f"{DST}/{name}.png")
    print(name, out.size, flush=True)
