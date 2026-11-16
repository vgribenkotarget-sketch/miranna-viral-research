"""Сторис первого анонса вебинара 04 (16.11), 6 шт., 1080x1920, стиль серии (светлый фон, Unbounded, синий/салатовый).
1 цифра-интерес (ВПЧ, Шотландия) → 2 тема и дата → 3 спикер → 4 что разберём → 5 с чем уйдёте → 6 как попасть + ссылка.
Факт 1: Public Health Scotland / Palmer et al., JNCI, 2024 — ни одного случая инвазивного рака шейки матки среди женщин,
полностью привитых от ВПЧ в 12–13 лет (данные 447 845 женщин 1988–1996 г. р.).
https://publichealthscotland.scot/news/2024/january/no-cervical-cancer-cases-detected-in-vaccinated-women-following-hpv-immunisation/
Факт 6: ВОЗ, фактшит «Рак» (2026) — около 38% случаев рака можно предотвратить.
Ссылка: https://club.miranna.io/kak-snizit-risk-raka?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=anons
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
INK, BLUE, LIME = "#14151C", "#3D6AE8", "#D4FF3A"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{LIGHT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.d{{background:{INK};color:#fff}} body.b{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{BLUE}}}
.d .kick,.b .kick{{color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:260px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.045em;line-height:1.02}}
.h em{{font-style:normal;color:{BLUE}}} .d .h em,.b .h em{{color:{LIME}}}
.t{{font-size:40px;line-height:1.36;font-weight:500}}
.card{{background:#fff;border-radius:36px;padding:30px 36px;box-shadow:0 18px 44px rgba(20,21,28,.08);color:{INK}}}
.li{{display:flex;gap:24px;align-items:flex-start;font-size:35px;line-height:1.3;font-weight:500}}
.li b{{font-weight:700}}
.n{{flex:none;font:800 30px 'Unbounded';color:{BLUE};width:58px;padding-top:3px}}
.ck{{flex:none;width:58px;height:58px;border-radius:18px;background:{LIME};display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800;color:{INK}}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.src{{position:absolute;left:80px;right:80px;bottom:110px;font:500 22px 'JetBrains Mono',monospace;line-height:1.5;opacity:.6}}
.series{{display:flex;gap:12px;flex-wrap:wrap}}
.s{{display:flex;align-items:center;gap:10px;border-radius:999px;padding:12px 22px 12px 14px;font-size:28px;font-weight:600;background:rgba(255,255,255,.75);color:#6B6E7E}}
.s i{{font:800 24px 'Unbounded';font-style:normal;background:#fff;border-radius:999px;padding:6px 11px;color:#9BA0B5}}
.s.on{{background:{INK};color:#fff}} .s.on i{{background:{LIME};color:{INK}}} .s .c{{color:{BLUE};font-weight:800}}
.ph{{position:absolute;filter:brightness(1.13) saturate(1.05);-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%),linear-gradient(0deg,#000 80%,transparent 100%);-webkit-mask-composite:source-in}}
"""
KICK = "<div class='kick'>БИОХАКИНГ-КЛУБ · ВСТРЕЧА №04</div><img class='logo' src='logo.png'>"


def page(body, cls=""):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{KICK}{body}</body></html>")


S = {}
# 1 — цифра, которая вызывает интерес, а не тревогу
S[1] = page(f"""<img src="syringe_3d.png" style="position:absolute;right:70px;top:280px;width:220px;transform:rotate(-20deg)">
<div class="wrap" style="top:400px">
 <div class="h" style="font-size:420px;color:{LIME};line-height:.85">0</div>
 <div class="h" style="font-size:64px;margin-top:50px">случаев рака шейки матки</div>
 <div class="t" style="margin-top:30px;color:#D9DBE5">среди женщин в Шотландии, которых привили от ВПЧ в 12–13 лет. Учёные проверили данные почти 450 000 женщин.</div>
 <div class="h" style="font-size:58px;margin-top:80px;color:#FDB8F6">А если вам уже 25+?</div>
 <div class="hand" style="font-size:80px;color:{LIME};margin-top:50px;transform:rotate(-3deg)">листайте →</div>
</div>
<div class="src">Public Health Scotland · Palmer et al., JNCI, 2024</div>""", "d")

# 2 — тема и дата
S[2] = page(f"""<div class="wrap">
 <div class="series"><span class="s"><i>02</i>гинеколог <span class="c">✓</span></span><span class="s"><i>03</i>сeксолог <span class="c">✓</span></span><span class="s on"><i>04</i>онколог</span></div>
 <div class="t" style="margin-top:70px">Об этом и не только — на следующей встрече клуба:</div>
 <div class="h" style="font-size:100px;margin-top:30px">Рак: что<br>правда <em>опасно</em></div>
 <div class="t" style="margin-top:34px">— и как снизить риск для себя. Сковородки, гель-лак, родинки, ВПЧ и наследственность: что требует внимания, а что нет.</div>
</div>
<div class="card" style="position:absolute;left:80px;right:80px;top:1260px;display:flex;gap:30px;align-items:center">
 <img src="spiral_calendar_3d.png" style="width:150px">
 <div><div class="h" style="font-size:54px">26 ноября, 18:30</div><div class="t" style="font-size:32px;margin-top:8px;color:#545766">по Москве · онлайн в Zoom</div></div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1580px;font-size:72px;color:{BLUE};transform:rotate(-3deg)">кто ведёт →</div>""")

