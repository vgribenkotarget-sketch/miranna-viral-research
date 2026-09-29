"""Final prop PNGs for the autumn carousel: resized cut-outs plus textured shapes
(puddle, spilled seeds, leaf-litter ground strip) masked out of the stock photos."""
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
from scipy import ndimage
SRC = "stock/x/default"; CUT = "stock/cut"; OUT = "artist-reel/public/autumn/props"
import os; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

def fit(im, m):
    im = im.copy(); im.thumbnail((m, m), Image.LANCZOS); return im

for n, m in [("bench", 900), ("soup", 700), ("pigeon", 600), ("sandwich", 700)]:
    fit(Image.open(f"{CUT}/{n}.png"), m).save(f"{OUT}/{n}.png")
for k in range(1, 6):
    fit(Image.open(f"{CUT}/leaf{k}.png"), 220).save(f"{OUT}/leaf{k}.png")

# lamp: see lamp.py (the stock shot crops the shade, so it is mirrored)

def blob(w, h, rough, seed):
    """Irregular flat ellipse mask (a patch lying on the ground)."""
    r = np.random.default_rng(seed)
    t = np.linspace(0, 2 * np.pi, 180, endpoint=False)
    rad = 1 + sum(r.uniform(0.02, rough) * np.sin(k * t + r.uniform(0, 6)) for k in range(2, 7))
    pts = [(w / 2 + np.cos(a) * rr * w * 0.46, h / 2 + np.sin(a) * rr * h * 0.44) for a, rr in zip(t, rad)]
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(2))

def texture(f, w, h, box=None):
    im = ImageOps.exif_transpose(Image.open(f"{SRC}/{f}")).convert("RGB")
    if box: W, H = im.size; im = im.crop((int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)))
    return ImageOps.fit(im, (w, h), Image.LANCZOS)

# puddle: leaves floating in water, squashed into a flat pool
p = texture("pexels-ryutaro-6249546.jpg", 520, 110, (0, 0.3, 1, 0.75)); p.putalpha(blob(520, 110, 0.10, 3)); p.save(f"{OUT}/puddle.png")
# seeds spilled on the ground
s = texture("pexels-enginakyurt-10111742.jpg", 300, 70, (0.2, 0.3, 0.6, 0.55)); s.putalpha(blob(300, 70, 0.16, 5)); s.save(f"{OUT}/seeds.png")
# leaf-litter ground strip for the whole panorama, ragged top edge
G_W, G_H = 7560, 150
tile = texture("pexels-seda-nur-korkmaz-325097232-14516673.jpg", 1260, G_H, (0, 0.2, 1, 0.5))
g = Image.new("RGB", (G_W, G_H))
for i in range(6):
    g.paste(tile if i % 2 == 0 else ImageOps.mirror(tile), (i * 1260, 0))
x = np.arange(G_W); top = 34 + 10 * np.sin(x / 57) + 8 * np.sin(x / 23 + 1) + rng.normal(0, 3, G_W)
mask = (np.arange(G_H)[:, None] > top[None, :]).astype(np.uint8) * 255
g.putalpha(Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.2))); g.save(f"{OUT}/ground.png")
print(sorted(os.listdir(OUT)))

# --- second pass -----------------------------------------------------------
from PIL import ImageEnhance
# TV without the stone plinth, a little brighter so it isn't a dark block
tv = Image.open(f"{CUT}/tv.png"); W, H = tv.size
tv = tv.crop((int(0.13 * W), 0, W, int(0.655 * H)))
rgb = ImageEnhance.Brightness(tv.convert("RGB")).enhance(1.3); rgb.putalpha(tv.split()[3])
rgb = rgb.crop(tv.split()[3].getbbox()); fit(rgb, 800).save(f"{OUT}/tv.png")
# seeds: a scatter, not a slab — clumps cut by low-frequency noise
sw, sh = 320, 90
s = texture("pexels-enginakyurt-10111742.jpg", sw, sh, (0.25, 0.3, 0.55, 0.45))
s = ImageEnhance.Brightness(s).enhance(1.15)
noise = ndimage.gaussian_filter(rng.random((sh, sw)), 5); noise = (noise - noise.min()) / (noise.max() - noise.min())
fall = np.array(blob(sw, sh, 0.2, 9)) / 255.0
a = np.clip((noise * fall * 1.9 - 0.55) * 6, 0, 1) * 255
s.putalpha(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))); s.save(f"{OUT}/seeds.png")

# story ground: 1080 wide leaf-litter band with a ragged top (one crop, no tiling — mirrored tiles read as a kaleidoscope)
t = texture("pexels-seda-nur-korkmaz-325097232-14516673.jpg", 1080, 440, (0, 0.3, 1, 0.72))
x = np.arange(1080); top = 30 + 8 * np.sin(x / 47) + 6 * np.sin(x / 19 + 1) + rng.normal(0, 2.5, 1080)
mask = (np.arange(440)[:, None] > top[None, :]).astype(np.uint8) * 255
t.putalpha(Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.2))); t.save(f"{OUT}/ground_story.png")
