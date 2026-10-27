"""(python3.12+) Дека вебинара 02 (Перименопауза, В. Метальникова) в стиле Miranna -> deck.html (+ render.mjs -> PDF).

Текст спикера берётся из src.json как есть; правятся только опечатки из FIX.
P(n, k) — k-й непустой абзац слайда n. Каждый использованный абзац записывается
в USED, verify.py сверяет, что все абзацы спикера попали в PDF без изменений.
"""
import html, json, pathlib, re

D = pathlib.Path(__file__).parent
SRC = {s['n']: s for s in json.load(open(D / 'src.json'))}

# Опечатки и пунктуация (единственное, что меняем в тексте спикера)
FIX = {
    9: [('заявили,что', 'заявили, что')],
    11: [('если  пока', 'если пока')],
    15: [('доказанно', 'доказано')],
    17: [('Кроме того тренировки', 'Кроме того, тренировки')],
    31: [('недостаточность яичников ', 'недостаточность яичников) ')],
    32: [('у вашей мамы', 'у вашей мамы?')],
    37: [('Grandi Get al', 'Grandi G et al')],
    40: [('менструально подобными', 'менструальноподобными')],
    49: [(' узи', ' УЗИ')],
}
SKIP = {(11, 1), (15, 2)}   # одиночный «-» и служебная пометка дизайнеру


def paras(n):
    out = []
    for it in SRC[n]['items']:
        if it['type'] != 'text':
            continue
        for p in it['paras']:
            runs = [[t, b] for t, b in p['runs']]
            if not ''.join(t for t, _ in runs).strip():
                continue
            for old, new in FIX.get(n, []):
                for r in runs:
                    r[0] = r[0].replace(old, new)
            out.append(runs)
    return out


PARAS = {n: paras(n) for n in SRC}
USED = set()
GLYPHS = ('✅', '✓', '▫️', '•', '—', '-')


def text(n, k):
    return ''.join(t for t, _ in PARAS[n][k])


def P(n, k, mark=(), big=None, glyph=True, strip_bold=False):
    """HTML абзаца. mark — регэкспы для акцента цветом, big — регэксп для крупной цифры,
    glyph — маркер списка в начале оформляется значком (символ сохраняется)."""
    USED.add((n, k))
    out = []
    first = True
    for t, b in PARAS[n][k]:
        t = re.sub(r'\s{2,}', ' ', t)
        if first:
            t = t.lstrip()
        g = ''
        if first and glyph:
            for gl in GLYPHS:
                if t.startswith(gl + ' ') or t.startswith(gl + ' '):
                    cls = {'✅': 'g gl', '✓': 'g', '▫️': 'g gs', '•': 'g gd', '—': 'g gd', '-': 'g gd'}[gl]
                    g = f'<span class="{cls}">{html.escape(gl)}</span>'
                    t = t[len(gl):].lstrip()
                    break
        e = html.escape(t)
        if big:
            e = re.sub(big, lambda m: f'<span class="big">{m.group(0)}</span>', e, count=1)
        for rx in mark:
            e = re.sub(rx, lambda m: f'<span class="m">{m.group(0)}</span>', e)
        if b and not strip_bold:
            e = f'<b>{e}</b>'
        out.append(g + e)
        first = False
    h = ''.join(out).rstrip()
    if h.startswith('<span class="g'):
        i = h.index('</span>') + 7
        h = h[:i] + '<span class="t">' + h[i:] + '</span>'
    return h


def img(name, cls='fig', style=''):
    return f'<div class="{cls}" style="{style}"><img src="{name}"></div>'


LOGO = '<img class="logo" src="logo.png">'
KICK = '<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>'


def slide(n, body, theme='', src=''):
    foot = f'<div class="src">{src}</div>' if src else ''
    return (f'<section class="s {theme}">{KICK}{LOGO}{body}{foot}'
            f'<div class="num">{n:02d}</div></section>')


S = {}

