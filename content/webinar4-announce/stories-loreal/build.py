"""Сторис-новость 17.11: L'Oréal и выпрямители волос → вебинар 04. 4 шт., 1080x1920, стиль серии.
Факты (Claims Journal / Reuters, 17.11.2026, https://www.claimsjournal.com/news/national/2026/11/17/341360.htm):
- более 12 700 исков объединены в федеральном суде Чикаго;
- первое дело, дошедшее до суда: 4 женщины, гинекологический рак; мировая во время процесса в Чикаго, сумма не раскрыта;
- исследование NIH 2022: у женщин, пользовавшихся выпрямителями несколько раз в год, рак матки более чем в 2 раза чаще;
- L'Oréal: исследование не устанавливает причинно-следственной связи; продукция безопасна.
Ссылка: https://club.miranna.io/kak-snizit-risk-raka?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
INK, BLUE, LIME, PINK = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{LIGHT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.d{{background:{INK};color:#fff}} body.b{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{BLUE}}}
.d .kick,.b .kick{{color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:270px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.045em;line-height:1.04}}
.h em{{font-style:normal;color:{BLUE}}} .d .h em,.b .h em{{color:{LIME}}}
.t{{font-size:42px;line-height:1.36;font-weight:500}}
.card{{background:#fff;border-radius:36px;padding:34px 40px;box-shadow:0 18px 44px rgba(20,21,28,.08);color:{INK}}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.src{{position:absolute;left:80px;right:80px;bottom:110px;font:500 22px 'JetBrains Mono',monospace;line-height:1.5;opacity:.6}}
.li{{display:flex;gap:24px;align-items:flex-start;font-size:40px;line-height:1.3;font-weight:500}}
.li b{{font-weight:800}}
.dot{{flex:none;width:20px;height:20px;border-radius:50%;background:{BLUE};margin-top:16px}}
"""
KICK = "<div class='kick'>НОВОСТЬ · ВЫПРЯМИТЕЛИ ВОЛОС</div><img class='logo' src='logo.png'>"


def page(body, cls=""):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""<img src="hammer_3d.png" style="position:absolute;right:70px;top:1380px;width:260px;transform:rotate(16deg)">
<div class="wrap" style="top:430px">
 <div class="h" style="font-size:230px;color:{LIME};line-height:.9">12&nbsp;700</div>
 <div class="h" style="font-size:62px;margin-top:40px">исков в США от женщин, которые связывают свой рак с&nbsp;выпрямителями волос</div>
 <div class="t" style="margin-top:44px;color:#D9DBE5">Среди ответчиков — L’Oréal. И вот первое такое дело дошло до суда</div>
 <div class="hand" style="font-size:80px;color:{PINK};margin-top:70px;transform:rotate(-3deg)">что случилось →</div>
</div>
<div class="src">Reuters / Claims Journal, 17.11.2026</div>""", "d")

S[2] = page(f"""<img src="newspaper_3d.png" style="position:absolute;right:70px;top:250px;width:200px;transform:rotate(8deg)">
<div class="wrap">
 <div class="h" style="font-size:76px;max-width:760px">L’Oréal пошла<br>на&nbsp;<em>мировую</em></div>
 <div class="card" style="margin-top:56px;display:flex;flex-direction:column;gap:30px">
  <div class="li"><span class="dot"></span><div><b>4 женщины</b> заявили, что у них развился гинекологический рак из-за многолетнего использования химических выпрямителей</div></div>
  <div class="li"><span class="dot"></span><div>Это <b>первое</b> такое дело, дошедшее до суда</div></div>
  <div class="li"><span class="dot"></span><div>Мировую заключили <b>прямо во время процесса</b> в Чикаго. Сумму не раскрывают</div></div>
 </div>
 <div class="t" style="margin-top:44px;font-size:36px;opacity:.75">Средства продавали под брендами Dark and Lovely, Optimum и другими</div>
</div>""")

S[3] = page(f"""<img src="magnifying_glass_tilted_left_3d.png" style="position:absolute;right:70px;top:250px;width:200px">
<div class="wrap">
 <div class="h" style="font-size:72px;max-width:740px">Откуда взялась история</div>
 <div class="card" style="margin-top:50px">
  <div class="t" style="font-size:36px;color:#545766">Исследование Национальных институтов здоровья США, 2022</div>
  <div class="h" style="font-size:130px;color:{BLUE};margin-top:20px">в 2+ раза</div>
  <div class="t" style="margin-top:16px;font-weight:600">чаще рак матки у женщин, которые пользовались выпрямителями несколько раз в год</div>
 </div>
 <div class="card" style="margin-top:28px;background:#FFF4F4">
  <div class="t" style="font-size:38px"><b>L’Oréal:</b> продукция безопасна, а исследование не доказывает, что выпрямители <b>вызывают</b> рак</div>
 </div>
 <div class="h" style="font-size:54px;margin-top:56px">Связь или причина? <em>Кому верить?</em></div>
</div>""")

S[4] = page(f"""<img src="lotion_bottle_3d.png" style="position:absolute;right:90px;top:1300px;width:260px;transform:rotate(-10deg)">
<div class="wrap" style="top:520px">
 <div class="h" style="font-size:96px;color:#fff">Вчера анонсировали вебинар —<br>сегодня <span style="color:{LIME}">новая новость</span></div>
 <div class="t" style="margin-top:60px;font-size:52px;font-weight:600">И ещё +100 к тревожности 😮‍💨</div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1420px;font-size:84px;color:{LIME};transform:rotate(-3deg)">разберёмся →</div>""", "b").replace("😮‍💨", '<span style="font-family:Noto Color Emoji">😮‍💨</span>')

S[5] = page(f"""<div class="wrap" style="top:300px">
 <div style="font:500 28px 'JetBrains Mono';letter-spacing:.14em;color:{BLUE}">ОНЛАЙН-ВСТРЕЧА БИОХАКИНГ-КЛУБА</div>
 <div class="h" style="font-size:84px;margin-top:24px">Рак: что правда <em>опасно</em></div>
 <div class="t" style="margin-top:24px">— и как снизить риск для себя</div>
 <div class="t" style="margin-top:50px">Врач-онколог <b>Полина Шило</b> разберёт, как читать такие новости и что правда влияет на риск, а что — шум</div>
 <div style="margin-top:60px;display:inline-block;background:{LIME};color:{INK};border-radius:30px;padding:26px 32px;transform:rotate(-2deg)">
  <div class="h" style="font-size:56px">26 ноября · 18:30</div><div style="font-size:32px;font-weight:600;margin-top:8px">онлайн · запись останется у вас</div></div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1480px;font-size:84px;color:{BLUE};transform:rotate(-3deg)">записывайтесь ↓</div>""")

S[5] = S[5].replace("НОВОСТЬ · ВЫПРЯМИТЕЛИ ВОЛОС", "БИОХАКИНГ-КЛУБ · ВСТРЕЧА №04").replace("ОНЛАЙН-ВСТРЕЧА БИОХАКИНГ-КЛУБА", "ОНЛАЙН-ВСТРЕЧА С ОНКОЛОГОМ")
for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
