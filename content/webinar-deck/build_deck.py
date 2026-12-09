"""Презентация Евгении Соколовой «Почему вес встал?» в дизайне Miranna.

Слайды пересобираются на сетке Miranna (фон, карточки, плашки, шрифты Golos Text /
Unbounded / JetBrains Mono). Текст, картинки и заметки спикера берутся из source.pptx
как есть: тексты копируются по runs, картинки остаются теми же объектами.
Всё, что добавлено для оформления, называется «mir-…» — так проверка отличает его от текста автора.

Запуск: python3 build_deck.py source.pptx miranna-webinar.pptx
"""
import copy
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

SRC, OUT = sys.argv[1], sys.argv[2]

INK, SUB, MUTED = "14151C", "545766", "8A8EA0"
BLUE, BLUE_D, PALE, PERI, PINK, LIME = "3D6AE8", "2D55CF", "D6E2FC", "9BAEE5", "FDB8F6", "D4FF3A"
BG, CARD, LINE, SOFT = "F5F7FD", "FFFFFF", "E3E5EE", "EEF3FF"
GOLOS, UNB, MONO = "Golos Text", "Unbounded", "JetBrains Mono"
W, H = 13.333, 7.5
X0, XR = 0.6, 12.73          # поля слева/справа
CW = XR - X0

prs = Presentation(SRC)
I = Inches


def rgb(h):
    return RGBColor.from_string(h)


# ---------------------------------------------------------------- чтение исходника
BR = "\n"   # маркер переноса строки внутри абзаца (a:br у автора)


def runs_of(par):
    out = []
    for el in par._p:
        if el.tag == qn("a:r"):
            rpr = el.find(qn("a:rPr"))
            b = rpr is not None and rpr.get("b") == "1"
            it = rpr is not None and rpr.get("i") == "1"
            out.append((el.findtext(qn("a:t")) or "", b, it))
        elif el.tag == qn("a:br"):
            out.append((BR, False, False))
    return out


def paras(shape):
    """Абзацы шейпа: список списков (text, bold, italic). Пустые абзацы пропускаются."""
    res = []
    for p in shape.text_frame.paragraphs:
        rr = runs_of(p)
        if "".join(t for t, *_ in rr).strip():
            res.append(rr)
    return res


def find(slide, name):
    for sh in slide.shapes:
        if sh.name == name:
            return sh
    raise KeyError(name)


def P(slide, name):
    return paras(find(slide, name))


def remove(shape):
    el = shape._element
    el.getparent().remove(el)


# ---------------------------------------------------------------- рисование
def _nostyle(sh):
    st = sh._element.find(qn("p:style"))
    if st is not None:
        sh._element.remove(st)


def box(slide, x, y, w, h, fill=CARD, line=None, radius=0.12, name="mir-card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, rot=0):
    sh = slide.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    _nostyle(sh)
    sh.name = name
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.5, radius / max(min(w, h), 0.01))
    if rot:
        sh.rotation = rot
    return sh


def text(slide, x, y, w, h, pars, size=14, color=INK, font=GOLOS, bold=None, italic=None,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.15, after=0, bullet=None,
         name="txt", spc=None, run_colors=None, bold_color=None):
    """pars — абзацы из исходника (runs). bold=None — жирность как у автора."""
    tb = slide.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if anchor == MSO_ANCHOR.MIDDLE:
        spacing = min(spacing, 1.05)
    for i, pr in enumerate(pars):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        if after:
            p.space_after = Pt(after)
        if bullet:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(0.28))))
            pPr.set("indent", str(-int(Inches(0.28))))
            bc = pPr.makeelement(qn("a:buClr"), {})
            sc = bc.makeelement(qn("a:srgbClr"), {"val": bullet})
            bc.append(sc)
            pPr.append(bc)
            bf = pPr.makeelement(qn("a:buFont"), {"typeface": "Arial"})
            pPr.append(bf)
            bu = pPr.makeelement(qn("a:buChar"), {"char": "■"})
            pPr.append(bu)
        for j, (t, b, it) in enumerate(pr):
            if t == BR:
                p.add_line_break()
                continue
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = font
            f.size = Pt(size)
            f.bold = b if bold is None else bold
            f.italic = it if italic is None else italic
            c = color
            if run_colors and j in run_colors:
                c = run_colors[j]
            elif bold_color and f.bold:
                c = bold_color
            f.color.rgb = rgb(c)
            if spc:
                r._r.get_or_add_rPr().set("spc", str(spc))
            if any(0xF000 <= ord(ch) <= 0xF0FF for ch in t):  # символ из шрифта Symbol, как у автора
                f.name = "Symbol"
                rp = r._r.get_or_add_rPr()
                rp.append(rp.makeelement(qn("a:sym"), {"typeface": "Symbol"}))
    return tb


def deco_text(slide, x, y, w, h, s, **kw):
    kw.setdefault("name", "mir-deco")
    return text(slide, x, y, w, h, [[(s, False, False)]], **kw)


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(color)


LOGO = "logo.png"


def chrome(slide, n, dark=False):
    slide.shapes.add_picture(LOGO, I(12.33), I(0.36), I(0.4), I(0.4)).name = "mir-logo"
    deco_text(slide, 11.73, 7.0, 1.0, 0.25, f"{n:02d}", size=9, font=MONO,
              color=("6B6F80" if dark else "A3A8BA"), align=PP_ALIGN.RIGHT)


def kicker(slide, pars, y=0.5, color=BLUE, x=X0, w=10.5):
    return text(slide, x, y, w, 0.3, pars, size=11, font=MONO, color=color, bold=False, spc=200, name="kicker")


def title(slide, pars, y=0.85, size=30, color=INK, x=X0, w=11.3, h=1.1, accent=None):
    return text(slide, x, y, w, h, pars, size=size, color=color, bold=True, spacing=1.0, name="title",
                run_colors=accent)


def source(slide, pars, x=X0, y=6.95, w=10.6, color=MUTED, align=PP_ALIGN.LEFT, size=9):
    return text(slide, x, y, w, 0.35, pars, size=size, color=color, spacing=1.05, name="source", align=align)


def fit(pic, x, y, w, h, align="c"):
    """Вписать картинку в рамку с сохранением пропорций."""
    ar = pic.width / pic.height
    if w / h > ar:
        nh, nw = h, h * ar
    else:
        nw, nh = w, w / ar
    nx = x + (w - nw) / 2 if align == "c" else x
    pic.left, pic.top, pic.width, pic.height = I(nx), I(y + (h - nh) / 2), I(nw), I(nh)
    return nx, y + (h - nh) / 2, nw, nh


def framed(slide, pic, x, y, w, h, pad=0.14):
    """Картинка в белой карточке."""
    nx, ny, nw, nh = fit(pic, x + pad, y + pad, w - 2 * pad, h - 2 * pad)
    card = box(slide, nx - pad, ny - pad, nw + 2 * pad, nh + 2 * pad, CARD, LINE, 0.14, "mir-frame")
    to_back(slide, card)
    return nx, ny, nw, nh


