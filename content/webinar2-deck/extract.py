"""Извлекает из source.pptx тексты (абзацы с жирностью по runs) и картинки по слайдам -> src.json + img/."""
import json, pathlib, sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
D = pathlib.Path(__file__).parent; (D / "img").mkdir(exist_ok=True)
E = 914400
prs = Presentation(D / "source.pptx"); out = []
for n, s in enumerate(prs.slides, 1):
    items = []
    def walk(shapes):
        for sh in shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP: walk(sh.shapes); continue
            box = [round(sh.left / E, 2), round(sh.top / E, 2), round(sh.width / E, 2), round(sh.height / E, 2)] if sh.width else None
            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE or getattr(sh, "image", None) is not None:
                try: img = sh.image
                except Exception: continue
                fn = f"s{n:02d}-{len(items)}.{img.ext}"; (D / "img" / fn).write_bytes(img.blob)
                items.append({"type": "img", "file": fn, "box": box, "name": sh.name}); continue
            if sh.has_text_frame and sh.text_frame.text.strip():
                ps = []
                for p in sh.text_frame.paragraphs:
                    runs = [[r.text, bool(r.font.bold)] for r in p.runs]
                    if "".join(r[0] for r in runs).strip(): ps.append({"runs": runs, "level": p.level})
                items.append({"type": "text", "paras": ps, "box": box, "name": sh.name})
    walk(s.shapes)
    out.append({"n": n, "items": items})
json.dump(out, open(D / "src.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(out))
