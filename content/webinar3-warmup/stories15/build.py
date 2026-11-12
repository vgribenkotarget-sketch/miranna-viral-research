"""Сторис в день вебинара 03 (12.11) — стиль презентации (синий/салатовый Miranna, Unbounded, карточки).
1 тест «почему пропало желание» (A/B/C) → 2 ответ → 3 «газ и тормоз» + задание → 4 фраза отказа без оправданий → 5 сегодня в 18:30 + ссылка.
Контент — из презентации Ангелины (слайды «Как понять, что происходит», «Газ и тормоз», «Как отказать без оправданий»).
Маскировка для Instagram: сeкс, сeксолог. Обращение на «вы».
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=den-vebinara
3D-объекты: Microsoft Fluent Emoji 3D (MIT)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, BG, PALE = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#F5F7FD", "#D6E2FC"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.b{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{BLUE}}}
.b .kick{{color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.02em;line-height:1.08}}
.card{{background:#fff;border-radius:40px;padding:38px 42px;box-shadow:0 2px 0 #E3E8F5,0 24px 50px rgba(30,45,110,.08);color:{INK}}}
.opt{{display:flex;gap:30px;align-items:center;font-size:40px;line-height:1.3;font-weight:600}}
.L{{flex:none;width:96px;height:96px;border-radius:28px;background:{LIME};color:{INK};font:800 50px 'Unbounded';display:flex;align-items:center;justify-content:center}}
.L.p{{background:{PINK}}}.L.bl{{background:{PALE};color:{BLUE}}}
.t{{font-size:40px;line-height:1.35;font-weight:500}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.emo{{font-family:'Noto Color Emoji'}}
.lines i{{display:block;height:3px;background:#C9D3EE;margin-top:58px;border-radius:2px}}
"""


def page(body, cls=""):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'><div class='kick'>СЕГОДНЯ В 18:30 · ВСТРЕЧА №03</div><img class='logo' src='logo.png'>{body}</body></html>")


S = {}
S[1] = page(f"""<div class="wrap">
 <div class="h" style="font-size:92px">Почему пропало желание?</div>
 <div class="t" style="margin-top:30px;opacity:.85">Тест на 10 секунд. Что больше похоже на вас?</div>
 <div style="display:flex;flex-direction:column;gap:26px;margin-top:60px">
  <div class="card opt"><span class="L">A</span>Нет сил ни на что. В отпуске желание возвращается</div>
  <div class="card opt"><span class="L p">B</span>Всё по одному сценарию — знаю каждый шаг заранее</div>
  <div class="card opt"><span class="L bl">C</span>Не хочется именно с партнёром, но фантазии есть</div>
 </div>
 <div class="hand" style="font-size:76px;color:{BLUE};margin-top:60px;transform:rotate(-3deg)">голосуйте ↓ ответ дальше</div>
</div>""")

S[2] = page(f"""<div class="wrap">
 <div class="h" style="font-size:80px">Что это значит</div>
 <div class="t" style="margin-top:22px;opacity:.85">по слайду врача-сeксолога Ангелины Прытковой</div>
 <div style="display:flex;flex-direction:column;gap:24px;margin-top:50px">
  <div class="card opt"><span class="L">A</span><div><b>Усталость и перегрузка</b><div style="font-size:32px;font-weight:500;margin-top:6px;color:#4A5262">тормоз — не в желании, а в ресурсе</div></div></div>
  <div class="card opt"><span class="L p">B</span><div><b>Привычный сценарий, скука</b><div style="font-size:32px;font-weight:500;margin-top:6px;color:#4A5262">не хватает новизны</div></div></div>
  <div class="card opt"><span class="L bl">C</span><div><b>Напряжение в отношениях</b><div style="font-size:32px;font-weight:500;margin-top:6px;color:#4A5262">обиды, недосказанность, неравный быт</div></div></div>
 </div>
 <div class="card" style="margin-top:40px;background:{INK};color:#fff;font-size:34px;line-height:1.35;font-weight:600">Если желание есть, но тело не откликается или больно — это повод к врачу.</div>
 <div class="t" style="margin-top:40px;font-weight:700">У каждого варианта свой выход. Разберём сегодня →</div>
</div>""")

