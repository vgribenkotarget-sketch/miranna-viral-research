"""Сторис-новость «Менопауза — не спуск, а обрыв», версия 2: кинетическая типографика, неон, каждая сторис — видео 5 с.
Факты: Nature Medicine, 12.10.2026, Институт Вейцмана — >300 млн анализов >1 млн женщин; 52 из 90 видов анализов резко меняются
около менопаузы; у мужчин того же возраста такого нет; гормоны начинают меняться почти за 10 лет до последней менструации."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
LIME, PINK, BLUE, INK = "#D4FF3A", "#FF5EDF", "#3D6AE8", "#0A0A0F"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#fff;background:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}}
.U{{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.05em;line-height:.88}}
.tag{{position:absolute;left:70px;top:230px;display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.16em}}
.tag i{{width:18px;height:18px;border-radius:50%;background:#FF3B30;animation:blink 1s steps(2) infinite}}
.logo{{position:absolute;right:70px;top:218px;width:58px;height:58px;border-radius:14px}}
.slot{{display:inline-block;height:1em;overflow:hidden;vertical-align:top}}
.slot b{{display:block;font-weight:inherit;animation:roll var(--d) cubic-bezier(.2,.7,.2,1) both}}
.slot b span{{display:block;height:1em}}
.slam{{animation:slam .45s var(--t) cubic-bezier(.2,1.6,.4,1) both}}
.up{{animation:up .5s var(--t) cubic-bezier(.2,.8,.2,1) both}}
.pop{{animation:pop .25s var(--t) ease-out both}}
.dot{{width:54px;height:54px;border-radius:50%;background:rgba(255,255,255,.13)}}
.dot.on{{animation:lit .2s var(--t) both}}
@keyframes roll{{from{{transform:translateY(0)}}to{{transform:translateY(calc(var(--k) * -1em))}}}}
@keyframes slam{{from{{opacity:0;transform:scale(2.4) rotate(-4deg)}}to{{opacity:1;transform:scale(1) rotate(-2deg)}}}}
@keyframes up{{from{{opacity:0;transform:translateY(80px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes lit{{from{{background:rgba(255,255,255,.13);transform:scale(.6)}}to{{background:{LIME};transform:scale(1);box-shadow:0 0 24px {LIME}}}}}
@keyframes blink{{50%{{opacity:.2}}}}
@keyframes draw{{from{{stroke-dashoffset:var(--len)}}to{{stroke-dashoffset:0}}}}
@keyframes shake{{0%,100%{{transform:none}}20%{{transform:translate(-14px,6px)}}40%{{transform:translate(12px,-8px)}}60%{{transform:translate(-8px,4px)}}80%{{transform:translate(6px,-2px)}}}}
"""
def page(body, bg=INK):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body style='background:{bg}'>{body}</body></html>"
HEAD = '<div class="tag"><i></i>НОВОСТИ НАУКИ · NATURE MEDICINE</div><img class="logo" src="logo.png">'
def slots(num, base=1.2, step=.12):
    out = []
    for i, ch in enumerate(num):
        if not ch.isdigit():
            out.append(f'<span style="display:inline-block;width:.28em"></span>'); continue
        k = 20 + int(ch)  # прокрутка через два круга цифр
        digits = "".join(f"<span>{d % 10}</span>" for d in range(k + 1))
        out.append(f'<span class="slot"><b style="--k:{k};--d:{base + i*step:.2f}s">{digits}</b></span>')
    return "".join(out)
