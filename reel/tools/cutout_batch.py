"""Background-remove an image sequence with one model load for the whole run."""
import os, sys, glob
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from rembg import new_session, remove

src_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
session = new_session("u2net_human_seg")

frames = sorted(glob.glob(f"{src_dir}/*.png"))
for i, path in enumerate(frames):
    name = os.path.basename(path)
    dst = f"{out_dir}/{name}"
    if os.path.exists(dst):
        continue
    im = remove(Image.open(path).convert("RGB"), session=session)
    a = np.array(im.split()[3])
    mask = a > 130
    lab, n = ndimage.label(mask)
    if n > 1:                                   # drop stray specks
        sizes = ndimage.sum(mask, lab, range(1, n + 1))
        a = np.where(lab == int(np.argmax(sizes)) + 1, a, 0).astype(np.uint8)
    alpha = Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.8))
    im.putalpha(alpha)
    im.save(dst)
    if i % 100 == 0:
        print(f"{i}/{len(frames)}", flush=True)
print("done", flush=True)