# 1 — обложка
S[1] = f'''<section class="s dark cover">
<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>
<div class="kick2">ОНЛАЙН-ВСТРЕЧА №02 · 29 ОКТЯБРЯ</div>
<h1 class="ct">{P(1,0, mark=[r'35\?'], strip_bold=True).replace(': ', ':<br>', 1)}</h1>
<div class="who"><b>Валерия Метальникова</b><br>врач-гинеколог, клиника доказательной медицины «Наше время»,<br>автор блога «Врач маминой подруги»</div>
<div class="photo"><div class="disc"></div><img src="valeria.png"></div>
<div class="dot lime" style="left:1012px;top:118px;transform:rotate(-12deg)"></div>
<div class="dot pink" style="left:1196px;top:410px;width:44px;height:44px;transform:rotate(14deg)"></div>
<div class="dot blue" style="left:690px;top:560px;width:40px;height:40px;transform:rotate(20deg)"></div>
</section>'''

# 2 — тренды
pct = [r'\d+[,.]?\d*\s?%', r'\d+[–-]\d+%']
S[2] = slide(2, f'''<h2>{P(2,0)}</h2>
<div class="fill"><div class="grid g3">
<div class="card stat">{P(2,1, big=r'с 12% до 22%')}</div>
<div class="card stat">{P(2,2, big=r'80 годам')}</div>
<div class="card stat">{P(2,3, big=r'1,2 миллиарда')}</div>
<div class="card stat">{P(2,4, big=r'47 миллионов')}</div>
<div class="card stat blue" style="grid-column:span 2">{P(2,5, big=r'30-40% жизни')}</div>
</div></div>''', src=P(2, 6))

# 3 — определения + схема этапов (перерисована на русский)
S[3] = slide(3, f'''<div class="row" style="gap:28px;margin-top:6px">
<div style="width:520px">
<p class="lead">{P(3,0)}</p>
<div class="card def"><div class="dt">{P(3,1)}</div><p>{P(3,2)}</p></div>
<div class="card def"><div class="dt">{P(3,3)}</div><p>{P(3,4)}</p></div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:16px">
<div class="fig" style="height:368px"><img src="stages.svg"></div>
<div class="fig" style="height:200px"><img src="img/s03-1.jpg"></div>
</div></div>''')

# 4 — средний возраст менопаузы
rows = ''
for k in range(7):
    t = text(4, k)
    USED.add((4, k))
    m = re.match(r'(.+?) - ([\d,]+) (\(.+\))', t.strip())
    rows += (f'<div class="tr"><span>{html.escape(m.group(1))}</span><b>{m.group(2)}</b>'
             f'<i>{html.escape(m.group(3))}</i></div>')
S[4] = slide(4, f'''<h2>{P(4,7, strip_bold=True)}</h2>
<div class="row" style="gap:24px;margin-top:26px">
<div class="fig" style="width:790px;height:470px"><img src="img/s04-0.png"></div>
<div class="card tbl" style="flex:1">{rows}<div class="unit">лет · 95% ДИ в скобках</div></div>
</div>''')

# 5 — норма
S[5] = slide(5, f'''<div class="fig" style="position:absolute;left:56px;top:84px;width:760px;height:580px"><img src="img/s05-0.png"></div>
<div class="word blue" style="left:846px;top:84px;width:378px;height:580px"><span>{P(5,0, strip_bold=True)}</span></div>''')

# 6 — перименопауза (американские горки)
S[6] = slide(6, f'''<div class="coaster"><img src="img/s06-0.jpg"></div>
<div class="sect" style="right:70px;top:150px;text-align:right">{P(6,0, strip_bold=True)}</div>''', theme='dark')

# 7 — цитата
S[7] = slide(7, f'''<div class="quote">{P(7,0, mark=[r'40–45 лет', r'4–8 лет'])}</div>''', theme='blueb')

