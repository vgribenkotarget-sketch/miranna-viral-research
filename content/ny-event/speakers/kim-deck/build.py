"""Презентация Екатерины Ким «Бум года — Оземпик и аналоги» в стиле лендинга премии (club.miranna.io/ny-premiya-2026).
1920x1080. Картинки — из её pptx (img/), видео — peptides.mp4 (вставляется в pptx на слайд 11)."""
import pathlib
D = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--blue:#3D6AE8;--blue2:#2C52C9;--lime:#D4FF3A;--pink:#FDB8F6;--rose:#E0459B}
body{background:#999;font-family:'Golos Text';color:var(--ink)}
.v{position:relative;width:1920px;height:1080px;overflow:hidden;margin-bottom:20px;
 background:radial-gradient(55% 60% at 88% 70%,rgba(150,180,255,.42),transparent 70%),radial-gradient(45% 50% at 4% 6%,rgba(253,184,246,.42),transparent 70%),#F6F7FF}
.abs{position:absolute}
.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em;line-height:1.04}
.hd{position:absolute;left:96px;top:44px;display:flex;align-items:center;gap:14px;font:700 21px Unbounded;letter-spacing:-.01em;color:var(--blue2)}
.hd img{height:46px}
.hr{position:absolute;right:96px;top:56px;font:600 21px 'Golos Text';color:#5B5E70}
.pn{position:absolute;right:96px;bottom:40px;font:600 20px 'Golos Text';color:#8A8DA0}
.pill{display:inline-flex;align-items:center;gap:12px;border-radius:999px;font:700 26px 'Golos Text';padding:12px 26px;background:#fff;box-shadow:0 10px 26px rgba(40,40,90,.1);white-space:nowrap}
.pill.l{background:var(--lime)}.pill.p{background:var(--pink)}
.card{position:absolute;background:#fff;border-radius:30px;padding:16px;box-shadow:0 26px 60px rgba(40,40,90,.14)}
.card img{display:block;border-radius:18px;width:100%;height:100%;object-fit:cover}
.st{filter:drop-shadow(0 24px 36px rgba(40,40,90,.28))}
.gs{filter:grayscale(1) contrast(.95) drop-shadow(0 24px 36px rgba(40,40,90,.28));opacity:.92}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.t{position:absolute;left:96px;top:150px;width:1500px}
.t .U{font-size:62px;margin-top:22px}
ul{list-style:none}
"""
def orn(x,h,s,c): return f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{s}px;height:{s}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>'
N=15
def chrome(n): return f'<div class="hd">Новогоднее спешл-шоу Miranna</div><div class="hr">«Бум года» · Оземпик и аналоги</div><div class="pn">{n}/{N}</div>'
def title(n,pill,t,cls='l',gray=False):
    st=''
    p=f'<span class="pill {cls}">{st}{pill}</span>' if pill else ''
    return f'<div class="t">{p}<div class="U" style="{"" if pill else "margin-top:0"}">{t}</div></div>'
def card(img,x,y,w,h,fit='cover'): return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="img/{img}.jpg" style="object-fit:{fit}"></div>'
S=[]
# 1 обложка
S.append(f'''<div class="v" id="s1">{orn(880,80,52,'#D4FF3A')}{orn(980,30,38,'#FDB8F6')}{orn(1060,140,44,'#3D6AE8')}
 <div class="hd">Новогоднее спешл-шоу Miranna</div><div class="pn">1/{N}</div>
 <div class="abs" style="left:96px;top:200px;width:900px">
  <span class="pill l">Номинация «Бум года»</span>
  <div class="U" style="font-size:128px;margin-top:34px">Оземпик<br>и&nbsp;аналоги</div>
  <div style="font:700 46px Unbounded;letter-spacing:-.02em;margin-top:64px">Екатерина Ким</div>
  <div style="font:600 30px/1.4 'Golos Text';margin-top:14px;color:var(--blue2)">Врач-эндокринолог, диетолог, к.&nbsp;м.&nbsp;н.</div>
  <div style="font:500 27px/1.45 'Golos Text';margin-top:12px;width:780px;color:#3A3D4D">Автор телеграм-канала «Карманный эндокринолог» и&nbsp;научно-популярного блога в&nbsp;Instagram с&nbsp;аудиторией 15&nbsp;000+</div>
  <div style="font:700 27px 'Golos Text';margin-top:14px">@dr.ekaterinakim</div>
 </div>
 {card('kim',1240,110,600,860)}
 <img class="abs st" src="ic/christmas_tree_3d.png" style="left:1060px;top:790px;width:200px;transform:rotate(-6deg)">
 <img class="abs st" src="ic/wrapped_gift_3d.png" style="left:1720px;top:840px;width:170px;transform:rotate(8deg)">
 <img class="abs" src="ic/snowflake_3d.png" style="left:1150px;top:300px;width:90px;opacity:.9">
 <img class="abs" src="ic/sparkles_3d.png" style="left:780px;top:880px;width:110px">
</div>''')
# 2
S.append(f'''<div class="v" id="s2">{chrome(2)}{orn(1180,90,46,'#D4FF3A')}{orn(1290,150,34,'#FDB8F6')}
 <div class="abs" style="left:96px;top:150px">
  <div style="font:700 34px 'Golos Text';color:#2C52C9;letter-spacing:.02em">НОМИНАЦИЯ</div>
  <div class="U" style="font-size:124px;margin-top:10px;color:var(--blue)">«Бум года»</div>
  <div style="font:600 48px 'Golos Text';margin-top:44px;color:#33364A">и&nbsp;побеждает&nbsp;—</div>
  <div class="U" style="font-size:112px;margin-top:22px">Оземпик<br><span style="background:#D4FF3A;padding:0 18px;border-radius:24px">и&nbsp;аналоги</span></div>
 </div>
 <img class="abs st" src="statuette.png" style="left:1590px;top:330px;height:660px">
 <img class="abs st" src="ic/clapping_hands_3d_default.png" style="left:930px;top:790px;width:180px;transform:rotate(-12deg)">
 <img class="abs st" src="ic/clapping_hands_3d_default.png" style="left:1450px;top:280px;width:150px;transform:rotate(14deg)">
 <img class="abs st" src="ic/party_popper_3d.png" style="left:1120px;top:330px;width:170px;transform:rotate(-10deg)">
 <img class="abs st" src="ic/confetti_ball_3d.png" style="left:1760px;top:200px;width:120px">
 <img class="abs" src="ic/sparkles_3d.png" style="left:1330px;top:470px;width:90px;transform:rotate(-15deg)">
</div>''')
# 3
S.append(f'''<div class="v" id="s2b">{chrome(3)}
 {card('show',260,150,1400,880)}
</div>''')
S.append(f'''<div class="v" id="s3">{chrome(3)}{title(3,'Бум года','Оземпик и&nbsp;Ко. От&nbsp;количества к&nbsp;качеству снижения веса')}
 {card('p1',340,380,1240,620,'contain')}
</div>''')
# 4
S.append(f'''<div class="v" id="s4">{chrome(4)}{title(4,'Бум года','Оземпик и&nbsp;Ко. Выжимаем максимум пользы из&nbsp;препаратов')}
 {card('p2',160,380,1600,594,'contain')}
 <div class="abs" style="left:0;right:0;text-align:center;top:1000px;font:700 34px 'Golos Text'">Покупали ради похудения, а&nbsp;получили <span style="background:var(--lime);padding:2px 12px;border-radius:10px">гораздо больше</span></div>
</div>''')
# 5
S.append(f'''<div class="v" id="s5">{chrome(5)}{title(5,'Бум года','Оземпик и&nbsp;его стремительно растущая семья')}
 {card('p3',180,400,1560,630,'contain')}
</div>''')
# 6
S.append(f'''<div class="v" id="s6">{chrome(6)}
 {card('babiesL',96,140,640,840)}
 <div class="abs U" style="left:820px;top:150px;font-size:76px">Ozempic babies</div>
 {card('babiesR',820,290,880,494)}
 <div class="abs" style="left:820px;top:830px;width:1000px">
  <div style="font:600 30px/1.35 'Golos Text'">В&nbsp;соответствии с&nbsp;официальной инструкцией отменить препараты:</div>
  <div style="display:flex;gap:14px;margin-top:20px;flex-wrap:wrap"><span class="pill l">семаглутид&nbsp;— за&nbsp;2&nbsp;месяца</span><span class="pill p">тирзепатид&nbsp;— за&nbsp;1&nbsp;месяц</span></div>
  <div style="font:500 26px 'Golos Text';margin-top:14px;color:#3A3D4D">до&nbsp;потенциального зачатия</div>
 </div>
</div>''')
# 7 раздел
S.append(f'''<div class="v" id="s7" style="background:radial-gradient(50% 60% at 80% 60%,rgba(253,184,246,.55),transparent 70%),radial-gradient(45% 50% at 6% 10%,rgba(150,180,255,.4),transparent 70%),#F6F7FF">{chrome(7)}{orn(900,90,50,'#FDB8F6')}{orn(1020,40,36,'#3D6AE8')}{orn(1160,120,46,'#D4FF3A')}
 <div class="abs" style="left:96px;top:380px"><span class="pill p">Где награду не&nbsp;вручим</span>
  <div class="U" style="font-size:150px;margin-top:30px">Антипремии<br>года</div></div>
 <img class="abs gs" src="statuette.png" style="left:1300px;top:170px;height:880px;transform:rotate(-8deg)">
</div>''')
# 8
items=["Скинуть 2&nbsp;кг к&nbsp;корпоративу","Похудеть на&nbsp;5&nbsp;кг к&nbsp;лету","Скинуть 7&nbsp;кг до&nbsp;идеальных пропорций","Влезть в&nbsp;платье пятилетней давности","Перестать хотеть сладкое","Избавиться от&nbsp;щёчек","Компенсировать новогодние застолья","Попробовать, потому что все подруги уже колют"]
li=''.join(f'<li style="display:flex;gap:18px;align-items:flex-start;padding:11px 0;border-bottom:1px solid #E6E7F0;font:500 29px/1.3 \'Golos Text\'"><span style="flex:none;width:34px;height:34px;border-radius:50%;background:var(--pink);font:800 20px/34px \'Golos Text\';text-align:center;color:var(--rose)">✕</span>{x}</li>' for x in items)
S.append(f'''<div class="v" id="s8">{chrome(8)}{title(8,'Антипремия №1','Оземпик как бьюти-аксессуар','p',True)}
 {card('beauty',96,380,700,620)}
 <div class="card" style="left:880px;top:380px;width:944px;padding:34px 44px"><div style="font:800 30px Unbounded;letter-spacing:-.02em;color:var(--rose)">НЕ&nbsp;является показанием:</div><ul style="margin-top:10px">{li}</ul></div>
</div>''')
# 9
blk=[("Сердце и&nbsp;сосуды","Брадикардия, гипотония, аритмии при выраженном истощении, неблагоприятные сердечно-сосудистые исходы."),("Костная ткань","Снижение минеральной плотности костей и&nbsp;повышение риска переломов."),("Мышцы","Потеря мышечной массы, силы и&nbsp;функциональности."),("Репродуктивное здоровье","Функциональная гипоталамическая аменорея, дефицит эстрогенов, нарушение овуляции и&nbsp;фертильности.")]
cols=['#D4FF3A','#FDB8F6','#C9D6FF','#FDE7A8']
bh=''.join(f'<div style="background:#fff;border-radius:28px;padding:30px 32px;box-shadow:0 18px 40px rgba(40,40,90,.1);border-top:10px solid {c}"><div style="font:800 30px Unbounded;letter-spacing:-.02em">{h}</div><div style="font:500 26px/1.4 \'Golos Text\';margin-top:14px;color:#33364A">{t}</div></div>' for (h,t),c in zip(blk,cols))
S.append(f'''<div class="v" id="s9">{chrome(9)}<div class="t" style="top:130px;width:1728px"><div class="U" style="font-size:58px">Обратная сторона экстремальной худобы</div></div>
 {card('thin',96,270,640,760)}
 <div class="abs" style="left:800px;top:270px;width:1024px;display:grid;grid-template-columns:1fr 1fr;gap:28px">{bh}</div>
</div>''')
# 10
S.append(f'''<div class="v" id="s10">{chrome(10)}<div class="t" style="width:1728px"><div class="U" style="font-size:80px">Микродозинг&nbsp;— <span style="color:var(--rose)">макровопросы</span></div></div>
 {card('micro',300,320,1320,620,'contain')}
</div>''')
# 11
rows=[("BPC-157","Восстановление тканей"),("TB-500","Регенерация"),("MOTS-c","Улучшение метаболизма"),("Эпиталон","Омоложение"),("CJC-1295","Рост мышц"),("Ретатрутид","Снижение веса")]
tr=''.join(f'<tr><td style="padding:14px 0;border-top:1px solid #E6E7F0;font:700 26px \'Golos Text\'">{a}</td><td style="padding:14px 0 14px 20px;border-top:1px solid #E6E7F0;font:500 26px \'Golos Text\'">{b}</td></tr>' for a,b in rows)
S.append(f'''<div class="v" id="s11">{chrome(11)}{title(11,'Антипремия №2','Пептиды&nbsp;— добровольное участие в&nbsp;клинических исследованиях','p',True)}
 <div class="card" style="left:96px;top:420px;width:560px;padding:30px 36px"><table style="border-collapse:collapse;width:100%"><tr><td style="padding-bottom:12px;font:800 24px Unbounded;color:var(--rose)">Пептид</td><td style="padding:0 0 12px 20px;font:800 24px Unbounded;color:var(--rose)">Что обещают</td></tr>{tr}</table></div>
 {card('pept',700,420,700,540)}
 <div class="card" id="vid" style="left:1444px;top:300px;width:380px;height:700px"><img src="img/peptvid.jpg"></div>
</div>''')
# 12
S.append(f'''<div class="v" id="s12">{chrome(12)}{title(12,'Антипремия №3','Война с&nbsp;собственной физиологией','p',True)}
 {card('phys',300,340,1320,660,'contain')}
</div>''')
S.append(f'''<div class="v" id="s13">{chrome(13)}{title(13,'Антипремия №3','Как на&nbsp;самом деле выглядит избыток кортизола','p',True)}
 {card('cushing',560,410,800,600,'contain')}
</div>''')
# 13
take=["Пользуемся достижениями современной фармакологии по&nbsp;показаниям","Здоровые отношения с&nbsp;едой, сбалансированное питание","Силовые тренировки","Полноценный сон","Заботу о&nbsp;ментальном здоровье","Доказательную профилактику заболеваний"]
leave=["Культ экстремальной худобы","Инкретиномиметики без показаний","Необоснованный микродозинг","Подпольные пептиды","Страх перед глюкозой и&nbsp;кортизолом"]
def lst(xs,bg,mk,col): return ''.join(f'<li style="display:flex;gap:18px;align-items:flex-start;padding:12px 0;font:500 29px/1.3 \'Golos Text\'"><span style="flex:none;width:36px;height:36px;border-radius:50%;background:{bg};font:800 20px/36px \'Golos Text\';text-align:center;color:{col}">{mk}</span>{x}</li>' for x in xs)
S.append(f'''<div class="v" id="s14">{chrome(14)}<div class="t" style="top:130px"><div class="U" style="font-size:80px">Что забираем в&nbsp;2027&nbsp;год?</div></div>
 <div class="card" style="left:96px;top:300px;width:900px;height:690px;padding:40px 46px"><span class="pill l" style="box-shadow:none">Забираем в&nbsp;2027</span><ul style="margin-top:18px">{lst(take,'#D4FF3A','✓','#14151C')}</ul></div>
 <div class="card" style="left:1036px;top:300px;width:788px;height:690px;padding:40px 46px"><span class="pill p" style="box-shadow:none">Оставляем в&nbsp;2026</span><ul style="margin-top:18px">{lst(leave,'#FDB8F6','✕','#E0459B')}</ul></div>
</div>''')

import re as _re
_html=''.join(S); _k=[0]
def _pn(m):
    _k[0]+=1; return f'<div class="pn">{_k[0]}/{N}</div>'
_html=_re.sub(r'<div class="pn">\d+/\d+</div>',_pn,_html)
(D/"deck.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>{CSS}</style></head><body>{_html}</body></html>")
