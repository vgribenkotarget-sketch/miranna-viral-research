"""Сторис «Наш 2026: женское здоровье edition» — пародия на годовые «итоги» стриминга (без чужих логотипов).
Шуточные «цифры» (подписаны как шутка) → финал: врачи по-настоящему разберут события года 17 декабря. RU Instagram, 1080x1920."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{background:#222}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text'}
.abs{position:absolute}
.U{font-family:Unbounded;font-weight:800;letter-spacing:-.045em}
.sh{position:absolute;border-radius:50%}
.tag{position:absolute;left:80px;top:150px;font:700 30px 'Golos Text';letter-spacing:.06em;padding:12px 24px;border-radius:999px}
.list div{display:flex;align-items:baseline;gap:28px;font:800 64px/1.15 Unbounded;letter-spacing:-.04em;margin-bottom:18px}
.list span{font-size:44px;opacity:.55;min-width:50px}
.foot{position:absolute;left:80px;right:80px;bottom:150px;font:600 30px 'Golos Text';opacity:.75}
"""
TAG = lambda bg, fg: f'<div class="tag" style="background:{bg};color:{fg}">Наш 2026 · женское здоровье edition</div>'
S = []
# 1 intro — синий
S.append(f'''<div class="s" id="w1" style="background:#3D6AE8;color:#fff">
 <div class="sh" style="left:-200px;top:1100px;width:900px;height:900px;background:#D4FF3A"></div>
 <div class="sh" style="right:-160px;top:-160px;width:620px;height:620px;background:#FF8FC8"></div>
 <div class="sh" style="left:520px;top:1380px;width:420px;height:420px;background:#14151C"></div>
 {TAG("#fff","#3D6AE8")}
 <div class="abs U" style="left:80px;right:60px;top:420px;font-size:150px;line-height:.95">Наш<br>2026</div>
 <div class="abs" style="left:80px;right:120px;top:760px;font:700 52px/1.2 'Golos Text'">в&nbsp;женском здоровье.<br>Смотрим?</div>
 <div class="abs" style="left:80px;top:1010px;font:700 34px 'Golos Text';background:#14151C;color:#fff;padding:18px 30px;border-radius:999px">Тапайте →</div>
</div>''')
# 2 minutes — розовый
S.append(f'''<div class="s" id="w2" style="background:#FFE0F0;color:#14151C">
 <div class="sh" style="right:-260px;top:900px;width:820px;height:820px;background:#3D6AE8"></div>
 <div class="sh" style="left:-120px;top:1500px;width:420px;height:420px;background:#D4FF3A"></div>
 {TAG("#14151C","#FFE0F0")}
 <div class="abs" style="left:80px;right:80px;top:380px;font:700 50px/1.2 'Golos Text'">Мы посмотрели рилсов про&nbsp;«кортизоловое лицо»</div>
 <div class="abs U" style="left:70px;top:560px;font-size:240px;line-height:1">1&nbsp;847</div>
 <div class="abs" style="left:80px;top:820px;font:800 64px Unbounded;letter-spacing:-.04em">минут</div>
 <div class="abs" style="left:80px;right:440px;top:960px;font:600 40px/1.3 'Golos Text'">Это почти целый сезон сериала. Только без финала.</div>
</div>''')
# 3 search — светлый лайм
S.append(f'''<div class="s" id="w3" style="background:#F2FFC4;color:#14151C">
 <div class="sh" style="left:-240px;top:-200px;width:700px;height:700px;background:#FF8FC8"></div>
 <div class="sh" style="right:-160px;top:300px;width:360px;height:360px;background:#D4FF3A"></div>
 <div class="sh" style="right:-200px;top:1350px;width:700px;height:700px;background:#14151C"></div>
 {TAG("#14151C","#F2FFC4")}
 <div class="abs" style="left:80px;right:80px;top:560px;font:700 50px/1.2 'Golos Text'">Наш самый частый запрос</div>
 <div class="abs U" style="left:70px;right:70px;top:660px;font-size:96px;line-height:1.02">«Почему я всё время устаю»</div>
 <div class="abs" style="left:80px;right:80px;top:1010px;font:700 46px 'Golos Text'">Мы загуглили это <span style="background:#14151C;color:#D4FF3A;padding:2px 16px;border-radius:14px">52&nbsp;раза</span></div>
</div>''')
# 4 top-5 — тёмный
S.append(f'''<div class="s" id="w4" style="background:#14151C;color:#fff">
 <div class="sh" style="right:-220px;top:-220px;width:640px;height:640px;background:#3D6AE8"></div>
 <div class="sh" style="left:-180px;top:1520px;width:560px;height:560px;background:#FF8FC8"></div>
 {TAG("#D4FF3A","#14151C")}
 <div class="abs" style="left:80px;right:80px;top:380px;font:700 50px/1.2 'Golos Text'">Наш топ-5 тем года</div>
 <div class="abs list" style="left:80px;right:60px;top:520px">
  <div><span>1</span>Оземпик</div><div><span>2</span>Ферритин</div><div><span>3</span>Уколы красоты</div><div><span>4</span>Гормоны после&nbsp;35</div><div><span>5</span>«Кортизоловое лицо»</div></div>
 <div class="abs" style="left:80px;right:80px;top:1230px;font:600 40px/1.3 'Golos Text';color:#D4FF3A">Слушали на&nbsp;повторе. Так и&nbsp;не&nbsp;поняли, что из&nbsp;этого правда.</div>
</div>''')
# 5 genre — фиолетово-синий
S.append(f'''<div class="s" id="w5" style="background:#4B2FD1;color:#fff">
 <div class="sh" style="left:-200px;top:1180px;width:760px;height:760px;background:#FF8FC8"></div>
 <div class="sh" style="right:-140px;top:120px;width:460px;height:460px;background:#D4FF3A"></div>
 {TAG("#fff","#4B2FD1")}
 <div class="abs" style="left:80px;right:80px;top:620px;font:700 50px/1.2 'Golos Text'">Наш жанр года</div>
 <div class="abs U" style="left:70px;right:70px;top:720px;font-size:104px;line-height:1.02">«А&nbsp;вдруг это дефицит?»</div>
 <div class="abs" style="left:80px;right:80px;top:1080px;font:600 40px/1.3 'Golos Text'">Мы в&nbsp;топ-1% слушательниц этого жанра.</div>
</div>''')
# 6 final — синий + статуэтка
S.append(f'''<div class="s" id="w6" style="background:#3D6AE8;color:#fff">
 <div class="sh" style="right:-200px;top:120px;width:700px;height:700px;background:#D4FF3A"></div>
 <img src="ic/statuette.png" style="position:absolute;left:720px;top:170px;height:640px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.35))">
 <div class="abs" style="left:80px;top:220px;font:700 30px 'Golos Text';background:#fff;color:#3D6AE8;padding:12px 24px;border-radius:999px">Цифры — шутка.<br>Врачи — настоящие</div>
 <div class="abs U" style="left:80px;right:60px;top:900px;font-size:78px;line-height:1.05">Пора разобраться по\u2011настоящему</div>
 <div class="abs" style="left:80px;right:80px;top:1110px;font:600 42px/1.35 'Golos Text'">17&nbsp;декабря на&nbsp;новогоднем спешл-шоу врачи доказательной медицины разберут главные события года в&nbsp;женском здоровье</div>
 <div class="abs" style="left:80px;top:1360px;display:flex;gap:14px"><span style="background:#fff;color:#14151C;border-radius:999px;padding:18px 30px;font:700 34px 'Golos Text'">17 декабря · 18:30 МСК</span><span style="background:#D4FF3A;color:#14151C;border-radius:999px;padding:18px 30px;font:700 34px 'Golos Text'">онлайн, бесплатно</span></div>
 <div class="abs U" style="left:80px;top:1510px;font-size:58px">Регистрация здесь 👇</div>
</div>''')
(D/"stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
