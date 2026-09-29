"""Stabilise a cut-out walk on the walker: same scale, feet on one line, torso
centred. Then measure how fast the planted foot slides backwards relative to
the body — that is the forward speed the clip must be moved at so the foot
stays put on the ground."""
import glob, os, sys, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out, disp_h, canvas_ratio = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
os.makedirs(out, exist_ok=True)
frames = sorted(glob.glob(f"{src}/*.png"))
data = []
for p in frames:
    im = Image.open(p).convert("RGBA")
    a = np.array(im.split()[3])
    m = a > 175
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1)); m = lab == int(np.argmax(sizes)) + 1
    m = ndimage.binary_fill_holes(m)
    ys, xs = np.nonzero(m)
    top, feet = ys.min(), ys.max()
    h = feet - top
    band = (ys < top + 0.45 * h)
    cx = xs[band].mean()
    data.append((im, m, top, feet, cx))

hs = np.array([d[3] - d[2] for d in data]); H = float(np.median(hs))
Hc = int(round(H * 1.04)); Wc = int(round(Hc * canvas_ratio))
foot_x = []
for i, (im, m, top, feet, cx) in enumerate(data):
    alpha = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    im.putalpha(alpha)
    canvas = Image.new("RGBA", (Wc, Hc), (0, 0, 0, 0))
    ox = int(round(Wc / 2 - cx)); oy = int(round(Hc - 2 - feet))
    canvas.paste(im, (ox, oy), im)
    canvas.save(f"{out}/{i+1:04d}.png")
    # foot blobs: bottom 4% of the body, in canvas x
    rows = m[int(feet - 0.04 * H): feet + 1]
    l2, n2 = ndimage.label(rows)
    blobs = [float(np.nonzero(l2 == k)[1].mean() + ox) for k in range(1, n2 + 1) if (l2 == k).sum() > 30]
    foot_x.append(blobs)

# planted foot drifts backwards (to the left) relative to the torso
vel = []
for a, b in zip(foot_x, foot_x[1:]):
    for x in b:
        if a:
            d = x - min(a, key=lambda p: abs(p - x))
            if -40 < d < 0:
                vel.append(-d)
v = float(np.median(vel)) if vel else 0.0
scale = disp_h / Hc
print(json.dumps({"frames": len(data), "median_h": H, "canvas": [Wc, Hc], "foot_px_per_frame": v,
                  "speed_at_display": v * scale, "canvas_w_at_display": Wc * scale}))
