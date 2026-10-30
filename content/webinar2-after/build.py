"""Сторис после вебинара 02 (30.10): спасибо Валерии, инсайт, ваши вопросы (перефразированы), запись.
1080x1920, стиль stories8. Скриншоты Zoom 29.10 целиком, с плитками участников; чат обрезан (вопросы анонимные). node render.mjs"""
import pathlib
HERE = pathlib.Path(__file__).parent
src = (HERE.parent / "webinar2-announce/stories8/build.py").read_text().split("# ── рисованные")[0]
ns = {"__file__": str(HERE / "build.py")}
exec(src.replace('HERE = pathlib.Path(__file__).parent', f'HERE = pathlib.Path("{HERE}")'), ns)
page, LOGO = ns["page"], ns["LOGO"]
EXTRA = """<style>
.shot{position:absolute;border-radius:28px;overflow:hidden;box-shadow:0 24px 50px rgba(20,21,28,.25);border:6px solid #fff}
.shot img{display:block;width:100%}
.tagbox{position:absolute;border:5px dashed rgba(20,21,28,.28);border-radius:26px;display:grid;place-items:center;font-size:26px;color:#8E93A6}
.dark .tagbox{border-color:rgba(255,255,255,.35);color:#B9BDCC}
.bub{background:#fff;color:var(--ink);border-radius:36px 36px 36px 10px;padding:34px 40px;font-size:40px;line-height:1.32;box-shadow:0 18px 40px rgba(20,21,28,.18)}
</style>"""
S = {}
S[1] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div style="font-size:54px;font-weight:800;line-height:1.2">Спасибо, Валерия, за&nbsp;честный и&nbsp;бережный разговор 💙</div>
 <div class="sub" style="margin-top:24px;font-size:40px">Вчера прошёл второй вебинар нашего Биохакинг-клуба — говорили о&nbsp;перименопаузе.</div>
</div>
<div class="shot" style="left:70px;width:780px;top:720px;transform:rotate(-1.5deg)"><img src="zoom-cases.png"></div>
<div class="shot" style="right:70px;width:780px;top:1230px;transform:rotate(1.5deg)"><img src="zoom-sleep.png"></div>
""", "soft")

S[2] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:380px">
 <div style="font-size:58px;font-weight:800;line-height:1.2">Наверное, главный инсайт вечера:</div>
 <div style="font-size:46px;line-height:1.35;margin-top:30px">гормональная терапия нужна не&nbsp;всем подряд. Есть и&nbsp;другие способы помочь себе.</div>
 <div style="font-size:46px;line-height:1.35;margin-top:30px">И&nbsp;сам переход теперь кажется не&nbsp;таким страшным, как раньше. Да, он неизбежен. Но&nbsp;к&nbsp;нему можно подготовиться и&nbsp;найти то, что подойдёт именно вам 🤍</div>
</div>
""", "soft")

QS = ["Мне 29. Стоит ли уже думать о&nbsp;перименопаузе?",
      "Что такое когнитивно-поведенческая терапия?",
      "Чем ЗГТ отличается от&nbsp;МГТ?",
      "Мне 50. Нужно ли переходить с&nbsp;КОК на&nbsp;гормональную терапию — и&nbsp;как?"]
qs = "".join(f'<div class="q" style="transform:rotate({r}deg);align-self:{a}">{q}</div>' for q, r, a in zip(QS, (-1.5, 1.2, -1, 1.5), ("flex-start", "flex-end", "flex-start", "flex-end")))
S[3] = page(EXTRA + """<style>.qs{position:absolute;left:80px;right:80px;top:640px;display:flex;flex-direction:column;gap:30px}
.q{max-width:840px;background:#fff;color:var(--ink);border-radius:30px;padding:30px 36px;font-size:42px;line-height:1.25;font-weight:700;box-shadow:0 16px 36px rgba(0,0,0,.25)}
.q:nth-child(even){background:var(--lime)}</style>""" + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <div style="font-size:64px;font-weight:800;line-height:1.1">Вы задали столько вопросов 🙌</div>
 <div class="sub" style="margin-top:20px;font-size:38px;color:#C9CCDA">И&nbsp;они были очень разные:</div>
</div>
<div class="qs">{qs}</div>
""", "dark")

S[4] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:420px">
 <div style="font-size:56px;font-weight:800;line-height:1.25">Если вы не&nbsp;смогли быть на&nbsp;встрече или не&nbsp;успели —</div>
 <div style="font-size:48px;line-height:1.35;margin-top:30px">запись скоро появится на&nbsp;нашем сайте. Её&nbsp;можно будет купить 🙌</div>
</div>
<div class="tagbox" style="left:80px;right:80px;top:1150px;height:170px;border-color:rgba(255,255,255,.5);color:#E3E9FF">стикер-ссылка на&nbsp;страницу встречи</div>
""", "blue")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
print("ok")
