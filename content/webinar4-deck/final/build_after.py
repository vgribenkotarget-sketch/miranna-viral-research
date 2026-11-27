"""Версия презентации вебинара 04 (Полина Шило, 26.11) для письма с записью: финальный PPTX спикера
без скрытых слайдов (visible.pdf, 68 стр.) + в конце слайд «О Miranna» с кликабельными QR.
python3.13 links.py && node render.mjs && python3.13 build_after.py"""
import pymupdf
from links import LINKS

about = pymupdf.open("about.pdf")
deck = pymupdf.open("visible.pdf")
out = pymupdf.open()
out.insert_pdf(deck)
r = deck[0].rect
page = out.new_page(width=r.width, height=r.height)
page.show_pdf_page(page.rect, about, 0)
k = r.width / 1920
for x0, key in ((122, "app"), (715, "club"), (1307, "cold")):
    page.insert_link({"kind": pymupdf.LINK_URI, "uri": LINKS[key],
                      "from": pymupdf.Rect(x0 * k, 780 * k, (x0 + 500) * k, 990 * k)})
out.set_metadata({"title": "Как обследоваться, если ничего не болит — Полина Шило × Miranna"})
out.save("miranna-skrining-shilo-final.pdf", garbage=4, deflate=True)
print(out.page_count)
