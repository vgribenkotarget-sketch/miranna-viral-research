"""Закреп «О нас» — Биохакинг-клуб Miranna, 13 сторис 1080x1920. Стиль серии: светлый фон, Unbounded, синий/салатовый/розовый, 3D-объекты.
Тексты согласованы в чате 18.11; формат встречи 45 + 15 минут. Отзыв — единственный реальный (чат сообщества), без имени и аватарки.
Вопросы участниц — реальные, со встречи №03. Маскировка Instagram: сeксолог, сeкс (лат. e), мастурбирoвать (лат. o).
Ссылка (сторис 13): https://club.miranna.io/?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
INK, BLUE, LIME, PINK, SUB = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#545766"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{LIGHT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.d{{background:{INK};color:#fff}} body.b{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{BLUE}}}
.d .kick,.b .kick{{color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:300px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.045em;line-height:1.04}}
.h em{{font-style:normal;color:{BLUE}}} .d .h em,.b .h em{{color:{LIME}}}
.t{{font-size:46px;line-height:1.36;font-weight:500}}
.t b{{font-weight:800}}
.card{{background:#fff;border-radius:40px;padding:40px 44px;box-shadow:0 20px 50px rgba(20,21,28,.08);color:{INK}}}
.li{{display:flex;gap:26px;align-items:flex-start;font-size:46px;line-height:1.28;font-weight:600}}
.ck{{flex:none;width:66px;height:66px;border-radius:20px;background:{LIME};display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;color:{INK}}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.emo{{font-family:'Noto Color Emoji'}}
.obj{{position:absolute}}
.chip{{display:inline-block;background:#fff;border-radius:999px;padding:18px 32px;font-size:40px;font-weight:700;margin:0 14px 18px 0;box-shadow:0 10px 26px rgba(20,21,28,.06)}}
"""
KICK = "<div class='kick'>О НАС · БИОХАКИНГ-КЛУБ</div><img class='logo' src='logo.png'>"


def page(body, cls=""):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{KICK}{body}</body></html>")


def obj(src, x, y, w, rot=0, side="right"):
    return f'<img class="obj" src="{src}" style="{side}:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'


S = {}
# 1 — привет
S[1] = page(f"""{obj("waving_hand_3d.png", 70, 300, 300, 12)}
<div class="wrap" style="top:640px">
 <div class="h" style="font-size:120px">Нас стало<br><em>больше</em></div>
 <div class="t" style="margin-top:50px">Привет всем, кто с нами недавно!</div>
 <div class="t" style="margin-top:24px">Решили ещё раз представиться и рассказать о нашем проекте —</div>
 <div class="h" style="font-size:66px;margin-top:30px;color:{BLUE}">Биохакинг-клубе Miranna</div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1560px;font-size:84px;color:{BLUE};transform:rotate(-3deg)">листайте →</div>""")

# 2 — что это
S[2] = page(f"""<div class="wrap">
 <div class="h" style="font-size:84px">Что такое<br><em>Биохакинг-клуб</em></div>
 <div class="t" style="margin-top:44px">Онлайн-встречи с врачами о женском здоровье.</div>
 <div style="margin-top:60px;display:flex;flex-direction:column;gap:22px">
  <div class="card" style="display:flex;gap:30px;align-items:center"><span class="h" style="font-size:72px;color:{BLUE};width:100px">1</span><div class="t" style="font-weight:700">тема</div></div>
  <div class="card" style="display:flex;gap:30px;align-items:center"><span class="h" style="font-size:72px;color:{BLUE};width:100px">1</span><div class="t" style="font-weight:700">врач</div></div>
  <div class="card" style="display:flex;gap:30px;align-items:center;background:{LIME}"><img src="video_camera_3d.png" style="width:100px"><div class="t" style="font-weight:700">ваши вопросы в прямом эфире</div></div>
 </div>
 <div class="t" style="margin-top:56px;font-size:40px;color:{SUB}">45 минут разбора + 15 минут ответов, можно анонимно. Запись остаётся у вас.</div>
</div>""")

# 3 — для кого
FOR = ["устали от информационного шума про здоровье", "не верите «протоколам» инфлюенсеров",
       "нет трёх часов на подкаст ради одной мысли", "хотите услышать врача коротко и по делу"]