S[3] = page(f"""<img src="fire_3d.png" style="position:absolute;right:70px;top:250px;width:230px;height:230px;transform:rotate(8deg)">
<div class="wrap">
 <div class="h" style="font-size:90px;max-width:700px">Газ и тормоз</div>
 <div class="t" style="margin-top:30px;max-width:760px">Часто проблема не в слабом «газе», а в нажатом «тормозе». Сначала убираем тормоза — потом добавляем газ.</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:56px">
  <div class="card" style="background:{LIME}"><div class="h" style="font-size:44px">Мой газ</div><div style="font-size:28px;margin-top:10px;color:#3A3F2A">запахи, прикосновения, новизна…</div><div class="lines"><i></i><i></i><i></i></div></div>
  <div class="card" style="background:#FFE0E1"><div class="h" style="font-size:44px">Мой тормоз</div><div style="font-size:28px;margin-top:10px;color:#5A3A3C">усталость, дети за стенкой, дела в голове…</div><div class="lines"><i></i><i></i><i></i></div></div>
 </div>
 <div class="hand" style="font-size:72px;color:{BLUE};margin-top:56px;transform:rotate(-3deg)">сделайте скрин и впишите по 3 ✍️</div>
</div>""")

S[4] = page(f"""<img src="feather_3d.png" style="position:absolute;right:60px;top:1260px;width:260px;height:260px;transform:rotate(-12deg)">
<div class="wrap">
 <div class="h" style="font-size:84px">Как отказать без оправданий</div>
 <div style="display:flex;flex-direction:column;gap:22px;margin-top:60px">
  <div style="align-self:flex-start;background:#fff;border-radius:44px 44px 44px 12px;padding:34px 40px;font-size:42px;font-weight:600;line-height:1.3;box-shadow:0 24px 50px rgba(30,45,110,.08)">«Я тебя люблю, и сегодня я не хочу»</div>
  <div style="align-self:flex-end;background:{BLUE};color:#fff;border-radius:44px 44px 12px 44px;padding:34px 40px;font-size:42px;font-weight:600;line-height:1.3">«Сегодня нет. Хочешь, просто полежим в обнимку?»</div>
 </div>
 <div class="card" style="margin-top:56px;font-size:40px;line-height:1.35;font-weight:700">Отказ от близости — не отказ от человека. Не нужно объяснять, болит ли голова и устали ли вы.</div>
 <div class="t" style="margin-top:36px;opacity:.8">Ещё фразы — как попросить о другом — на встрече сегодня.</div>
</div>""")

S[5] = page(f"""<div class="wrap">
 <div class="h" style="font-size:96px;color:#fff">Сегодня в 18:30 МСК</div>
 <div class="h" style="font-size:58px;color:{LIME};margin-top:26px">«Я тебя люблю, но сeкса не хочу»</div>
 <div style="display:flex;gap:30px;align-items:center;margin-top:60px">
  <img src="angelina.jpg" style="width:190px;height:190px;border-radius:50%;object-fit:cover;border:8px solid {LIME}">
  <div style="font-size:36px;line-height:1.35"><b>Ангелина Прыткова</b><br>врач-сeксолог, специалист по тазовому дну</div>
 </div>
 <div style="display:flex;flex-direction:column;gap:18px;margin-top:60px;font-size:38px;font-weight:600">
  <div>✓ онлайн, можно просто слушать</div><div>✓ вопросы — анонимно в чат</div><div>✓ запись останется у вас</div><div>🎁 чек-лист «Моя карта удовольствия»</div>
 </div>
 <div class="hand" style="font-size:80px;color:{LIME};margin-top:70px;transform:rotate(-3deg)">ещё можно успеть ↓</div>
</div>""", "b")

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
