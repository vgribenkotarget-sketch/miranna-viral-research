"""Дека вебинара 03 «Я тебя люблю, но секса не хочу» (Ангелина Прыткова) в стиле Miranna -> deck.html (+ render.mjs -> PDF).

Стиль и токены — как у деки вебинара 02 (deck.css скопирован), плюс линейные иконки для разделения пунктов.
Текст спикера берётся из source.txt (выгрузка source.docx) построчно; правятся только опечатки/пунктуация из FIX.
Служебные пометки спикеру (слайд 10 «Предложить слушательницам…», слово «Подчеркнуть:» на слайде 17) на слайды не выносятся —
см. NOTES. verify: каждая строка спикера попадает в USED (print в конце).
python3 build.py && node render.mjs   (PREVIEW=1 node render.mjs — ещё PNG-превью в preview/)"""
import html, os, pathlib, re
ILL = os.environ.get('ILL', '1') == '1'   # ILL=0 — версия без иллюстраций и мемов

D = pathlib.Path(__file__).parent
FIX = [('Sex &amp; Marital', 'Sex & Marital')]
NOTES = {'Предложить слушательницам выписать по 3 своих «газа» и «тормоза»'}

# ---------- разбор source.txt ----------
SL, BL, REFS, cur = {}, {}, [], None
mode = None
for raw in (D / 'source.txt').read_text().splitlines():
    t = raw.split(' | ', 1)[1] if ' | ' in raw else raw
    for a, b in FIX:
        t = t.replace(a, b)
    t = t.strip()
    m = re.match(r'Слайд (\d+)\s*·\s*(.+)', t)
    if m:
        cur = int(m.group(1)); SL[cur] = {'title': m.group(2).strip(), 'L': []}; mode = 'slide'; continue
    m = re.match(r'Блок (\d+)\.\s*(.+)', t)
    if m:
        BL[int(m.group(1))] = m.group(2).strip(); continue
    if t == 'Источники':
        mode = 'refs'; continue
    if t.startswith('Спасибо!'):
        SL['end'] = {'title': t, 'L': []}; cur = 'end'; continue
    if mode == 'refs':
        REFS.append(t.lstrip('•').strip()); continue
    if cur is None or t in ('.', '') or t in NOTES:
        continue
    SL[cur]['L'].append(t.lstrip('•').strip())

USED = set()


def L(n, k):
    USED.add((n, k))
    return SL[n]['L'][k]


def E(s):
    e = html.escape(s)
    e = re.sub(r'\[(\d+)\]', r'<sup class="rf">[\1]</sup>', e)
    return e


def T(n):
    return E(SL[n]['title'])


# ---------- иконки (линейные, 24×24) ----------
IC = {
    'heart': 'M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z',
    'flame': 'M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z',
    'moon': 'M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z',
    'pill': 'm10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z M8.5 8.5l7 7',
    'msg': 'M7.9 20A9 9 0 1 0 4 16.1L2 22Z',
    'search': 'M11 3a8 8 0 1 0 0 16a8 8 0 1 0 0-16 M21 21l-4.3-4.3',
    'battery': 'M4 7h13a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2z M22 11v2 M6 11v2',
    'repeat': 'm17 2 4 4-4 4 M3 11v-1a4 4 0 0 1 4-4h14 m7 22-4-4 4-4 M21 13v1a4 4 0 0 1-4 4H3',
    'users': 'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2 M9 3a4 4 0 1 0 0 8a4 4 0 1 0 0-8 M22 21v-2a4 4 0 0 0-3-3.87 M16 3.13a4 4 0 0 1 0 7.75',
    'steth': 'M4.8 2.3A.3.3 0 1 0 5 2H4a2 2 0 0 0-2 2v5a6 6 0 0 0 6 6 6 6 0 0 0 6-6V4a2 2 0 0 0-2-2h-1a.2.2 0 1 0 .3.3 M8 15v1a6 6 0 0 0 6 6 6 6 0 0 0 6-6v-4 M20 8a2 2 0 1 0 0 4a2 2 0 1 0 0-4',
    'alert': 'M12 9v4 M12 17h.01 M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z',
    'check': 'M20 6 9 17l-5-5',
    'x': 'M18 6 6 18 M6 6l12 12',
    'spark': 'M12 3l1.9 5.8L20 10l-6.1 1.2L12 17l-1.9-5.8L4 10l6.1-1.2z',
    'brain': 'M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 4.44-2.04Z M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-4.44-2.04Z',
    'hand': 'M18 11V6a2 2 0 0 0-4 0v5 M14 10V4a2 2 0 0 0-4 0v6 M10 10.5V6a2 2 0 0 0-4 0v8 M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15',
    'home': 'M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z M9 22V12h6v10',
    'clock': 'M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20 M12 6v6l4 2',
    'gift': 'M20 12v10H4V12 M2 7h20v5H2z M12 22V7 M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z',
    'cal': 'M3 4h18v18H3z M16 2v4 M8 2v4 M3 10h18',
    'drop': 'M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z',
    'thermo': 'M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0Z',
    'zap': 'M13 2 3 14h9l-1 8 10-12h-9l1-8z',
    'shield': 'M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10',
    'q': 'M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20 M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3 M12 17h.01',
    'link': 'M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7 M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7',
    'weight': 'M12 5a3 3 0 1 0 0 6a3 3 0 1 0 0-6 M6.5 8h11l2.5 13H4z',
    'eye': 'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z M12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6',
    'grad': 'M22 10 12 5 2 10l10 5 10-5z M6 12v5c3 3 9 3 12 0v-5',
    'globe': 'M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20 M2 12h20 M12 2a15 15 0 0 1 0 20 M12 2a15 15 0 0 0 0 20',
    'book': 'M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20',
    'sun': 'M12 8a4 4 0 1 0 0 8a4 4 0 1 0 0-8 M12 2v2 M12 20v2 M4.9 4.9l1.4 1.4 M17.7 17.7l1.4 1.4 M2 12h2 M20 12h2 M4.9 19.1l1.4-1.4 M17.7 6.3l1.4-1.4',
}


