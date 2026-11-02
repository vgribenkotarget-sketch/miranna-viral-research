"""Карусель «переписки подруг в Telegram» к вебинару 03 (1080x1350, iOS, светлая тема) -> tg-1..6.html.
Переписки собирательные: конкретные сцены по формулировкам женщин с форумов (webinar3-warmup/research/pains.md),
имена условные. Маскировка Instagram: «сeксолог», «сeкса» — латинская e. Рендер: node ../../webinar3-announce/sets/shot.mjs jobs-tg.json"""
import html, json, pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
S = 2.2

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'Inter',-apple-system,sans-serif;-webkit-font-smoothing:antialiased;color:#000;position:relative}}
.wall{{position:absolute;inset:0;background:linear-gradient(160deg,#D5E3B0 0%,#B9D39A 35%,#9FC79A 65%,#C7D9A2 100%)}}
.wall:after{{content:'';position:absolute;inset:0;opacity:.18;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160' viewBox='0 0 160 160' fill='none' stroke='%23335522' stroke-width='2.2' stroke-linecap='round'%3E%3Cpath d='M20 30c8-12 22-12 30 0s22 12 30 0'/%3E%3Ccircle cx='120' cy='34' r='12'/%3E%3Cpath d='M28 110l14-14 14 14-14 14z'/%3E%3Cpath d='M100 100h30v22h-30zM104 100v-8h22v8'/%3E%3Cpath d='M70 70l5 10 11 2-8 8 2 11-10-5-10 5 2-11-8-8 11-2z'/%3E%3C/svg%3E");background-size:330px 330px}}
.status{{position:absolute;left:0;right:0;top:0;height:{int(50*S)}px;display:flex;align-items:center;justify-content:space-between;padding:0 {int(30*S)}px 0 {int(40*S)}px;font-weight:600;font-size:{int(17*S)}px;background:#F7F7F7;z-index:3}}
.status .ic{{display:flex;gap:{int(6*S)}px;align-items:center}}
.hdr{{position:absolute;left:0;right:0;top:{int(44*S)}px;height:{int(52*S)}px;background:#F7F7F7;border-bottom:1px solid #D3D3D6;display:flex;align-items:center;padding:0 {int(10*S)}px;z-index:3}}
.back{{display:flex;align-items:center;color:#007AFF;font-size:{int(17*S)}px;gap:{int(4*S)}px;width:{int(110*S)}px}}
.back b{{font-weight:500;background:#007AFF;color:#fff;border-radius:999px;font-size:{int(13*S)}px;padding:{int(1*S)}px {int(6*S)}px}}
.nm{{flex:1;text-align:center;line-height:1.2}}
.nm b{{display:block;font-size:{int(16.5*S)}px;font-weight:600}}
.nm span{{font-size:{int(13*S)}px;color:#8E8E93}}
.nm span.on{{color:#007AFF}}
.ava{{width:{int(37*S)}px;height:{int(37*S)}px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:600;font-size:{int(16*S)}px;margin-left:auto;margin-right:{int(4*S)}px}}
.rt{{width:{int(110*S)}px;display:flex;justify-content:flex-end}}
.msgs{{overflow:hidden;position:absolute;left:0;right:0;top:{int(98*S)}px;bottom:{int(50*S)}px;padding:{int(6*S)}px {int(8*S)}px;display:flex;flex-direction:column;justify-content:flex-end;gap:{int(2.5*S)}px;z-index:2}}
.day{{align-self:center;background:rgba(40,60,30,.28);color:#fff;font-size:{int(13*S)}px;font-weight:600;padding:{int(3*S)}px {int(9*S)}px;border-radius:999px;margin:{int(4*S)}px 0 {int(8*S)}px}}
.m{{max-width:80%;padding:{int(6*S)}px {int(9*S)}px {int(6*S)}px {int(10*S)}px;border-radius:{int(17*S)}px;font-size:{int(16*S)}px;line-height:1.3;position:relative}}
.m.in{{align-self:flex-start;background:#fff}}
.m.out{{align-self:flex-end;background:#E2FFC7}}
.m.gap{{margin-top:{int(6*S)}px}}
.m.in.last{{border-bottom-left-radius:{int(5*S)}px}}
.m.out.last{{border-bottom-right-radius:{int(5*S)}px}}
.m .t{{float:right;margin:{int(8*S)}px 0 {int(-5*S)}px {int(8*S)}px;font-size:{int(11*S)}px;color:#A0A0A5;display:flex;align-items:center;gap:{int(2*S)}px;font-style:italic}}
.m.out .t{{color:#5DAE58}}
.m .tk{{font-size:{int(12*S)}px;letter-spacing:-.3em;font-style:normal;font-weight:700}}
.inp{{position:absolute;left:0;right:0;bottom:0;height:{int(50*S)}px;background:#F7F7F7;border-top:1px solid #D3D3D6;display:flex;align-items:center;gap:{int(10*S)}px;padding:0 {int(10*S)}px;color:#8E8E93;z-index:3}}
.inp .fld{{flex:1;height:{int(34*S)}px;border-radius:999px;background:#fff;border:1px solid #DADADA;display:flex;align-items:center;padding-left:{int(12*S)}px;font-size:{int(16*S)}px;color:#C4C4C7}}
.link{{border-left:{int(2.5*S)}px solid #5DAE58;padding-left:{int(7*S)}px;margin:{int(4*S)}px 0 {int(2*S)}px}}
.link .site{{color:#4C9A47;font-weight:600;font-size:{int(14.5*S)}px}}
.link b{{display:block;font-size:{int(14.5*S)}px;font-weight:600;line-height:1.25;margin-top:{int(1*S)}px}}
.link span{{display:block;font-size:{int(14*S)}px;color:#333;line-height:1.3;margin-top:{int(2*S)}px}}
.link .img{{margin-top:{int(6*S)}px;height:{int(84*S)}px;border-radius:{int(8*S)}px;background:linear-gradient(135deg,#3D6AE8,#9BAEE5);display:flex;align-items:flex-end;padding:{int(10*S)}px;color:#fff;font-weight:800;font-size:{int(18*S)}px;line-height:1.1}}
.m.in .link{{border-color:#3A8EE6}} .m.in .link .site{{color:#3A8EE6}}
.lu{{color:#3A8EE6}}
"""
ICONS = """<span class="ic"><svg width="52" height="34" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1" fill="#000"/><rect x="5" y="5.5" width="3" height="6.5" rx="1" fill="#000"/><rect x="10" y="3" width="3" height="9" rx="1" fill="#000"/><rect x="15" y="0" width="3" height="12" rx="1" fill="#000"/></svg><svg width="46" height="34" viewBox="0 0 16 12"><path d="M8 11.5l2.4-2.9a3.4 3.4 0 0 0-4.8 0z M3.7 6.4a6.2 6.2 0 0 1 8.6 0l1.6-1.8a8.6 8.6 0 0 0-11.8 0z M0 2.6l1.6 1.8a10.9 10.9 0 0 1 12.8 0L16 2.6a13.3 13.3 0 0 0-16 0z" fill="#000"/></svg><svg width="78" height="36" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="#000" opacity=".4"/><rect x="2" y="2" width="{bat}" height="9" rx="2" fill="#000"/></svg></span>"""
CLIP = '<svg width="62" height="62" viewBox="0 0 24 24" fill="none" stroke="#8E8E93" stroke-width="1.8" stroke-linecap="round"><path d="M21 11.5l-8.5 8.5a5 5 0 0 1-7-7L14 4.5a3.3 3.3 0 0 1 4.7 4.7L10.2 17.7a1.7 1.7 0 0 1-2.4-2.4L15.5 7.6"/></svg>'
MIC = '<svg width="62" height="62" viewBox="0 0 24 24" fill="none" stroke="#8E8E93" stroke-width="1.8" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'

def chat(name, initial, color, status, time, unread, msgs, bat=17):
    out = []
    for i, (side, text, t) in enumerate(msgs):
        nxt = msgs[i + 1][0] if i + 1 < len(msgs) else None
        prev = msgs[i - 1][0] if i else None
        cls = ["m", side] + (["gap"] if prev and prev != side else []) + (["last"] if nxt != side else [])
        ticks = '<span class="tk">✓✓</span>' if side == "out" else ""
        body = text if text.startswith("<") else html.escape(text).replace("\n", "<br>")
        out.append(f'<div class="{" ".join(cls)}">{body}<span class="t">{t}{ticks}</span></div>')
    st = f'<span class="on">{status}</span>' if status in ("в сети", "печатает…") else f"<span>{status}</span>"
    badge = f"<b>{unread}</b>" if unread else ""
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{CSS}</style></head><body>
<div class="wall"></div>
<div class="status"><span>{time}</span>{ICONS.format(bat=bat)}</div>
<div class="hdr"><div class="back"><svg width="30" height="52" viewBox="0 0 12 20" fill="none" stroke="#007AFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2L2 10l8 8"/></svg>{badge}</div>
<div class="nm"><b>{html.escape(name)}</b>{st}</div><div class="rt"><div class="ava" style="background:{color}">{initial}</div></div></div>
<div class="msgs"><div class="day">Сегодня</div>{''.join(out)}</div>
<div class="inp">{CLIP}<div class="fld">Сообщение</div>{MIC}</div>
</body></html>"""

LINK = ('<div class="link"><div class="site">Биохакинг-клуб Miranna</div><b>Я тебя люблю, но сeкса не хочу</b>'
        '<span>Встреча с врачом-сeксологом Ангелиной Прытковой. 12 ноября, 18:30 МСК, онлайн. Вопросы можно задать анонимно</span>'
        '<div class="img">Я тебя люблю,<br>но сeкса не хочу</div></div>')

CHATS = [
    chat("Катя", "К", "#E57B6F", "в сети", "23:58", 3, [
        ("out", "не спишь?", "23:51"),
        ("out", "он вчера вышел из душа и такой: «ты спишь?»", "23:51"),
        ("out", "а я лежу с закрытыми глазами и дышу ровно-ровно", "23:52"),
        ("out", "минут пять так. он постоял и ушёл на кухню", "23:52"),
        ("out", "и мне так стыдно. он же ничего плохого не сделал", "23:52"),
        ("in", "ох", "23:55"),
        ("in", "я полгода сидела в ванной, пока мой не уснёт 🫠", "23:55"),
        ("out", "и чем закончилось?", "23:56"),
        ("in", "он спросил, не разлюбила ли я его. я час ревела", "23:57"),
    ]),
    chat("Аня 🌸", "А", "#7B8CE5", "в сети", "21:14", 12, [
        ("out", "мыла посуду, он подошёл сзади обнять", "21:06"),
        ("out", "и я вся сжалась. как ёжик", "21:06"),
        ("out", "а он просто обнял. постоял и ушёл", "21:07"),
        ("out", "и мне стало так грустно. я уже на обычные объятия так реагирую", "21:07"),
        ("in", "потому что «просто обнять» обычно заканчивается спальней?", "21:10"),
        ("out", "ну да. каждый раз", "21:11"),
        ("in", "а ты ему говорила?", "21:12"),
        ("out", "что? «не обнимай меня, а то вдруг продолжение»? 🙃", "21:13"),
    ], bat=12),
    chat("Лена", "Л", "#5FB58A", "печатает…", "08:47", 1, [
        ("out", "вчера сказала, что голова болит", "08:40"),
        ("out", "он «ок» и отвернулся", "08:40"),
        ("out", "а утром сварил кофе себе. мне нет", "08:41"),
        ("in", "а голова правда болела?", "08:43"),
        ("out", "нет 🙃", "08:43"),
        ("out", "просто не хотела. а сказать «не хочу» как будто нельзя", "08:44"),
        ("in", "почему нельзя?", "08:45"),
        ("out", "потому что он спросит «а почему». а я сама не знаю", "08:46"),
    ], bat=8),
    chat("Маша", "М", "#D99A4E", "в сети", "13:36", 5, [
        ("out", "он вчера сказал: «у нас последний раз было 3 сентября»", "13:29"),
        ("out", "ОН ПОСЧИТАЛ", "13:29"),
        ("in", "😳", "13:31"),
        ("in", "а ты?", "13:31"),
        ("out", "а я тоже помню. и от этого ещё хуже", "13:32"),
        ("in", "а ты сама-то хочешь?", "13:33"),
        ("out", "я хочу хотеть", "13:35"),
        ("out", "понимаешь разницу?", "13:35"),
    ], bat=20),
    chat("Оля", "О", "#B07BE5", "в сети", "07:52", 2, [
        ("out", "вчера было", "07:44"),
        ("out", "и я всё время думала, что в садик нужны бахилы и 300 рублей на подарок воспитательнице", "07:45"),
        ("out", "а он в конце: «тебе было хорошо?»", "07:45"),
        ("out", "я сказала «да». как всегда", "07:46"),
        ("in", "«как всегда»?", "07:48"),
        ("out", "ну. девять лет «да»", "07:49"),
        ("in", "Оль…", "07:50"),
        ("out", "и что я ему сейчас скажу? что девять лет было не очень?", "07:51"),
    ], bat=15),
    chat("Катя", "К", "#E57B6F", "в сети", "10:03", 0, [
        ("in", "помнишь, ты про «ты спишь?» рассказывала", "09:57"),
        ("in", LINK + '<span class="lu">club.miranna.io/pochemu-propalo-zhelanie</span>', "09:57"),
        ("in", "давай вместе? там вопрос можно задать анонимно", "09:58"),
        ("out", "а если он увидит в телефоне?", "10:01"),
        ("in", "скажешь, что вебинар про сон 😅", "10:02"),
        ("out", "ахах. записываюсь", "10:02"),
    ], bat=18),
]
jobs = []
for i, h in enumerate(CHATS, 1):
    p = HERE / f"tg-{i}.html"; p.write_text(h)
    jobs.append([str(p), str(HERE / f"w03-perepiski-tg-{i}.png")])
(HERE / "jobs-tg.json").write_text(json.dumps(jobs))
print(len(CHATS))
