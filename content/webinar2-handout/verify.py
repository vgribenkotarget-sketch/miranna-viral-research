"""Сверка: текст спикера из src/original.pdf перенесён в pamyatka-vrach.pdf дословно.
Сравниваем последовательности слов (без пунктуации и регистра), служебные элементы вёрстки исключены."""
import re, difflib, pymupdf, pathlib
H = pathlib.Path(__file__).parent
SERVICE = ['01', '02', '03', 'miranna', 'Биохакинг-клуб · встреча №02', 'ПАМЯТКА · КАК РАЗГОВАРИВАТЬ С ВРАЧОМ']
def words(t):
    return re.findall(r'[0-9a-zа-яё/]+', t.lower())
src = words(''.join(p.get_text() for p in pymupdf.open(H / 'src/original.pdf')))
doc = pymupdf.open(H / 'pamyatka-vrach.pdf')
out = words(''.join(p.get_text() for p in doc))
sm = difflib.SequenceMatcher(None, src, out, autojunk=False)
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op != 'equal':
        print(op, '| оригинал:', ' '.join(src[a1:a2]) or '—', '| памятка:', ' '.join(out[b1:b2]) or '—')
print('совпадение:', round(sm.ratio(), 4))