def ic(name, cls=''):
    return (f'<span class="ic {cls}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{IC[name]}"/></svg></span>')


LOGO = '<img class="logo" src="logo.png">'
KICK = '<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>'
PAGE = [0]


def slide(body, title='', theme='', src=''):
    PAGE[0] += 1
    t = f'<h2>{title}</h2>' if title else ''
    foot = f'<div class="src">{src}</div>' if src else ''
    return (f'<section class="s {theme}">{KICK}{LOGO}{t}<div class="body">{body}</div>{foot}'
            f'<div class="num">{PAGE[0]:02d}</div></section>')


def items(n, ks, icons, cls='icard'):
    return ''.join(f'<div class="card {cls}">{ic(i)}<div class="t">{E(L(n, k))}</div></div>' for k, i in zip(ks, icons))


def statement(n, k, cls='blue'):
    return f'<div class="card stmt {cls}">{ic("spark", "lg")}<div>{E(L(n, k))}</div></div>'


SECT_ILL = {  # Microsoft Fluent Emoji 3D (MIT), ill/
    1: ['low_battery_3d.png'], 2: ['fire_3d.png'], 3: ['alarm_clock_3d.png', 'hot_beverage_3d.png'],
    4: ['speech_balloon_3d.png', 'left_speech_bubble_3d.png'], 5: ['feather_3d.png'],
}


BTW = ' style="width:1100px"'


def section(k):
    PAGE[0] += 1
    ims = SECT_ILL[k] if ILL else []
    art = ''.join(f'<img class="si si{i}" src="ill/{f}">' for i, f in enumerate(ims))
    return (f'<section class="s blueb sectn">{KICK}{LOGO}<div class="bn">Блок {k}</div>'
            f'<div class="bt"{BTW if not ims else ""}>{E(BL[k])}</div>' + (f'<div class="sart n{len(ims)}"><div class="sdisc"></div>{art}</div>' if ims else '') +
            f'<div class="num">{PAGE[0]:02d}</div></section>')


S = []

# 1 — обложка
PAGE[0] += 1
S.append(f'''<section class="s dark cover">
<div class="kick">MIRANNA · БИОХАКИНГ-КЛУБ</div>
<div class="kick2">ОНЛАЙН-ВСТРЕЧА №03 · 12 НОЯБРЯ</div>
<h1 class="ct">{E(L(1, 0))}</h1>
<div class="csub">{E(L(1, 1))}</div>
<div class="who">{E(L(1, 2))}</div>
<div class="ph3"><div class="disc"></div><img src="angelina.jpg"></div>
<div class="dot lime" style="left:1150px;top:120px;transform:rotate(-12deg)"></div>
<div class="dot pink" style="left:1200px;top:560px;width:44px;height:44px;transform:rotate(14deg)"></div>
<div class="dot blue" style="left:700px;top:600px;width:40px;height:40px;transform:rotate(20deg)"></div>
</section>''')

