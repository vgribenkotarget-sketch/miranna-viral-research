import sys, os
from PIL import Image, ImageFilter, ImageChops

SRC = sys.argv[1]; OUT = sys.argv[2]
STROKE = int(sys.argv[3]) if len(sys.argv) > 3 else 16
COLOR  = sys.argv[4] if len(sys.argv) > 4 else "#FFFFFF"
OUTER  = int(sys.argv[5]) if len(sys.argv) > 5 else 0
OUTER_COLOR = sys.argv[6] if len(sys.argv) > 6 else "#12C2FF"

im = Image.open(SRC).convert("RGBA")
a = im.split()[3]

# clean the matte: blur-threshold kills speckle, keeps the silhouette crisp
a = a.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 140 else 0)
im.putalpha(a)

bbox = a.getbbox()
if bbox:
    pad = STROKE + OUTER + 8
    l, t, r, b = bbox
    l, t = max(0, l - pad), max(0, t - pad)
    r, b = min(im.width, r + pad), min(im.height, b + pad)
    im = im.crop((l, t, r, b)); a = im.split()[3]

def grow(mask, px):
    m = mask
    # MaxFilter kernels must be odd and small; apply repeatedly
    step = 5
    for _ in range(max(1, px // (step // 2))):
        m = m.filter(ImageFilter.MaxFilter(step))
    return m

canvas = Image.new("RGBA", im.size, (0, 0, 0, 0))

if OUTER > 0:
    outer_mask = grow(a, STROKE + OUTER).filter(ImageFilter.GaussianBlur(0.8)).point(lambda v: 255 if v > 100 else 0)
    layer = Image.new("RGBA", im.size, OUTER_COLOR)
    layer.putalpha(outer_mask)
    canvas = Image.alpha_composite(canvas, layer)

stroke_mask = grow(a, STROKE).filter(ImageFilter.GaussianBlur(0.8)).point(lambda v: 255 if v > 100 else 0)
layer = Image.new("RGBA", im.size, COLOR)
layer.putalpha(stroke_mask)
canvas = Image.alpha_composite(canvas, layer)
canvas = Image.alpha_composite(canvas, im)

canvas.save(OUT)
print(f"{os.path.basename(OUT)} {canvas.size}")