def to_back(slide, shape):
    tree = slide.shapes._spTree
    el = shape._element
    tree.remove(el)
    tree.insert(2, el)


def to_front(slide, shape):
    tree = slide.shapes._spTree
    el = shape._element
    tree.remove(el)
    tree.append(el)


def geom(sh):
    return sh.left / 914400, sh.top / 914400, sh.width / 914400, sh.height / 914400


def follow(overlays, old, new):
    """Перенести наложенные на картинку подписи вместе с картинкой."""
    ox, oy, ow, oh = old
    nx, ny, nw, nh = new
    sx, sy = nw / ow, nh / oh
    for sh in overlays:
        x, y, w, h = geom(sh)
        sh.left, sh.top = I(nx + (x - ox) * sx), I(ny + (y - oy) * sy)
        sh.width, sh.height = I(w * sx), I(h * sy)


def tiles(slide, spec):
    for x, y, s, c, rot in spec:
        box(slide, x, y, s, s, c, None, s * 0.28, "mir-tile", rot=rot)


def clear(slide, keep=()):
    """Удалить всё, кроме картинок из keep (по имени). Тексты предварительно уже прочитаны."""
    for sh in list(slide.shapes):
        if sh.name not in keep:
            remove(sh)


def table(slide, src, x, y, w, col_w, size=12, head_fill=INK, hl_last=False, row_h=0.5):
    rows = [[paras_cell(c) for c in r.cells] for r in src.table.rows]
    nr, nc = len(rows), len(rows[0])
    gf = slide.shapes.add_table(nr, nc, I(x), I(y), I(w), I(row_h * nr))
    gf.name = "table"
    t = gf.table
    tblPr = t._tbl.tblPr
    for k in ("firstRow", "bandRow"):
        tblPr.set(k, "0")
    st = tblPr.find(qn("a:tableStyleId"))
    if st is not None:
        st.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
    for j, cw in enumerate(col_w):
        t.columns[j].width = I(cw)
    for i, r in enumerate(rows):
        t.rows[i].height = I(row_h)
        for j, cell_pars in enumerate(r):
            c = t.cell(i, j)
            head = i == 0
            last = hl_last and i == nr - 1
            fill = head_fill if head else (BLUE if last else (CARD if i % 2 else SOFT))
            c.fill.solid()
            c.fill.fore_color.rgb = rgb(fill)
            c.margin_left = c.margin_right = I(0.16)
            c.margin_top = c.margin_bottom = I(0.09)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame
            tf.word_wrap = True
            for k, pr in enumerate(cell_pars or [[("", False, False)]]):
                p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                for (tx, b, it) in pr:
                    if tx == BR:
                        p.add_line_break()
                        continue
                    rr = p.add_run()
                    rr.text = tx
                    rr.font.name = MONO if head else GOLOS
                    rr.font.size = Pt(size - 2 if head else size)
                    rr.font.bold = True if (j == 0 and not head) else (b if not head else False)
                    rr.font.color.rgb = rgb("FFFFFF" if (head or last) else (INK if j == 0 else "2A2C38"))
    return gf


def paras_cell(cell):
    res = []
    for p in cell.text_frame.paragraphs:
        rr = runs_of(p)
        if "".join(t for t, *_ in rr).strip():
            res.append(rr)
    return res


slides = list(prs.slides)


def S(n):
    return slides[n - 1]


# ======================================================== сборка по слайдам
def figure_slide(n, title_name, pics, sources=(), overlays=(), extra=None, title_size=28):
    """Слайд с научной иллюстрацией: заголовок, картинки в карточках, источники внизу."""
    s = S(n)
    tp = P(s, title_name) if title_name else None
    src = [P(s, nm) for nm in sources]
    pic_objs = [find(s, nm) for nm in pics]
    ov = {k: [find(s, nm) for nm in v] for k, v in dict(overlays).items()}
    old = {nm: geom(find(s, nm)) for nm in pics}
    keep = set(pics) | {nm for v in dict(overlays).values() for nm in v}
    clear(s, keep)
    set_bg(s, BG)
    top = 0.5
    if tp:
        title(s, tp, y=0.5, size=title_size, w=11.2, h=0.9)
        top = 1.55 if len("".join(t for t, *_ in tp[0])) < 58 else 1.95
    bottom = 6.75
    if extra:
        top, bottom = extra(s, top, bottom, pic_objs) or (top, bottom)
    # раскладка картинок в ряд: ширина пропорциональна их пропорциям при общей высоте
    gap = 0.3
    ars = [p.width / p.height for p in pic_objs]
    avail_w = CW - gap * (len(pic_objs) - 1)
    hgt = min(bottom - top, avail_w / sum(ars))
    total = sum(a * hgt for a in ars) + gap * (len(pic_objs) - 1)
    x = X0 + (CW - total) / 2
    for p, a in zip(pic_objs, ars):
        new = framed(s, p, x, top + (bottom - top - hgt) / 2, a * hgt, hgt)
        if p.name in ov:
            follow(ov[p.name], old[p.name], new)
            for o in ov[p.name]:
                to_front(s, o)
        x += a * hgt + gap
    for i, sp in enumerate(src):
        source(s, sp, x=X0 + i * 5.6, w=5.4 if len(src) > 1 else 10.6)
    chrome(s, n)


# 1 — обложка
s = S(1)
k, t1, sub, nm, role = P(s, "Text 1"), P(s, "Text 2"), P(s, "Text 3"), P(s, "Text 4"), P(s, "Text 5")
clear(s)
set_bg(s, INK)
tiles(s, [(8.15, 1.0, 0.85, LIME, 12), (12.05, 0.55, 0.5, PINK, -10), (8.45, 6.25, 0.55, BLUE, 18)])
pic = s.shapes.add_picture("sokolova-src.png", I(9.0), I(1.15), I(3.75), I(6.35))
pic.name = "mir-photo"
side = (1 - 3.75 / 6.35) / 2          # фото квадратное — срезаем бока под пропорции капсулы
pic.crop_left = pic.crop_right = side
geo = pic._element.spPr.find(qn("a:prstGeom"))
geo.set("prst", "roundRect")
geo.find(qn("a:avLst")).append(geo.makeelement(qn("a:gd"), {"name": "adj", "fmla": "val 50000"}))
kicker(s, k, y=0.9, color=LIME)
title(s, t1, y=2.05, size=64, color="FFFFFF", w=8.0, h=2.0, accent={2: LIME, 3: LIME, 4: LIME, 5: LIME})
text(s, X0, 4.25, 7.4, 0.9, sub, size=20, color="C9CCDA", spacing=1.25, name="subtitle")
text(s, X0, 5.75, 7.6, 0.4, nm, size=18, color="FFFFFF", bold=True, name="author")
text(s, X0, 6.15, 7.6, 0.6, role, size=12, color="A3A8BA", spacing=1.25, name="author-role")
s.shapes.add_picture(LOGO, I(X0), I(0.36), I(0.4), I(0.4)).name = "mir-logo"
deco_text(s, X0 + 0.55, 0.43, 4, 0.3, "MIRANNA · БИОХАКИНГ-КЛУБ", size=10, font=MONO, color="FFFFFF", spc=250)