# 2 — о спикере (био из Google Doc «Био Прыткова Ангелина Алексеевна», 11.11)
ABOUT_ROWS = [
    ('globe', 'Шесть лет опыта, в том числе три года в Южной Америке'),
    ('grad', 'РостГМУ, «Лечебное дело». Дополнительная подготовка по сексологии, когнитивно-поведенческой терапии сексуальных трудностей в паре и секс-терапии нарушений оргазма'),
    ('users', 'Член Ассоциации специалистов по хронической тазовой боли'),
    ('msg', 'Автор Telegram-канала «Сексолог против секса»'),
    ('book', 'Готовит к выпуску в 2027 году книгу «Твоё тело изнутри: честно о тазовом дне и женском здоровье» (издательство «Эксмо»)'),
]
WORKS = ['снижение желания', 'трудности с возбуждением и оргазмом', 'боль при близости', 'ощущение, что секс стал обязанностью']
arows = ''.join(f'<div class="ab">{ic(i)}<div>{E(t)}</div></div>' for i, t in ABOUT_ROWS)
achips = ''.join(f'<span class="chip">{E(w)}</span>' for w in WORKS)
PAGE[0] += 1
S.append(f'''<section class="s notitle">{KICK}{LOGO}<div class="body">
<div class="cols" style="grid-template-columns:380px minmax(0,1fr)">
<div class="stack" style="justify-content:flex-start">
<div class="photo" style="width:380px;height:330px"><img src="angelina.jpg" style="object-position:50% 30%"></div>
<div class="card mission"><div class="dt">На встрече поможет</div><p>разобраться, что мешает желанию и удовольствию, как говорить о своих потребностях и с чего начать — без обязанности хотеть чаще, чувства вины и советов «просто больше стараться» ради партнёра.</p></div>
</div>
<div class="stack" style="justify-content:flex-start;gap:16px">
<div><div class="dt">О спикере</div><h2 style="margin-top:6px">Ангелина Прыткова</h2>
<div class="sub2">Сексолог с медицинским образованием, специалист по тазовому дну московской клиники «Наше время»</div></div>
<div class="card abc">{arows}</div>
<div><div class="dt" style="font-size:12px">Работает с вопросами, о которых сложно заговорить</div><div class="chips">{achips}</div></div>
</div></div></div><div class="num">{PAGE[0]:02d}</div></section>''')

# 2 — о чём поговорим
S.append(slide(f'<div class="g3c agenda">{items(2, range(6), ["search", "flame", "battery", "msg", "shield", "gift"])}</div>', T(2)))