# 8 — не просто переход
chips8 = ''.join(f'<span class="chip">{P(8,k)}</span>' for k in range(2, 8))
S[8] = slide(8, f'''<h2>{P(8,0, strip_bold=True)}</h2>
<div class="row" style="gap:24px;margin-top:24px">
<div class="fig" style="width:700px;height:490px"><img src="img/s08-2.png"></div>
<div style="flex:1;display:flex;flex-direction:column;gap:16px">
<div class="card"><div class="dt">{P(8,1, strip_bold=True)}</div><div class="chips">{chips8}</div></div>
<div class="fig" style="flex:1"><img src="img/s08-3.png"></div>
</div></div>''')

# 9 — опрос 2406 женщин
chips9 = ''.join(f'<span class="chip">{P(9,k)}</span>' for k in range(1, 6))
S[9] = slide(9, f'''<div class="row" style="gap:24px;margin-top:4px">
<div style="width:560px;display:flex;flex-direction:column;gap:16px">
<div class="fig" style="height:300px"><img src="img/s09-1.png"></div>
<div class="row" style="gap:16px;align-items:center">
<div class="fig" style="width:170px;height:170px;padding:10px"><img src="img/s09-0.png"></div>
</div>
</div>
<div style="flex:1">
<p class="lead">{P(9,0, mark=[r'2406 женщин'])}</p>
<div class="chips" style="margin:6px 0 22px">{chips9}</div>
<div class="card blue big63">{P(9,6, big=r'63%')}</div>
</div></div>''')

# 10 — LifeStance Health
def stat10(k):
    span = 3 if k > 3 else 2
    return f'<div class="card stat" style="grid-column:span {span}">{P(10, k, big=r"\d+%")}</div>'
c10 = [stat10(k) for k in range(1, 6)]
S[10] = slide(10, f'''<h2>{P(10,0)}</h2>
<div class="fill"><div class="grid g6">{''.join(c10)}</div></div>''')

# 11 — раздел
S[11] = slide(11, f'''<div class="sect big" style="left:70px;top:230px;width:900px">{P(11,0)}</div>
<div class="dot lime" style="left:1040px;top:420px;width:120px;height:120px;transform:rotate(-14deg)"></div>
<div class="dot pink" style="left:960px;top:200px;width:56px;height:56px;transform:rotate(18deg)"></div>''', theme='blueb')

# 12 — HARMONY
def harm(k):
    h = P(12, k)
    return re.sub(r'^(<span class="g">✓</span><span class="t">)(\w)', r'\1<span class="L">\2</span>', h)
items12 = ''.join(f'<div class="card hm">{harm(k)}</div>' for k in range(2, 9))
S[12] = slide(12, f'''<div class="fill" style="top:70px"><p class="lead" style="width:1000px">{P(12,0, mark=[r'HARMONY'])}</p>
<div class="dt" style="margin:4px 0 12px">{P(12,1)}</div>
<div class="grid g4">{items12}<div class="card hmw">HARMONY</div></div></div>''')

# 13 — питание
items13 = ''.join(f'<div class="card li{" blue" if k == 5 else ""}">{P(13,k)}</div>' for k in range(1, 6))
S[13] = slide(13, f'''<h2>{P(13,6, strip_bold=True)}</h2>
<div class="fill" style="top:130px"><p class="lead" style="width:1060px">{P(13,0, mark=[r'ZOE PREDICT'])}</p>
<div class="grid g2 f17">{items13}</div></div>''')

# 14 — фото с конференции
S[14] = slide(14, '<div class="photo-c" style="width:700px;height:525px"><img src="img/s14-0.jpg"></div>', theme='dark')

# 15 — спорт
S[15] = slide(15, f'''<h2>{P(15,3, strip_bold=True)}</h2>
<div class="row" style="gap:24px;margin-top:22px">
<div class="card qt" style="width:560px"><p>{P(15,0, mark=[r'70% женщин'])}</p><p>{P(15,1, mark=[r'силовые тренировки'])}</p></div>
<div class="fig" style="flex:1;height:470px;padding:22px"><img src="thigh.svg"></div>
</div>''')

# 16 — силовые
S[16] = slide(16, f'''<div class="s16"><h2 class="stmt">{P(16,0, mark=[r'профилактика инфаркта в 60'])}</h2>
<div class="row" style="gap:24px;margin-top:60px">
<div class="card stat" style="flex:1.3">{P(16,1, big=r'3–8%')}</div>
<div class="card stat blue" style="flex:1">{P(16,2, big=r'6–7%')}</div>
</div></div>''', src=P(16, 3))