# 2 — кто говорит
s = S(2)
k1, nm, bl, k2, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2"), P(s, "Text 3"), P(s, "Text 12")
stats = [(P(s, a), P(s, b)) for a, b in (("Text 5", "Text 6"), ("Text 8", "Text 9"), ("Text 10", "Text 11"))]
clear(s)
set_bg(s, BG)
kicker(s, k1)
title(s, nm, size=34, w=5.8, h=0.7)
box(s, X0, 1.7, 5.9, 5.0, CARD, LINE, 0.18)
text(s, X0 + 0.3, 1.95, 5.3, 4.6, bl, size=11.5, color="2A2C38", spacing=1.1, after=4, bullet=BLUE, name="regalia")
kicker(s, k2, x=6.95, w=5.6)
for i, (num, lab) in enumerate(stats):
    y = 0.95 + i * 1.95
    hl = i == 2
    box(s, 6.95, y, 5.78, 1.75, BLUE if hl else CARD, None if hl else LINE, 0.18)
    text(s, 7.25, y + 0.25, 3.0, 0.8, num, size=34, font=UNB, color=(LIME if hl else BLUE), bold=True, name="stat")
    text(s, 7.25, y + 1.0, 5.2, 0.6, lab, size=13, color=("FFFFFF" if hl else "2A2C38"), spacing=1.15, name="stat-label")
source(s, src)
chrome(s, 2)

# 3 — две картинки без текста
figure_slide(3, None, ["Picture 1026", "Рисунок 1"])

figure_slide(4, "Заголовок 1", ["Объект 4"], ["TextBox 7"])
figure_slide(5, "Название 1", ["Содержимое 3"], ["TextBox 7"],
             overlays={"Содержимое 3": ["Прямоугольник 4", "Прямоугольник 5", "Прямоугольник 6"]})
figure_slide(6, "Заголовок 1", ["Объект 4"], ["TextBox 5"])


# 7 — гипотеза: текст + картинка
s = S(7)
tp, body, src = P(s, "Rectangle 2"), P(s, "Rectangle 3"), P(s, "TextBox 1")
pic = find(s, "Picture 2")
clear(s, {"Picture 2"})
set_bg(s, BG)
title(s, tp, y=0.5, size=28)
box(s, X0, 1.6, 5.4, 4.9, CARD, LINE, 0.18)
text(s, X0 + 0.35, 1.9, 4.7, 4.4, body, size=17, color="2A2C38", spacing=1.3, name="body")
framed(s, pic, 6.3, 1.45, 6.43, 5.3)
source(s, src)
chrome(s, 7)

figure_slide(8, "Заголовок 1", ["Объект 4"], ["TextBox 5"])
figure_slide(9, "Заголовок 1", ["Объект 4"], ["TextBox 6", "TextBox 5"])
figure_slide(10, "Заголовок 1", ["Объект 4"], ["TextBox 5"])
figure_slide(11, "Заголовок 1", ["Объект 4", "Picture 8"], ["TextBox 12"])
figure_slide(12, "Заголовок 1", ["Picture 4"])

# 13 — термостат: 4 карточки
s = S(13)
tp = P(s, "Text 0")
cards = [(P(s, f"Text {a}"), P(s, f"Text {a+1}"), P(s, f"Text {a+2}")) for a in (2, 6, 10, 14)]
note = P(s, "Text 17")
clear(s)
set_bg(s, BG)
title(s, tp, y=0.6, size=34)
cw, gap = (CW - 3 * 0.25) / 4, 0.25
for i, (num, hd, bd) in enumerate(cards):
    x = X0 + i * (cw + gap)
    hl = i == 3
    box(s, x, 1.75, cw, 3.4, INK if hl else CARD, None if hl else LINE, 0.2)
    pill = box(s, x + 0.3, 2.05, 0.75, 0.4, LIME if hl else PALE, None, 0.2, "mir-pill")
    text(s, x + 0.3, 2.05, 0.75, 0.4, num, size=12, font=UNB, color=INK, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, name="num")
    text(s, x + 0.3, 2.7, cw - 0.6, 0.8, hd, size=19, color=("FFFFFF" if hl else INK), bold=True, spacing=1.05, name="head")
    text(s, x + 0.3, 3.55, cw - 0.6, 1.5, bd, size=13, color=("C9CCDA" if hl else SUB), spacing=1.25, name="body")
box(s, X0, 5.5, CW, 0.9, BLUE, None, 0.2)
text(s, X0 + 0.4, 5.5, CW - 0.8, 0.9, note, size=20, color="FFFFFF", bold=True, italic=False, anchor=MSO_ANCHOR.MIDDLE, name="note")
chrome(s, 13)

# 14 — плато
s = S(14)
k, tp = P(s, "Text 0"), P(s, "Text 1")
a1, a2, b1, b2 = P(s, "Text 3"), P(s, "Text 4"), P(s, "Text 6"), P(s, "Text 7")
note, src = P(s, "Text 8"), P(s, "Text 9")
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
cw2 = 5.45
for i, (num, lab) in enumerate(((a1, a2), (b1, b2))):
    x = X0 if i == 0 else XR - cw2
    hl = i == 1
    box(s, x, 2.05, cw2, 2.6, BLUE if hl else CARD, None if hl else LINE, 0.22)
    text(s, x + 0.4, 2.35, cw2 - 0.8, 1.1, num, size=54, font=UNB, color=(LIME if hl else BLUE), bold=True, name="stat")
    text(s, x + 0.4, 3.55, cw2 - 0.8, 0.9, lab, size=15, color=("FFFFFF" if hl else "2A2C38"), spacing=1.2, name="stat-label")