S[3] = page(f"""{obj("magnifying_glass_tilted_left_3d.png", 70, 270, 200)}
<div class="wrap">
 <div class="h" style="font-size:84px;max-width:700px">Клуб <em>для вас</em>, если:</div>
 <div class="card" style="margin-top:60px;display:flex;flex-direction:column;gap:40px;padding:50px 46px">
  {''.join(f'<div class="li"><span class="ck">✓</span><div>{t}</div></div>' for t in FOR)}
 </div>
</div>""")

# 4 — женское тело
S[4] = page(f"""<div class="wrap" style="top:380px">
 <div class="h" style="font-size:92px">Женское телоЖенское тело —<br><em>не уменьшеннаяnbsp;—<br><em>не уменьшенная версия мужского</em></div>
 <div class="t" style="margin-top:60px;color:#D9DBE5">Женщин десятилетиями лечили и тренировали по мужским протоколам: исследования, дозировки, спортивная физиология строились на мужских выборках.</div>
 <div class="t" style="margin-top:40px;font-weight:700">Женское тело работает иначе. И это начали учитывать только сейчас.</div>
</div>""", "d")

# 5 — привилегия поколения
S[5] = page(f"""{obj("seedling_3d.png", 70, 280, 230, -6)}
<div class="wrap" style="top:560px">
 <div class="h" style="font-size:80px">У нашего поколения есть <em>привилегия</em></div>
 <div class="t" style="margin-top:50px">Знания, которых не было у мам и бабушек. Они помогают не только лечить, но и <b>предупреждать</b>.</div>
 <div class="t" style="margin-top:36px">Мы хотим, чтобы эти знания доходили до вас — понятным языком и от врачей.</div>
</div>""")

# 6 — для себя
S[6] = page(f"""{obj("sparkling_heart_3d.png", 70, 280, 220, 10)}
<div class="wrap" style="top:560px">
 <div class="hand" style="font-size:96px;color:{BLUE}">Честно?</div>
 <div class="h" style="font-size:84px;margin-top:10px">Сначала мы сделали клуб <em>для себя</em></div>
 <div class="t" style="margin-top:50px">Нам самим нужно было место, где можно задать вопрос о своём теле и услышать честный ответ от врача.</div>
 <div class="t" style="margin-top:30px;font-weight:700">Темы выбираем, потому что сами хотим разобраться. И вопросы в чат задаём первыми.</div>
</div>""")

# 7 — как обычно бывает (сценка предметами)
STEPS = [("face_with_head-bandage_3d.png", "Что-то болит — терпим"), ("magnifying_glass_tilted_left_3d.png", "Ищем хорошего врача"),
         ("bullet_train_3d.png", "Едем в другой город"), ("stethoscope_3d.png", "На приёме решаем то, что болит прямо сейчас")]
steps = "".join(f'<div class="card" style="display:flex;gap:30px;align-items:center;padding:26px 36px"><img src="{i}" style="width:110px;flex:none"><div class="t" style="font-weight:700;font-size:42px">{t}</div></div>' for i, t in STEPS)
S[7] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:80px">Как обычно <em>бывает</em></div>
 <div style="margin-top:50px;display:flex;flex-direction:column;gap:22px">{steps}</div>
 <div class="t" style="margin-top:50px">А спросить <b>«что делать, чтобы так больше не было»</b> уже некогда.</div>
</div>""")

# 8 — чем отличается
S[8] = page(f"""{obj("light_bulb_3d.png", 70, 270, 210, 12)}
<div class="wrap" style="top:520px">
 <div class="h" style="font-size:80px;color:#fff">Наши встречи — про то, до чего на приёме <em>не доходит</em></div>
 <div style="margin-top:60px;display:flex;flex-direction:column;gap:30px">
  <div class="card li"><span class="ck">✓</span><div>как не довести до «уже невыносимо»</div></div>
  <div class="card li"><span class="ck">✓</span><div>база о своём здоровье, которую важно знать сегодня</div></div>
 </div>
</div>""", "b")

# 9 — какие врачи
S[9] = page(f"""{obj("gem_stone_3d.png", 70, 270, 210, -8)}
<div class="wrap" style="top:520px">
 <div class="h" style="font-size:78px">Врач, который <em>читает исследования</em> — редкость</div>
 <div class="t" style="margin-top:44px">Во многих городах найти профильного врача — уже задача. А того, кто постоянно учится и учитывает особенности женского организма, — ещё сложнее.</div>
 <div class="card" style="margin-top:44px"><div class="t" style="font-weight:700;font-size:42px">В клубе можно задать вопрос именно такому врачу. А к своему прийти с базой — и увереннее разбираться в назначениях и анализах.</div></div>