# 17 — факты
S[17] = slide(17, f'''<h2>{P(17,0)}</h2>
<div class="fill"><div class="row" style="gap:24px">
<div class="card stat lime xl" style="flex:1">{P(17,1, mark=[r'44%', r'117 000 женщин'])}</div>
<div class="card stat xl2" style="flex:1.25">{P(17,2, mark=[r'Каждая третья женщина'])}</div>
</div></div>''')

# 18 — память
items18 = ''.join(f'<div class="li2">{P(18,k)}</div>' for k in range(0, 4))
S[18] = slide(18, f'''<h2>{P(18,4, strip_bold=True)}</h2>
<div class="row" style="gap:24px;margin-top:22px">
<div style="width:620px">
<div class="card stat blue" style="margin-bottom:18px">{P(18,5, big=r'около 40%')}</div>
<div class="card">{items18}</div>
</div>
<div class="photo-c" style="position:static;flex:1;height:420px;transform:none"><img src="img/s18-1.jpg"></div>
</div>''')

# 19 — факторы риска деменции
items19 = ''.join(f'<div class="card chipc">{P(19,k)}</div>' for k in range(2, 14))
S[19] = slide(19, f'''<h2>{P(19,0, big=r'12')}</h2>
<div class="dt" style="margin:8px 0 18px">{P(19,1)}</div>
<div class="grid g4 f17">{items19}</div>''', src=P(19, 14))

# 20 — сон
items20 = ''.join(f'<div class="card li sm">{P(20,k, mark=[r"«[^»]+»"])}</div>' for k in range(3, 7))
S[20] = slide(20, f'''<h2>{P(20,8, strip_bold=True)}</h2>
<div class="row" style="gap:20px;margin-top:16px">
<div class="card stat blue" style="width:470px">{P(20,0, big=r'40–60%')}</div>
<div class="card" style="flex:1"><p class="sm2">{P(20,1)}</p></div>
</div>
<div class="dt" style="margin:16px 0 10px">{P(20,2)}</div>
<div class="grid g4">{items20}</div>''', src=P(20, 7))

# 21 — лечение нарушений сна
items21 = ''.join(f'<div class="li2">{P(21,k)}</div>' for k in range(1, 7))
S[21] = slide(21, f'''<h2>{P(21,0)}</h2>
<div class="row" style="gap:24px;margin-top:20px">
<div class="card" style="width:790px">{items21}</div>
<div class="photo-c" style="position:static;flex:1;height:520px;transform:none"><img src="img/s21-1.jpg"></div>
</div>''')

# 22 — три кейса
cases = ''.join(f'<div class="case"><span class="n">{i}</span>{P(22,k)}</div>' for i, k in enumerate((1, 2, 3), 1))
S[22] = slide(22, f'''<div class="sect" style="left:70px;top:110px">{P(22,0)}</div>
<div class="cases">{cases}</div>''', theme='dark')

# 23 — «Кто хочет стать миллионером»
opts = ''.join(f'<div class="opt">{P(23,k)}</div>' for k in range(4))
S[23] = slide(23, f'''<div class="fig dk" style="position:absolute;left:70px;top:120px;width:640px;height:400px"><img src="img/s23-0.png"></div>
<div class="opts">{opts}</div>''', theme='dark')

# 24 — шкала Грина
S[24] = slide(24, ''.join(img(f'img/s24-{i}.jpg', style=f'position:absolute;top:78px;left:{56+i*396}px;width:372px;height:590px') for i in range(3)))

# 25, 29 — гормональные кривые; 26 — STRAW; 39 — показания; 42 — комментарий
S[25] = slide(25, img('img/s25-0.png', style='position:absolute;left:290px;top:74px;width:700px;height:604px'))
S[29] = slide(29, img('img/s29-0.png', style='position:absolute;left:290px;top:74px;width:700px;height:604px'))
S[26] = slide(26, img('img/s26-0.jpg', style='position:absolute;left:190px;top:74px;width:900px;height:604px'))