arr = box(s, 6.32, 3.05, 0.7, 0.6, INK, None, 0, "mir-arrow", shape=MSO_SHAPE.RIGHT_ARROW)
box(s, X0, 5.0, CW, 1.0, INK, None, 0.2)
text(s, X0 + 0.4, 5.0, CW - 0.8, 1.0, note, size=18, color="FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE, name="note")
source(s, src)
chrome(s, 14)

# 15 — три причины
s = S(15)
tp = P(s, "Text 0")
items = [(P(s, f"Text {a}"), P(s, f"Text {a+1}"), P(s, f"Text {a+2}")) for a in (1, 4, 7)]
kk, p70, l70, p30, l30, nt, src = (P(s, n) for n in ("Text 11", "Text 14", "Text 15", "Text 16", "Text 17", "Text 18", "Text 19"))
clear(s)
set_bg(s, BG)
title(s, tp, y=0.6, size=30, w=6.9, h=1.3)
for i, (num, hd, bd) in enumerate(items):
    y = 2.2 + i * 1.4
    box(s, X0, y, 6.9, 1.2, CARD, LINE, 0.18)
    box(s, X0 + 0.3, y + 0.3, 0.6, 0.6, LIME, None, 0.3, "mir-dot", shape=MSO_SHAPE.OVAL)
    text(s, X0 + 0.3, y + 0.3, 0.6, 0.6, num, size=16, font=UNB, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="num")
    text(s, X0 + 1.15, y + 0.2, 5.5, 0.4, hd, size=17, bold=True, name="head")
    text(s, X0 + 1.15, y + 0.6, 5.5, 0.5, bd, size=13, color=SUB, name="body")
bx = 7.85
box(s, bx, 0.95, XR - bx, 5.6, INK, None, 0.25)
kicker(s, kk, x=bx + 0.45, y=1.35, color=LIME, w=4.2)
bw = XR - bx - 0.9
box(s, bx + 0.45, 1.95, bw * 0.7, 0.6, BLUE, None, 0.12, "mir-bar")
box(s, bx + 0.45 + bw * 0.7 + 0.06, 1.95, bw * 0.3 - 0.06, 0.6, LIME, None, 0.12, "mir-bar")
text(s, bx + 0.45, 2.85, 2.5, 0.8, p70, size=30, font=UNB, color=BLUE, bold=True, name="stat")
text(s, bx + 0.45, 3.65, 2.4, 0.4, l70, size=13, color="C9CCDA", name="stat-label")
text(s, bx + 2.9, 2.85, 2.0, 0.8, p30, size=30, font=UNB, color=LIME, bold=True, name="stat")
text(s, bx + 2.9, 3.65, 1.9, 0.7, l30, size=13, color="C9CCDA", name="stat-label")
text(s, bx + 0.45, 4.85, bw, 1.2, nt, size=17, color="FFFFFF", bold=True, spacing=1.2, name="note")
source(s, src)
chrome(s, 15)

figure_slide(16, "Заголовок 1", ["Объект 4", "Рисунок 4"], ["TextBox 5"])

# 17 — талия / рост
s = S(17)
k, tp, a, b, big, txt, ex, src = (P(s, n) for n in ("Text 0", "Text 1", "Text 3", "Text 4", "Text 5", "Text 6", "Text 7", "Text 8"))
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
box(s, X0, 2.0, 4.0, 2.6, CARD, LINE, 0.22)
text(s, X0, 2.35, 4.0, 0.6, a, size=24, bold=True, align=PP_ALIGN.CENTER, name="frac")
box(s, X0 + 0.6, 3.27, 2.8, 0.06, INK, None, 0, "mir-line", shape=MSO_SHAPE.RECTANGLE)
text(s, X0, 3.55, 4.0, 0.6, b, size=24, bold=True, align=PP_ALIGN.CENTER, name="frac")
box(s, 4.85, 2.0, 7.88, 2.6, BLUE, None, 0.22)
text(s, 5.25, 2.25, 3.4, 1.4, big, size=60, font=UNB, color=LIME, bold=True, anchor=MSO_ANCHOR.MIDDLE, name="stat")
text(s, 8.7, 2.25, 3.8, 2.1, txt, size=17, color="FFFFFF", spacing=1.25, anchor=MSO_ANCHOR.MIDDLE, name="stat-label", bold_color=LIME)
box(s, X0, 4.9, CW, 1.3, SOFT, None, 0.2)
text(s, X0 + 0.4, 4.9, CW - 0.8, 1.3, ex, size=16, color="2A2C38", spacing=1.3, anchor=MSO_ANCHOR.MIDDLE, name="body")
source(s, src)
chrome(s, 17)


# 18 — окружность талии
def s18_extra(s, top, bottom, pics):
    return 2.1, 6.55


s = S(18)
tp, sub, src = P(s, "Google Shape;385;p10"), P(s, "Google Shape;386;p10"), P(s, "Google Shape;384;p10")
small = find(s, "Google Shape;378;p10")
p1, p2 = find(s, "Рисунок 1"), find(s, "Google Shape;365;p10")
old1 = geom(p1)
clear(s, {"Google Shape;378;p10", "Рисунок 1", "Google Shape;365;p10"})
set_bg(s, BG)
title(s, tp, y=0.5, size=30, h=0.6)
text(s, X0, 1.15, 11, 0.5, sub, size=15, color=SUB, name="subtitle")
n1 = framed(s, p1, X0, 1.85, 5.6, 4.75)
follow([small], old1, n1)
to_front(s, small)
framed(s, p2, 6.4, 1.85, 6.33, 4.75)
source(s, src, w=11.4, size=8)
chrome(s, 18)

# 19 — дебаты
s = S(19)
k, tp, h1, b1, h2, b2, nt, src = (P(s, n) for n in ("Text 0", "Text 1", "Text 4", "Text 5", "Text 8", "Text 9", "Text 10", "Text 11"))
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=34)
for i, (hd, bd) in enumerate(((h1, b1), (h2, b2))):
    x = X0 + i * (CW / 2 + 0.15)
    w2 = CW / 2 - 0.15
    box(s, x, 2.05, w2, 2.55, CARD, LINE, 0.22)
    box(s, x + 0.35, 2.35, 3.0, 0.45, PALE if i == 0 else PINK, None, 0.22, "mir-pill")
    text(s, x + 0.35, 2.35, 3.0, 0.45, hd, size=14, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="head")
    text(s, x + 0.35, 3.05, w2 - 0.7, 1.4, bd, size=15, color="2A2C38", spacing=1.3, name="body")
box(s, X0, 4.9, CW, 1.3, INK, None, 0.22)
text(s, X0 + 0.45, 4.9, CW - 0.9, 1.3, nt, size=20, color="FFFFFF", bold=True, italic=False, anchor=MSO_ANCHOR.MIDDLE, name="note")
source(s, src)
chrome(s, 19)

figure_slide(20, "Заголовок 1", ["Объект 4"], ["TextBox 5"])

# 21 — таблица отёки/стресс
s = S(21)
k, tp, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2")
tb = find(s, "Table 0")
gf = table(s, tb, X0, 2.0, CW, [2.3, 2.9, 4.0, 2.93], size=13, row_h=0.75)
remove(tb)
for sh in list(s.shapes):
    if sh.name not in ("table",):
        remove(sh)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
to_front(s, gf)
source(s, src)
chrome(s, 21)

# 22 — HbA1c
s = S(22)
k, tp, nt, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 11"), P(s, "Text 12")
cols = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (3, 6, 9)]
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=30, w=10.5)
cw3 = (CW - 0.5) / 3
for i, (hd, bd) in enumerate(cols):
    x = X0 + i * (cw3 + 0.25)
    hl = i == 2
    box(s, x, 2.2, cw3, 2.75, BLUE if hl else CARD, None if hl else LINE, 0.22)
    text(s, x + 0.35, 2.5, cw3 - 0.7, 0.4, hd, size=17, bold=True, color=(LIME if hl else INK), name="head")
    text(s, x + 0.35, 3.0, cw3 - 0.7, 1.85, bd, size=13.5, color=("FFFFFF" if hl else "2A2C38"), spacing=1.25, name="body")
