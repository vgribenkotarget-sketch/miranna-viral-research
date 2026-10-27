"""Проверка: каждый абзац спикера (после правки опечаток из build.FIX) есть в PDF на своей странице.
Запуск после build.py (пишет used.json) и render.mjs."""
import json, re, pathlib
import pymupdf
D = pathlib.Path(__file__).parent
used = json.load(open(D / 'used.json'))
assert not used['missing'], used['missing']
pdf = pymupdf.open(D / 'miranna-perimenopause-metalnikova.pdf')
# регистр (заголовки набраны капсом через CSS) и маркеры списков (✓ ▫️ • — эмодзи) не сравниваем
norm = lambda t: re.sub(r'[\s✓✅▫️•—\U0001F300-\U0001FAFF]+', '', t).lower()
bad = 0
for n, k, t in used['used']:
    t = norm(t)
    if n == 4 and k < 7:            # таблица регионов: «Европа - 50,54» разнесено по колонкам
        t = t.replace('-', '', 1)
    if t not in norm(pdf[n - 1 + (n >= 2)].get_text()):   # после обложки вставлен слайд «О спикере»
        bad += 1
        print('НЕТ', n, k, t[:80])
print('pages', len(pdf), 'paras', len(used['used']), 'bad', bad)