# 3 — миф
HF = '<div class="hf"><img src="ill/red_heart_3d.png"><span>≠</span><img src="ill/fire_3d.png"></div>' if ILL else ic('heart', 'lg')
S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 440px">
<div class="stack"><p class="lead">{E(L(3, 0))}</p>
{items(3, [1, 2, 3], ["search", "x", "hand"], "icard row")}</div>
<div class="card stmt blue big">{HF}<div>{E(L(3, 4))}</div></div></div>''',
               f'<span class="mythw">Миф:</span> {T(3).split("Миф: ", 1)[1]}', theme='myth'))

# 4 — исследования
S.append(slide(f'''<div class="g3c solo">
<div class="card metric"><div class="mnum">34%</div><div class="mtxt">{E(L(4, 0))}</div></div>
<div class="card metric blue"><div class="mnum">{ic("spark", "lg w")}</div><div class="mtxt">{E(L(4, 1))}</div></div>
<div class="card metric"><div class="mnum">706</div><div class="mtxt">{E(L(4, 2))}</div></div></div>''', T(4)))

# 5 — не только гормоны
S.append(slide(f'''<p class="lead">{E(L(5, 0))}</p>
<div class="g3c" style="flex:none">
<div class="card metric"><div class="mnum">×5</div><div class="mtxt">{E(L(5, 1))}</div></div>
<div class="card metric"><div class="mnum">×4,6</div><div class="mtxt">{E(L(5, 2))}</div></div>
<div class="card metric"><div class="mnum">×2</div><div class="mtxt">{E(L(5, 3))}</div></div></div>
<div class="g2" style="flex:none">{items(5, [4, 5], ["cal", "heart"], "icard row")}</div>''', T(5)))

# блок 1
S.append(section(1))
# 6 — таблица
rows = ''
icons6 = ['battery', 'repeat', 'users', 'alert', 'steth']
for r, k in enumerate(range(2, 12, 2)):
    flag = ' flag' if r >= 3 else ''
    rows += (f'<div class="trw{flag}">{ic(icons6[r])}<div class="c1">{E(L(6, k))}</div>'
             f'<div class="arw">→</div><div class="c2">{E(L(6, k + 1))}</div></div>')
S.append(slide(f'''<div class="card tab6"><div class="trh"><span></span><div class="c1">{E(L(6, 0))}</div><div></div><div class="c2">{E(L(6, 1))}</div></div>{rows}</div>''', T(6)))
# 7 — самопроверка
def qc(i):
    return f'<div class="card qc"><span class="qn">{i + 1}</span><div>{E(L(7, i))}</div></div>'
def ck(n, k):
    return f'<div class="ck">{ic("check")}<div>{E(L(n, k))}</div></div>'
def cr(k, i):
    return f'<div class="card cr">{ic(i)}<div>{E(L(8, k))}</div></div>' + ('<div class="plus">+</div>' if k < 3 else '')
QG = ''.join(qc(i) for i in range(5))
S.append(slide(f'<div class="qgrid">{QG}</div>', T(7)))
# 8 — расстройство
S.append(slide(f'''<p class="lead">{E(L(8, 0))}</p>
<div class="crit">{''.join(cr(k, i) for k, i in zip([1, 2, 3], ["clock", "alert", "search"]))}</div>
<div class="card stmt lime">{ic("check", "lg")}<div>{E(L(8, 4))}</div></div>''', T(8)))

# блок 2
S.append(section(2))
# 9 — спонтанное / отзывчивое + модель Басон
basson = L(9, 2)
head, chain = basson.split(': ', 1)
steps = [s.strip().rstrip('.') for s in chain.split('→')]
flow = ''.join(f'<div class="stp"><span class="sn">{i + 1}</span>{E(s)}</div>' + ('<div class="sa">→</div>' if i < len(steps) - 1 else '') for i, s in enumerate(steps))
S.append(slide(f'''<div class="g2" style="flex:none">{items(9, [0, 1], ["zap", "hand"], "icard row")}</div>
<div class="card basson"><div class="dt">{E(head)}</div><div class="flow">{flow}</div></div>
<div class="card stmt blue">{ic("check", "lg")}<div>{E(L(9, 3))}</div></div>''', T(9)))
# 10 — газ и тормоз
def pedal(w, h, col):
    ribs = ''.join(f'<rect x="{w*0.18:.0f}" y="{10 + i*(h-20)/6:.0f}" width="{w*0.64:.0f}" height="5" rx="2.5" fill="rgba(0,0,0,.18)"/>' for i in range(1, 6))
    return (f'<svg class="pd" width="{w + 10}" height="{h + 40}" viewBox="0 0 {w + 10} {h + 40}">'
            f'<rect x="{w/2 - 3:.0f}" y="0" width="16" height="30" rx="4" fill="#9AA3B8"/>'
            f'<rect x="5" y="22" width="{w}" height="{h}" rx="16" fill="{col}" stroke="#14151C" stroke-width="4"/>'
            f'<g transform="translate(5,22)">{ribs}</g></svg>')
PEDAL_GAS = pedal(64, 150, '#9BD60B')
PEDAL_BRAKE = pedal(120, 100, '#FF7A85')
if not ILL:
    PEDAL_GAS, PEDAL_BRAKE = ic('flame', 'lg'), ic('hand', 'lg')
S.append(slide(f'''<p class="lead">{E(L(10, 0))}</p>
<div class="g2"><div class="card pedal gas">{PEDAL_GAS}<div>{E(L(10, 1))}</div></div>
<div class="card pedal brake">{PEDAL_BRAKE}<div>{E(L(10, 2))}</div></div></div>
<div class="card stmt blue">{ic("spark", "lg")}<div>{E(L(10, 3))}</div></div>''', T(10)))
# 11 — тело и голова
S.append(slide(f'<div class="g3c solo">{items(11, [0, 1, 2], ["brain", "drop", "check"], "icard tall")}</div>', T(11)))
# 12 — удовольствие
S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr)">
<div class="stack">{items(12, [0, 2], ["spark", "heart"], "icard row")}
<div class="card stmt blue">{ic("check", "lg")}<div>{E(L(12, 3))}</div></div></div>
<div class="card gap"><div class="bars"><div class="bar"><div class="bv" style="height:95%"><b>95%</b></div><span>мужчины</span></div>
<div class="bar"><div class="bv w" style="height:65%"><b>65%</b></div><span>женщины</span></div></div>
<div class="mtxt">{E(L(12, 1))}</div></div></div>''', T(12)))