</div>""")

# 10 — что остаётся
S[10] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:80px">Что остаётся <em>после встречи</em></div>
</div>
<img src="mat-deck.png" style="position:absolute;left:70px;top:560px;width:620px;border-radius:18px;border:8px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(-4deg)">
<img src="mat-w2.png" style="position:absolute;right:60px;top:520px;width:330px;border-radius:12px;border:6px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(5deg)">
<img src="mat-w3.png" style="position:absolute;right:250px;top:830px;width:330px;border-radius:12px;border:6px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(-2deg)">
<div class="card" style="position:absolute;left:80px;right:80px;top:1340px;display:flex;flex-direction:column;gap:26px">
 <div class="li"><span class="ck">✓</span><div>запись встречи</div></div>
 <div class="li"><span class="ck">✓</span><div>презентация врача</div></div>
 <div class="li"><span class="ck">✓</span><div>чек-листы и дневники</div></div>
</div>""")

# 11 — доступно
S[11] = page(f"""{obj("shield_3d.png", 70, 280, 210, 8)}
<div class="wrap" style="top:600px">
 <div class="h" style="font-size:96px">И это <em>доступно</em></div>
 <div class="t" style="margin-top:50px">Поговорить с врачом такого уровня в клубе — <b>дешевле одного приёма</b>.</div>
 <div class="t" style="margin-top:30px">А запись остаётся у вас: можно пересматривать.</div>
</div>""")

# 12 — кто уже был + отзыв
SP = [("sokolova.jpg", "01", "Евгения Соколова", "эндокринолог · вес после 30"),
      ("valeria.jpg", "02", "Валерия Метальникова", "гинеколог · перименопауза"),
      ("angelina.jpg", "03", "Ангелина Прыткова", "сeксолог · желание в паре"),
      ("polina-sq.jpg", "04", "Полина Шило", "онколог · что правда опасно")]
sp = "".join(f'''<div style="display:flex;gap:26px;align-items:center"><img src="{p}" style="width:118px;height:118px;border-radius:50%;object-fit:cover;flex:none;border:5px solid #fff;box-shadow:0 8px 20px rgba(20,21,28,.12)">
<div><div style="font-size:38px;font-weight:800"><span style="font-family:Unbounded;color:{BLUE};margin-right:12px">{n}</span>{nm}</div><div style="font-size:32px;color:{SUB};margin-top:4px">{d}</div></div></div>''' for p, n, nm, d in SP)
S[12] = page(f"""<div class="wrap" style="top:270px">
 <div class="h" style="font-size:76px">Кто уже <em>был в клубе</em></div>
 <div class="card" style="margin-top:40px;display:flex;flex-direction:column;gap:28px;padding:36px 40px">{sp}</div>
 <div style="margin-top:56px;font:500 26px 'JetBrains Mono';letter-spacing:.16em;color:{SUB}">ИЗ ЧАТА СООБЩЕСТВА</div>
 <div style="margin-top:20px;background:#fff;border-radius:40px 40px 40px 12px;padding:34px 40px;box-shadow:0 20px 50px rgba(20,21,28,.10);font-size:46px;line-height:1.32;font-weight:500">
  Какие же у вас интересные и полезные вебинары! Каждый раз восхищаюсь <span class="emo">💓</span></div>
</div>""")

# 13 — записи
S[13] = page(f"""<div class="wrap" style="top:420px">
 <div class="h" style="font-size:96px;color:#fff">Не успели на встречу?</div>
 <div class="t" style="margin-top:40px;font-size:52px;font-weight:700">Не страшно <span class="emo">🧡</span></div>
 <div class="card" style="margin-top:60px">
  <div class="h" style="font-size:58px">Записи прошедших встреч можно <em style="color:{BLUE}">купить на сайте</em></div>
  <div class="t" style="margin-top:24px;font-size:40px;color:{SUB}">Смотрите в удобный вечер и пересматривайте, когда нужно: ссылка не сгорает.</div>
 </div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1480px;font-size:88px;color:{LIME};transform:rotate(-3deg)">смотреть записи ↓</div>""", "b")

for n, h in S.items():
    (D / f"story-{n:02d}.html").write_text(h)
