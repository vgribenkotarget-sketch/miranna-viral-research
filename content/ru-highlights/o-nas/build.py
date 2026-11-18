"""Закреп «О нас» — Биохакинг-клуб Miranna, 13 сторис 1080x1920. Стиль серии: светлый фон, Unbounded, синий/салатовый/розовый, 3D-объекты.
Тексты v2 (18.11): одна история, каждая сторис отвечает на вопрос; сторис 6 — анимация (scene/, Remotion); формат встречи 45 + 15 минут. Отзыв — единственный реальный (чат сообщества), без имени и аватарки.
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
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.02em;word-spacing:.06em;line-height:1.08}}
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


def q(title, body, top=300, extra="", cls="", icon=""):
    return page(f"""{icon}<div class="wrap" style="top:{top}px">
 <div class="h" style="font-size:80px">{title}</div>
 {body}
</div>{extra}""", cls)


# 1 — привет
S[1] = page(f"""{obj("waving_hand_3d.png", 70, 300, 300, 12)}
<div class="wrap" style="top:640px">
 <div class="h" style="font-size:110px">Привет!</div>
 <div class="t" style="margin-top:50px">Нас стало больше — и мы решили познакомиться заново.</div>
 <div class="t" style="margin-top:30px">Расскажем, что такое <b>Биохакинг-клуб Miranna</b> и зачем мы его сделали.</div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1560px;font-size:84px;color:{BLUE};transform:rotate(-3deg)">листайте →</div>""")

# 2 — что это
S[2] = q("Что такое <em>Биохакинг-клуб?</em>", f"""
 <div class="t" style="margin-top:44px">Это онлайн-встречи с врачами о женском здоровье.</div>
 <div class="t" style="margin-top:30px">Каждый раз — <b>одна тема и один врач</b>, который в ней по-настоящему разбирается.</div>
 <div class="card" style="margin-top:50px;display:flex;gap:30px;align-items:center"><img src="video_camera_3d.png" style="width:120px;flex:none">
  <div class="t" style="font-size:42px">45 минут врач рассказывает, потом 15 минут отвечает на ваши вопросы. Можно анонимно.</div></div>
 <div class="t" style="margin-top:40px;font-weight:700">Запись остаётся у вас.</div>""")

# 3 — для кого
FOR = ["устали от информационного шума про здоровье", "не верите «протоколам» из соцсетей",
       "нет трёх часов на подкаст ради одной полезной мысли", "хотите услышать врача коротко и по делу — и задать свой вопрос"]
S[3] = q("Для кого <em>этот клуб?</em>", f"""
 <div class="t" style="margin-top:40px">Для занятых женщин, которые:</div>
 <div class="card" style="margin-top:40px;display:flex;flex-direction:column;gap:36px;padding:46px 44px">
  {''.join(f'<div class="li"><span class="ck">✓</span><div>{t}</div></div>' for t in FOR)}
 </div>""")

# 4 — почему открыли
S[4] = q("Почему мы <em>открыли клуб?</em>", f"""
 <div class="t" style="margin-top:44px">Нам кажется, нашему поколению очень повезло. У нас есть знания, которые помогают не только лечить, но и <b>предотвращать</b> многие состояния.</div>
 <div class="t" style="margin-top:34px">А в женском здоровье это особенно важно: его ещё недавно почти не изучали отдельно. Исследования, лекарства и тренировки долго строили на мужчинах.</div>
 <div class="card" style="margin-top:44px;background:{LIME}"><div class="t" style="font-weight:700;font-size:42px">Мы хотим, чтобы новые знания доходили до вас — от врачей и понятным языком.</div></div>""",
          top=280, icon=obj("seedling_3d.png", 80, 1560, 200, -6))

