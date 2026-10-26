"""Мем «Expanding brain» для поста о вебинаре 02 (Threads)."""
import pathlib
from PIL import Image, ImageDraw
from build_memes_lib import F, wrap, mark
D = pathlib.Path(__file__).parent
im = Image.open(D / "img" / "1jwhww.jpg").convert("RGB").resize((1286, 1803), Image.LANCZOS); d = ImageDraw.Draw(im)
s = 1.5
panels = [(0, 295), (300, 600), (610, 880), (890, 1202)]
texts = ["Плохо сплю — наверное, кофе", "Срываюсь на близких — наверное, работа",
         "Всё сразу — наверное, ретроградный Меркурий", "Спросить гинеколога, может ли это быть перименопауза"]
for (y0, y1), t in zip(panels, texts):
    f = F(800, 52); lines = wrap(d, t, f, 560); lh = 62
    y = (y0 + y1) / 2 * s - len(lines) * lh / 2
    for l in lines:
        w = d.textlength(l, font=f); d.text(((415 * s - w) / 2, y), l, font=f, fill="#14151C"); y += lh
mark(im).save(D / "batch-02" / "10-webinar02-brain.jpg", quality=92); print("ok")
