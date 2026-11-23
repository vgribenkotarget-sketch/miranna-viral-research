"""Сторис 1080x1920 «Чёрная пятница» — те же 8 карточек, что для Telegram (cards.html), в вертикальном формате.
Место под стикер-ссылку — на 1-й и 8-й сторис. Instagram: «сeкс/сeксолог» с латинской e.
python3 build_stories.py && node render-stories.mjs"""
import re, pathlib
D = pathlib.Path(__file__).parent
s = (D / "cards.html").read_text()
head = s[:s.index('</style>')].replace('height:1080px', 'height:1920px')
css = '''
.slot{position:absolute;left:190px;right:190px;height:150px;border:5px dashed rgba(251,250,248,.55);border-radius:80px;display:flex;align-items:center;justify-content:center;font:600 30px Onest;color:rgba(251,250,248,.55)}
.full{position:absolute;inset:0}.full img{width:100%;height:100%;object-fit:cover}
.full:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,9,11,.35) 0%,rgba(9,9,11,0) 18%,rgba(9,9,11,0) 45%,rgba(9,9,11,.92) 75%,var(--bg) 100%)}
.ov{position:absolute;left:64px;right:64px;bottom:300px;z-index:2}
.nm{font:700 50px Onest;margin-top:28px}
.tt{font:800 72px/1.06 Unbounded;letter-spacing:-.03em;margin-top:20px}
.lbl{font:700 32px Onest;color:var(--lime);letter-spacing:.14em}
.big{list-style:none;position:absolute;left:64px;right:64px;top:440px}
.big li{font:600 56px/1.2 Onest;color:var(--w);padding-left:64px;margin-top:46px;position:relative}
.big li:before{content:"";position:absolute;left:0;top:22px;width:26px;height:26px;border-radius:6px;background:var(--pink)}
.mini{flex:1;height:470px;border-radius:26px;overflow:hidden;position:relative;border:2px solid var(--line)}
.mini img{width:100%;height:100%;object-fit:cover}
.mini:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(4,4,6,.95) 78%)}
.mini em{position:absolute;left:18px;bottom:170px;font:700 26px Onest;color:var(--lime);font-style:normal;z-index:2}
.mini b{position:absolute;left:18px;right:14px;bottom:20px;height:140px;display:flex;align-items:flex-end;font:700 30px/1.15 Onest;z-index:2}
.m{background:var(--card);border:2px solid var(--line);border-radius:26px;padding:32px;font:700 40px/1.25 Onest;min-height:250px}
.m span{display:block;font:700 26px Onest;color:var(--pink);letter-spacing:.12em;margin-bottom:14px}
.brand{display:flex;align-items:center;gap:12px;font:600 32px Onest}
.brand i{width:14px;height:14px;border-radius:50%;background:#3B66E8;display:block}
'''
badge = re.search(r'<svg width="240".*?</svg>', s, re.S).group(0).replace('right:44px;top:130px;transform:rotate(-12deg)', 'right:30px;top:300px;transform:rotate(-12deg) scale(.8)')


def sx(t):  # маскировка для Instagram: латинская e
    return t.replace('секс', 'сeкс').replace('Секс', 'Сeкс').replace('СЕКС', 'СEКС')


L = [('01', 'sokolova.png', '50% 22%', 'ЭНДОКРИНОЛОГ', 'Евгения Соколова', 'Почему вес встал после 30 — и как его сдвинуть'),
     ('02', 'valeria.jpg', '50% 12%', 'ГИНЕКОЛОГ', 'Валерия Метальникова', 'Перименопауза: что стоит знать уже в 35'),
     ('03', 'angelina.png', '50% 20%', 'СЕКСОЛОГ', 'Ангелина Прыткова', 'Я тебя люблю, но секса не хочу')]
