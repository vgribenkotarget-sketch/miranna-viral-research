"""Lamp prop: the stock shot crops the shade on the right, so take the left
half (shade traced as a polygon, vase from rembg) and mirror it."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
from rembg import new_session, remove
K = 2  # work at 2x the 1/4-scale grid used to trace the shade
im = Image.open("stock/x/default/pexels-minan1398-1638503.jpg"); W, H = im.size
im = im.crop((int(0.45 * W), 0, W, int(0.75 * H))).resize((585 * K, 531 * K), Image.LANCZOS)
cx = 328 * K
vase = np.array(remove(im, session=new_session("u2net")).split()[3]) > 128
vase[: 212 * K] = False; vase[478 * K:] = False
m = Image.fromarray((vase * 255).astype(np.uint8))
d = ImageDraw.Draw(m)
# shade: flat top, slanted side, pleated zig-zag hem
hem = [(62 * K, 204 * K)]
for i, x in enumerate(range(62, 329, 18)):
    hem.append((x * K, (214 if i % 2 else 200) * K))
d.polygon([(154 * K, 0), (cx + 2, 0), (cx + 2, 214 * K)] + hem[::-1], fill=255)
a = np.array(m); a[:, cx:] = 0
left = im.copy(); left.putalpha(Image.fromarray(a))
half = left.crop((0, 0, cx, 478 * K))
out = Image.new("RGBA", (cx * 2, 478 * K), (0, 0, 0, 0))
out.paste(half, (0, 0)); out.paste(ImageOps.mirror(half), (cx, 0))
alpha = out.split()[3].filter(ImageFilter.GaussianBlur(1.2)); out.putalpha(alpha)
out = out.crop(alpha.getbbox()); out.thumbnail((800, 800), Image.LANCZOS)
out.save("artist-reel/public/autumn/props/lamp.png"); print(out.size)
