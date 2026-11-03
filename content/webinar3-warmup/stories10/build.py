"""Прогрев к вебинару 03 — сторис-квиз «вопросы, которые разберёт Ангелина» (стиль телевикторины).
Темы из канала Ангелины Прытковой t.me/dr_pangy (пересказ, не дословно): пост 4709 (КОК назначили «для либидо»),
4735–4736 (антидепрессанты + КОК), 4027 («нормально ли хотеть раз в месяц»). Клинические тезисы — только с атрибуцией Ангелине.
Маскировка Instagram: латинская e в «сeкс», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(ellipse at 50% 30%,#3B2A8C 0%,#1E1452 55%,#0E0A2A 100%)}
body.ans{background:radial-gradient(ellipse at 50% 30%,#F7F3EE 0%,#EDE7F7 60%,#DDE4FB 100%);color:#14151C}
body.blue{background:#3D6AE8}
.abs{position:absolute}
.top{position:absolute;left:80px;right:80px;top:230px;display:flex;justify-content:space-between;align-items:center}
.badge{font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;padding:12px 24px;border-radius:999px;border:2px solid #D4FF3A;color:#D4FF3A}
.ans .badge{border-color:#3D6AE8;color:#3D6AE8}
.dots{display:flex;gap:14px}.dots i{width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.25)}.dots i.on{background:#D4FF3A}
.ans .dots i{background:#C9CFE3}.ans .dots i.on{background:#3D6AE8}
.qbox{position:absolute;left:60px;right:60px;top:380px;border-radius:48px;padding:60px 56px;background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04));border:3px solid rgba(255,255,255,.25)}
.kicker{font-size:32px;font-weight:600;color:#C9C3F2;line-height:1.3}
h1{font-weight:800;font-size:76px;line-height:1.06;letter-spacing:-.03em;margin-top:26px}
h2{font-weight:800;font-size:64px;line-height:1.08;letter-spacing:-.03em}
p.s{font-size:40px;line-height:1.34;font-weight:500}
.mut{color:#C9C3F2}.ans .mut{color:#545766}
.lime{color:#D4FF3A}.blue-t{color:#3D6AE8}
.hint{position:absolute;left:80px;right:80px;font-size:30px;color:rgba(255,255,255,.55);text-align:center;font-family:'JetBrains Mono',monospace;letter-spacing:.1em}
.ok{display:inline-flex;align-items:center;gap:16px;background:#D4FF3A;color:#14151C;border-radius:999px;padding:16px 30px;font-weight:800;font-size:38px}
.doc{display:flex;align-items:center;gap:24px;background:#fff;border-radius:999px;padding:12px 34px 12px 12px;box-shadow:0 14px 34px rgba(20,21,28,.10);align-self:flex-start}
.doc img{width:96px;height:96px;border-radius:50%;object-fit:cover}
.doc b{display:block;font-size:32px;font-weight:800}.doc span{display:block;font-size:26px;color:#545766}
.card{background:#fff;border-radius:40px;padding:48px 50px;box-shadow:0 16px 36px rgba(61,106,232,.12)}
.warn{display:flex;gap:20px;align-items:flex-start;background:#FDE8E8;border-radius:28px;padding:30px 34px;font-size:34px;line-height:1.3;font-weight:600;color:#7A1F22}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
def top(n, label="ВОПРОС"):
    d = "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(3))
    return f'<div class="top"><span class="badge">{label} {n} ИЗ 3</span><div class="dots">{d}</div></div>'
DOC = '<div class="doc"><img src="ava.jpg"><div><b>Отвечает Ангелина Прыткова</b><span>врач-сeксолог</span></div></div>'
S = {}
S[1] = page(top(1) + """
<div class="qbox">
 <div class="kicker">История с приёма врача-сeксолога</div>
 <h1>Женщина пожаловалась гинекологу на сниженное желание. Ей выписали противозачаточные таблетки — «для либидо»</h1>
 <p class="s mut" style="margin-top:40px">Что, по-вашему, было дальше?</p>
