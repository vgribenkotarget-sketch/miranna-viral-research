"""Переоформление презентации Соколовой «Почему вес встал» в стиле Miranna.
Меняем только оформление: цвета, шрифты заголовков, фон, логотип. Текст, картинки и заметки не трогаем.
Запуск: python3 restyle.py source.pptx out.pptx"""
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

SRC, OUT = sys.argv[1], sys.argv[2]
HERE = Path(__file__).parent

INK, SUB, BLUE, BLUE_D, PALE, PERI, LIME = "14151C", "545766", "3D6AE8", "2D55CF", "D6E2FC", "9BAEE5", "D4FF3A"
COLORS = {
    "1F2A33": INK, "242424": INK, "3F3F3F": "2A2C38",
    "4A5560": SUB, "555D62": SUB, "6A737C": "6B6F80",
    "C5C3BF": "C9CEDD", "BDB8AE": "C9CEDD", "B7B5B1": "BFC4D4", "B5ABA0": "BFC4D4",
    "D9CFC1": "DCE2F0", "E5E2DD": "E3E5EE", "E1E0DC": "E3E5EE",
    "A9441E": BLUE, "B4491F": BLUE, "7A2F14": BLUE_D,
    "E58A5F": PERI, "F3D9C9": PALE, "FBE3D6": PALE,
    "2C6E6A": INK, "7FB5AF": PERI, "ACB9B6": PERI, "E4EFEC": "EEF3FF", "D7E7E4": PALE,
    "F7F4EF": "F5F7FD", "FBF9F5": "FFFFFF", "FBF4EE": "FFFFFF", "F3EDE4": "EEF3FF", "EDE6DA": "E4EBFD",
}
DARK_BG = re.compile(r'<p:bg>.*?srgbClr val="1F2A33".*?</p:bg>', re.S)


def recolor(xml, dark):
    def sub(m, lime=False):
        v = m.group(1).upper()
        if lime and v in ("A9441E", "B4491F", "E58A5F"):
            return f'srgbClr val="{LIME}"'
        if dark and v == "E58A5F":  # светло-оранжевые плашки на тёмном фоне
            return f'srgbClr val="{LIME}"'
        return f'srgbClr val="{COLORS.get(v, v)}"'
    if dark:
        # на тёмных слайдах акцентный текст — лаймовый, как в айдентике Miranna
        xml = re.sub(r'<a:rPr\b[^>]*?(?:/>|>.*?</a:rPr>)',
                     lambda m: re.sub(r'srgbClr val="([0-9A-Fa-f]{6})"', lambda k: sub(k, True), m.group(0)), xml, flags=re.S)
    return re.sub(r'srgbClr val="([0-9A-Fa-f]{6})"', sub, xml)


def fonts(xml):
    # Заголовки в Lora/Montserrat → Golos Text жирный, как в айдентике Miranna
    def rpr(m):
        tag = m.group(0)
        if 'typeface="Lora"' in tag or 'typeface="Montserrat' in tag:
            tag = re.sub(r'typeface="(Lora|Montserrat ExtraBold|Montserrat)"', 'typeface="Golos Text"', tag)
            if ' b="' not in tag.split(">")[0]:
                tag = tag.replace("<a:rPr", '<a:rPr b="1"', 1).replace("<a:defRPr", '<a:defRPr b="1"', 1).replace("<a:endParaRPr", '<a:endParaRPr b="1"', 1)
        return tag
    xml = re.sub(r'<a:(rPr|defRPr|endParaRPr)\b[^>]*?(/>|>.*?</a:\1>)', rpr, xml, flags=re.S)
    return re.sub(r'typeface="(Lora|Montserrat ExtraBold|Montserrat)"', 'typeface="Golos Text"', xml)


LOGO_PIC = """<p:pic><p:nvPicPr><p:cNvPr id="9001" name="Miranna logo" descr="Miranna"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr><p:blipFill><a:blip r:embed="rIdMiranna"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="11597640" y="228600"/><a:ext cx="320040" cy="320040"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 22000"/></a:avLst></a:prstGeom></p:spPr></p:pic>"""

tmp = Path(tempfile.mkdtemp())
with zipfile.ZipFile(SRC) as z:
    z.extractall(tmp)
    order = z.namelist()

