"""Продающие сторис 10.11 к встрече 12.11 «Я тебя люблю, но сeкса не хочу». Стиль «заметки в телефоне».
1 узнаю себя (опрос) → 2 вы не одна (Natsal-3) → 3 что разберём → 4 с чем уйдёте + бонус → 5 неловко? + ссылка + отсчёт.
Маскировка: сeкс, сeксолог, оргaзм. Обращение на «вы».
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=prodazha"""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, YEL, PINK, GREY = "#1C1C1E", "#F7C744", "#E8336D", "#8E8E93"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:#FFFDF6;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.bar{{position:absolute;left:0;right:0;top:0;height:230px;padding:0 70px;display:flex;align-items:flex-end;justify-content:space-between;padding-bottom:30px}}
.bar .b{{color:{YEL};font-size:40px;font-weight:600}}
.wrap{{position:absolute;left:80px;right:80px;top:270px}}
.date{{color:{GREY};font-size:30px;text-align:center}}
.title{{font-size:76px;font-weight:800;letter-spacing:-.02em;line-height:1.08;margin-top:26px}}
.t{{font-size:44px;line-height:1.38;font-weight:500}}
.li{{display:flex;gap:24px;align-items:flex-start;font-size:42px;line-height:1.3;font-weight:500;margin-top:30px}}
.ck{{flex:none;width:52px;height:52px;border-radius:50%;border:4px solid {YEL};margin-top:2px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:32px;font-weight:800}}
.ck.on{{background:{YEL}}}
.hl{{background:linear-gradient(transparent 55%,rgba(247,199,68,.55) 55%);padding:0 4px}}
.big{{font-size:200px;font-weight:800;letter-spacing:-.04em;line-height:.9;color:{PINK}}}
.emo{{font-family:'Noto Color Emoji'}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1;color:{PINK}}}
.src{{position:absolute;left:80px;right:80px;bottom:80px;font-size:24px;color:{GREY}}}
.logo{{position:absolute;right:80px;top:120px;width:64px;height:64px;border-radius:16px}}
"""
BAR = '<div class="bar"><span class="b">‹ Заметки</span><span class="b">Готово</span></div>'


def page(body, date="10 ноября 2026 г., 21:47"):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{BAR}"
            f"<div class='wrap'><div class='date'>{date}</div>{body}</div></body></html>")


def li(text, on=False):
    return f'<div class="li"><div class="ck{" on" if on else ""}">{"✓" if on else ""}</div><div>{text}</div></div>'


S = {}
S[1] = page(f"""<div class="title">Мысль, которую не говорю вслух</div>
 <div class="t" style="margin-top:50px;font-size:58px;font-weight:700;line-height:1.25">Я его люблю.<br>Но сeкса <span class="hl">не хочу.</span></div>
 {li("Соглашаюсь, чтобы он не обиделся")}
 {li("Обнимает — а я жду, что за этим «продолжение»")}
 {li("Списываю на усталость. Уже который месяц")}
 {li("Думаю: может, со мной что-то не так?")}
 <div class="hand" style="font-size:66px;margin-top:60px;transform:rotate(-3deg)">знакомо? ↓</div>""")

S[2] = page(f"""<div class="title">Вы точно не одна</div>
 <div class="big" style="margin-top:60px">1 из 3</div>
 <div class="t" style="margin-top:30px;font-weight:700">женщин хотя бы 3 месяца в году не чувствуют интереса к сeксу</div>
 <div class="t" style="margin-top:50px">Желание — такой же показатель самочувствия, как сон и энергия. И чаще всего дело не в том, что «со мной что-то не так». А в усталости, стрессе, привычном сценарии пары или в теле.</div>
 <div class="t" style="margin-top:40px;font-weight:700"><span class="hl">С этим можно работать.</span></div>
 <div class="hand" style="font-size:64px;margin-top:50px;transform:rotate(-3deg)">как — разберём через 2 дня →</div>
 <div class="src" style="position:static;margin-top:60px">Natsal-3, Великобритания, The Lancet / BMJ Open</div>""")

S[3] = page(f"""<div class="title">12 ноября разберём с врачом-сeксологом</div>
 {li("Это либидо — или просто усталость? Как отличить", True)}
 {li("Что включает желание, а что его глушит", True)}
 {li("Почему одного проникновения часто мало", True)}
 {li("Стресс, недосып, таблетки, гормоны: когда идти к врачу", True)}
 {li("Готовые фразы: попросить о другом и отказать без оправданий", True)}
 {li("Удовольствие для себя — без стыда", True)}""")

S[4] = page(f"""<div class="title">С чем вы уйдёте</div>
 {li("Поймёте, что включает ваше желание, а что тормозит", True)}
 {li("Разберётесь, как устроены возбуждение, удовольствие и оргaзм", True)}
 {li("Унесёте фразы для разговора с партнёром — без ссор", True)}
 {li("Выберете одно изменение, с которого начать", True)}
 <div style="margin-top:56px;background:#FFF1C9;border-radius:32px;padding:36px 40px"><div class="t" style="font-weight:700"><span class="emo">🎁</span> Бонус от врача — чек-лист «Моя карта удовольствия»</div><div class="t" style="font-size:36px;margin-top:10px;color:#55545A">Останется у вас</div></div>
 <div class="t" style="margin-top:40px;font-size:36px;color:#55545A">Без «надо стараться ради мужа» и советов купить красивое бельё.</div>""")

S[5] = page(f"""<div class="title">«А вдруг неловко?»</div>
 {li("Можно просто слушать", True)}
 {li("Вопросы — анонимно в чат", True)}
 {li("Запись останется у вас", True)}
 <div style="margin-top:56px;display:flex;gap:30px;align-items:center">
  <img src="angelina-big.jpg" style="width:170px;height:170px;border-radius:50%;object-fit:cover;border:6px solid {YEL}">
  <div class="t" style="font-size:38px"><b>Ангелина Прыткова</b><br>врач-сeксолог, специалист по тазовому дну клиники «Наше время»</div>
 </div>
 <div class="t" style="margin-top:50px;font-weight:800;font-size:54px">12 ноября · 18:30 МСК · онлайн</div>
 <div class="hand" style="font-size:72px;margin-top:40px;transform:rotate(-3deg)">записаться ↓</div>""", date="Встреча через 2 дня")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
