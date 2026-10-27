"""Дека вебинара 02 (Перименопауза, В. Метальникова) в стиле Miranna -> deck.html (+ render.mjs -> PDF).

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


from PIL import Image

PAD = 14   # внутренний отступ карточки с картинкой


def fig(name, w, h, cls='fig', pad=PAD):
    """Карточка, подогнанная под пропорции картинки и вписанная в рамку w×h (без пустых полей)."""
    if name.endswith('.svg'):
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', (D / name).read_text())
        iw, ih = float(m.group(1)), float(m.group(2))
    else:
        iw, ih = Image.open(D / name).size
    k = min((w - 2 * pad) / iw, (h - 2 * pad) / ih)
    fw, fh = round(iw * k) + 2 * pad, round(ih * k) + 2 * pad
    return f'<div class="{cls}" style="width:{fw}px;height:{fh}px;padding:{pad}px"><img src="{name}"></div>'


def metric(n, k, num, cls='', mark=()):
    """Карточка-метрика: цифра отдельной строкой сверху, полный текст спикера снизу."""
    return (f'<div class="card metric {cls}"><div class="mnum">{num}</div>'
            f'<div class="mtxt">{P(n, k, mark=mark)}</div></div>')


LOGO = '<img class="logo" src="logo.png">'
KICK = '<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>'


def page(n):
    """Номер страницы в PDF для слайда n оригинала: после обложки вставлен слайд «О спикере»."""
    return n if n < 2 else n + 1


def slide(n, body, theme='', src='', title=''):
    foot = f'<div class="src">{src}</div>' if src else ''
    t = f'<h2>{title}</h2>' if title else ''
    return (f'<section class="s {theme}">{KICK}{LOGO}{t}<div class="body">{body}</div>{foot}'
            f'<div class="num">{page(n):02d}</div></section>')


S = {}

# 1 — обложка
Q35 = r'35\?'
S[1] = f'''<section class="s dark cover">
<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>
<div class="kick2">ОНЛАЙН-ВСТРЕЧА №02 · 29 ОКТЯБРЯ</div>
<h1 class="ct">{P(1,0, mark=[Q35], strip_bold=True).replace(': ', ':<br>', 1)}</h1>
<div class="who"><b>Валерия Метальникова</b><br>врач-гинеколог, клиника доказательной медицины «Наше время»,<br>автор блога «Врач маминой подруги»</div>
<div class="photo"><div class="disc"></div><img src="valeria.png"></div>
<div class="dot lime" style="left:1150px;top:150px;transform:rotate(-12deg)"></div>
<div class="dot pink" style="left:1196px;top:410px;width:44px;height:44px;transform:rotate(14deg)"></div>
<div class="dot blue" style="left:690px;top:560px;width:40px;height:40px;transform:rotate(20deg)"></div>
</section>'''

# 1.5 — о спикере (данные от Валерии: образование, опыт, главная задача — со скриншота её сайта)
TIMELINE = [
    ('2017–2023', 'РНИМУ им. Н.И. Пирогова, лечебное дело'),
    ('2023–2025', 'Ординатура на кафедре акушерства и гинекологии Института хирургии под руководством Доброхотовой Ю.Э.'),
    ('', 'Роддом при ГКБ № 52, отделение экстренной гинекологии ГКБ № 1'),
    ('2024–2025', 'Ультразвуковая диагностика, УЗ-диагностика в акушерстве и гинекологии'),
    ('2025', 'Клиника «Мать и дитя», клиника Фомина'),
    ('2026 — н.в.', 'Клиника доказательной медицины «Наше время»'),
]
tl = ''.join(f'<div class="tl"><span class="ty">{html.escape(y)}</span><span class="tt">{html.escape(t)}</span></div>' for y, t in TIMELINE)
S[1.5] = f'''<section class="s notitle">{KICK}{LOGO}<div class="body">
<div class="cols" style="grid-template-columns:400px minmax(0,1fr)">
<div class="stack">
<div class="photo" style="width:400px;height:370px"><img src="valeria-sq.jpg" style="object-position:50% 22%"></div>
<div class="card mission"><div class="dt">Моя главная задача —</div><p>сделать тему женского здоровья менее табуированной, а&nbsp;гинекологию — не&nbsp;карательной, а&nbsp;бережной</p></div>
</div>
<div class="stack">
<div><div class="dt">О спикере</div><h2 style="margin-top:8px">Валерия Метальникова</h2>
<div class="sub2">Врач-гинеколог · автор блога «Врач маминой подруги»</div></div>
<div class="card tlc">{tl}</div>
</div></div></div><div class="num">02</div></section>'''

# 2 — тренды: метрики, главная (30–40% жизни) крупно слева
S[2] = slide(2, f'''<div class="g2-hero">
<div class="card metric blue hero" style="grid-row:span 2"><div class="mnum">30–40%</div><div class="mtxt">{P(2,5)}</div></div>
{metric(2,1,'12% → 22%')}
{metric(2,2,'80 лет')}
{metric(2,3,'1,2 млрд')}
{metric(2,4,'47 млн')}
</div>''', title=P(2, 0), src=P(2, 6))

# 3 — определения + схема этапов (перерисована на русский)
S[3] = slide(3, f'''<div class="cols" style="grid-template-columns:500px 1fr">
<div class="stack">
<p class="lead">{P(3,0)}</p>
<div class="card def"><div class="dt">{P(3,1)}</div><p>{P(3,2)}</p></div>
<div class="card def"><div class="dt">{P(3,3)}</div><p>{P(3,4)}</p></div>
</div>
<div class="stack center">{fig('stages.svg', 640, 350)}{fig('img/s03-1.jpg', 640, 230)}</div>
</div>''')

# 4 — средний возраст менопаузы: только карта (как обрезано в оригинале) + таблица
rows = ''
for k in range(7):
    t = text(4, k)
    USED.add((4, k))
    m = re.match(r'(.+?) - ([\d,]+) (\(.+\))', t.strip())
    rows += (f'<div class="tr"><span>{html.escape(m.group(1))}</span><b>{m.group(2)}</b>'
             f'<i>{html.escape(m.group(3))}</i></div>')
S[4] = slide(4, f'''<div class="cols" style="grid-template-columns:1fr 330px">
<div class="center">{fig('img/s04-0-crop.png', 800, 480)}</div>
<div class="card tbl">{rows}</div>
</div>''', title=P(4, 7, strip_bold=True))

# 5, 6 — пара «норма → перименопауза»: заголовок на одном месте, картинка по центру
S[5] = slide(5, '<div class="center fillc pair">' + fig('img/s05-0.png', 760, 520, cls='bare', pad=0) + '</div>',
             title=P(5, 0, strip_bold=True), theme='pairs')
S[6] = slide(6, '<div class="center fillc pair">' + fig('img/s06-0.jpg', 1000, 520, cls='bare', pad=0) + '</div>',
             title=P(6, 0, strip_bold=True), theme='pairs')

# 7 — цитата
S[7] = slide(7, f'''<div class="quote">{P(7,0, mark=[r'40–45 лет', r'4–8 лет'])}</div>''', theme='blueb full')

# 8 — не просто переход
chips8 = ''.join(f'<span class="chip">{P(8,k)}</span>' for k in range(2, 8))
S[8] = slide(8, f'''<div class="cols" style="grid-template-columns:1fr 440px">
<div class="center">{fig('img/s08-2.png', 700, 480)}</div>
<div class="stack">
<div class="card"><div class="dt">{P(8,1, strip_bold=True)}</div><div class="chips">{chips8}</div></div>
{fig('img/s08-3-crop.png', 440, 200)}
</div></div>''', title=P(8, 0, strip_bold=True))

# 9 — опрос: сначала что за опрос, потом симптомы, потом вывод 63%, источник (статья + QR на неё) внизу мелко
chips9 = ''.join(f'<div class="sym">{P(9,k)}</div>' for k in range(1, 6))
S[9] = slide(9, f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 470px">
<div class="stack">
<p class="lead9">{P(9,0, mark=[r'2406 женщин'])}</p>
<div class="syms">{chips9}</div>
</div>
<div class="card metric blue hero">{'<div class="mnum">63%</div>'}<div class="mtxt">{P(9,6)}</div></div>
</div>
<div class="srcrow">{fig('img/s09-1-crop.png', 300, 96, pad=8)}{fig('img/s09-0.png', 96, 96, pad=6)}</div>''', theme='notitle')

# 10 — LifeStance Health: пять метрик в ряд
c10 = ''.join(metric(10, k, re.search(r'\d+%', text(10, k)).group(0)) for k in range(1, 6))
S[10] = slide(10, f'<div class="g5">{c10}</div>', title=P(10, 0))

# 11 — раздел
S[11] = slide(11, f'''<div class="sect big" style="left:70px;top:230px;width:900px">{P(11,0)}</div>
<div class="dot lime" style="left:1040px;top:420px;width:120px;height:120px;transform:rotate(-14deg)"></div>
<div class="dot pink" style="left:960px;top:200px;width:56px;height:56px;transform:rotate(18deg)"></div>''', theme='blueb full')

# 12 — HARMONY
def harm(k):
    h = P(12, k)
    return re.sub(r'^(<span class="g">✓</span><span class="t">)(\w)', r'\1<span class="L">\2</span>', h)
items12 = ''.join(f'<div class="card hm">{harm(k)}</div>' for k in range(2, 9))
S[12] = slide(12, f'''<p class="lead">{P(12,0, mark=[r'HARMONY'])}</p>
<div class="dt">{P(12,1)}</div>
<div class="g4 grow">{items12}<div class="card hmw">HARMONY</div></div>''', theme='notitle')

# 13 — питание
items13 = ''.join(f'<div class="card li{" blue" if k == 5 else ""}">{P(13,k)}</div>' for k in range(1, 6))
S[13] = slide(13, f'''<p class="lead">{P(13,0, mark=[r'ZOE PREDICT'])}</p>
<div class="g2 grow c13">{items13}</div>''', title=P(13, 6, strip_bold=True))

# 14 — слайд ZOE: фото экрана выпрямлено по перспективе (img/s14-flat.png, см. flatten14.py)
S[14] = slide(14, f'<div class="center fillc">{fig("img/s14-flat.png", 1100, 600, pad=0)}</div>', theme='notitle')

# 15 — спорт: реальная МРТ бедра (Yoshiko et al., BMC Med Imaging 2017, CC BY 4.0) вместо пометки спикера
MRI = (f'<div class="mri"><figure>{fig("img/thigh-21.png", 190, 190, cls="photo", pad=0)}<figcaption>21 год</figcaption></figure>'
       f'<figure>{fig("img/thigh-71.png", 190, 190, cls="photo", pad=0)}<figcaption>71 год</figcaption></figure></div>'
       '<div class="toest">то есть</div>'
       f'<div class="center">{fig("thigh.svg", 560, 256, cls="bare", pad=0)}</div>')
S[15] = slide(15, f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 600px">
<div class="card qt"><p>{P(15,0, mark=[r'70% женщин'])}</p><p>{P(15,1, mark=[r'силовые тренировки'])}</p></div>
<div class="stack s15" style="justify-content:center">{MRI}</div>
</div>''', title=P(15, 3, strip_bold=True),
    src='МРТ: Yoshiko A. et al. Three-dimensional comparison of intramuscular fat content between young and old adults. BMC Med Imaging. 2017;17:12. doi:10.1186/s12880-017-0185-9 (CC BY 4.0)')

# 16 — силовые
S[16] = slide(16, f'''<h2 class="stmt">{P(16,0, mark=[r'профилактика инфаркта в 60'])}</h2>
<div class="g2 grow">{metric(16,1,'3–8%')}{metric(16,2,'6–7%','blue')}</div>''', theme='notitle', src=P(16, 3))

# 17 — факты
S[17] = slide(17, f'''<div class="g2 grow" style="grid-template-columns:1fr 1.2fr">
{metric(17,1,'44%','lime xl', mark=[r'117 000 женщин'])}
<div class="card textc"><div>{P(17,2, mark=[r'Каждая третья женщина'])}</div></div>
</div>''', title=P(17, 0))

# 18 — память
items18 = ''.join(f'<div class="li2">{P(18,k)}</div>' for k in range(0, 4))
S[18] = slide(18, f'''<div class="cols" style="grid-template-columns:1fr 1fr">
<div class="stack">{metric(18,5,'40%','blue row')}<div class="card">{items18}</div></div>
<div class="center">{fig('img/s18-1.jpg', 560, 480, cls='photo', pad=0)}</div>
</div>''', title=P(18, 4, strip_bold=True))

# 19 — факторы риска деменции
items19 = ''.join(f'<div class="card chipc">{P(19,k)}</div>' for k in range(2, 14))
S[19] = slide(19, f'''<div class="dt">{P(19,1)}</div>
<div class="g4 grow">{items19}</div>''', title=P(19, 0, mark=[r'^12']), src=P(19, 14))

# 20 — сон
items20 = ''.join(f'<div class="card li sm">{P(20,k, mark=[r"«[^»]+»"])}</div>' for k in range(3, 7))
S[20] = slide(20, f'''<div class="g2" style="grid-template-columns:1fr 1fr">
{metric(20,0,'40–60%','blue compact')}
<div class="card textc sm2"><div>{P(20,1)}</div></div>
</div>
<div class="dt">{P(20,2)}</div>
<div class="g4 grow">{items20}</div>''', title=P(20, 8, strip_bold=True), src=P(20, 7))

# 21 — лечение нарушений сна
items21 = ''.join(f'<div class="li2">{P(21,k)}</div>' for k in range(1, 7))
S[21] = slide(21, f'''<div class="cols" style="grid-template-columns:1fr 360px">
<div class="card">{items21}</div>
<div class="center">{fig('img/s21-1.jpg', 360, 500, cls='photo', pad=0)}</div>
</div>''', title=P(21, 0))

# 22 — три кейса
cases = ''.join(f'<div class="case"><span class="n">{i}</span>{P(22,k)}</div>' for i, k in enumerate((1, 2, 3), 1))
S[22] = slide(22, f'''<div class="sect" style="left:56px;top:120px">{P(22,0)}</div>
<div class="cases">{cases}</div>''', theme='dark full')

# 23 — «Кто хочет стать миллионером»
opts = ''.join(f'<div class="opt">{P(23,k)}</div>' for k in range(4))
S[23] = slide(23, f'''<div class="cols" style="grid-template-columns:1fr 420px;align-items:center">
<div class="center">{fig('img/s23-0.png', 700, 460, cls='photo', pad=0)}</div>
<div class="stack">{opts}</div>
</div>''', theme='dark')

# 24 — шкала Грина
S[24] = slide(24, '<div class="g3c">' + ''.join(f'<div class="center">{fig(f"img/s24-{i}.jpg", 370, 590)}</div>' for i in range(3)) + '</div>', theme='notitle')

# 25, 29 — гормональные кривые; 26 — STRAW; 39 — показания; 42 — комментарий (обрезка как в оригинале)
for n, f in ((25, 'img/s25-0-crop.png'), (29, 'img/s29-0-crop.png'), (26, 'img/s26-0.jpg'), (39, 'img/s39-0-crop.png')):
    S[n] = slide(n, f'<div class="center fillc">{fig(f, 1000, 590)}</div>', theme='notitle')
# 42 — только комментарий пузырём (текст символ в символ со скриншота)
COMMENT = 'Пока будем предупреждать якобы  остеопению ,а РМЖ сам себя вырастит.. побольше такой пропаганды...а потом в онкоцентрах очередя сумасшедшие ... Вы хоть думайте что пишите..'
S[42] = slide(42, f'''<div class="c42">
<div class="reply solo"><div class="bubble">{html.escape(COMMENT)}</div></div>
</div>''', theme='pale notitle')

# 27 — АМГ по возрасту
S[27] = slide(27, f'''<div class="cols" style="grid-template-columns:1fr 480px;align-items:center">
<div class="center">{fig('img/s27-0.jpg', 640, 590)}</div>
<div class="card phys">
<div class="dt">{P(27,0)}</div>
<div class="ar"><span class="arr dn">↓</span>{P(27,1)}</div>
<div class="ar"><span class="arr up">↑</span>{P(27,2)}</div>
</div></div>''', theme='notitle')

# 28 — АМГ: анализ и УЗИ
S[28] = slide(28, f'''<div class="cols" style="grid-template-columns:1fr 440px;align-items:center">
<div class="center">{fig('img/s28-1.jpg', 700, 200)}</div>
<div class="center">{fig('img/s28-2.jpg', 440, 420)}</div>
</div>''', title=P(28, 0, strip_bold=True))

# 30 — АМГ и гормоны
def hrow(k):
    h = P(30, k)
    m = re.search(r'(→ )?(−\d+%)', h)
    if m:
        h = h[:m.start()] + f'<span class="val">{m.group(0)}</span>' + h[m.end():]
    return f'<div class="hr">{h}</div>'
rows30 = ''.join(hrow(k) for k in range(2, 8))
S[30] = slide(30, f'''<div class="cols" style="grid-template-columns:500px 1fr">
<div class="card"><div class="dt" style="margin-bottom:10px">{P(30,1)}</div>{rows30}</div>
<div class="stack center">{fig('img/s30-2.jpg', 640, 270)}{fig('img/s30-3.jpg', 640, 240)}</div>
</div>''', title=P(30, 0, strip_bold=True))

# 31 — красный флаг
FLAG = '<svg viewBox="0 0 40 48" width="34" height="40"><path d="M6 4v42" stroke="#14151C" stroke-width="4" stroke-linecap="round"/><path d="M8 6h26l-7 9 7 9H8z" fill="#E5484D"/></svg>'
S[31] = slide(31, f'''<div class="stack grow" style="justify-content:center"><div class="g2">
<div class="card eq"><div>{P(31,1, mark=[r'= ПНЯ'])}</div></div>
<div class="card eq"><div>{P(31,2, mark=[r'= ранняя менопауза'])}</div></div>
</div>
<div class="card warn">{P(31,3)}</div></div>''', title=FLAG + P(31, 0, strip_bold=True), theme='flag')

# 32 — важный вопрос
S[32] = slide(32, f'''<div class="cols" style="grid-template-columns:1fr 480px;align-items:center">
<div><div class="dt">{P(32,0, strip_bold=True)}</div><div class="bigq">{P(32,1)}</div></div>
<div class="center">{fig('img/s32-2.jpg', 480, 400)}</div>
</div>''', theme='notitle')

# 33 — три кейса с ответами
def case33(i, k):
    h = P(33, k)
    a, b = h.split(' &gt; ', 1)
    return f'<div class="card c33"><span class="n">{i}</span><span class="q">{a}</span><span class="gt">&gt;</span><span class="ans">{b}</span></div>'
S[33] = slide(33, f'''<div class="stack grow" style="justify-content:center">{''.join(case33(i, k) for i, k in enumerate((1, 2, 3), 1))}</div>''', title=P(33, 0))

# 34 — слайд «individualization»: фото экрана выпрямлено (flatten34.py)
S[34] = slide(34, f'<div class="center fillc">{fig("img/s34-flat.png", 1100, 600, cls="photo", pad=0)}</div>', theme='dark notitle')

# 35 — почему МГТ не всегда оптимальна
S[35] = slide(35, f'''<div class="g3c grow">{''.join(f'<div class="card li tall">{P(35,k)}</div>' for k in (1, 2, 3))}</div>''', title=P(35, 0))

# 36 — подавить и заместить
S[36] = slide(36, f'''<div class="quote q36">{P(36,0, mark=[r'«подавить и заместить»'])}</div>''', theme='blueb full')

# 37 — гормональные контрацептивы
items37 = ''.join(f'<div class="li2">{P(37,k)}</div>' for k in range(1, 11))
S[37] = slide(37, f'''<p class="lead">{P(37,0, mark=[r'одна из терапий первой линии'])}</p>
<div class="card two grow">{items37}</div>''', theme='notitle', src=P(37, 11))

# 38 — когда нужна МГТ
S[38] = slide(38, f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 520px">
{metric(38,1,'6 месяцев','blue hero m38')}
<div class="center">{fig('img/s38-2.jpg', 520, 520)}</div>
</div>''', title=P(38, 0, strip_bold=True))

# 40 — виды МГТ (режимы)
def reg(i, k):
    h = P(40, k)
    head, rest = re.split(r'(?<=\.) ', h, maxsplit=1)
    return f'<div class="card rg"><span class="n">{i}</span><div><div class="rh">{head}</div>{rest}</div></div>'
S[40] = slide(40, f'''<div class="g2 grow">{''.join(reg(i, k) for i, k in enumerate(range(1, 5), 1))}</div>''', title=P(40, 0, strip_bold=True))

# 41 — формы МГТ
ICONS = {
    1: '<svg viewBox="0 0 48 48"><rect x="6" y="17" width="36" height="14" rx="7" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><path d="M24 17v14" stroke="#14151C" stroke-width="2.5"/><path d="M24 17h11a7 7 0 010 14H24z" fill="#3D6AE8"/></svg>',
    2: '<svg viewBox="0 0 48 48"><rect x="15" y="14" width="18" height="28" rx="4" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><rect x="19" y="6" width="10" height="8" rx="2" fill="#3D6AE8" stroke="#14151C" stroke-width="2.5"/></svg>',
    3: '<svg viewBox="0 0 48 48"><rect x="14" y="18" width="16" height="24" rx="3" fill="#D6E2FC" stroke="#14151C" stroke-width="2.5"/><rect x="18" y="10" width="8" height="8" fill="#3D6AE8" stroke="#14151C" stroke-width="2.5"/><path d="M32 12l8-3M32 15h9M32 18l8 3" stroke="#3D6AE8" stroke-width="2.5" stroke-linecap="round"/></svg>',
}
forms = ''.join(f'<div class="card form">{ICONS[k]}<span>{P(41,k)}</span></div>' for k in (1, 2, 3))
S[41] = slide(41, f'''<div class="cols" style="grid-template-columns:380px 1fr;align-items:center">
<div class="stack">{forms}</div>
<div class="center">{fig('img/s41-2.png', 740, 470, cls='photo', pad=0)}</div>
</div>''', title=P(41, 0, strip_bold=True))

# 43 — МГТ и риск рака
items43 = ''.join(f'<div class="li2">{P(43,k)}</div>' for k in range(3, 7))
src43 = ' '.join(P(43, k) for k in range(8, 12))
S[43] = slide(43, f'''<p class="lead">{P(43,1, mark=[r'919 женщин'])}</p>
<div class="cols grow" style="grid-template-columns:1fr 380px">
<div class="card"><div class="dt" style="margin-bottom:6px">{P(43,2)}</div>{items43}</div>
{metric(43,7,'0,90 · 0,87','lime hero43')}
</div>''', title=P(43, 0, strip_bold=True), src=src43)

# 44 — МГТ и риск тромбозов
items44 = (metric(44, 4, '0,09%', 'blue') + metric(44, 5, '1 / 1055')
           + ''.join(f'<div class="card li">{P(44,k)}</div>' for k in range(6, 10)))
S[44] = slide(44, f'''<div class="dt">{P(44,1)}</div>
<p class="lead">{P(44,3)}</p>
<div class="g44 grow">{items44}</div>''', title=P(44, 0, strip_bold=True), src=P(44, 2))

S[45] = slide(45, '<div class="row center fillc" style="gap:24px">' + fig('img/s45-0.jpg', 440, 590) + fig('img/s45-1.jpg', 440, 590) + '</div>', theme='notitle')

S[46] = slide(46, f'''<div class="cols" style="grid-template-columns:1fr 1fr;align-items:center">
<div class="stack center">{fig('img/s46-0.jpg', 560, 280)}{fig('img/s46-1.jpg', 560, 300)}</div>
<div class="center">{fig('img/s46-2.jpg', 580, 590)}</div>
</div>''', theme='notitle')

# 47 — пробел в знаниях
S[47] = slide(47, f'''<div class="cols" style="grid-template-columns:1fr 420px">
<div class="stack" style="justify-content:center">
<div class="card li big2">{P(47,0, mark=[r'огромным дефицитом знаний'])}</div>
<div class="card li big2">{P(47,1, mark=[r'коммерческий рынок'])}</div>
</div>
<div class="center">{fig('img/s47-0.jpg', 420, 590, cls='photo', pad=0)}</div>
</div>''', theme='notitle')

# 48 — продаём истории
S[48] = slide(48, f'''<div class="stack grow" style="justify-content:center">
<div class="card li big2">{P(48,0, mark=[r'мы продаём истории'])}</div>
<div class="card li big2">{P(48,1, mark=[r'«натуральных»'])}</div>
<div class="card big2 inkc">{P(48,2)}</div>
</div>''', theme='notitle')

# 49 — что делать
items49 = ''.join(f'<div class="card todo"><span class="box"></span>{P(49,k)}</div>' for k in range(1, 7))
S[49] = slide(49, f'<div class="g2 grow">{items49}</div>', title=P(49, 0, strip_bold=True))

# 50 — ресурсы: ссылки из оригинала + все источники, упомянутые на слайдах (номер слайда слева).
# Где на слайде указаны только авторы/год и полных данных найти не удалось — пишем как на слайде.
LINKS = [('British Menopause Society', 'https://thebms.org.uk', 'thebms.org.uk'),
         ('Доктор Карина Бондаренко', 'https://karinabondarenko.ru', 'karinabondarenko.ru')]
links = ''.join(f'<a class="card lk" href="{u}"><span class="lt">{t}</span><span class="lu">{s} ↗</span></a>' for t, u, s in LINKS)
REFS = [
    ('02', 'Schneider H.P.G., Birkhäuser M. Quality of life in climacteric women. Climacteric. 2017. doi:10.1080/13697137.2017.1279599'),
    ('04', 'Schoenaker D.A. et al. Socioeconomic position, lifestyle factors and age at natural menopause. Int J Epidemiol. 2014;43(5):1542–1562'),
    ('08', 'Thurston R.C. et al. Menopause as a biological and psychological transition. Nat Rev Psychol. 2025;4:530–543'),
    ('09', 'Coslov N., Richardson M.K., Woods N.F. “Not feeling like myself” in perimenopause. Menopause. 2024;31(5):390–398'),
    ('10', 'LifeStance Health — опрос'),
    ('13', 'Bermingham K.M. et al. Menopause is associated with postprandial metabolism, metabolic health and lifestyle: the ZOE PREDICT study. EBioMedicine. 2022;85:104303'),
    ('14', 'Donato et al., 2006'),
    ('15', 'Yoshiko A. et al. Three-dimensional comparison of intramuscular fat content between young and old adults. BMC Med Imaging. 2017;17:12'),
    ('16', 'El Khoudary S.R. et al. The menopause transition and women’s health at midlife: a progress report from SWAN. Menopause. 2019;26(10):1213–1227'),
    ('17', 'JACC, июнь 2026 — силовые тренировки и риск инфаркта, 117 000 женщин'),
    ('19', 'Livingston G. et al. Dementia prevention, intervention, and care: 2020 report of the Lancet Commission. Lancet. 2020;396:413–446'),
    ('20', 'Williams & Maki, 2025 — обзор о когнитивных изменениях, сне и настроении в менопаузальном переходе'),
    ('30', 'Hariton E. et al. Anti-Müllerian hormone levels among contraceptive users. Am J Obstet Gynecol. 2021;225(5):515.e1–515.e10'),
    ('37', 'Grandi G. et al. Contraception During Perimenopause: Practical Guidance. Int J Womens Health. 2022;14:913–929'),
    ('43', 'Regev-Sadeh S. et al. Hormone Therapy After Oophorectomy and Breast Cancer Risk in Women With BRCA Pathogenic Variant. JAMA Netw Open. 2026;9(4):e265648'),
    ('44', 'Berggreen J. et al. Contemporary menopausal hormone therapy and thrombotic disease. BMJ. 2026;394:e100688'),
    ('45', 'Шляхто Е.В., Дедов И.И., Серов В.Н. и др. Российские критерии приемлемости назначения МГТ пациенткам с сердечно-сосудистыми и метаболическими заболеваниями. Согласительный документ. Проблемы эндокринологии'),
    ('46', 'Доктор Карина Бондаренко: «В России зарегистрирован элинзанетант», karinabondarenko.ru'),
]
ref = lambda n, t: f'<div class="ref"><span class="rn">{page(int(n)):02d}</span><span>{html.escape(t)}</span></div>'
refs = ''.join(f'<div class="rcol">{"".join(ref(n, t) for n, t in part)}</div>' for part in (REFS[:9], REFS[9:]))
S[50] = slide(50, f'''<div class="lk2">{links}</div>
<div class="dt">Источники · номер слайда слева</div>
<div class="refs grow">{refs}</div>''', title=P(50, 0, strip_bold=True))

CSS = (D / 'deck.css').read_text()
doc = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css">'
       f'<style>{CSS}</style></head><body>' + '\n'.join(S[n] for n in sorted(S)) + '</body></html>')
(D / 'deck.html').write_text(doc)

# какие абзацы спикера не попали на слайды
missing = [(n, k, text(n, k)) for n in PARAS for k in range(len(PARAS[n])) if (n, k) not in USED and (n, k) not in SKIP]
json.dump({'used': [[n, k, text(n, k)] for n, k in sorted(USED)], 'missing': missing}, open(D / 'used.json', 'w'), ensure_ascii=False)
print('slides', len(S), 'missing', missing)
