"""Версия для показа: каждый слайд — картинка из PDF (выглядит одинаково везде, шрифты не нужны),
заметки спикера перенесены из исходника без изменений.
Запуск: python3 build_show.py miranna-webinar.pdf source.pptx miranna-webinar-show.pptx"""
import io
import sys

import pymupdf
from pptx import Presentation
from pptx.util import Emu

PDF, SRC, OUT = sys.argv[1:4]
src = Presentation(SRC)
doc = pymupdf.open(PDF)
assert doc.page_count == len(src.slides)

out = Presentation()
out.slide_width, out.slide_height = src.slide_width, src.slide_height
blank = out.slide_layouts[6]
for page, s in zip(doc, src.slides):
    pix = page.get_pixmap(dpi=144)
    img = io.BytesIO(pix.tobytes("jpg", jpg_quality=88))
    sl = out.slides.add_slide(blank)
    sl.shapes.add_picture(img, 0, 0, out.slide_width, out.slide_height)
    if s.has_notes_slide:
        sl.notes_slide.notes_text_frame.text = s.notes_slide.notes_text_frame.text
out.save(OUT)
print("saved", OUT)
