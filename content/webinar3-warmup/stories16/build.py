"""Сторис в день вебинара 03 (12.11), v3 — структура «шок-факт → подробности → сегодня (место под отсчёт) → поговорим → заберёте → ведёт → ещё + ссылка».
Стиль презентации. Маскировка: сeкс, сeксолог, оргaзм. Обращение на «вы».
Факты (Natsal-3, Великобритания, 15 000+ участников):
 - 51,2% женщин сообщили хотя бы об одной трудности в сексуальной жизни за последний год; переживают из-за своей сексуальной жизни 10,9%
   (Mitchell et al., The Lancet, 2013).
 - у женщин отсутствие интереса к сексу выше, если у партнёров разный уровень интереса — OR 4,57; разные предпочтения — OR 2,91
   (Graham et al., BMJ Open, 2017).
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=den-vebinara"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, BG, PALE = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#F5F7FD", "#D6E2FC"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.b{{background:{BLUE};color:#fff}} body.d{{background:{INK};color:#fff}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{BLUE}}}
.b .kick,.d .kick{{color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:260px}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.02em;line-height:1.08}}
.num{{font-family:'Unbounded';font-weight:800;letter-spacing:-.04em;line-height:.9}}
.card{{background:#fff;border-radius:40px;padding:36px 42px;box-shadow:0 2px 0 #E3E8F5,0 24px 50px rgba(30,45,110,.08);color:{INK}}}
.t{{font-size:40px;line-height:1.35;font-weight:500}}
.li{{display:flex;gap:24px;align-items:center;font-size:38px;line-height:1.3;font-weight:600}}
.ck{{flex:none;width:64px;height:64px;border-radius:20px;background:{LIME};color:{INK};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.src{{position:absolute;left:80px;right:80px;bottom:90px;font:500 22px 'JetBrains Mono',monospace;opacity:.6}}
.emo{{font-family:'Noto Color Emoji'}}
"""
KICK = "<div class='kick'>СЕГОДНЯ В 18:30 · ВСТРЕЧА №03</div><img class='logo' src='logo.png'>"


def page(body, cls="", kick=True):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{KICK if kick else ''}{body}</body></html>")


S = {}
# 1 — шок-факт
S[1] = page(f"""<div class="wrap" style="top:300px">
 <div class="num" style="font-size:330px;color:{LIME}">51%</div>
 <div class="h" style="font-size:62px;margin-top:30px">женщин за последний год сталкивались с трудностями в сeксуальной жизни</div>
 <div class="h" style="font-size:62px;margin-top:70px;color:{PINK}">А переживают из-за этого — только 11%</div>
 <div class="hand" style="font-size:76px;color:{LIME};margin-top:80px;transform:rotate(-3deg)">почему так →</div>
</div>
<div class="src">Natsal-3, Великобритания, 15 000+ участников · The Lancet, 2013</div>""", "d", kick=False)

# 2 — подробности
S[2] = page(f"""<div class="wrap">
 <div class="h" style="font-size:74px">Трудности — это норма. Вопрос в том, что с ними делать</div>
 <div class="t" style="margin-top:36px">В том же исследовании отсутствие интереса к сeксу у женщин было сильнее всего связано с отношениями:</div>
 <div class="card" style="margin-top:46px;display:flex;gap:34px;align-items:center"><div class="num" style="font-size:120px;color:{BLUE}">×4,6</div><div class="t" style="font-weight:600">разный с партнёром уровень интереса к сeксу</div></div>
 <div class="card" style="margin-top:24px;display:flex;gap:34px;align-items:center"><div class="num" style="font-size:120px;color:{BLUE}">×2,9</div><div class="t" style="font-weight:600">разные предпочтения в постели</div></div>
 <div class="t" style="margin-top:44px;font-weight:700">Желание живёт не только в гормонах. Оно живёт в паре.</div>
</div>
<div class="src">Graham et al., BMJ Open, 2017 (Natsal-3)</div>""")

# 3 — сегодня + место под отсчёт
S[3] = page(f"""<img src="red_heart_3d.png" style="position:absolute;right:70px;top:260px;width:220px;height:220px;transform:rotate(10deg)">
<div class="wrap">
 <div class="h" style="font-size:96px;max-width:700px">Сегодня об этом говорим</div>
 <div class="h" style="font-size:54px;color:{LIME};margin-top:40px">«Я тебя люблю, но сeкса не хочу»</div>
 <div class="t" style="margin-top:30px">Онлайн-встреча с врачом-сeксологом · 18:30 МСК</div>
</div>
<div style="position:absolute;left:140px;right:140px;top:1040px;height:330px;border-radius:40px;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.0)">.</div>
<div class="hand" style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-size:72px;color:{LIME}">нажмите, чтобы не пропустить ↑</div>""", "b")