box(s, X0, 5.25, CW, 0.95, SOFT, None, 0.2)
text(s, X0 + 0.4, 5.25, CW - 0.8, 0.95, nt, size=17, bold=True, italic=False, color=BLUE_D, anchor=MSO_ANCHOR.MIDDLE, name="note")
source(s, src)
chrome(s, 22)

# 23 — спичка и люстра (тёмный)
s = S(23)
k, tp, h1, b1, h2, b2, nt, src = (P(s, n) for n in ("Text 0", "Text 1", "Text 3", "Text 4", "Text 6", "Text 7", "Text 8", "Text 9"))
clear(s)
set_bg(s, INK)
kicker(s, k, color=LIME)
title(s, tp, size=40, color="FFFFFF")
for i, (hd, bd) in enumerate(((h1, b1), (h2, b2))):
    x = X0 + i * (CW / 2 + 0.15)
    w2 = CW / 2 - 0.15
    hl = i == 1
    box(s, x, 2.15, w2, 2.6, LIME if hl else "23252F", None, 0.22)
    box(s, x + 0.4, 2.5, 0.5, 0.5, INK if hl else LIME, None, 0.25, "mir-dot", shape=MSO_SHAPE.OVAL)
    text(s, x + 0.4, 3.2, w2 - 0.8, 0.5, hd, size=20, bold=True, color=(INK if hl else "FFFFFF"), name="head")
    text(s, x + 0.4, 3.75, w2 - 0.8, 0.9, bd, size=15, color=("2A2C38" if hl else "C9CCDA"), spacing=1.25, name="body")
text(s, X0, 5.15, CW, 0.6, nt, size=18, color="FFFFFF", bold=True, name="note")
source(s, src, color="6B6F80")
chrome(s, 23, dark=True)


# 24 — ожирение у женщин: большая схема + две вырезки
def s24(s, top, bottom, pics):
    return top, bottom


s = S(24)
tp, src = P(s, "Заголовок 1"), P(s, "TextBox 9")
big_p, a_p, b_p = find(s, "Объект 8"), find(s, "Объект 4"), find(s, "Рисунок 12")
clear(s, {"Объект 8", "Объект 4", "Рисунок 12"})
set_bg(s, BG)
title(s, tp, y=0.5, size=28, h=0.6)
framed(s, big_p, X0, 1.25, CW, 3.0)
framed(s, a_p, X0, 4.45, CW / 2 - 0.15, 2.35)
framed(s, b_p, X0 + CW / 2 + 0.15, 4.45, CW / 2 - 0.15, 2.35)
source(s, src, x=X0, y=6.95)
chrome(s, 24)

figure_slide(25, "Заголовок 1", ["Объект 4"], ["TextBox 5"])

# 26 — пожилые: две схемы, легенда, два источника
s = S(26)
tp, src1, legend, src2 = P(s, "Заголовок 1"), P(s, "TextBox 5"), P(s, "TextBox 7"), P(s, "TextBox 8")
pics = [sh for sh in s.shapes if sh.name == "Объект 4"]
left_p, right_p = sorted(pics, key=lambda p: p.left)
for p in pics:
    p.name = "keep-" + str(pics.index(p))
clear(s, {p.name for p in pics})
set_bg(s, BG)
title(s, tp, y=0.5, size=28, h=0.6)
framed(s, left_p, X0, 1.3, 5.7, 5.4)
framed(s, right_p, 6.55, 1.3, 6.18, 4.1)
text(s, 6.55, 5.55, 6.18, 1.2, legend, size=9, color=SUB, spacing=1.1, name="legend")
source(s, src1, x=X0, w=5.7)
source(s, src2, x=6.55, w=6.18)
chrome(s, 26)

s = S(27)
tp, src = P(s, "Заголовок 1"), P(s, "TextBox 5")
pics = sorted([sh for sh in s.shapes if sh.name == "Объект 4"], key=lambda p: p.left)
for i, p in enumerate(pics):
    p.name = f"keep-{i}"
clear(s, {"keep-0", "keep-1"})
set_bg(s, BG)
title(s, tp, y=0.5, size=28, h=0.6)
ars = [p.width / p.height for p in pics]
hh = min(5.2, (CW - 0.3) / sum(ars))
x = X0 + (CW - sum(a * hh for a in ars) - 0.3) / 2
for p, a in zip(pics, ars):
    framed(s, p, x, 1.4 + (5.2 - hh) / 2, a * hh, hh)
    x += a * hh + 0.3
source(s, src)
chrome(s, 27)

# 28 — ожирение и рак
s = S(28)
tp, src_r, src_l = P(s, "Заголовок 1"), P(s, "TextBox 9"), P(s, "TextBox 11")
lp, rp = find(s, "Объект 4"), find(s, "Объект 8")
clear(s, {"Объект 4", "Объект 8"})
set_bg(s, BG)
title(s, tp, y=0.5, size=28, h=0.6)
framed(s, lp, X0, 1.4, CW / 2 - 0.15, 5.3)
framed(s, rp, X0 + CW / 2 + 0.15, 1.4, CW / 2 - 0.15, 5.3)
source(s, src_l, x=X0, w=5.8)
source(s, src_r, x=X0 + CW / 2 + 0.15, w=5.8)
chrome(s, 28)

# 29 — три сценария
s = S(29)
k, tp = P(s, "Text 0"), P(s, "Text 1")
sc = [tuple(P(s, f"Text {a+i}") for i in range(4)) for a in (4, 10, 16)]
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
accents = [BLUE, PINK, LIME]
for i, (num, hd, bd, step) in enumerate(sc):
    x = X0 + i * (cw3 + 0.25)
    box(s, x, 2.05, cw3, 4.6, CARD, LINE, 0.22)
    box(s, x + 0.35, 2.4, 0.75, 0.75, accents[i], None, 0.22, "mir-tile")
    text(s, x + 0.35, 2.4, 0.75, 0.75, num, size=24, font=UNB, bold=True, color=("FFFFFF" if i == 0 else INK),
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="num")
    text(s, x + 0.35, 3.3, cw3 - 0.7, 0.8, hd, size=18, bold=True, spacing=1.0, anchor=MSO_ANCHOR.BOTTOM, name="head")
    text(s, x + 0.35, 4.2, cw3 - 0.7, 1.05, bd, size=12.5, color=SUB, spacing=1.2, name="body")
    box(s, x + 0.2, 5.3, cw3 - 0.4, 1.15, SOFT, None, 0.16, "mir-step")
    text(s, x + 0.4, 5.3, cw3 - 0.8, 1.15, step, size=12.5, color=BLUE_D, bold=True, spacing=1.15, anchor=MSO_ANCHOR.MIDDLE, name="step")
