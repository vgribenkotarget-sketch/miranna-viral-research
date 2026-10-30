"""Версия презентации вебинара 02 для рассылки: весь вебинар + в конце слайд «О Miranna» (как в вебинаре 01).
python3.13 links.py && node render.mjs && python3.13 build_after.py"""
import pymupdf
from links import LINKS

deck = pymupdf.open("../miranna-perimenopause-metalnikova.pdf")
about = pymupdf.open("about.pdf")
out = pymupdf.open()
out.insert_pdf(deck)
r = deck[0].rect
page = out.new_page(width=r.width, height=r.height)
page.show_pdf_page(page.rect, about, 0)
# QR-коды кликабельные (координаты карточек в макете 1920×1080)
k = r.width / 1920
for x0, key in ((122, "app"), (715, "club"), (1307, "cold")):
    page.insert_link({"kind": pymupdf.LINK_URI, "uri": LINKS[key],
                      "from": pymupdf.Rect(x0 * k, 780 * k, (x0 + 500) * k, 990 * k)})
out.set_metadata({"title": "Перименопауза: что стоит знать уже в 35 — Валерия Метальникова × Miranna"})
out.save("miranna-perimenopause-metalnikova-final.pdf", garbage=4, deflate=True)
print(out.page_count)