</div>
<div class="hint" style="top:1780px">ОТВЕТ — В СЛЕДУЮЩЕЙ СТОРИС →</div>
<!-- место под стикер «Викторина»: «Желание вернулось» / «Ничего не изменилось» / «Могло стать ещё меньше» ✅, top 1380–1720 -->""")
S[2] = page(top(1, "ОТВЕТ") + f"""
<div class="abs" style="left:80px;right:80px;top:380px;display:flex;flex-direction:column">
 {DOC}
 <span class="ok" style="margin-top:56px;align-self:flex-start">✓ Могло стать ещё меньше</span>
 <div class="card" style="margin-top:44px">
  <p class="s">Ангелина объясняет: сниженное либидо — известный побочный эффект комбинированных оральных контрацептивов (КОК). Они уменьшают количество свободного тестостерона, который участвует в желании.</p>
  <p class="s" style="margin-top:30px;font-weight:700">То есть на сниженное желание назначили то, что может снизить его ещё сильнее.</p>
 </div>
 <p class="s mut" style="margin-top:44px">Поэтому, по её словам, либидо не «поднимают» таблеткой. Ищут, на каком этапе что-то пошло не так.</p>
</div>""", "ans")
S[3] = page(top(2) + """
<div class="qbox">
 <div class="kicker">Сочетание, которого побаиваются сeксологи</div>
 <h1>Какой «коктейль» особенно сильно бьёт по желанию?</h1>
 <p class="s mut" style="margin-top:40px">Подсказка: его принимают по назначению врача, и таких женщин всё больше</p>
</div>
<div class="hint" style="top:1780px">ОТВЕТ — В СЛЕДУЮЩЕЙ СТОРИС →</div>
<!-- место под стикер «Викторина»: «Кофе + недосып» / «Вино + стресс» / «Антидепрессанты + КОК» ✅, top 1300–1720 -->""")
S[4] = page(top(2, "ОТВЕТ") + f"""
<div class="abs" style="left:80px;right:80px;top:380px;display:flex;flex-direction:column">
 {DOC}
 <span class="ok" style="margin-top:56px;align-self:flex-start">✓ Антидепрессанты + КОК</span>
 <div class="card" style="margin-top:44px">
  <p class="s">По словам Ангелины, когда их принимают одновременно, желание может снизиться резко и заметно. Антидепрессанты влияют на систему удовольствия и мотивации, КОК — на свободный тестостерон.</p>
  <p class="s" style="margin-top:30px;font-weight:700">Хорошая новость: это решаемо. Просто терапия становится сложнее.</p>
 </div>
 <div class="warn" style="margin-top:40px"><span>⚠️</span><span>Не отменяйте и не меняйте препараты сами. Это разговор с вашим врачом.</span></div>
</div>""", "ans")
S[5] = page(top(3) + """
<div class="qbox">
 <div class="kicker">Вопрос, который часто задают сeксологу</div>
 <h1>Нормально ли хотеть близости раз в месяц?</h1>
 <p class="s mut" style="margin-top:40px">Как думаете?</p>
</div>
<!-- место под стикер «Опрос»: «Да, это норма» / «Нет, это мало», top 1250–1600 -->""")
S[6] = page(top(3, "ОТВЕТ") + f"""
<div class="abs" style="left:80px;right:80px;top:380px;display:flex;flex-direction:column">
 {DOC}
 <span class="ok" style="margin-top:56px;align-self:flex-start">Зависит не от цифры</span>
 <div class="card" style="margin-top:44px">
  <p class="s">Единой нормы частоты нет. Ангелина советует присмотреться, если:</p>
  <p class="s" style="margin-top:26px;font-weight:700">· раньше хотелось намного чаще<br>· к себе желание есть, а к партнёру нет<br>· из-за разницы в желании в паре напряжение</p>
 </div>
 <p class="s mut" style="margin-top:44px">Если вас обоих всё устраивает — это и есть ваша норма.</p>
</div>""", "ans")
S[7] = page("""
<div class="abs" style="left:80px;right:80px;top:300px">
 <div style="font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;color:#D4FF3A">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</div>
 <h1 style="margin-top:56px;font-size:84px">12 ноября — ещё больше таких вопросов</h1>
 <p class="s" style="margin-top:46px">Ангелина Прыткова разберёт, как лекарства, стресс и гормоны влияют на желание, и ответит на ваши вопросы. Их можно задать анонимно.</p>
 <p class="s" style="margin-top:34px;color:#D6E2FC">Встреча «Я тебя люблю, но сeкса не хочу»<br>18:30 МСК</p>
</div>
<div class="abs" style="left:80px;right:80px;top:1260px;font-size:40px;font-weight:700;text-align:center">Подробности и запись 👇</div>""", "blue")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
