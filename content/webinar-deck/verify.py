"""Проверка: каждый абзац текста автора (слайды, таблицы, заметки) есть в новой версии без изменений."""
import sys
from collections import Counter
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def texts(path, skip_deco):
    out = Counter()
    def walk(shapes):
        for sh in shapes:
            if skip_deco and sh.name.startswith("mir-"):
                continue
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                walk(sh.shapes); continue
            if getattr(sh, "has_table", False) and sh.has_table:
                for r in sh.table.rows:
                    for c in r.cells:
                        for p in c.text_frame.paragraphs:
                            if p.text.strip(): out[p.text] += 1
                continue
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    t = "".join(r.text for r in p.runs)
                    if t.strip(): out[t] += 1
    for s in Presentation(path).slides:
        walk(s.shapes)
        if s.has_notes_slide:
            out["NOTES:" + s.notes_slide.notes_text_frame.text] += 1
    return out


a, b = texts(sys.argv[1], False), texts(sys.argv[2], True)
print("missing:", dict(a - b))
print("extra:", dict(b - a))