# 27 — АМГ по возрасту
S[27] = slide(27, f'''{img('img/s27-0.jpg', style='position:absolute;left:56px;top:74px;width:620px;height:604px')}
<div class="card phys">
<div class="dt">{P(27,0)}</div>
<div class="ar"><span class="arr dn">↓</span>{P(27,1)}</div>
<div class="ar"><span class="arr up">↑</span>{P(27,2)}</div>
</div>''')

# 28 — АМГ: анализ и УЗИ
S[28] = slide(28, f'''<h2>{P(28,0, strip_bold=True)}</h2>
{img('img/s28-1.jpg', style='position:absolute;left:56px;top:250px;width:700px;height:150px')}
{img('img/s28-2.jpg', style='position:absolute;left:790px;top:150px;width:434px;height:330px')}''')

# 30 — АМГ и гормоны
def hrow(k):
    h = P(30, k)
    m = re.search(r'(→ )?(−\d+%)', h)
    if m:
        h = h[:m.start()] + f'<span class="val">{m.group(0)}</span>' + h[m.end():]
    return f'<div class="hr">{h}</div>'
rows30 = ''.join(hrow(k) for k in range(2, 8))
S[30] = slide(30, f'''<h2>{P(30,0, strip_bold=True)}</h2>
<div class="row" style="gap:22px;margin-top:18px">
<div class="card" style="width:520px"><div class="dt" style="margin-bottom:10px">{P(30,1)}</div>{rows30}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:16px;height:540px">
<div class="fig" style="flex:1.1"><img src="img/s30-2.jpg"></div>
<div class="fig" style="flex:1"><img src="img/s30-3.jpg"></div>
</div></div>''')

# 31 — красный флаг
FLAG = '<svg viewBox="0 0 40 48" width="34" height="40"><path d="M6 4v42" stroke="#14151C" stroke-width="4" stroke-linecap="round"/><path d="M8 6h26l-7 9 7 9H8z" fill="#E5484D"/></svg>'
S[31] = slide(31, f'''<h2 class="flag">{FLAG}{P(31,0, strip_bold=True)}</h2>
<div class="fill"><div class="grid g2">
<div class="card eq">{P(31,1, mark=[r'= ПНЯ'])}</div>
<div class="card eq">{P(31,2, mark=[r'= ранняя менопауза'])}</div>
</div>
<div class="card warn">{P(31,3)}</div></div>''')

# 32 — важный вопрос
S[32] = slide(32, f'''<div class="dt pinkt" style="position:absolute;left:70px;top:150px">{P(32,0, strip_bold=True)}</div>
<div class="bigq">{P(32,1)}</div>
{img('img/s32-2.jpg', style='position:absolute;left:760px;top:150px;width:460px;height:380px')}''')

# 33 — три кейса с ответами
def case33(i, k):
    h = P(33, k)
    a, b = h.split(' &gt; ', 1)
    return f'<div class="card c33"><span class="n">{i}</span><span class="q">{a}</span><span class="gt">&gt;</span><span class="ans">{b}</span></div>'
S[33] = slide(33, f'''<h2>{P(33,0)}</h2>
<div class="fill" style="gap:20px">{''.join(case33(i, k) for i, k in enumerate((1, 2, 3), 1))}</div>''')

# 34 — фото слайда «individualization»
S[34] = slide(34, '<div class="photo-c" style="width:420px;height:560px"><img src="img/s34-0.jpg"></div>', theme='dark')

# 35 — почему МГТ не всегда оптимальна
S[35] = slide(35, f'''<h2 style="width:1000px">{P(35,0)}</h2>
<div class="fill" style="top:200px"><div class="grid g3">{''.join(f'<div class="card li tall">{P(35,k)}</div>' for k in (1, 2, 3))}</div></div>''')

# 36 — подавить и заместить
S[36] = slide(36, f'''<div class="quote q36">{P(36,0, mark=[r'«подавить и заместить»'])}</div>''', theme='blueb')

