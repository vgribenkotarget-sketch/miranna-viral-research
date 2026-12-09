"""Сторис на 9 декабря после новостей: новый спикер (Анна Марон) → «5 врачей без очереди». Стиль лендинга премии. Без текста «регистрация по ссылке» — под стикер-ссылку оставлено место."""
import pathlib
D = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#999;font-family:'Golos Text';color:#14151C}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;margin-bottom:20px;
 background:radial-gradient(60% 40% at 90% 75%,rgba(150,180,255,.5),transparent 70%),radial-gradient(55% 35% at 5% 8%,rgba(253,184,246,.5),transparent 70%),#F6F7FF}
.abs{position:absolute}.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em;line-height:1.05}
.hd{position:absolute;left:70px;top:150px;font:700 26px Unbounded;color:#2C52C9;letter-spacing:-.01em}
.pill{display:inline-block;border-radius:999px;font:700 36px 'Golos Text';padding:18px 34px;background:#fff;box-shadow:0 12px 30px rgba(40,40,90,.12);white-space:nowrap}
.pill.l{background:#D4FF3A}.pill.p{background:#FDB8F6}
.st{filter:drop-shadow(0 24px 36px rgba(40,40,90,.25))}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.cta{position:absolute;left:0;right:0;text-align:center;font:700 40px 'Golos Text'}
"""


def orn(x, h, s, c):
    return f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{s}px;height:{s}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>'


HD = '<div class="hd">Новогоднее спешл-шоу Miranna</div>'
S = []
S.append(f'''<div class="s" id="s1">{orn(120,70,50,'#FDB8F6')}{orn(860,110,56,'#D4FF3A')}{orn(970,40,40,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:250px">
  <div style="font:600 40px 'Golos Text';color:#2C52C9">В&nbsp;составе пополнение 🎉</div>
  <div class="U" style="font-size:80px;margin-top:18px">Анна Марон</div>
  <div style="font:500 38px/1.4 'Golos Text';margin-top:18px;color:#33364A">акушер-гинеколог, основательница проекта Lovenopain</div>
 </div>
 <div class="abs" style="left:260px;top:700px;width:560px;height:560px;border-radius:50%;background:url(maron.jpg) no-repeat;background-size:1187px auto;background-position:-296px -314px;box-shadow:0 0 0 14px #fff,0 30px 70px rgba(40,40,90,.22)"></div>
 <img class="abs st" src="statuette.png" style="left:760px;top:900px;height:430px;transform:rotate(8deg)">
 <div class="abs" style="left:70px;right:70px;top:1340px;text-align:center">
  <span class="pill p" style="font-size:38px">«Реабилитация года»</span>
  <div style="font:700 44px/1.3 'Golos Text';margin-top:26px">Разберёт, почему гормональную терапию в&nbsp;менопаузе 20&nbsp;лет боялись&nbsp;— и&nbsp;что&nbsp;изменилось</div>
 </div>
</div>''')
DOCS = ["эндокринолог","гинеколог","гематолог","кардиолог","репродуктолог","дерматолог-косметолог"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-bottom:2px dashed #E2E5F2"><span style="width:52px;height:52px;border-radius:14px;background:#D4FF3A;display:flex;align-items:center;justify-content:center;font:800 34px Unbounded">✓</span><span style="font:600 42px Golos Text">{d}</span></div>' for d in DOCS)
S.append(f'''<div class="s" id="s2">{orn(140,90,52,'#FDB8F6')}{orn(860,60,40,'#D4FF3A')}{orn(960,140,50,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:260px">
  <div style="font:600 40px 'Golos Text';color:#2C52C9">Главная угроза женскому здоровью&nbsp;— не&nbsp;то, чего мы боимся больше всего</div>
 </div>
 <div class="abs" style="left:70px;right:70px;top:400px;background:#fff;border-radius:40px;padding:56px 56px 54px;box-shadow:0 30px 70px rgba(40,40,90,.16);transform:rotate(-1deg)">
  <div class="U" style="font-size:230px;line-height:.9;color:#E0459B">35%</div>
  <div style="font:700 50px/1.2 'Golos Text';margin-top:28px">смертей женщин в&nbsp;мире&nbsp;— от&nbsp;болезней сердца</div>
  <div style="font:500 36px/1.4 'Golos Text';margin-top:22px;color:#33364A">Это главная причина смерти женщин&nbsp;— не&nbsp;рак&nbsp;груди.</div>
  <div style="font:400 26px 'Golos Text';margin-top:26px;color:#7A7D92">The Lancet, 2021; ВОЗ</div>
 </div>
 <div class="abs" style="left:70px;right:70px;top:1180px">
  <div style="font:600 42px/1.35 'Golos Text'">А&nbsp;ещё в&nbsp;2026 году выяснили: у&nbsp;женщин риск инфаркта растёт <span style="background:#D4FF3A;padding:0 8px;border-radius:10px">при меньшем количестве бляшек</span>, чем у&nbsp;мужчин</div>
  <div style="font:400 26px 'Golos Text';margin-top:16px;color:#7A7D92">Circulation: Cardiovascular Imaging, 2026</div>
 </div>
 <img class="abs st" src="ic/heart_3d.png" style="right:60px;top:330px;width:200px;transform:rotate(12deg)">
</div>''')
S.append(f'''<div class="s" id="s3">{orn(120,70,50,'#D4FF3A')}{orn(240,30,36,'#FDB8F6')}{orn(900,110,54,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:260px">
  <div class="U" style="font-size:70px">Почему сердце&nbsp;— <span style="background:#D4FF3A;padding:0 12px;border-radius:14px">главная роль года</span></div>
  <div style="font:500 40px/1.4 'Golos Text';margin-top:30px">Кардиолог объяснит на&nbsp;новогоднем шоу, почему врачи призывают смотреть на&nbsp;сердце женщины по-новому и&nbsp;какие симптомы нельзя списывать на&nbsp;усталость.</div>
 </div>
 <div class="abs" style="left:70px;right:230px;top:800px;background:#fff;border-radius:40px;padding:44px 50px;box-shadow:0 30px 70px rgba(40,40,90,.16);transform:rotate(1deg)">
  <div style="font:700 34px 'Golos Text';color:#2C52C9">А&nbsp;ещё в&nbsp;номинациях:</div>
  <div style="font:600 36px/1.6 'Golos Text';margin-top:14px">Оземпик и&nbsp;аналоги<br>Вакцина от&nbsp;ВПЧ<br>Гормональная терапия<br>в&nbsp;менопаузе<br>Ферритин: 30 вместо 15<br>и&nbsp;не&nbsp;только</div>
 </div>
 <img class="abs st" src="statuette.png" style="left:800px;top:1000px;height:480px;transform:rotate(8deg)">
 <div class="abs" style="left:70px;top:1560px;display:flex;gap:14px"><span class="pill">17 декабря · 18:30 МСК</span><span class="pill l">онлайн, бесплатно</span></div>
</div>''')
(D / "stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>{CSS}</style></head><body>{''.join(S)}</body></html>")
