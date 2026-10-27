"""Слайд 42: из скриншота (img/s42-0.jpg) вырезаются сторис и аватар комментатора -> img/s42-story.png, img/s42-ava.png.
Сам комментарий набран текстом в build.py (символ в символ как на скриншоте)."""
import pathlib
from PIL import Image, ImageDraw
D = pathlib.Path(__file__).parent
im = Image.open(D / 'img/s42-0.jpg').convert('RGB')
im.crop((218, 33, 458, 471)).save(D / 'img/s42-story.png')
a = im.crop((48, 966, 130, 1048)).resize((164, 164), Image.LANCZOS)
m = Image.new('L', a.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 163, 163), fill=255)
a.putalpha(m); a.save(D / 'img/s42-ava.png')
