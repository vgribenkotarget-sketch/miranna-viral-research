"""Версия презентации для рассылки после вебинара: обложка, слайд «О Miranna», дальше весь вебинар."""
import pymupdf

deck = pymupdf.open("../miranna-webinar.pdf")
about = pymupdf.open("about.pdf")
out = pymupdf.open()
out.insert_pdf(deck, from_page=0, to_page=0)
r = deck[0].rect
page = out.new_page(width=r.width, height=r.height)
page.show_pdf_page(page.rect, about, 0)
# QR-коды на слайде 2 ещё и кликабельные (координаты карточек в макете 1920×1080)
from links import LINKS
k = r.width / 1920
for x0, key in ((122, "app"), (715, "club"), (1307, "cold")):
    page.insert_link({"kind": pymupdf.LINK_URI, "uri": LINKS[key],
                      "from": pymupdf.Rect(x0 * k, 780 * k, (x0 + 500) * k, 990 * k)})
out.insert_pdf(deck, from_page=1)
out.set_metadata({"title": "Почему вес встал? — Евгения Соколова × Miranna"})
out.save("miranna-webinar-sokolova.pdf", garbage=4, deflate=True)
print(out.page_count)
