"""Применяет обрезку картинок из PowerPoint (crop_*) -> img/<имя>-crop.png. В оригинале эти картинки показаны обрезанными."""
import json, pathlib
from pptx import Presentation
from PIL import Image
D = pathlib.Path(__file__).parent
src = {s['n']: s for s in json.load(open(D / 'src.json'))}
prs = Presentation(D / 'source.pptx')
for n, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        c = [getattr(sh, a, 0) for a in ('crop_left', 'crop_top', 'crop_right', 'crop_bottom')] if sh.shape_type == 13 else [0]
        if not any(abs(x) > 1e-3 for x in c):
            continue
        it = next(i for i in src[n]['items'] if i.get('name') == sh.name)
        im = Image.open(D / 'img' / it['file'])
        w, h = im.size
        l, t, r, b = c
        out = D / 'img' / (it['file'].rsplit('.', 1)[0] + '-crop.png')
        im.crop((round(w * l), round(h * t), round(w * (1 - r)), round(h * (1 - b)))).save(out)
        print(out.name, im.size, '->', Image.open(out).size)