# 4 — поговорим о
ITEMS = [("🔍", "Как отличить снижение желания от усталости, привычного сценария и напряжения в отношениях"),
         ("🔥", "Как устроены возбуждение и удовольствие"),
         ("🩺", "Стресс, недосып, лекарства, гормоны — и когда идти к врачу"),
         ("💬", "Фразы, чтобы попросить о другом и отказать без оправданий"),
         ("🪶", "Как убрать давление «обязательной» близости")]
rows = "".join(f'<div class="card li"><span class="emo" style="font-size:52px">{e}</span><div>{t}</div></div>' for e, t in ITEMS)
S[4] = page(f"""<div class="wrap">
 <div class="h" style="font-size:84px">Поговорим о том, что важно</div>
 <div style="display:flex;flex-direction:column;gap:20px;margin-top:50px">{rows}</div>
</div>""")

# 5 — заберёте
TAKE = ["Поймёте, что включает ваше желание, а что тормозит", "Фразы для разговора с партнёром — без ссор и оправданий",
        "Одно конкретное изменение, с которого начать"]
trows = "".join(f'<div class="li"><span class="ck">✓</span><div>{t}</div></div>' for t in TAKE)
S[5] = page(f"""<div class="wrap">
 <div class="h" style="font-size:84px">Что вы заберёте</div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:34px">{trows}</div>
 <div class="card" style="margin-top:30px;background:{LIME};display:flex;gap:30px;align-items:center">
  <span class="emo" style="font-size:90px">🎁</span><div><div class="h" style="font-size:44px">Бонус от врача</div><div class="t" style="margin-top:8px">чек-лист «Моя карта удовольствия»: чего хочется вам, чего не хватает и что мешает близости</div></div></div>
 <div class="t" style="margin-top:40px;opacity:.8">Без «надо стараться ради мужа» и советов купить красивое бельё.</div>
</div>""")

# 6 — ведёт
BIO = ["6 лет опыта, в том числе 3 года в Южной Америке", "Специалист по тазовому дну клиники «Наше время»",
       "Член Ассоциации специалистов по хронической тазовой боли", "Автор Telegram-канала «Сeксолог против сeкса»",
       "Готовит книгу о тазовом дне и женском здоровье для «Эксмо» (2027)"]
brows = "".join(f'<div class="li" style="font-size:34px"><span class="ck" style="width:52px;height:52px;font-size:28px">✓</span><div>{t}</div></div>' for t in BIO)
S[6] = page(f"""<div class="wrap">
 <div class="h" style="font-size:80px">Ведёт встречу</div>
 <div style="display:flex;gap:34px;align-items:center;margin-top:50px">
  <img src="angelina.jpg" style="width:250px;height:250px;border-radius:50%;object-fit:cover;border:10px solid {LIME}">
  <div><div class="h" style="font-size:56px">Ангелина Прыткова</div><div class="t" style="margin-top:12px;font-size:34px">сeксолог с медицинским образованием</div></div></div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:26px">{brows}</div>
</div>""")

# 7 — что ещё + ссылка
S[7] = page(f"""<div class="wrap">
 <div class="h" style="font-size:86px;color:#fff">Сегодня в 18:30 МСК</div>
 <div class="h" style="font-size:52px;color:{LIME};margin-top:24px">«Я тебя люблю, но сeкса не хочу»</div>
 <div style="display:flex;flex-direction:column;gap:26px;margin-top:70px;font-size:42px;font-weight:600">
  <div>💻 онлайн — можно просто слушать</div><div>🙊 вопросы — анонимно в чат</div><div>💾 запись останется у вас</div><div>🎁 чек-лист «Моя карта удовольствия»</div>
 </div>
 <div class="hand" style="font-size:88px;color:{LIME};margin-top:80px;transform:rotate(-3deg)">записывайтесь по ссылке ↓</div>
</div>""", "b")
S[7] = S[7].replace('<div>💻', '<div><span class="emo">💻</span>').replace('<div>🙊', '<div><span class="emo">🙊</span>').replace('<div>💾', '<div><span class="emo">💾</span>').replace('<div>🎁', '<div><span class="emo">🎁</span>')

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