# 3 — спикер
BIO = ["Автор «Не страшной книги о раке»", "Исполнительный директор Высшей школы онкологии — выпустила более 140 врачей",
       "Гарвардская медицинская школа (GCSRT), магистратура ИТМО, экзамен ESMO", "Forbes «30 до 30», Merit Award ASCO"]
bio = "".join(f'<div class="li" style="font-size:33px"><span class="ck" style="width:50px;height:50px;font-size:26px">✓</span><div>{t}</div></div>' for t in BIO)
S[3] = page(f"""<img class="ph" src="../polina-1.jpg" style="left:0;top:0;width:1080px;-webkit-mask-image:linear-gradient(0deg,transparent 0%,#000 30%);-webkit-mask-composite:initial">
<div style="position:absolute;left:80px;right:80px;top:820px">
 <span style="display:inline-block;background:{LIME};border-radius:999px;padding:12px 26px;font-size:30px;font-weight:700">Ведёт встречу</span>
 <div class="h" style="font-size:84px;margin-top:24px">Полина Шило</div>
 <div class="t" style="margin-top:12px;color:{BLUE};font-weight:700;font-size:36px">врач-онколог, Санкт-Петербург</div>
 <div class="card" style="margin-top:36px;display:flex;flex-direction:column;gap:22px">{bio}</div>
 <div class="t" style="margin-top:34px;font-size:34px;font-style:italic;color:#2A2C38">«Моя задача на встрече — помочь разобраться в сложной информации простым языком: без запугивания и без потери смысла»</div>
</div>""")

# 4 — что разберём
PROG = ["<b>Сковородки и мембрана:</b> что значит новость о «вечных химикатах»",
        "<b>Солнце, солярий и лампа для гель-лака</b> — одинаково ли это опасно",
        "<b>SPF без фанатизма</b> и родинки, которые стоит показать врачу",
        "<b>Сахар, «антираковые» диеты, витамины и детоксы</b>",
        "<b>Прививка от ВПЧ после 25</b> и наследственность",
        "<b>Какие скрининги обсуждать</b> в 25, 35 и 45 лет"]
prog = "".join(f'<div class="li"><span class="n">{i:02d}</span><div>{t}</div></div>' for i, t in enumerate(PROG, 1))
S[4] = page(f"""<div class="wrap">
 <div class="h" style="font-size:80px">Что разберём<br><em>с онкологом</em></div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:30px;padding:40px 40px">{prog}</div>
 <div class="card" style="margin-top:26px;background:{BLUE};color:#fff;display:flex;gap:24px;align-items:center">
  <img src="speech_balloon_3d.png" style="width:90px"><div class="t" style="font-size:34px;font-weight:600">15 минут — ваши вопросы онкологу, можно анонимно</div></div>
</div>""")

# 5 — с чем уйдёте
TAKE = [("Схема маршрута", "нет жалоб — одно, изменилась родинка — другое, необычный результат — третье"),
        ("Семейная карта", "кто из родственников болел, чем и в каком возрасте — и с каким вопросом идти к врачу"),
        ("Правила для кожи", "когда SPF правда нужен и какие изменения родинок нельзя откладывать"),
        ("Список для врача", "что уточнить про прививки и последнее обследование")]
take = "".join(f'<div class="li"><span class="ck">✓</span><div><b>{a}:</b> {b}</div></div>' for a, b in TAKE)
S[5] = page(f"""<div class="wrap">
 <div class="h" style="font-size:84px">С чем<br><em>уйдёте</em></div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:34px;padding:42px 40px">{take}</div>
 <div class="t" style="margin-top:40px;font-weight:700">И поймёте, что в быту можно спокойно оставить — и перестать об этом думать.</div>
 <div class="t" style="margin-top:16px;font-size:32px;opacity:.75">Без списка анализов «на всякий случай» и без запугивания.</div>
</div>""")

# 6 — как попасть
S[6] = page(f"""<img class="ph" src="../polina-4.jpg" style="right:-230px;bottom:0;height:1150px">
<div class="wrap">
 <div class="h" style="font-size:96px;color:#fff">26 ноября<br>в 18:30</div>
 <div class="h" style="font-size:50px;color:{LIME};margin-top:26px">Рак: что правда опасно</div>
 <div style="display:flex;flex-direction:column;gap:24px;margin-top:60px;font-size:38px;font-weight:600;width:620px">
  <div>💻 онлайн в Zoom, 45 + 15 минут</div><div>🙊 вопросы — можно анонимно</div><div>💾 запись останется у вас</div>
 </div>
 <div style="margin-top:56px;display:inline-block;background:{LIME};color:{INK};border-radius:30px;padding:22px 28px;width:560px;transform:rotate(-2deg)">
  <div class="h" style="font-size:66px">38%</div><div style="margin-top:6px;font-size:28px;line-height:1.3;font-weight:600">случаев рака можно предотвратить — по оценке ВОЗ. Разберёмся, как</div></div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1520px;font-size:84px;color:{LIME};transform:rotate(-3deg)">записывайтесь ↓</div>""", "b").replace("<div>💻", '<div><span style="font-family:Noto Color Emoji">💻</span>').replace("<div>🙊", '<div><span style="font-family:Noto Color Emoji">🙊</span>').replace("<div>💾", '<div><span style="font-family:Noto Color Emoji">💾</span>')

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