# 5 — для себя
S[5] = page(f"""{obj("sparkling_heart_3d.png", 70, 280, 220, 10)}
<div class="wrap" style="top:560px">
 <div class="h" style="font-size:80px">И честно — сначала мы сделали его <em>для себя</em></div>
 <div class="t" style="margin-top:50px">Нам самим нужно было место, где можно спросить о своём теле и услышать честный ответ от врача, который в этой теме реально работает.</div>
 <div class="t" style="margin-top:34px;font-weight:700">Темы выбираем, потому что сами хотим разобраться. И вопросы в чат задаём первыми.</div>
</div>""")

# 6 — анимированная сцена (видео из scene/); здесь статичный кадр-заглушка
# S[6] — видео scene/out/kak-obychno.mp4 (Remotion)
_S6 = (f"""<div class="wrap"><div class="h" style="font-size:80px">Как обычно <em>бывает</em></div>
<div class="t" style="margin-top:40px">(анимированная сцена — scene/out/kak-obychno.mp4)</div></div>""")

# 7 — чем отличается
S[7] = q("Чем клуб отличается <em>от приёма?</em>", f"""
 <div class="t" style="margin-top:44px;color:#fff">На приёме мы решаем то, что болит прямо сейчас. Это правильно.</div>
 <div class="t" style="margin-top:30px;color:#fff">А на встречах клуба говорим о том, до чего на приёме обычно не доходит:</div>
 <div style="margin-top:44px;display:flex;flex-direction:column;gap:26px">
  <div class="card li"><span class="ck">✓</span><div>как не довести до «уже невыносимо»</div></div>
  <div class="card li"><span class="ck">✓</span><div>что важно знать о своём здоровье сегодня — базу, о которой мы врача обычно не спрашиваем</div></div>
 </div>""", cls="b", top=300)

# 8 — каких врачей
S[8] = q("Каких врачей <em>мы приглашаем?</em>", f"""
 <div class="t" style="margin-top:44px">Во многих городах даже к профильному врачу попасть непросто. А врачей, которые читают свежие исследования, постоянно учатся и учитывают особенности женского организма, совсем немного.</div>
 <div class="t" style="margin-top:34px;font-weight:700">Именно таких мы и зовём в клуб.</div>
 <div class="card" style="margin-top:44px"><div class="t" style="font-size:42px">Вы задаёте им свой вопрос — и к своему врачу идёте уже с базой: понятнее, какие анализы и назначения обсуждать.</div></div>""",
          top=280, icon=obj("gem_stone_3d.png", 80, 1560, 200, -8))

# 9 — что остаётся
S[9] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:80px">Что остаётся <em>после встречи?</em></div>
</div>
<img src="mat-deck.png" style="position:absolute;left:70px;top:580px;width:620px;border-radius:18px;border:8px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(-4deg)">
<img src="mat-w2.png" style="position:absolute;right:60px;top:540px;width:330px;border-radius:12px;border:6px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(5deg)">
<img src="mat-w3.png" style="position:absolute;right:250px;top:850px;width:330px;border-radius:12px;border:6px solid #fff;box-shadow:0 24px 50px rgba(20,21,28,.18);transform:rotate(-2deg)">
<div class="card" style="position:absolute;left:80px;right:80px;top:1350px;display:flex;flex-direction:column;gap:26px">
 <div class="li"><span class="ck">✓</span><div>запись встречи</div></div>
 <div class="li"><span class="ck">✓</span><div>презентация врача</div></div>
 <div class="li"><span class="ck">✓</span><div>чек-листы и дневники</div></div>
