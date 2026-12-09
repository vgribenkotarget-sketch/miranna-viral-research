"""EN Instagram carousel «Green flag or red flag? Tooth-care habits» -> slide-NN.html (render.mjs -> PNG 1080×1350).
All facts come from the Miranna oral-health protocol (Cold Shower, Oct 2026); each slide names the protocol's source."""
import os, pathlib

D = pathlib.Path(__file__).parent
# LI=1 — версия для LinkedIn-документа: служебные строки и карточки уведены от краёв
# (сверху лента LinkedIn кладёт автора, снизу — свой счётчик страниц) -> li-slide-NN.html
LI = os.environ.get('LI') == '1'
PFX = 'li-slide' if LI else 'slide'
LI_CSS = '''
.top{top:130px}.foot{bottom:175px}
.verdict{bottom:270px !important}.verdict p{font-size:34px !important}.guess{margin-top:30px !important}.verdict{padding:40px 48px !important}
.habit{font-size:76px !important}
body>div[style*="top:190px"]{top:225px !important}
body>div[style*="top:200px"]{top:220px !important}
body>div[style*="top:150px"]{top:205px !important}
body>div[style*="top:150px"] h1{font-size:76px !important}
.tier{padding:12px 30px !important;margin-top:12px !important;font-size:32px !important}
.cta{margin-top:24px !important;padding:30px 40px !important}.ct1{font-size:40px !important}
''' if LI else ''

FLAG = {
    'red':   ('#E5484D', '#FDE8E8', 'RED FLAG'),
    'green': ('#1FA463', '#E3F6EC', 'GREEN FLAG'),
    'beige': ('#B08D57', '#F4ECDD', 'BEIGE FLAG'),
}

# (verdict, habit, why, source)
HABITS = [
    ('red', 'Rinsing with water right after brushing',
     'Water washes away the fluoride from your toothpaste. Spit out the excess and skip the rinse.', 'NHS'),
    ('red', 'Skipping the water rinse after Zero cola',
     'No sugar doesn’t mean no acid. Zero cola can still erode enamel, so a glass of plain water after it applies too.', 'ADA'),
    ('green', 'Having cola with a meal, through a straw',
     'Less sipping means less acid contact. A straw placed behind your front teeth may reduce contact with them.', 'ADA'),
    ('red', 'Sipping lemon water all day',
     'How often and how long acid touches your teeth matters. Same for juice, sports drinks and vinegar drinks.', 'ADA'),
    ('red', 'Whitening with lemon, vinegar or charcoal',
     'Acids and abrasive powders can damage the tooth surface. Get your teeth checked first, then pick a whitening option.', 'ADA'),
    ('green', 'Sugar-free gum for <span style="white-space:nowrap">10–20 minutes</span> after a meal',
     'It gets saliva going and may add protection against decay. It doesn’t replace brushing or flossing.', 'ADA'),
    ('beige', 'Waiting an hour to brush after a soda',
     'Even the guidelines disagree. The ADA suggests a pause; a 2026 German guideline says studies don’t support it. Rinse with water, and don’t skip brushing just to wait.', 'ADA · S3 guideline 2026'),
    ('green', 'Telling your dentist about a new dry mouth in perimenopause',
     'Dryness can show up at this stage, but hormones aren’t always the reason. Medicines can play a role too, so get it assessed.', 'NIDCR · menopausal transition review 2026'),
]
N = len(HABITS) + 2

FLAG_SVG = '''<svg viewBox="0 0 60 72" width="{w}" height="{h}"><path d="M8 6v62" stroke="#14151C" stroke-width="6" stroke-linecap="round"/><path d="M11 8h40l-10 14 10 14H11z" fill="{c}"/></svg>'''

CSS = '''
:root{--ink:#14151C;--blue:#3D6AE8;--pale:#D6E2FC;--lime:#D4FF3A;--bg:#F7F7F4;--mut:#6B6F80}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:var(--bg);font-family:'Golos Text',sans-serif;color:var(--ink);overflow:hidden;position:relative}
.top{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;align-items:center;font:500 22px 'JetBrains Mono',monospace;letter-spacing:.18em;color:var(--blue)}
.foot{position:absolute;left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:var(--mut)}
.brand{display:flex;align-items:center;gap:14px;font-weight:700;color:var(--ink);font-size:30px}
.brand img{width:44px;height:44px;border-radius:10px}
.script{font:600 1.15em 'Caveat',cursive;color:var(--blue)}
h1{font-weight:800;letter-spacing:-.02em}
'''


def page(i, body, extra=''):
    return (f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css">'
            f'<style>{CSS}{extra}{LI_CSS}</style></head><body>{body}</body></html>')


def chrome(i, swipe=True):
    s = '<span>swipe →</span>' if swipe else '<span></span>'
    return (f'<div class="top"><span>ORAL HEALTH · FLAG CHECK</span><span>{i}/{N}</span></div>'
            f'<div class="foot"><span class="brand"><img src="logo.png">miranna</span>{s}</div>')


