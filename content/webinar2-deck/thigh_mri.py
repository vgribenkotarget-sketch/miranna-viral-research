"""Слайд 15: МРТ бедра женщин 21 и 71 года (Yoshiko et al., BMC Med Imaging 2017, Fig. 1a/1b, CC BY 4.0)
-> img/thigh-21.png, img/thigh-71.png. Буквы панелей (a, b) закрашены, увеличение ×3.
Источник: https://doi.org/10.1186/s12880-017-0185-9"""
import pathlib
from PIL import Image, ImageDraw, ImageFilter
D = pathlib.Path(__file__).parent
im = Image.open(D / 'img/yoshiko2017-fig1.png').convert('L')
for name, box in (('thigh-71', (3, 0, 232, 233)), ('thigh-21', (240, 0, 471, 233))):
    p = im.crop(box)
    ImageDraw.Draw(p).rectangle((0, 0, 32, 32), fill=0)          # буква панели
    p = p.resize((p.width * 3, p.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    p.save(D / f'img/{name}.png')
print('ok')