</div>""")

# 10 — сколько стоит
S[10] = q("А сколько <em>это стоит?</em>", f"""
 <div class="t" style="margin-top:50px">Поговорить с врачом такого уровня в клубе — <b>примерно в 10 раз дешевле, чем сходить к нему на один приём</b>.</div>
 <div class="t" style="margin-top:34px">Это и была наша цель: сделать такие знания доступными.</div>""",
          top=560, extra=obj("shield_3d.png", 70, 280, 210, 8))

# 11 — кто уже был + отзыв
SP = [("sokolova.jpg", "01", "Евгения Соколова", "эндокринолог · вес после 30"),
      ("valeria.jpg", "02", "Валерия Метальникова", "гинеколог · перименопауза"),
      ("angelina.jpg", "03", "Ангелина Прыткова", "сeксолог · желание в паре"),
      ("polina-sq.jpg", "04", "Полина Шило", "онколог · что правда опасно")]
sp = "".join(f'''<div style="display:flex;gap:26px;align-items:center"><img src="{p}" style="width:118px;height:118px;border-radius:50%;object-fit:cover;flex:none;border:5px solid #fff;box-shadow:0 8px 20px rgba(20,21,28,.12)">
<div><div style="font-size:38px;font-weight:800"><span style="font-family:Unbounded;color:{BLUE};margin-right:12px">{n}</span>{nm}</div><div style="font-size:32px;color:{SUB};margin-top:4px">{d}</div></div></div>''' for p, n, nm, d in SP)
S[11] = page(f"""<div class="wrap" style="top:300px">
 <div class="h" style="font-size:80px">Кто уже был <em>у нас в клубе?</em></div>
 <div class="card" style="margin-top:56px;display:flex;flex-direction:column;gap:40px;padding:46px 44px">{sp}</div>
</div>""").replace("width:118px;height:118px", "width:150px;height:150px").replace("font-size:38px;font-weight:800", "font-size:42px;font-weight:800").replace("font-size:32px;color", "font-size:34px;color")

# 12 — отзывы (реальные: чат сообщества, директ; третий прислан как отзыв участницы 18.11)
BUB = "background:#fff;padding:30px 38px;box-shadow:0 16px 40px rgba(20,21,28,.10);font-size:44px;line-height:1.32;font-weight:500;color:#14151C;display:inline-block;max-width:880px"
LBL = f"font:500 24px 'JetBrains Mono';letter-spacing:.16em;color:{SUB};margin:0 0 14px 6px"
S[12] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:80px">Что говорят <em>участницы</em></div>
 <div style="margin-top:60px"><div style="{LBL}">ИЗ ЧАТА СООБЩЕСТВА</div>
  <div style="{BUB};border-radius:36px 36px 36px 10px">Какие же у вас интересные и полезные вебинары! Каждый раз восхищаюсь <span class="emo">💓</span></div></div>
 <div style="margin-top:56px"><div style="{LBL}">ИЗ ДИРЕКТА</div>
  <div style="{BUB};border-radius:36px">Да, спасибо, всё пришло</div><br>
  <div style="{BUB};border-radius:36px 36px 36px 10px;margin-top:12px">Великолепная лекция</div></div>
 <div style="margin-top:56px"><div style="{LBL}">ИЗ СООБЩЕНИЙ</div>
  <div style="{BUB};border-radius:36px 36px 36px 10px">Я так много нового от врача никогда не слышала. Классно поговорить без тревоги, что уже что-то болит</div></div>
</div>""")

# 13 — записи
S[13] = page(f"""<div class="wrap" style="top:420px">
 <div class="h" style="font-size:90px;color:#fff">Не успели на встречу?</div>
 <div class="t" style="margin-top:40px;font-size:52px;font-weight:700">Не страшно <span class="emo">🧡</span></div>
 <div class="card" style="margin-top:60px">
  <div class="h" style="font-size:56px">Записи прошедших встреч можно <em style="color:{BLUE}">купить на нашем сайте</em></div>
  <div class="t" style="margin-top:24px;font-size:40px;color:{SUB}">Смотрите в удобный вечер и пересматривайте, когда нужно: ссылка не сгорает.</div>
 </div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1480px;font-size:88px;color:{LIME};transform:rotate(-3deg)">смотреть записи ↓</div>""", "b")

for f in D.glob("story-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"story-{n:02d}.html").write_text(h)