# блок 3
S.append(section(3))
# 13 — стресс
TABS = ['Записать к врачу', 'Подарок свекрови', 'Кружок в среду', 'Что на ужин?', 'Желание']
def tab(i, t):
    last = i == len(TABS) - 1
    spin = '<i class="spin"></i>' if last else ''
    return f'<div class="tab{" ld" if last else ""}">{spin}{t}<b>×</b></div>'
TABH = ''.join(tab(i, t) for i, t in enumerate(TABS))
if not ILL:
    S.append(slide(f'''<div class="g3c" style="flex:none">{items(13, [0, 1, 2], ["zap", "brain", "home"], "icard tall")}</div>
<div class="card stmt blue">{ic("users", "lg")}<div>{E(L(13, 3))}</div></div>''', T(13)))
else: S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 560px">
<div class="stack">{items(13, [0, 1, 2], ["zap", "brain", "home"], "icard row")}
<div class="card stmt blue">{ic("users", "lg")}<div>{E(L(13, 3))}</div></div></div>
<div class="brw"><div class="bdots"><i></i><i></i><i></i><span>47 вкладок</span></div><div class="tabs">{TABH}</div>
<div class="bbody"><div class="ld2"><i class="spin big"></i></div></div></div></div>''', T(13)))
# 14 — сон
SLEEP = '<div class="sleepart"><img src="ill/crescent_moon_3d.png"><img class="z" src="ill/zzz_3d.png"></div>' if ILL else ''
S.append(slide(f'''<div class="cols" style="grid-template-columns:420px minmax(0,1fr)">
<div class="card metric blue hero"><div class="mnum">+14%</div><div class="mtxt">{E(L(14, 0))}</div></div>
<div class="stack">{SLEEP}{items(14, [1], ["moon"], "icard row")}
<div class="card stmt lime">{ic("moon", "lg")}<div>{E(L(14, 2))}</div></div></div></div>''', T(14)))
# 15 — лекарства
S.append(slide(f'''<p class="lead">{E(L(15, 0))}</p>
<div class="g3c" style="flex:none">{items(15, [1, 2, 3], ["pill", "pill", "pill"], "icard tall s19")}</div>
<div class="card warn2">{ic("alert", "lg")}<div>{E(L(15, 4))}</div></div>''', T(15)))
# 16 — гормоны и периоды жизни
S.append(slide(f'<div class="g2r">{items(16, range(5), ["drop", "thermo", "zap", "battery", "alert"], "icard row")}</div>', T(16)))
# 17 — когда к врачу (служебное «Подчеркнуть:» убрано)
note17 = L(17, 6).replace('Подчеркнуть: ', '', 1)
note17 = note17[0].upper() + note17[1:]
S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 400px">
<div class="card chk">{''.join(ck(17, k) for k in range(6))}</div>
<div class="card stmt blue big">{ic("steth", "lg")}<div>{E(note17)}</div></div></div>''', T(17)))

# блок 4
S.append(section(4))
# 18, 19 — фразы
def bubbles(n, ks):
    return ''.join(f'<div class="bub">{E(L(n, k))}</div>' for k in ks)
S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 420px">
<div class="bubs">{bubbles(18, range(4))}</div>
<div class="card rules">{ic("msg", "lg")}<div>{E(L(18, 4))}</div></div></div>''', T(18)))
S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 420px">
<div class="bubs">{bubbles(19, range(4))}</div>
<div class="card stmt blue big">{ic("heart", "lg")}<div>{E(L(19, 4))}</div></div></div>''', T(19)))

# блок 5
S.append(section(5))
# 20 — почему «надо» выключает
if not ILL:
    S.append(slide(f'<div class="g3c solo">{items(20, [0, 1, 2], ["x", "hand", "brain"], "icard tall")}</div>', T(20)))
else: S.append(slide(f'''<div class="cols" style="grid-template-columns:minmax(0,1fr) 440px">
<div class="stack">{items(20, [0, 1, 2], ["x", "hand", "brain"], "icard row")}</div>
<div class="fridge"><div class="stick"><div class="mag"></div><div class="sl">✓ оплатить коммуналку</div><div class="sl">✓ купить молоко</div><div class="sl">✓ записать сына к стоматологу</div><div class="sl un">☐ секс (вторник)</div></div></div></div>''', T(20)))
# 21 — что помогает
S.append(slide(f'<div class="g2r">{items(21, range(5), ["heart", "hand", "users", "home", "msg"], "icard row")}</div>', T(21)))
# 22 — главное
CK22 = ''.join(ck(22, k) for k in range(5))
S.append(slide(f'<div class="card chk big">{CK22}</div>', T(22)))

