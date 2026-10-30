"""Сторис после вебинара 02 (30.10): спасибо Валерии, главный инсайт, ваши вопросы, «не страшно», запись.
1080x1920, стиль stories8. Скриншоты — из Zoom 29.10 (участница в чате обезличена). node render.mjs"""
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
 <div class="hand" style="font-size:68px;color:var(--blue)">вчера, встреча №02</div>
 <h1 style="font-size:88px;margin-top:8px">Перименопауза: что стоит знать уже в&nbsp;35</h1>
</div>
<div class="shot" style="left:80px;right:80px;top:760px;transform:rotate(-1.5deg)"><img src="slide-cases.png"></div>
<div class="abs" style="left:80px;right:80px;top:1340px;font-size:46px;font-weight:800;line-height:1.2">Спасибо, Валерия, за честный и&nbsp;бережный разговор 💙</div>
<div class="tagbox" style="left:80px;width:520px;top:1500px;height:130px">отметка @Валерии</div>
""", "soft")

S[2] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="chip" style="background:var(--lime)">главный инсайт вечера</div>
 <h1 style="font-size:96px;margin-top:34px">Гормональная терапия — не&nbsp;для&nbsp;всех</h1>
 <div class="sub" style="margin-top:30px">И&nbsp;это не&nbsp;приговор. Есть другие варианты помощи, и&nbsp;Валерия разобрала, какие и&nbsp;кому они подходят.</div>
</div>
<div class="shot" style="left:120px;right:60px;top:1150px;transform:rotate(1.5deg)"><img src="slide-sleep.png"></div>
<div class="abs" style="left:80px;right:80px;top:1800px;font-size:22px;color:#6B6F80">Решение о&nbsp;терапии — только вместе с&nbsp;врачом</div>
""", "soft")

S[3] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:88px">Вы задали столько вопросов 🙌</h1>
 <div class="sub" style="margin-top:24px;color:#C9CCDA">Вот один из&nbsp;них — кажется, он про многих:</div>
</div>
<div class="bub abs" style="left:80px;right:110px;top:760px">«Мне пока 29, но я&nbsp;уже тревожусь насчёт перименопаузы. Детей ещё не&nbsp;планирую, возможно ближе к&nbsp;38. А&nbsp;у&nbsp;мамы перименопауза началась в&nbsp;45. Надо ли думать и&nbsp;планировать всё заранее?»</div>
<div class="hand abs" style="left:80px;right:80px;top:1440px;font-size:66px;line-height:1.05;color:var(--lime);transform:rotate(-1.5deg)">думать заранее — нормально. бояться — не&nbsp;обязательно</div>
""", "dark")

S[4] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:420px">
 <h1 style="font-size:100px">Перименопауза — не&nbsp;обрыв, а&nbsp;этап</h1>
 <div class="sub" style="margin-top:40px">К&nbsp;нему можно подготовиться: понимать, что происходит с&nbsp;телом, знать, какие вопросы задать врачу, и&nbsp;выбирать помощь под себя.</div>
</div>
<div class="card abs" style="left:80px;right:80px;top:1250px;background:var(--lime);transform:rotate(-1deg)">
 <div class="hand" style="font-size:70px;line-height:1.05">и&nbsp;тогда он&nbsp;перестаёт пугать 💛</div>
</div>
""", "soft")

S[5] = page(EXTRA + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:380px">
 <div class="hand" style="font-size:70px;color:var(--lime)">не&nbsp;успели?</div>
 <h1 style="font-size:96px;margin-top:10px">Запись встречи скоро будет на&nbsp;сайте</h1>
 <div class="sub" style="margin-top:34px">Её можно будет купить и&nbsp;посмотреть в&nbsp;удобное время. Очень рекомендуем — особенно если вам 35+ или вы&nbsp;думаете о&nbsp;будущем заранее.</div>
</div>
<div class="tagbox" style="left:80px;right:80px;top:1300px;height:170px;border-color:rgba(255,255,255,.5);color:#E3E9FF">стикер-ссылка на&nbsp;страницу встречи</div>
""", "blue")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
print("ok")