chrome(s, 29)

# 30 — алгоритм врача
s = S(30)
k, tp, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 25")
steps = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (3, 6, 9, 12, 15, 18, 21)]
last = P(s, "Text 24")
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
cw4 = (CW - 3 * 0.25) / 4
for i in range(8):
    x = X0 + (i % 4) * (cw4 + 0.25)
    y = 2.0 + (i // 4) * 2.25
    if i < 7:
        num, bd = steps[i]
        box(s, x, y, cw4, 2.0, CARD, LINE, 0.2)
        text(s, x + 0.3, y + 0.25, 1.0, 0.6, num, size=28, font=UNB, color=BLUE, bold=True, name="num")
        text(s, x + 0.3, y + 0.95, cw4 - 0.6, 0.95, bd, size=14, color="2A2C38", spacing=1.2, name="body")
    else:
        box(s, x, y, cw4, 2.0, INK, None, 0.2)
        text(s, x + 0.3, y, cw4 - 0.6, 2.0, last, size=16, color=LIME, bold=True, spacing=1.2, anchor=MSO_ANCHOR.MIDDLE, name="note")
source(s, src)
chrome(s, 30)

# 31 — ICHOM
s = S(31)
k, tp, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 20")
cells = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (3, 6, 9, 12, 15, 18)]
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
dots = [BLUE, BLUE, BLUE, PINK, PINK, PINK]
for i, (hd, bd) in enumerate(cells):
    x = X0 + (i % 3) * (cw3 + 0.25)
    y = 2.0 + (i // 3) * 2.2
    box(s, x, y, cw3, 1.95, CARD, LINE, 0.2)
    box(s, x + 0.35, y + 0.38, 0.22, 0.22, dots[i], None, 0.06, "mir-dot")
    text(s, x + 0.75, y + 0.3, cw3 - 1.1, 0.4, hd, size=17, bold=True, name="head")
    text(s, x + 0.35, y + 0.85, cw3 - 0.7, 1.0, bd, size=14, color="2A2C38", spacing=1.2, name="body")
source(s, src)
chrome(s, 31)

# 32 — что не имеет смысла
s = S(32)
k, tp, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 8")
its = [P(s, f"Text {a}") for a in range(2, 8)]
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
cw2 = CW / 2 - 0.13
for i, it in enumerate(its):
    x = X0 + (i % 2) * (cw2 + 0.26)
    y = 2.0 + (i // 2) * 1.5
    box(s, x, y, cw2, 1.3, CARD, LINE, 0.2)
    box(s, x + 0.3, y + 0.38, 0.55, 0.55, PINK, None, 0.27, "mir-dot", shape=MSO_SHAPE.OVAL)
    deco_text(s, x + 0.3, y + 0.38, 0.55, 0.55, "×", size=20, bold=True, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 1.1, y, cw2 - 1.35, 1.3, it, size=15, color="2A2C38", spacing=1.2, anchor=MSO_ANCHOR.MIDDLE, name="body")
source(s, src)
chrome(s, 32)

# 33 — мышцы (тёмный)
s = S(33)
k, tp, sub = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2")
c1h, c1b, c2h, c2b = P(s, "Text 4"), P(s, "Text 5"), P(s, "Text 7"), P(s, "Text 8")
clear(s)
set_bg(s, INK)
tiles(s, [(11.35, 1.25, 0.95, LIME, 12), (10.6, 2.45, 0.5, PINK, -10)])
kicker(s, k, color=LIME)
title(s, tp, y=1.5, size=48, color="FFFFFF", w=10, h=1.8)
text(s, X0, 3.45, 10.5, 0.5, sub, size=18, color="C9CCDA", name="subtitle")
for i, (hd, bd) in enumerate(((c1h, c1b), (c2h, c2b))):
    x = X0 + i * (CW / 2 + 0.15)
    w2 = CW / 2 - 0.15
    hl = i == 1
    box(s, x, 4.5, w2, 2.0, LIME if hl else "23252F", None, 0.22)
    text(s, x + 0.4, 4.8, w2 - 0.8, 0.5, hd, size=22, bold=True, color=(INK if hl else "FFFFFF"), name="head")
    text(s, x + 0.4, 5.4, w2 - 0.8, 0.9, bd, size=15, color=("2A2C38" if hl else "C9CCDA"), spacing=1.25, name="body")
chrome(s, 33, dark=True)

# 34 — S-LITE таблица
s = S(34)
k, tp, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2")
tb = find(s, "Table 0")
gf = table(s, tb, X0, 2.2, CW, [3.2, 4.47, 4.46], size=14, hl_last=True, row_h=0.72)
remove(tb)
for sh in list(s.shapes):
    if sh.name != "table":
        remove(sh)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=30, w=10.5)
to_front(s, gf)
source(s, src)
chrome(s, 34)

# 35 — как начать
s = S(35)
tp, lst, kk = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 3")
pairs = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (4, 6, 8, 10, 12)]
clear(s)
set_bg(s, BG)
title(s, tp, y=0.6, size=34)
for i, pr in enumerate(lst):
    y = 1.65 + i * 1.25
    box(s, X0, y, 6.1, 1.1, CARD, LINE, 0.18)
    box(s, X0 + 0.3, y + 0.28, 0.55, 0.55, LIME, None, 0.27, "mir-dot", shape=MSO_SHAPE.OVAL)
    deco_text(s, X0 + 0.3, y + 0.28, 0.55, 0.55, str(i + 1), size=14, font=UNB, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, X0 + 1.1, y, 4.8, 1.1, [pr], size=13.5, color="2A2C38", spacing=1.2, anchor=MSO_ANCHOR.MIDDLE, name="body", bold_color=INK)
bx = 7.0
box(s, bx, 0.95, XR - bx, 5.8, INK, None, 0.25)
kicker(s, kk, x=bx + 0.45, y=1.3, color=LIME, w=5)
for i, (hd, bd) in enumerate(pairs):
    y = 1.85 + i * 0.95
    text(s, bx + 0.45, y, XR - bx - 0.9, 0.35, hd, size=17, bold=True, color="FFFFFF", name="head")
    text(s, bx + 0.45, y + 0.38, XR - bx - 0.9, 0.45, bd, size=13.5, color="C9CCDA", name="body")
chrome(s, 35)