for p in list((tmp / "ppt").rglob("*.xml")):
    rel = p.relative_to(tmp).as_posix()
    if not re.match(r"ppt/(slides|slideLayouts|slideMasters|theme|notesMasters)/", rel):
        continue
    xml = p.read_text(encoding="utf-8")
    dark = bool(DARK_BG.search(xml)) if rel.startswith("ppt/slides/") else False
    xml = recolor(xml, dark)
    xml = fonts(xml)
    p.write_text(xml, encoding="utf-8")

# Логотип Miranna в правом верхнем углу мастера (виден на всех слайдах)
shutil.copy(HERE / "logo.png", tmp / "ppt/media/miranna-logo.png")
m = tmp / "ppt/slideMasters/slideMaster1.xml"
xml = m.read_text(encoding="utf-8")
xml = xml.replace("</p:spTree>", LOGO_PIC + "</p:spTree>", 1)
m.write_text(xml, encoding="utf-8")
r = tmp / "ppt/slideMasters/_rels/slideMaster1.xml.rels"
rx = r.read_text(encoding="utf-8").replace("</Relationships>", '<Relationship Id="rIdMiranna" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/miranna-logo.png"/></Relationships>')
r.write_text(rx, encoding="utf-8")
ct = tmp / "[Content_Types].xml"
c = ct.read_text(encoding="utf-8")
if 'Extension="png"' not in c:
    c = c.replace("<Default ", '<Default Extension="png" ContentType="image/png"/><Default ', 1)
    ct.write_text(c, encoding="utf-8")
order.append("ppt/media/miranna-logo.png")

Path(OUT).unlink(missing_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    seen = set()
    for n in order:
        if n in seen or not (tmp / n).is_file():
            continue
        seen.add(n)
        z.write(tmp / n, n)
shutil.rmtree(tmp)
print("ok", OUT)


# Точечная вёрстка отдельных слайдов (текст не меняется, только размеры и положение)
from pptx import Presentation  # noqa: E402
from pptx.util import Emu, Inches, Pt  # noqa: E402
from lxml import etree  # noqa: E402

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
prs = Presentation(OUT)
by_name = lambda s, n: next(sh for sh in s.shapes if sh.name == n)

# Слайд 2: цифры не наезжают на подписи, подписи выровнены по одной линии и по центру цифры,
# список регалий — читаемым кеглем и одним цветом
s2 = prs.slides[1]
for num, lab in (("Text 5", "Text 6"), ("Text 8", "Text 9"), ("Text 10", "Text 11")):
    n, l = by_name(s2, num), by_name(s2, lab)
    n.left, n.width = Inches(0.89 + 5.11), Inches(2.45)
    l.left, l.width, l.top, l.height = Inches(8.6), Inches(4.1), n.top, n.height
    l.text_frame._txBody.find(A + "bodyPr").set("anchor", "ctr")
bul = by_name(s2, "Text 2")
body = bul.text_frame._txBody
bp = body.find(A + "bodyPr")
for ch in list(bp):
    bp.remove(ch)
bul.top, bul.height, bul.width = Inches(2.05), Inches(4.55), Inches(4.75)
for p in body.findall(A + "p"):
    ppr = p.find(A + "pPr")
    if ppr is not None:
        ls = ppr.find(A + "lnSpc")
        if ls is not None:
            ppr.remove(ls)
        sa = etree.SubElement(ppr, A + "spcAft")
        etree.SubElement(sa, A + "spcPts").set("val", "300")
        ppr.insert(0, sa)
    for r in p.findall(A + "r") + p.findall(A + "endParaRPr"):
        rpr = r if r.tag == A + "endParaRPr" else r.find(A + "rPr")
        rpr.set("sz", "1150")
        for f in rpr.findall(A + "solidFill"):
            rpr.remove(f)
        sf = etree.Element(A + "solidFill")
        etree.SubElement(sf, A + "srgbClr").set("val", "2A2C38")
        rpr.insert(0, sf)

# Слайд 6: заголовок не вылезает за край и не заходит под логотип
s6 = prs.slides[5]
t = by_name(s6, "Заголовок 1")
t.left, t.top, t.width, t.height = Inches(0.52), Inches(0.3), Inches(11.4), Inches(1.05)
pic = by_name(s6, "Объект 4")
ratio = pic.width / pic.height
pic.top, pic.height = Inches(1.45), Inches(4.75)
pic.width = int(pic.height * ratio)
pic.left = int((prs.slide_width - pic.width) / 2)
prs.save(OUT)
print("slides 2, 6 adjusted")