uls = re.findall(r'<ul class="big">(.*?)</ul>', s)
body = f'''<div class="c" id="s1">
 <div class="ribbon" style="top:210px;height:80px;font-size:28px">★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ ЧЁРНАЯ ПЯТНИЦА ★ ДО 30 НОЯБРЯ ★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★</div>
 <div class="brand" style="position:absolute;left:64px;top:340px"><i></i>Miranna · Биохакинг-клуб</div>
 {badge}
 <div style="position:absolute;left:64px;top:420px"><span class="pinktag" style="font-size:30px">ТОЛЬКО ДО 30 НОЯБРЯ</span></div>
 <div class="u" style="position:absolute;left:64px;top:545px;font-size:112px;line-height:1">Три лекции<br>с врачами<br>за <span style="color:var(--lime)">1000 ₽</span></div>
 <div style="position:absolute;left:64px;top:905px;display:flex;align-items:center;gap:22px">
  <s style="font:600 46px Onest;color:var(--mut)">2530 ₽</s>
  <span style="background:var(--pink);color:#2A0014;font:700 32px Onest;padding:12px 26px;border-radius:999px">выгода 1530 ₽ · скидка 60%</span></div>
 <div style="position:absolute;left:64px;right:64px;top:1010px;display:flex;gap:20px">
  <div class="mini"><img src="img/sokolova.png" style="object-position:50% 20%"><em>эндокринолог</em><b>Почему вес встал после 30</b></div>
  <div class="mini"><img src="img/valeria.jpg" style="object-position:50% 12%"><em>гинеколог</em><b>Перименопауза: что знать уже в 35</b></div>
  <div class="mini"><img src="img/angelina.png" style="object-position:50% 22%"><em>{sx("сексолог")}</em><b>{sx("Я тебя люблю, но секса не хочу")}</b></div></div>
 <div style="position:absolute;left:64px;right:64px;top:1515px;display:flex;align-items:center;justify-content:space-between;font:700 38px Onest">
  <span>Что внутри каждой лекции</span><span style="background:var(--lime);color:#17210A;width:84px;height:84px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 50px Onest">→</span></div>
 <div class="slot" style="top:1630px">место для ссылки</div>
</div>
'''
n = 2
for (num, img, pos, role, name, title), ul in zip(L, uls):
    body += f'''<div class="c" id="s{n}"><div class="full"><img src="img/{img}" style="object-position:{pos}"></div>
 <div class="num" style="top:230px">{num}</div>
 <div class="brand" style="position:absolute;right:56px;top:236px;z-index:3;background:rgba(9,9,11,.7);padding:12px 24px;border-radius:999px;font-size:30px"><i></i>Miranna · Биохакинг-клуб</div>
 <div class="ov"><span class="lime" style="font-size:32px">{sx(role)}</span><div class="nm">{name}</div><div class="tt">{sx(title)}</div></div></div>
<div class="c" id="s{n + 1}"><div class="num" style="position:absolute;top:240px">{num}</div>
 <div style="position:absolute;left:190px;top:244px"><div class="lbl">ЧТО ОБСУДИЛИ</div><div style="font:600 34px Onest;color:var(--mut);margin-top:8px">{name} · {sx(role.lower())}</div></div>
 <ul class="big">{sx(ul)}</ul>
</div>
'''
    n += 2
body += f'''<div class="c" id="s{n}">
 <div class="lbl" style="position:absolute;left:64px;top:240px">И ЭТО ТОЖЕ ВНУТРИ</div>
 <div style="position:absolute;right:56px;top:226px"><span class="pinktag" style="font-size:26px">ДО 30 НОЯБРЯ</span></div>
 <div class="u" style="position:absolute;left:64px;top:300px;font-size:76px;line-height:1.05">Материалы<br>к каждой встрече</div>
 <div style="position:absolute;left:64px;right:64px;top:520px;display:grid;grid-template-columns:1fr 1fr;gap:22px">
  <div class="m"><span>ГИНЕКОЛОГ</span>Дневник цикла и самочувствия</div>
  <div class="m"><span>ГИНЕКОЛОГ</span>Как говорить с врачом, чтобы быть услышанной</div>
  <div class="m"><span>{sx("СЕКСОЛОГ")}</span>Моя карта удовольствия</div>
  <div class="m"><span>ЭНДОКРИНОЛОГ</span>Когда и к какому врачу идти</div></div>
 <div style="position:absolute;left:64px;top:1095px;font:600 36px Onest;color:var(--mut)">+ презентации всех трёх врачей</div>
 <div style="position:absolute;left:40px;right:40px;top:1180px;height:330px;background:var(--lime);border-radius:36px;color:#17210A;padding:40px 48px">
  <div style="font:700 36px Onest">Три лекции + материалы</div>
  <div style="display:flex;align-items:flex-end;gap:26px;margin-top:10px"><div class="u" style="font-size:150px;line-height:1;white-space:nowrap">1000 ₽</div><s style="font:600 44px Onest;opacity:.55;margin-bottom:22px">2530 ₽</s></div></div>
 <div class="slot" style="top:1570px">место для ссылки</div>
</div>
'''
text = re.sub(r'<[^>]+>', ' ', body).lower()
assert 'секс' not in text, 'немаскированное слово'
(D / "stories.html").write_text(head + css + '</style></head><body>\n' + body + '</body></html>')
print(n)