# 1 — обложка
cover = page(1, f'''{chrome(1)}
<div style="position:absolute;left:80px;right:80px;top:200px">
  <div style="display:flex;gap:18px;margin-bottom:40px">
    <div class="pill" style="background:#E3F6EC">{FLAG_SVG.format(w=54,h=64,c='#1FA463')}</div>
    <div class="pill" style="background:#FDE8E8">{FLAG_SVG.format(w=54,h=64,c='#E5484D')}</div>
  </div>
  <h1 style="font-size:112px;line-height:1.02">Green flag<br>or <span style="color:#E5484D">red flag?</span></h1>
  <div style="font-size:52px;line-height:1.2;font-weight:700;margin-top:34px">8 everyday <span class="script" style="font-size:1.35em">tooth-care</span> habits,<br>checked against dental guidelines</div>
  <div class="score">Keep score of your <b>red flags</b>.<br>The total is on the last slide.</div>
</div>''', '''
.pill{width:110px;height:110px;border-radius:28px;display:flex;align-items:center;justify-content:center}
.score{margin-top:60px;background:#fff;border-radius:28px;padding:34px 40px;font-size:36px;line-height:1.35;box-shadow:0 12px 40px rgba(20,21,28,.06);border-left:12px solid var(--lime)}
''')
(D / f'{PFX}-01.html').write_text(cover)

# 2…9 — привычки
for k, (v, habit, why, src) in enumerate(HABITS, 2):
    c, bg, label = FLAG[v]
    body = f'''{chrome(k)}
<div style="position:absolute;left:80px;right:80px;top:190px">
  <div class="num">{k-1:02d}</div>
  <h1 class="habit">{habit}</h1>
  <div class="guess"><span class="gq">Your guess?</span><span class="gb">🟢 green</span><span class="gb">🔴 red</span></div>
</div>
<div class="verdict" style="background:{bg}">
  <div class="vrow">{FLAG_SVG.format(w=64,h=76,c=c)}<span style="color:{c}">{label}</span></div>
  <p>{why}</p>
  <div class="src">Source: {src}</div>
</div>'''
    extra = '''
.num{font:700 40px 'Unbounded',sans-serif;color:var(--blue);margin-bottom:26px}
.habit{font-size:84px;line-height:1.08}
.guess{display:flex;align-items:center;gap:18px;margin-top:56px}
.gq{font:600 54px 'Caveat',cursive;color:var(--blue);margin-right:8px}
.gb{background:#fff;border:3px dashed #C9CDE0;border-radius:999px;padding:14px 28px;font-size:30px;font-weight:700;color:var(--mut)}
.verdict{position:absolute;left:80px;right:80px;bottom:150px;border-radius:36px;padding:48px 52px}
.vrow{display:flex;align-items:center;gap:22px;font:800 56px 'Unbounded',sans-serif;letter-spacing:.01em}
.verdict p{font-size:38px;line-height:1.4;margin-top:26px}
.src{font-size:24px;color:var(--mut);margin-top:24px}
'''
    (D / f'{PFX}-{k:02d}.html').write_text(page(k, body, extra))

# 10 — счёт + призыв
final = page(N, f'''{chrome(N, swipe=False)}
<div style="position:absolute;left:80px;right:80px;top:150px">
  <h1 style="font-size:88px;line-height:1.05">Count your<br><span style="color:#E5484D">red flags</span></h1>
  <div class="tier"><b>0</b><span>Your enamel says thank you</span></div>
  <div class="tier"><b>1–2</b><span>Easy fixes, starting tonight</span></div>
  <div class="tier"><b>3+</b><span>The full protocol is for you</span></div>
  <div class="cta">
    <div class="ct1">We turned 28 sources into one <span class="script" style="color:var(--lime)">simple</span> protocol</div>
    <div class="ct2">Morning, evening, cola, whitening, pregnancy, perimenopause</div>
    <div class="tg">✈ The guide is in our Cold Shower community on Telegram · {'link in the post' if LI else 'link in bio'}</div>
  </div>
</div>''', '''
.tier{display:flex;align-items:center;gap:30px;background:#fff;border-radius:24px;padding:18px 34px;margin-top:16px;font-size:36px;box-shadow:0 10px 30px rgba(20,21,28,.05)}
.tier b{font:700 48px 'Unbounded',sans-serif;color:#E5484D;width:150px}
.cta{margin-top:34px;background:var(--blue);color:#fff;border-radius:36px;padding:38px 44px}
.ct1{font-size:46px;font-weight:800;line-height:1.15}
.ct2{font-size:30px;margin-top:16px;opacity:.9}
.tg{display:inline-block;margin-top:24px;background:#fff;color:var(--blue);border-radius:999px;padding:18px 30px;font-size:28px;font-weight:700}
''')
(D / f'{PFX}-{N:02d}.html').write_text(final)
print('slides', N)