# 36, 37 — истории пациенток
def story(n, last_bottom_name):
    s = S(n)
    k, tp = P(s, "Text 0"), P(s, "Text 1")
    cols = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (3, 6, 9, 12)]
    qt = P(s, last_bottom_name)
    clear(s)
    set_bg(s, BG)
    kicker(s, k)
    title(s, tp, size=26 if n == 37 else 32, w=11.2, h=1.0)
    y0 = 2.15 if n == 37 else 1.9
    ch = 3.7 if n == 37 else 3.6
    bsz = 12 if n == 37 else 13.5
    for i, (hd, bd) in enumerate(cols):
        x = X0 + i * (cw4 + 0.25)
        hl = i == 3
        box(s, x, y0, cw4, ch, BLUE if hl else CARD, None if hl else LINE, 0.2)
        box(s, x + 0.3, y0 + 0.3, 1.9, 0.4, LIME if hl else PALE, None, 0.2, "mir-pill")
        text(s, x + 0.3, y0 + 0.3, 1.9, 0.4, hd, size=12, font=MONO, bold=False, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="head")
        text(s, x + 0.3, y0 + 0.85, cw4 - 0.6, ch - 1.0, bd, size=bsz, color=("FFFFFF" if hl else "2A2C38"), spacing=1.15, name="body")
    box(s, X0, 6.05, CW, 0.75, INK, None, 0.2)
    text(s, X0 + 0.4, 6.05, CW - 0.8, 0.75, qt, size=16, bold=True, italic=False, color=LIME, anchor=MSO_ANCHOR.MIDDLE, name="note")
    chrome(s, n)


story(36, "Text 14")
story(37, "Text 14")

figure_slide(38, "Заголовок 1", ["Picture 2"], ["TextBox 3"])

# 39 — коллаж: оставляем как есть, только фон и логотип
s = S(39)
for sh in list(s.shapes):
    if sh.is_placeholder and sh.has_text_frame and not sh.text_frame.text.strip():
        remove(sh)
set_bg(s, INK)
deco_text(s, 11.73, 7.0, 1.0, 0.25, "39", size=9, font=MONO, color="FFFFFF", align=PP_ALIGN.RIGHT)

# 40 — препарат
s = S(40)
k, tp, nt, src = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 11"), P(s, "Text 12")
st3 = [(P(s, f"Text {a}"), P(s, f"Text {a+1}")) for a in (3, 6, 9)]
clear(s)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
for i, (num, lab) in enumerate(st3):
    x = X0 + i * (cw3 + 0.25)
    hl = i == 0
    box(s, x, 2.15, cw3, 2.5, BLUE if hl else CARD, None if hl else LINE, 0.22)
    text(s, x + 0.35, 2.4, cw3 - 0.7, 0.9, num, size=40, font=UNB, bold=True, color=(LIME if hl else BLUE), name="stat")
    text(s, x + 0.35, 3.4, cw3 - 0.7, 1.1, lab, size=14, color=("FFFFFF" if hl else "2A2C38"), spacing=1.2, name="stat-label")
box(s, X0, 5.0, CW, 1.15, SOFT, None, 0.2)
text(s, X0 + 0.4, 5.0, CW - 0.8, 1.15, nt, size=17, bold=True, color=BLUE_D, spacing=1.2, anchor=MSO_ANCHOR.MIDDLE, name="note")
source(s, src)
chrome(s, 40)

figure_slide(41, "Заголовок 1", ["Объект 4"], ["TextBox 5"])

# 42 — итог (тёмный)
s = S(42)
k, tp = P(s, "Text 0"), P(s, "Text 1")
pills = [P(s, f"Text {a}") for a in (3, 5, 7, 9, 11)]
clear(s)
set_bg(s, INK)
tiles(s, [(11.25, 1.35, 1.0, BLUE, 14), (10.5, 2.7, 0.5, LIME, -10), (12.0, 3.0, 0.45, PINK, 8)])
kicker(s, k, color=LIME)
title(s, tp, y=2.0, size=50, color="FFFFFF", w=10.2, h=2.6)
x = X0
for i, pp in enumerate(pills):
    ln = len("".join(t for t, *_ in pp[0]))
    w_ = 0.5 + ln * 0.135
    last_ = i == 4
    box(s, x, 5.75, w_, 0.62, "FFFFFF" if last_ else LIME, None, 0.31, "mir-pill")
    text(s, x, 5.75, w_, 0.62, pp, size=15, bold=True, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="pill")
    x += w_ + 0.18
chrome(s, 42, dark=True)

# 43 — чек-лист
s = S(43)
k, tp = P(s, "Text 0"), P(s, "Text 1")
tb = find(s, "Table 0")
gf = table(s, tb, X0, 2.0, CW, [8.0, 4.13], size=14, row_h=0.62)
remove(tb)
for sh in list(s.shapes):
    if sh.name != "table":
        remove(sh)
set_bg(s, BG)
kicker(s, k)
title(s, tp, size=32)
to_front(s, gf)
chrome(s, 43)


# 44, 45, 47 — списки
DASH_FIX = ("Действия важны сейчас", "Все сложности")  # слайд 47, правка заказчика


def fix_dash(pr):
    full = "".join(t for t, *_ in pr)
    if not full.startswith(DASH_FIX):
        return pr
    return [(t.replace("  - ", " – ").replace(" - ", " – "), b, i) for t, b, i in pr]


