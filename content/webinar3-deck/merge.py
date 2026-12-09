"""merge.py <dir страниц> <out.pdf> [dir превью] — склейка постраничных PDF и PNG-превью с итогового файла."""
import pathlib, sys
import pymupdf
src, out = pathlib.Path(sys.argv[1]), sys.argv[2]
doc = pymupdf.open()
for f in sorted(src.glob('*.pdf')):
    doc.insert_pdf(pymupdf.open(f))
doc.save(out, garbage=4, deflate=True)
if len(sys.argv) > 3 and sys.argv[3]:
    pv = pathlib.Path(sys.argv[3]); pv.mkdir(exist_ok=True)
    for i, p in enumerate(doc, 1):
        p.get_pixmap(dpi=96).save(pv / f'p-{i:02d}.png')
print('pages', len(doc))
