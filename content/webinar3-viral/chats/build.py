"""Карусель «скриншоты переписок в WhatsApp» к вебинару 03 (1080x1350, iOS, светлая тема).
Переписки собирательные: по формулировкам женщин с форумов (research/pains.md), без реальных имён.
Рендер: node render.mjs"""
import html
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

S = 2.45  # масштаб: 1 pt iOS ≈ 2.45 px, чтобы переписка влезала целиком

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'Inter',-apple-system,sans-serif;-webkit-font-smoothing:antialiased;color:#111B21;position:relative;background:#EFE7DE}}
.wall{{position:absolute;inset:0;background-color:#EFE7DE;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180' viewBox='0 0 180 180' fill='none' stroke='%23d9cfc3' stroke-width='2'%3E%3Ccircle cx='30' cy='30' r='10'/%3E%3Cpath d='M120 20l12 12-12 12-12-12z'/%3E%3Cpath d='M20 120c10-10 20 10 30 0'/%3E%3Crect x='110' y='110' width='22' height='16' rx='4'/%3E%3Cpath d='M80 80l6 14 14 2-10 10 3 14-13-7-13 7 3-14-10-10 14-2z'/%3E%3C/svg%3E");background-size:300px 300px}}
.status{{position:absolute;left:0;right:0;top:0;height:{int(54*S)}px;display:flex;align-items:center;justify-content:space-between;padding:0 {int(30*S)}px 0 {int(40*S)}px;font-weight:600;font-size:{int(17*S)}px;background:#F6F5F3;z-index:3}}
.status .ic{{display:flex;gap:{int(6*S)}px;align-items:center}}
.hdr{{position:absolute;left:0;right:0;top:{int(44*S)}px;height:{int(58*S)}px;background:#F6F5F3;border-bottom:1px solid #D9D9D9;display:flex;align-items:center;padding:0 {int(10*S)}px;gap:{int(8*S)}px;z-index:3}}
.back{{display:flex;align-items:center;color:#007AFF;font-size:{int(17*S)}px;gap:{int(2*S)}px}}
.back b{{font-weight:400;background:#007AFF;color:#fff;border-radius:999px;font-size:{int(13*S)}px;padding:{int(1*S)}px {int(6*S)}px;margin-left:{int(2*S)}px}}
.ava{{width:{int(36*S)}px;height:{int(36*S)}px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:600;font-size:{int(16*S)}px;flex:none}}
.nm{{flex:1;line-height:1.2}}
.nm b{{display:block;font-size:{int(16.5*S)}px;font-weight:600}}
.nm span{{font-size:{int(12.5*S)}px;color:#667781}}
.acts{{display:flex;gap:{int(22*S)}px;color:#007AFF;padding-right:{int(8*S)}px}}
.msgs{{position:absolute;left:0;right:0;top:{int(110*S)}px;bottom:{int(56*S)}px;padding:{int(8*S)}px {int(10*S)}px;display:flex;flex-direction:column;justify-content:flex-end;gap:{int(3*S)}px;z-index:2}}
.day{{align-self:center;background:#fff;color:#54656F;font-size:{int(12.5*S)}px;font-weight:500;padding:{int(4*S)}px {int(10*S)}px;border-radius:{int(8*S)}px;margin:{int(4*S)}px 0 {int(8*S)}px;box-shadow:0 1px 1px rgba(0,0,0,.08)}}
.m{{max-width:78%;padding:{int(6*S)}px {int(8*S)}px {int(6*S)}px {int(9*S)}px;border-radius:{int(10*S)}px;font-size:{int(16*S)}px;line-height:1.28;position:relative;box-shadow:0 1px 1px rgba(0,0,0,.10)}}
.m.in{{align-self:flex-start;background:#fff}}
.m.out{{align-self:flex-end;background:#D9FDD3}}
.m.gap{{margin-top:{int(7*S)}px}}
.m .t{{float:right;margin:{int(7*S)}px 0 {int(-4*S)}px {int(8*S)}px;font-size:{int(11*S)}px;color:#667781;display:flex;align-items:center;gap:{int(3*S)}px}}
.m .tk{{color:#53BDEB;font-size:{int(12*S)}px;letter-spacing:-.25em;font-weight:700}}
.tail-in{{border-top-left-radius:{int(2*S)}px}}
.tail-out{{border-top-right-radius:{int(2*S)}px}}
.inp{{position:absolute;left:0;right:0;bottom:0;height:{int(56*S)}px;background:#F6F5F3;border-top:1px solid #D9D9D9;display:flex;align-items:center;gap:{int(10*S)}px;padding:0 {int(10*S)}px;color:#007AFF;font-size:{int(26*S)}px;z-index:3}}
.inp .fld{{flex:1;height:{int(34*S)}px;border-radius:999px;background:#fff;border:1px solid #DADADA}}
.link{{display:block;background:#CBEFC4;border-radius:{int(7*S)}px;overflow:hidden;margin:-{int(2*S)}px -{int(4*S)}px {int(6*S)}px}}
.link .img{{height:{int(120*S)}px;background:linear-gradient(135deg,#3D6AE8,#9BAEE5);display:flex;align-items:flex-end;padding:{int(10*S)}px;color:#fff;font-weight:800;font-size:{int(18*S)}px;line-height:1.1}}
.link .tx{{padding:{int(6*S)}px {int(8*S)}px}}
.link .tx b{{display:block;font-size:{int(14.5*S)}px;font-weight:600;line-height:1.25}}
.link .tx span{{display:block;font-size:{int(12.5*S)}px;color:#54656F;margin-top:{int(2*S)}px}}
.link .tx i{{display:block;font-style:normal;font-size:{int(12*S)}px;color:#54656F;margin-top:{int(3*S)}px}}
.lu{{color:#027EB5}}
"""

ICONS = """<span class="ic"><svg width="52" height="34" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1" fill="#000"/><rect x="5" y="5.5" width="3" height="6.5" rx="1" fill="#000"/><rect x="10" y="3" width="3" height="9" rx="1" fill="#000"/><rect x="15" y="0" width="3" height="12" rx="1" fill="#000"/></svg><svg width="46" height="34" viewBox="0 0 16 12"><path d="M8 11.5l2.4-2.9a3.4 3.4 0 0 0-4.8 0z M3.7 6.4a6.2 6.2 0 0 1 8.6 0l1.6-1.8a8.6 8.6 0 0 0-11.8 0z M0 2.6l1.6 1.8a10.9 10.9 0 0 1 12.8 0L16 2.6a13.3 13.3 0 0 0-16 0z" fill="#000"/></svg><svg width="78" height="36" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="#000" opacity=".4"/><rect x="2" y="2" width="{bat}" height="9" rx="2" fill="#000"/><path d="M25 4.5v4c.8-.3 1.3-1.1 1.3-2s-.5-1.7-1.3-2z" fill="#000" opacity=".5"/></svg></span>"""

VIDEO = '<svg width="70" height="50" viewBox="0 0 24 17" fill="none" stroke="#007AFF" stroke-width="1.8"><rect x="1" y="2" width="15" height="13" rx="3"/><path d="M16 7l6-4v11l-6-4z" stroke-linejoin="round"/></svg>'
PHONE = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#007AFF" stroke-width="1.8"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z" stroke-linejoin="round"/></svg>'


def chat(name, initial, color, status, time, unread, msgs, bat=17):
    """msgs: список (сторона, текст, время) — сторона 'in'/'out'; текст может быть html для превью ссылки."""
    out, prev = [], None
    for side, text, t in msgs:
        cls = ["m", side]
        if side != prev:
            cls.append(f"tail-{side}")
            if prev is not None:
                cls.append("gap")
        ticks = '<span class="tk">✓✓</span>' if side == "out" else ""
        body = text if text.startswith("<") else html.escape(text).replace("\n", "<br>")
        out.append(f'<div class="{" ".join(cls)}">{body}<span class="t">{t}{ticks}</span></div>')
        prev = side
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{CSS}</style></head><body>
<div class="wall"></div>
<div class="status"><span>{time}</span>{ICONS.format(bat=bat)}</div>
<div class="hdr"><div class="back"><svg width="34" height="58" viewBox="0 0 12 20" fill="none" stroke="#007AFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2L2 10l8 8"/></svg><b>{unread}</b></div>
<div class="ava" style="background:{color}">{initial}</div><div class="nm"><b>{html.escape(name)}</b><span>{status}</span></div><div class="acts">{VIDEO}{PHONE}</div></div>
<div class="msgs"><div class="day">Сегодня</div>{''.join(out)}</div>
<div class="inp"><span>＋</span><div class="fld"></div><span style="font-size:60px">◎</span><span style="font-size:60px">🎙</span></div>
</body></html>"""


LINK = """<div class="link"><div class="img">Я тебя люблю,<br>но сeкса не хочу</div><div class="tx"><b>Встреча с врачом-сeксологом · Биохакинг-клуб Miranna</b><span>12 ноября, 18:30 МСК · онлайн · вопросы можно задать анонимно</span><i>club.miranna.io</i></div></div><span class="lu">club.miranna.io/pochemu-propalo-zhelanie</span>"""

CHATS = [
    chat("Катя", "К", "#E57B6F", "в сети", "22:47", 3, [
        ("out", "можно странный вопрос", "22:41"),
        ("out", "у тебя бывает, что мужа любишь, а хотеть его не хочешь?", "22:41"),
        ("out", "он классный, правда. но как только начинает приставать вечером, я делаю вид, что уже сплю 🙈", "22:42"),
        ("in", "ахахах «делаю вид, что сплю» это прям база", "22:44"),
        ("in", "у меня так полгода было после второго", "22:44"),
        ("out", "и что, само прошло?", "22:45"),
        ("in", "не само)) расскажу при встрече", "22:46"),
    ]),
    chat("Аня 🌸", "А", "#7B8CE5", "в сети", "23:12", 12, [
        ("out", "короч я поняла, почему перестала его обнимать", "23:05"),
        ("out", "стоит обнять его на кухне — через минуту уже руки куда не надо и «пойдём в спальню»", "23:06"),
        ("out", "а я просто хотела обнять!!!", "23:06"),
        ("in", "ооо знакомо", "23:09"),
        ("in", "я своему прямо сказала: можно я просто полежу у тебя на плече и на этом всё?", "23:10"),
        ("out", "и как он?", "23:10"),
        ("in", "сначала надулся. а теперь обнимаемся чаще, чем раньше", "23:11"),
    ], bat=12),
    chat("Лена", "Л", "#5FB58A", "печатает…", "00:21", 1, [
        ("out", "не спишь?", "00:14"),
        ("out", "я сказала, что устала, а он молча отвернулся к стене", "00:15"),
        ("out", "и вот я лежу и чувствую себя виноватой. хотя я правда устала", "00:15"),
        ("in", "🤍", "00:18"),
        ("in", "ты не обязана, когда не хочешь", "00:18"),
        ("out", "я знаю. но в голове всё равно «ну вот, опять отказала»", "00:19"),
        ("in", "это вот прям то, о чём надо говорить словами, а не молчать вдвоём", "00:20"),
    ], bat=8),
    chat("Маша", "М", "#D99A4E", "в сети", "13:36", 5, [
        ("out", "признаюсь только тебе", "13:30"),
        ("out", "я считаю дни. «так, неделя прошла, пора бы уже»", "13:30"),
        ("out", "как дедлайн на работе 😐", "13:31"),
        ("in", "ПОДОЖДИ", "13:33"),
        ("in", "у тебя тоже??? я думала, я одна такая", "13:33"),
        ("out", "видимо нет)", "13:34"),
        ("in", "надо с этим что-то делать, это же не жизнь", "13:35"),
    ], bat=20),
    chat("Оля", "О", "#B07BE5", "в сети", "21:58", 2, [
        ("in", "слушай, а ты вообще… ну… получаешь удовольствие?", "21:50"),
        ("out", "честно? иногда", "21:52"),
        ("out", "чаще лежу и думаю про список дел", "21:52"),
        ("out", "и что молоко на завтра не купила", "21:52"),
        ("in", "ахахах молоко 😭", "21:54"),
        ("in", "у меня тоже голова не выключается вообще", "21:55"),
        ("out", "и как её выключить, никто не рассказывает", "21:57"),
    ], bat=15),
    chat("Катя", "К", "#E57B6F", "в сети", "10:03", 0, [
        ("in", "помнишь, мы обсуждали? нашла", "09:58"),
        ("in", LINK, "09:58"),
        ("in", "врач-сeксолог, 12 ноября онлайн. пойдём вместе? вопросы можно задать анонимно", "09:59"),
        ("out", "пойдём 🙏", "10:02"),
    ], bat=18),
]

for i, h in enumerate(CHATS, 1):
    if "<b>0</b>" in h:
        h = h.replace("<b>0</b>", "")
    (HERE / f"chat-{i}.html").write_text(h)
print(len(CHATS))