def list_slide(n, title_name, body_name, src_name=None, two_cols=False, numbered=False):
    s = S(n)
    tp, body = P(s, title_name), P(s, body_name)
    if n == 47:
        body = [fix_dash(pr) for pr in body]
    if n == 45:  # опечатка у автора, правка заказчика
        body = [[(t.replace("активностью вен этой", "активностью вне этой"), b, i) for t, b, i in pr] for pr in body]
    src = P(s, src_name) if src_name else None
    clear(s)
    set_bg(s, BG)
    title(s, tp, y=0.6, size=32, h=1.3)
    nrow = (len(body) + 1) // 2 if two_cols else len(body)
    long_title = len("".join(t for t, *_ in tp[0])) > 45
    top, bottom = (2.2 if long_title else 1.65), 6.7
    gap = 0.16
    rh = (bottom - top - gap * (nrow - 1)) / nrow
    for i, pr in enumerate(body):
        col = (i // nrow) if two_cols else 0
        row = (i % nrow) if two_cols else i
        cwid = (CW / 2 - 0.13) if two_cols else CW
        x = X0 + col * (cwid + 0.26)
        y = top + row * (rh + gap)
        box(s, x, y, cwid, rh, CARD, LINE, 0.16)
        if numbered:
            deco_text(s, x + 0.3, y, 0.8, rh, f"{i + 1:02d}", size=20, font=UNB, bold=True, color=BLUE, anchor=MSO_ANCHOR.MIDDLE)
            tx = x + 1.2
        else:
            box(s, x + 0.3, y + rh / 2 - 0.08, 0.16, 0.16, BLUE, None, 0.04, "mir-dot")
            tx = x + 0.7
        text(s, tx, y, cwid - (tx - x) - 0.3, rh, [pr], size=(15 if numbered else 13.5), color="2A2C38",
             spacing=1.15, anchor=MSO_ANCHOR.MIDDLE, name="body")
    if src:
        source(s, src, y=6.8, size=8)
    chrome(s, n)


list_slide(44, "Заголовок 1", "Объект 2", "TextBox 3", two_cols=True)
list_slide(45, "Заголовок 1", "Объект 2")

# 46 — обратитесь к врачу (синий)
s = S(46)
k, tp, bd = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2")
clear(s)
set_bg(s, BLUE)
tiles(s, [(11.0, 1.2, 1.1, LIME, 12), (12.1, 2.55, 0.55, PINK, -10), (-0.3, 6.6, 1.2, "5A82EE", 18)])
kicker(s, k, color="FFFFFF")
title(s, tp, y=2.3, size=44, color="FFFFFF", w=11.8, h=0.9)
text(s, X0, 3.65, 10.0, 1.4, bd, size=20, color="E6ECFF", spacing=1.35, name="body")
chrome(s, 46, dark=True)

list_slide(47, "Заголовок 1", "Объект 2", numbered=True)

# 48 — как прожить дольше
s = S(48)
tp, legend, src = P(s, "Заголовок 1"), P(s, "TextBox 5"), P(s, "TextBox 6")
img, qr = find(s, "Объект 4"), find(s, "Рисунок 7")
clear(s, {"Объект 4", "Рисунок 7"})
set_bg(s, BG)
title(s, tp, y=0.5, size=30, h=0.6)
framed(s, img, X0, 1.3, 10.0, 4.6)
box(s, 10.85, 1.3, 1.88, 2.25, CARD, LINE, 0.18)
fit(qr, 10.97, 1.42, 1.64, 2.0)
to_front(s, qr)
text(s, X0, 6.05, 10.0, 0.8, legend, size=8, color=SUB, spacing=1.05, name="legend")
source(s, src, x=10.85, y=3.7, w=1.9, size=8)
chrome(s, 48)

# 49 — код долголетия
s = S(49)
tp, body, src = P(s, "Заголовок 1"), P(s, "Объект 2"), P(s, "TextBox 3")
img, qr = find(s, "Рисунок 8"), find(s, "Рисунок 6")
clear(s, {"Рисунок 8", "Рисунок 6"})
set_bg(s, BG)
title(s, tp, y=0.5, size=30, h=0.6)
box(s, X0, 1.35, 6.9, 5.4, CARD, LINE, 0.2)
# первый пункт автор выделил рамкой — у нас это лаймовая подложка
box(s, X0 + 0.2, 1.55, 6.5, 0.48, LIME, None, 0.14, "mir-highlight")
text(s, X0 + 0.4, 1.63, 6.2, 5.0, body, size=13, color="2A2C38", spacing=1.1, after=8, name="body")
framed(s, img, 7.75, 1.35, 4.98, 2.9)
box(s, 10.55, 4.45, 2.18, 2.3, CARD, LINE, 0.18)
fit(qr, 10.67, 4.57, 1.94, 2.06)
to_front(s, qr)
source(s, src, x=7.75, y=4.6, w=2.6, size=9)
chrome(s, 49)

# 50 — контакты. Программу ИТМО на этом вебинаре не продаём — убрана; остаются фото, QR телеграм-канала и контакты
s = S(50)
grp = find(s, "Google Shape;397;p59")
email = paras(next(sh for sh in grp.shapes if sh.name == "Google Shape;400;p59"))
handle = P(s, "TextBox 1")
for nm in ("Google Shape;398;p59", "Google Shape;399;p59"):   # вынимаем картинки из группы
    el = next(sh for sh in grp.shapes if sh.name == nm)._element
    s.shapes._spTree.append(el)
clear(s, {"Google Shape;398;p59", "Google Shape;399;p59"})
set_bg(s, INK)
tiles(s, [(6.6, 0.9, 0.9, LIME, 12), (7.35, 2.05, 0.45, PINK, -10), (6.3, 6.1, 0.6, BLUE, 18)])
photo, qr = find(s, "Google Shape;399;p59"), find(s, "Google Shape;398;p59")
photo.left, photo.top, photo.width, photo.height = I(X0), I(1.2), I(2.3), I(2.3)
g = photo._element.spPr.find(qn("a:prstGeom"))
if g is None:
    g = photo._element.spPr.makeelement(qn("a:prstGeom"), {"prst": "ellipse"})
    photo._element.spPr.append(g)
g.set("prst", "ellipse")
deco_text(s, X0, 3.9, 6.0, 0.8, "Евгения Соколова", size=40, bold=True, color="FFFFFF")
text(s, X0, 4.85, 6.0, 0.5, handle, size=22, color=LIME, bold=True, name="handle")
text(s, X0, 5.45, 6.0, 0.5, email, size=18, color="C9CCDA", bold=False, name="email")
# в картинке QR сверху остаётся край фото — срезаем его и кладём QR на свою белую карточку
ct0, cb0 = qr.crop_top, qr.crop_bottom
qr.crop_top = ct0 + 0.04
qr.height = int(qr.height * (1 - qr.crop_top - cb0) / (1 - ct0 - cb0))
box(s, 8.35, 1.0, 4.38, 5.3, "FFFFFF", None, 0.35, "mir-qr-card")
fit(qr, 8.55, 1.2, 3.98, 4.9)
to_front(s, qr)
deco_text(s, 11.73, 7.0, 1.0, 0.25, "50", size=9, font=MONO, color="6B6F80", align=PP_ALIGN.RIGHT)

# 51 — цитата (тёмный)
s = S(51)
q1, q2, q3 = P(s, "Text 0"), P(s, "Text 1"), P(s, "Text 2")
clear(s)
set_bg(s, INK)
tiles(s, [(11.2, 1.3, 1.0, BLUE, 14), (10.45, 5.6, 0.55, LIME, -10)])
text(s, X0, 1.2, 2, 1.3, q1, size=96, font=UNB, color=LIME, bold=True, name="quote-mark")
text(s, X0, 2.8, 10.4, 2.2, q2, size=36, color="FFFFFF", bold=True, spacing=1.15, name="quote")
text(s, X0, 5.2, 10, 0.5, q3, size=16, font=MONO, color="A3A8BA", name="quote-author")
chrome(s, 51, dark=True)

# мастер: фон по умолчанию — наш
prs.slide_masters[0].background.fill.solid()
prs.slide_masters[0].background.fill.fore_color.rgb = rgb(BG)
# Уникальные id фигур во всей презентации (по 1000 на слайд): превью iOS/Quick Look иначе путает фигуры
# соседних слайдов. Анимации автора ссылались на удалённые старые фигуры — такие анимации снимаем.
for n, sl in enumerate(prs.slides, 1):
    root = sl._element
    alive = {el.get("id") for el in root.iter(qn("p:cNvPr"))}
    timing = root.find(qn("p:timing"))
    if timing is not None:
        refs = {el.get("spid") for el in timing.iter(qn("p:spTgt"))}
        if refs - alive:
            root.remove(timing)
    remap = {}
    for k, el in enumerate(root.iter(qn("p:cNvPr")), 1):
        remap[el.get("id")] = str(n * 1000 + k)
        el.set("id", remap[el.get("id")])
    for el in root.iter():
        if el.get("spid") in remap:
            el.set("spid", remap[el.get("spid")])

prs.save(OUT)
print("saved", OUT)