# 37 — гормональные контрацептивы
items37 = ''.join(f'<div class="li2 sm">{P(37,k)}</div>' for k in range(1, 11))
S[37] = slide(37, f'''<div class="fill" style="top:70px"><p class="lead" style="width:1100px">{P(37,0, mark=[r'одна из терапий первой линии'])}</p>
<div class="card two">{items37}</div></div>''', src=P(37, 11))

# 38 — когда нужна МГТ
S[38] = slide(38, f'''<h2>{P(38,0, strip_bold=True)}</h2>
<div class="card stat blue" style="position:absolute;left:56px;top:250px;width:560px">{P(38,1, big=r'через 6 месяцев')}</div>
{img('img/s38-2.jpg', style='position:absolute;left:680px;top:74px;width:540px;height:604px')}''')

S[39] = slide(39, img('img/s39-0.png', style='position:absolute;left:340px;top:74px;width:600px;height:604px'))

# 40 — виды МГТ (режимы)
def reg(i, k):
    h = P(40, k)
    head, rest = re.split(r'(?<=\.) ', h, maxsplit=1)
    return f'<div class="card rg"><span class="n">{i}</span><div><div class="rh">{head}</div>{rest}</div></div>'
S[40] = slide(40, f'''<h2>{P(40,0, strip_bold=True)}</h2>
<div class="fill"><div class="grid g2">{''.join(reg(i, k) for i, k in enumerate(range(1, 5), 1))}</div></div>''')

# 41 — формы МГТ
ICONS = {
    1: '<svg viewBox="0 0 48 48"><rect x="6" y="17" width="36" height="14" rx="7" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><path d="M24 17v14" stroke="#14151C" stroke-width="2.5"/><path d="M24 17h11a7 7 0 010 14H24z" fill="#3D6AE8"/></svg>',
    2: '<svg viewBox="0 0 48 48"><rect x="15" y="14" width="18" height="28" rx="4" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><rect x="19" y="6" width="10" height="8" rx="2" fill="#3D6AE8" stroke="#14151C" stroke-width="2.5"/></svg>',
    3: '<svg viewBox="0 0 48 48"><rect x="14" y="18" width="16" height="24" rx="3" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><rect x="18" y="10" width="8" height="8" fill="#3D6AE8" stroke="#14151C" stroke-width="2.5"/><path d="M32 12l8-3M32 15h9M32 18l8 3" stroke="#3D6AE8" stroke-width="2.5" stroke-linecap="round"/></svg>',
}
forms = ''.join(f'<div class="card form">{ICONS[k]}<span>{P(41,k)}</span></div>' for k in (1, 2, 3))
S[41] = slide(41, f'''<h2>{P(41,0, strip_bold=True)}</h2>
<div class="forms">{forms}</div>
{img('img/s41-2.png', style='position:absolute;left:560px;top:180px;width:664px;height:380px')}''')

S[42] = slide(42, img('img/s42-0.jpg', style='position:absolute;left:330px;top:84px;width:620px;height:560px'), theme='pale')

# 43 — МГТ и риск рака
items43 = ''.join(f'<div class="li2 sm">{P(43,k)}</div>' for k in range(3, 7))
src43 = ' '.join(P(43, k) for k in range(8, 12))
S[43] = slide(43, f'''<h2>{P(43,0, strip_bold=True)}</h2>
<div class="fill" style="top:140px"><p class="lead">{P(43,1, mark=[r'919 женщин'])}</p>
<div class="row" style="gap:22px">
<div class="card" style="width:760px"><div class="dt" style="margin-bottom:8px">{P(43,2)}</div>{items43}</div>
<div class="card stat lime hr43" style="flex:1"><div>{P(43,7, mark=[r'HR 0,\d+'])}</div></div>
</div></div>''', src=src43)