# 23 — спасибо
PAGE[0] += 1
S.append(f'''<section class="s dark cover">{KICK}
<h1 class="ct" style="top:220px">{E(SL["end"]["title"])}</h1>
<div class="who" style="top:400px">{E(SL["end"]["L"][0])}</div>
<div class="ph3"><div class="disc"></div><img src="angelina.jpg"></div>
<div class="dot lime" style="left:1150px;top:120px;transform:rotate(-12deg)"></div>
<div class="num">{PAGE[0]:02d}</div></section>''')
USED.add(('end', 0))

# 24 — источники
half = (len(REFS) + 1) // 2
cols = ''.join('<div class="rcol">' + ''.join(f'<div class="ref"><span class="rn">{i + 1}</span><span>{E(r)}</span></div>' for i, r in enumerate(REFS) if lo <= i < hi) + '</div>'
               for lo, hi in [(0, half), (half, len(REFS))])
S.append(slide(f'<div class="refs">{cols}</div>', 'Источники'))

CSS = (D / 'deck.css').read_text() + """
/* --- дека 03: иконки и компоненты --- */
.ic{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:14px;background:var(--pale);color:var(--blue);flex:none}
.ic svg{width:24px;height:24px}
.ic.lg{width:56px;height:56px;border-radius:16px}.ic.lg svg{width:30px;height:30px}
.card.blue .ic{background:rgba(255,255,255,.16);color:var(--lime)}
.card.lime .ic{background:rgba(20,21,28,.08);color:var(--ink)}
.ic.w{background:rgba(255,255,255,.16);color:var(--lime);width:64px;height:64px}.ic.w svg{width:34px;height:34px}
.rf{font-size:.62em;color:var(--blue);font-weight:700;vertical-align:.5em;margin-left:2px}
.card.blue .rf{color:var(--lime)}
.icard{display:flex;flex-direction:column;gap:16px;font-size:18px;line-height:1.45}
.icard.row{flex-direction:row;align-items:center;gap:18px;padding:20px 24px}
.icard.tall{justify-content:flex-start;padding:28px}
.agenda .icard{font-size:19px;font-weight:600;justify-content:center}
.stmt{display:flex;align-items:center;gap:20px;font-size:20px;font-weight:700;line-height:1.4;padding:24px 28px}
.stmt.big{flex-direction:column;align-items:flex-start;justify-content:center;font-size:24px;padding:36px}
.myth h2 .mythw{color:var(--red)}
.myth h2 .strike{text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:5px}
.cover .ct{top:150px;font-size:54px;width:720px}
.csub{position:absolute;left:56px;top:350px;width:640px;font-size:21px;line-height:1.45;color:#c9cde0}
.cover .who{top:500px;width:620px;font-size:17px;color:#fff;font-weight:600}
.ph3{position:absolute;left:800px;top:110px;width:420px;height:420px}
.ph3 .disc{position:absolute;inset:-20px;border-radius:50%;background:var(--blue)}
.ph3 img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:50%;border:8px solid var(--ink)}
.sectn{display:block}
.bn{position:absolute;left:56px;top:230px;font:800 22px var(--f-mono);letter-spacing:.2em;color:var(--lime);text-transform:uppercase}
.bt{position:absolute;left:56px;top:280px;width:1100px;font:800 56px/1.12 var(--f-num);color:#fff;letter-spacing:-.02em}
.tab6{padding:10px 26px;flex:1;display:flex;flex-direction:column;justify-content:center}
.trh,.trw{display:grid;grid-template-columns:46px minmax(0,1fr) 40px minmax(0,1fr);gap:18px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
.trh{font-weight:800;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue);padding:8px 0}
.trw{font-size:16.5px;line-height:1.4}.trw:last-child{border-bottom:0}
.trw .c2{font-weight:700}
.arw{color:var(--blue);font-weight:800;font-size:22px;text-align:center}
.trw.flag .ic{background:#FDE4E5;color:var(--red)}.trw.flag .c2{color:var(--red)}
.qgrid{flex:1;display:grid;grid-template-columns:repeat(6,1fr);gap:18px;align-content:center}
.qc{grid-column:span 2;display:flex;gap:16px;align-items:flex-start;font-size:19px;line-height:1.45;font-weight:600;padding:26px}
.qc:nth-child(4){grid-column:2/span 2}.qc:nth-child(5){grid-column:4/span 2}
.qn{flex:none;width:44px;height:44px;border-radius:50%;background:var(--blue);color:#fff;font:800 20px var(--f-num);display:flex;align-items:center;justify-content:center}
.crit{display:flex;align-items:stretch;gap:12px}
.cr{flex:1;display:flex;flex-direction:column;gap:14px;font-size:18px;line-height:1.45;font-weight:600}
.plus{align-self:center;font:800 34px var(--f-num);color:var(--blue)}
.basson{padding:22px 26px}.basson .dt{margin-bottom:14px}
.flow{display:flex;align-items:stretch;gap:8px}
.stp{flex:1;background:var(--bg);border-radius:16px;padding:14px 16px;font-size:15px;line-height:1.4;font-weight:600;display:flex;flex-direction:column;gap:8px}
.sn{width:28px;height:28px;border-radius:50%;background:var(--blue);color:#fff;font:800 13px var(--f-num);display:flex;align-items:center;justify-content:center}
.sa{align-self:center;color:var(--blue);font-weight:800;font-size:20px}
.pedal{display:flex;gap:20px;align-items:flex-start;font-size:19px;line-height:1.5;padding:30px}
.pedal.gas{background:var(--lime)}.pedal.gas .ic{background:rgba(20,21,28,.08);color:var(--ink)}
.pedal.brake{background:#FFE0E1}.pedal.brake .ic{background:#fff;color:var(--red)}
.gap{display:flex;flex-direction:column;gap:22px;padding:30px}
.bars{flex:1;display:flex;gap:40px;align-items:flex-end;justify-content:center;min-height:200px}
.bar{display:flex;flex-direction:column;align-items:center;gap:10px;height:100%;justify-content:flex-end;width:130px}
.bv{width:100%;background:var(--blue);border-radius:16px 16px 6px 6px;display:flex;align-items:flex-start;justify-content:center;padding-top:14px}
.bv.w{background:var(--pink)}
.bv b{font:800 26px var(--f-num);color:#fff}.bv.w b{color:var(--ink)}
.bar span{font-size:15px;font-weight:700;color:var(--mut)}
.gap .mtxt{font-size:16px}
.warn2{display:flex;align-items:center;gap:20px;background:var(--ink);color:#fff;font-size:20px;font-weight:700;padding:24px 28px;border-left:10px solid var(--red)}
.warn2 .ic{background:rgba(229,72,77,.2);color:#FF8A8D}
.g5i{flex:1;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;align-content:center}
.g5i .icard{font-size:17px;min-height:250px}
.chk{padding:20px 30px;display:flex;flex-direction:column;justify-content:center}
.ck{display:flex;gap:16px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);font-size:18px;line-height:1.4}
.ck:last-child{border-bottom:0}
.ck .ic{width:36px;height:36px;border-radius:50%;background:var(--lime);color:var(--ink)}.ck .ic svg{width:20px;height:20px}
.chk.big{flex:1}.chk.big .ck{font-size:23px;font-weight:600;padding:18px 0}
.bubs{display:flex;flex-direction:column;gap:16px;justify-content:center}
.bub{align-self:flex-start;max-width:640px;background:#fff;border-radius:26px 26px 26px 8px;padding:20px 26px;font-size:21px;font-weight:600;line-height:1.4;box-shadow:var(--shadow)}
.bub:nth-child(even){align-self:flex-end;background:var(--blue);color:#fff;border-radius:26px 26px 8px 26px}
.rules{display:flex;flex-direction:column;gap:18px;justify-content:center;font-size:19px;line-height:1.5;padding:34px}
.refs{flex:1;display:grid;grid-template-columns:1fr 1fr;column-gap:36px;align-content:start}
.ref{font-size:12.5px;line-height:1.4;word-break:break-word}
/* крупнее для показа в Zoom, карточки заполняют высоту, текст по центру */
.lead{font-size:23px}
.icard{font-size:21px}.icard.row{font-size:20px;padding:24px 28px}
.icard.tall{justify-content:center;gap:22px;padding:34px}
.agenda .icard{font-size:21px}
.g3c{flex:1}.g3c[style*="flex:none"]{flex:1 !important}
.metric .mtxt{font-size:20px}.metric{justify-content:center}
.stmt{font-size:22px}.stmt.big{font-size:26px}
.trw{font-size:19px;padding:15px 0}.trh{font-size:14px}
.qc{font-size:22px;padding:30px}
.cr{font-size:21px;justify-content:center;padding:30px}.crit{flex:1}
.stp{font-size:17px}
.pedal{font-size:22px;align-items:center}.g2{flex:1}
.g5i .icard{font-size:19px;min-height:330px;justify-content:center}
.ck{font-size:21px;padding:14px 0}.chk.big .ck{font-size:26px;padding:20px 0}
.bub{font-size:23px;padding:22px 30px}.rules{font-size:21px}
.stack{justify-content:center}
.gap .mtxt{font-size:18px}
.basson{flex:none}
.abc{padding:8px 24px}
.ab{display:flex;gap:16px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line);font-size:16.5px;line-height:1.4}
.ab:last-child{border-bottom:0}.ab .ic{width:38px;height:38px;border-radius:11px}.ab .ic svg{width:20px;height:20px}
.mission p{font-size:17px}
/* иллюстрации: Microsoft Fluent Emoji 3D (MIT) + нарисованные педали и мемы */
.sart{position:absolute;right:70px;top:150px;width:420px;height:420px}
.sdisc{position:absolute;inset:0;border-radius:50%;background:rgba(255,255,255,.12)}
.si{position:absolute;width:300px;height:300px;left:60px;top:60px;filter:drop-shadow(0 30px 40px rgba(10,20,80,.35))}
.sart.n2 .si0{width:260px;height:260px;left:10px;top:30px}.sart.n2 .si1{width:220px;height:220px;left:190px;top:180px}
.sectn .bt{width:700px}
.hf{display:flex;align-items:center;gap:18px}.hf img{width:96px;height:96px}.hf span{font:800 52px var(--f-num);color:var(--lime)}
.pd{flex:none}.pedal{align-items:center}
.brw{background:#fff;border-radius:22px;box-shadow:var(--shadow);overflow:hidden;display:flex;flex-direction:column;align-self:center;height:430px}
.bdots{display:flex;gap:8px;align-items:center;padding:14px 18px;background:#E9ECF3}.bdots i{width:12px;height:12px;border-radius:50%;background:#FF6B6B;display:block}
.bdots i:nth-child(2){background:#FFC94D}.bdots i:nth-child(3){background:#4ED07A}.bdots span{margin-left:auto;font:500 13px var(--f-mono);color:var(--mut)}
.tabs{display:flex;flex-direction:column;gap:8px;padding:14px}
.tab{display:flex;align-items:center;gap:10px;background:var(--bg);border-radius:12px;padding:12px 14px;font-size:17px;font-weight:600}
.tab b{margin-left:auto;color:var(--mut);font-weight:400}
.tab.ld{background:var(--pale);color:var(--blue)}
.spin{width:18px;height:18px;border-radius:50%;border:3px solid #B9C6F5;border-top-color:var(--blue);display:inline-block;flex:none}
.bbody{flex:1;display:flex;align-items:center;justify-content:center;border-top:1px solid var(--line)}.spin.big{width:44px;height:44px;border-width:5px}
.sleepart{position:relative;height:150px}.sleepart img{position:absolute;left:40px;top:0;width:150px;height:150px}.sleepart .z{left:180px;top:-10px;width:90px;height:90px}
.fridge{align-self:center;position:relative;height:440px;background:linear-gradient(90deg,#E8ECF2,#F7F9FC 40%,#E3E8EF);border-radius:28px;box-shadow:var(--shadow);display:flex;align-items:center;justify-content:center}
.fridge:before{content:'';position:absolute;left:24px;top:40px;width:10px;height:120px;border-radius:5px;background:#C9D0DC}
.stick{width:300px;background:#FFF07A;padding:40px 26px 26px;transform:rotate(-3deg);box-shadow:0 14px 26px rgba(0,0,0,.12);font:600 34px/1.3 'Caveat',cursive}
.sl{padding:3px 0}.sl.un{color:var(--red)}
.stick{position:relative}.mag{position:absolute;z-index:2;top:-20px;left:50%;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:var(--blue);box-shadow:0 4px 8px rgba(0,0,0,.2)}
.g3c{align-content:center;grid-auto-rows:auto}
.g3c.solo .card{min-height:340px}
.icard.tall.s19{font-size:19px;padding:26px;gap:14px}
.g5i .icard{font-size:18px}
.g2r{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:18px;align-content:center}
.g2r .icard.row{font-size:21px;padding:26px 30px;min-height:120px}
.g2r .icard:last-child{grid-column:1/3}
.icard.tall{font-size:23px;justify-content:flex-start;padding:36px}

"""

out = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>Я тебя люблю, но секса не хочу — Miranna</title>
<style>{(D / 'fonts.css').read_text()}{CSS}</style></head><body>{''.join(S)}</body></html>"""
(D / ('deck.html' if ILL else 'deck-noill.html')).write_text(out)

missing = [(n, k) for n in SL for k in range(len(SL[n]['L'])) if (n, k) not in USED]
print('slides', PAGE[0], '| unused speaker lines:', missing, '| refs', len(REFS))
