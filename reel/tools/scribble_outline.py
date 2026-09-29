"""Hand-drawn marker outline around each walk frame.

For every cut-out frame: close the gap between the legs, grow the mask,
trace its outline, then redraw it as a wobbly marker line that overshoots
its start (the way a quick hand outline does). The wobble is re-seeded
every 3 frames, so the line "boils" like drawn animation instead of
crawling. Output frames are padded by PAD px on every side.
"""
import sys, glob, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from skimage import measure, morphology

src, dst = sys.argv[1], sys.argv[2]
COLOR = tuple(int(sys.argv[3][i:i + 2], 16) for i in (1, 3, 5)) if len(sys.argv) > 3 else (233, 138, 59)
PAD, GROW, WIDTH, SS = 70, 26, 9, 2
os.makedirs(dst, exist_ok=True)

paths = sorted(glob.glob(f"{src}/*.png"))
masks = [np.array(Image.open(p))[..., 3] > 128 for p in paths]
H, W = masks[0].shape
disk = morphology.disk(30)

def smooth_mask(i):
    # average with neighbours so a swinging hand doesn't make the line jump
    lo, hi = max(0, i - 2), min(len(masks), i + 3)
    m = np.mean([masks[k] for k in range(lo, hi)], axis=0) > 0.4
    m = np.pad(m, PAD)
    m = ndimage.binary_closing(m, structure=disk, iterations=1)
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_dilation(m, structure=morphology.disk(GROW))
    return ndimage.gaussian_filter(m.astype(float), 9)

def resample(c, step):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    t = np.arange(0, d[-1], step)
    return np.c_[np.interp(t, d, c[:, 0]), np.interp(t, d, c[:, 1])]

for i, p in enumerate(paths):
    f = smooth_mask(i)
    cs = measure.find_contours(f, 0.5)
    c = max(cs, key=len)
    c = resample(c, 34)                              # coarse = hand-drawn, not traced
    rng = np.random.default_rng(1000 + i // 3)
    n = len(c)
    # low-frequency wobble along the normal
    k = np.arange(n)
    wob = sum(rng.uniform(4, 9) * np.sin(2 * np.pi * (k * rng.integers(2, 7) / n) + rng.uniform(0, 6)) for _ in range(3)) / 2
    wob += rng.normal(0, 2.2, n)
    tang = np.roll(c, -1, 0) - np.roll(c, 1, 0)
    nrm = np.c_[-tang[:, 1], tang[:, 0]] / (np.linalg.norm(tang, axis=1)[:, None] + 1e-6)
    c = c + nrm * wob[:, None]
    # start at the top-left and go 1.08 turns so the ends overlap, like a real outline
    start = int(np.argmin(c[:, 0] + c[:, 1] * 0.3))
    c = np.roll(c, -start, 0)
    extra = int(n * 0.08)
    pts = np.r_[c, c[:extra] + rng.normal(0, 6, (extra, 2)) + np.array([8, 10])]
    # smooth polyline (Catmull-Rom-ish via upsampling + gaussian)
    up = np.repeat(pts, 6, axis=0)
    up = np.c_[ndimage.gaussian_filter1d(up[:, 0], 5, mode="nearest"), ndimage.gaussian_filter1d(up[:, 1], 5, mode="nearest")]
    im = Image.new("RGBA", ((W + 2 * PAD) * SS, (H + 2 * PAD) * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    xy = [(x * SS, y * SS) for y, x in up]
    # marker: pressure varies a little along the stroke
    for j in range(len(xy) - 1):
        w = WIDTH * SS * (0.85 + 0.25 * np.sin(j / 37 + i // 3))
        dr.line([xy[j], xy[j + 1]], fill=COLOR + (255,), width=int(w))
        dr.ellipse([xy[j][0] - w / 2, xy[j][1] - w / 2, xy[j][0] + w / 2, xy[j][1] + w / 2], fill=COLOR + (255,))
    im = im.resize((W + 2 * PAD, H + 2 * PAD), Image.LANCZOS)
    im.save(f"{dst}/{os.path.basename(p)}")
print("done", len(paths), W, H, PAD)
