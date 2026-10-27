import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
p = Presentation("source.pptx")
E = 914400
def walk(shapes, d=0):
    for sh in shapes:
        pos = f"{sh.left/E:.2f},{sh.top/E:.2f} {sh.width/E:.2f}x{sh.height/E:.2f}" if sh.width else ""
        kind = sh.shape_type
        if kind == MSO_SHAPE_TYPE.GROUP:
            print("  " * d + f"[G] {sh.name} {pos}"); walk(sh.shapes, d + 1); continue
        if kind == MSO_SHAPE_TYPE.PICTURE or getattr(sh, "image", None) is not None and kind != MSO_SHAPE_TYPE.PLACEHOLDER:
            print("  " * d + f"[P] {sh.name} {pos}"); continue
        if sh.has_table if hasattr(sh, "has_table") else False:
            print("  " * d + f"[T] {sh.name} {pos} rows={len(sh.table.rows)}"); continue
        t = ""
        if sh.has_text_frame and sh.text_frame.text.strip():
            ps = []
            for para in sh.text_frame.paragraphs:
                s = "".join(("**" + r.text + "**") if r.font.bold else r.text for r in para.runs)
                if s.strip(): ps.append(s)
            t = " | ".join(ps)
        ph = "ph" if sh.is_placeholder else ""
        print("  " * d + f"[{kind}{ph}] {sh.name} {pos} :: {t[:160]}")
for i, s in enumerate(p.slides, 1):
    if len(sys.argv) > 1 and str(i) not in sys.argv[1].split(","): continue
    print(f"===== {i} layout={s.slide_layout.name}")
    walk(s.shapes)