# 44 — МГТ и риск тромбозов
items44 = ''.join(f'<div class="card li sm">{P(44,k, big=(r"0,09%" if k == 4 else r"1055 женщин" if k == 5 else None))}</div>' for k in range(4, 10))
S[44] = slide(44, f'''<h2>{P(44,0, strip_bold=True)}</h2>
<div class="dt" style="margin-top:6px;color:var(--blue)">{P(44,1)}</div>
<div class="fill" style="top:170px"><p class="lead">{P(44,3)}</p>
<div class="grid g3 b44">{items44}</div></div>''', src=P(44, 2))

S[45] = slide(45, img('img/s45-0.jpg', style='position:absolute;left:200px;top:74px;width:432px;height:604px')
              + img('img/s45-1.jpg', style='position:absolute;left:648px;top:74px;width:432px;height:604px'))

S[46] = slide(46, img('img/s46-0.jpg', style='position:absolute;left:56px;top:74px;width:560px;height:300px')
              + img('img/s46-1.jpg', style='position:absolute;left:56px;top:390px;width:560px;height:288px')
              + img('img/s46-2.jpg', style='position:absolute;left:640px;top:74px;width:584px;height:604px'))

# 47 — пробел в знаниях
S[47] = slide(47, f'''<div style="position:absolute;left:56px;top:110px;width:720px;display:flex;flex-direction:column;gap:20px">
<div class="card li big2">{P(47,0, mark=[r'огромным дефицитом знаний'])}</div>
<div class="card li big2">{P(47,1, mark=[r'коммерческий рынок'])}</div>
</div>
<div class="photo-c" style="left:820px;top:74px;width:404px;height:604px;transform:none"><img src="img/s47-0.jpg"></div>''')

# 48 — продаём истории
S[48] = slide(48, f'''<div style="position:absolute;left:56px;top:96px;right:56px;display:flex;flex-direction:column;gap:18px">
<div class="card li big2">{P(48,0, mark=[r'мы продаём истории'])}</div>
<div class="card li big2">{P(48,1, mark=[r'«натуральных»'])}</div>
<div class="card big2 inkc">{P(48,2)}</div>
</div>''')

# 49 — что делать
items49 = ''.join(f'<div class="card todo"><span class="box"></span>{P(49,k)}</div>' for k in range(1, 7))
S[49] = slide(49, f'''<h2>{P(49,0, strip_bold=True)}</h2>
<div class="fill"><div class="grid g2">{items49}</div></div>
<div class="dot lime" style="left:1150px;top:110px;width:60px;height:60px;transform:rotate(-10deg)"></div>''')

# 50 — ресурсы: ссылки вместо скриншотов
LINKS = [('British Menopause Society', 'https://thebms.org.uk', 'thebms.org.uk'),
         ('Доктор Карина Бондаренко', 'https://karinabondarenko.ru', 'karinabondarenko.ru')]
links = ''.join(f'<a class="card lk" href="{u}"><span class="lt">{t}</span><span class="lu">{s} ↗</span></a>' for t, u, s in LINKS)
S[50] = slide(50, f'''<h2>{P(50,0, strip_bold=True)}</h2>
<div class="fill" style="gap:22px;right:auto;width:780px">{links}</div>
<div class="dot lime" style="left:1010px;top:300px;width:130px;height:130px;transform:rotate(-12deg)"></div>
<div class="dot pink" style="left:1150px;top:220px;width:50px;height:50px;transform:rotate(14deg)"></div>
<div class="dot blue" style="left:940px;top:470px;width:44px;height:44px;transform:rotate(20deg)"></div>''')

CSS = (D / 'deck.css').read_text()
doc = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css">'
       f'<style>{CSS}</style></head><body>' + '\n'.join(S[n] for n in sorted(S)) + '</body></html>')
(D / 'deck.html').write_text(doc)

# какие абзацы спикера не попали на слайды
missing = [(n, k, text(n, k)) for n in PARAS for k in range(len(PARAS[n])) if (n, k) not in USED and (n, k) not in SKIP]
json.dump({'used': [[n, k, text(n, k)] for n, k in sorted(USED)], 'missing': missing}, open(D / 'used.json', 'w'), ensure_ascii=False)
print('slides', len(S), 'missing', missing)