S = {}
S[1] = page(HEAD + f"""
<div class="abs U" style="left:60px;right:40px;top:480px;font-size:108px;color:{LIME};white-space:nowrap">{slots("300 000 000")}</div>
<div class="abs up" style="left:70px;top:640px;font-size:48px;font-weight:700;--t:2.4s">анализов · больше миллиона женщин</div>
<div class="abs U slam" style="left:70px;right:60px;top:900px;font-size:128px;--t:2.9s">Учёные<br>нашли<br>в теле<br><span style="color:{PINK}">обрыв</span></div>
<div class="abs up" style="left:70px;top:1660px;font-size:38px;font-weight:600;opacity:.8;--t:3.6s">листай →</div>""", BLUE)
S[2] = page(HEAD + f"""
<svg class="abs" width="1080" height="1100" viewBox="0 0 1080 1100" style="left:0;top:520px;overflow:visible;animation:shake .5s 2.1s both">
 <defs><filter id="g"><feGaussianBlur stdDeviation="14" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
 <path d="M-20 260 C 300 300, 700 520, 1100 700" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="10" stroke-dasharray="6 26" stroke-linecap="round"/>
 <path d="M-20 240 L 560 280 C 610 285, 630 300, 645 380 L 690 860 C 705 930, 760 950, 1100 960" fill="none" stroke="{PINK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" filter="url(#g)" stroke-dasharray="1900" style="--len:1900;animation:draw 2.2s .2s cubic-bezier(.7,0,.3,1) both"/>
</svg>
<div class="abs U slam" style="left:70px;top:420px;font-size:110px;--t:.1s">Не спуск.</div>
<div class="abs U slam" style="left:70px;top:1500px;font-size:150px;color:{LIME};--t:2.2s">Обрыв.</div>
<div class="abs up" style="left:70px;right:70px;top:1700px;font-size:34px;font-weight:600;opacity:.75;--t:2.8s">Так меняется тело в менопаузу (схема)</div>""")
dots = "".join(f'<div class="dot{" on" if k < 52 else ""}" style="--t:{.6 + (k if k < 52 else 0)*.035:.3f}s"></div>' for k in range(90))
S[3] = page(HEAD + f"""
<div class="abs" style="left:70px;top:380px;display:flex;align-items:flex-end;gap:20px">
 <span class="U" style="font-size:260px;color:{LIME}">{slots("52", base=1.4, step=.25)}</span><span class="U" style="font-size:90px;padding-bottom:24px;opacity:.6">/90</span></div>
<div class="abs up" style="left:70px;right:70px;top:680px;font-size:52px;font-weight:800;line-height:1.1;--t:.3s">показателей в анализах резко меняются</div>
<div class="abs" style="left:70px;top:860px;display:grid;grid-template-columns:repeat(10,54px);gap:26px">{dots}</div>
<div class="abs U slam" style="left:70px;right:70px;top:1600px;font-size:84px;--t:3.0s">У мужчин —<br><span style="color:{PINK}">нет</span></div>""")
S[4] = page(HEAD + f"""
<div class="abs U slam" style="left:50px;top:420px;font-size:420px;color:{INK};--t:.2s">−10</div>
<div class="abs U up" style="left:70px;top:820px;font-size:110px;color:{INK};--t:.8s">лет</div>
<div class="abs up" style="left:70px;right:70px;top:1050px;font-size:64px;font-weight:800;line-height:1.08;color:{INK};--t:1.4s">Гормоны начинают меняться почти за 10 лет до последних месячных</div>
<div class="abs up" style="left:70px;right:70px;top:1420px;font-size:40px;font-weight:600;line-height:1.3;color:{INK};opacity:.75;--t:2.2s">Это не «обвал здоровья». Это окно, когда можно подготовиться</div>""", LIME)
S[5] = page(f"""<img class="logo" src="logo.png">
<div class="abs U slam" style="left:70px;right:60px;top:380px;font-size:120px;color:{INK};--t:.1s">Что<br>делать<br>эти 10&nbsp;лет?</div>
<div class="abs up" style="left:70px;right:70px;top:930px;font-size:44px;font-weight:600;line-height:1.3;color:{INK};--t:.7s">Разобрали с врачом-гинекологом Валерией Метальниковой на встрече о перименопаузе</div>
<div class="abs pop" style="left:70px;top:1170px;background:{INK};color:#fff;border-radius:999px;padding:24px 40px;font-size:44px;font-weight:800;--t:1.3s">🎥 Запись уже доступна</div>
<div class="abs pop" style="left:70px;top:1300px;background:#fff;color:{INK};border-radius:999px;padding:18px 34px;font-size:34px;font-weight:700;--t:1.6s">+ чек-лист и памятка «Как говорить с врачом»</div>
<!-- стикер-ссылка «Купить запись» ~top 1550 -->""", PINK)
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
