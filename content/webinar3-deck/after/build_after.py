"""Версия презентации вебинара 03 для рассылки: весь вебинар + в конце слайд «О Miranna» (как в вебинарах 01 и 02).
python3.13 links.py && node render.mjs && python3.13 build_after.py"""
import pymupdf
from links import LINKS

about = pymupdf.open("about.pdf")
for src, dst in (("../miranna-zhelanie-prytkova.pdf", "miranna-zhelanie-prytkova-final.pdf"),
                 ("../miranna-zhelanie-prytkova-bez-kartinok.pdf", "miranna-zhelanie-prytkova-bez-kartinok-final.pdf")):
    deck = pymupdf.open(src)
    out = pymupdf.open()
    out.insert_pdf(deck)
    r = deck[0].rect
    page = out.new_page(width=r.width, height=r.height)
    page.show_pdf_page(page.rect, about, 0)
    k = r.width / 1920   # QR-коды кликабельные (координаты карточек в макете 1920×1080)
    for x0, key in ((122, "app"), (715, "club"), (1307, "cold")):
        page.insert_link({"kind": pymupdf.LINK_URI, "uri": LINKS[key],
                          "from": pymupdf.Rect(x0 * k, 780 * k, (x0 + 500) * k, 990 * k)})
    out.set_metadata({"title": "Я тебя люблю, но секса не хочу — Ангелина Прыткова × Miranna"})
    out.save(dst, garbage=4, deflate=True)
    print(dst, out.page_count)
