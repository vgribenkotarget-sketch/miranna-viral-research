"""Сторис 10.11 «Мифы о желании» — продажа встречи 12.11. Стиль раздела «Мифы» («штампы на льду»).
1 обложка → 3 мифа с данными → 5 встреча + ссылка + отсчёт. Маскировка: сeкс, сeксолог.
Источники:
- Muise, Schimmack, Impett, Social Psychological and Personality Science, 2016 (3 исследования, 30 645 человек): у пар связь частоты
  сeкса с благополучием пропадает выше раза в неделю. Причинность не доказана.
- Natsal-3 (Mitchell et al., Lancet, 2013): 27,4% женщин сообщают о несовпадении интереса к сeксу у них и партнёра.
- Muise, Harasymchuk et al., Journal of Personality and Social Psychology, 2019: новые, «расширяющие» занятия вместе связаны с более
  высоким желанием (дневники пар 3 недели + эксперимент).
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=mify"""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, RED, BLUE, ICE = "#121826", "#E0352B", "#2A6BE0", "#DCEEFB"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(120% 70% at 20% 0%,#F4FAFF 0%,{ICE} 55%,#C4E1F7 100%)}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.lab{{font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.14em;text-transform:uppercase;color:#5B7A96}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.04}}
.q{{font-family:'Lora',serif;font-style:italic;font-weight:600;line-height:1.15}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.emo{{font-family:'Noto Color Emoji'}}
.stamp{{display:inline-block;font-family:'Unbounded';font-weight:800;letter-spacing:.08em;border:7px solid currentColor;border-radius:18px;padding:10px 26px;font-size:46px}}
.card{{background:rgba(255,255,255,.85);border-radius:40px;padding:44px 46px;box-shadow:0 20px 50px rgba(42,107,224,.12)}}
.big{{font-family:'Unbounded';font-weight:700;letter-spacing:-.04em;line-height:.95;color:{BLUE}}}
.logo{{position:absolute;right:80px;top:120px;width:64px;height:64px;border-radius:16px}}
.src{{position:absolute;left:80px;right:80px;bottom:90px;font-family:'JetBrains Mono',monospace;font-size:22px;color:#6E8AA3}}
.tg{{background:#fff;border-radius:40px;box-shadow:0 30px 70px rgba(18,24,38,.18);overflow:hidden}}
.tg .top{{display:flex;align-items:center;gap:22px;padding:30px 36px;border-bottom:2px solid #EEF1F5}}
.av{{width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#9FD3F5,#3E7FD6);display:flex;align-items:center;justify-content:center;font-size:44px}}
.row{{display:flex;align-items:center;gap:24px;padding:22px 36px;border-bottom:2px solid #F2F4F7;position:relative}}
.row .e{{font-family:'Noto Color Emoji';font-size:40px;width:52px;text-align:center}}
.row .n{{font-size:38px;font-weight:600}}
.row .p{{height:16px;border-radius:8px;background:#E7EBF0;margin-top:14px}}
.row.hl{{background:#FFF3B0;transform:scale(1.04);border-radius:24px;box-shadow:0 18px 40px rgba(0,0,0,.18);z-index:2;border:none}}
"""
LOGO = '<img class="logo" src="logo.png">'


def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{LOGO}</body></html>"


def row(e, n, w, hl=False, prev=""):
    p = f'<div style="font-size:28px;color:#3A4A5C;margin-top:8px">{prev}</div>' if prev else f'<div class="p" style="width:{w}px"></div>'
    return f'<div class="row{" hl" if hl else ""}"><div class="e">{e}</div><div style="flex:1"><div class="n">{n}</div>{p}</div></div>'


def myth(n, text, num, fact, note, src):
    return page(f"""<div class="wrap">
 <div class="lab">Миф №{n}</div>
 <div class="stamp" style="color:{RED};margin-top:30px;transform:rotate(-6deg)">МИФ</div>
 <div class="q" style="font-size:76px;margin-top:40px">«{text}»</div>
 <div class="card" style="margin-top:70px">
  <div class="stamp" style="color:{BLUE};font-size:34px;padding:8px 20px;border-width:5px;transform:rotate(-3deg)">ДАННЫЕ</div>
  <div class="big" style="font-size:150px;margin-top:30px">{num}</div>
  <div style="font-size:44px;line-height:1.3;font-weight:700;margin-top:18px">{fact}</div>
  <div style="font-size:36px;line-height:1.38;font-weight:500;margin-top:24px;color:#3A4A5C">{note}</div>
 </div>
</div><div class="src">{src}</div>""")



S = {}
S[1] = page(f"""<div class="wrap" style="top:300px">
 <div class="lab">Рубрика «Мифы» · про желание</div>
 <div class="h" style="font-size:100px;margin-top:30px">3 мифа о желании, в которые верит почти каждая пара</div>
 <div class="stamp" style="color:{RED};margin-top:70px;transform:rotate(-6deg);font-size:60px">МИФ × 3</div>
 <div class="hand" style="font-size:74px;margin-top:70px;color:{BLUE};transform:rotate(-3deg)">проверим данными →</div>
</div>""")
S[2] = myth(1, "Счастливые пары — те, у кого близость почти каждый день", "1 раз",
            "в неделю — дальше связь с ощущением счастья пропадает",
            "Так показали 3 исследования, больше 30 000 человек. Чаще — не значит счастливее.",
            "Muise et al., Social Psychological and Personality Science, 2016")
S[3] = myth(2, "Желание пропало — значит, любовь прошла", "27%",
            "женщин замечают, что интерес к сeксу у них и у партнёра не совпадает",
            "Это одна из самых частых ситуаций в паре, а не приговор отношениям.",
            "Natsal-3, The Lancet, 2013")
S[4] = myth(3, "Чтобы вернуть желание, нужен романтический ужин", "новое",
            "а не свечи: в дни, когда пары делают вместе что-то новое, желание выше",
            "Учиться, пробовать, ехать туда, где ещё не были. Это показали дневники пар и эксперимент.",
            "Muise et al., Journal of Personality and Social Psychology, 2019")
S[5] = page(f"""<div class="wrap">
 <div class="lab">Остальные мифы — разберём вживую</div>
 <div class="h" style="font-size:80px;margin-top:24px">«Я тебя люблю, но сeкса не хочу»</div>
 <div style="margin-top:40px;font-size:42px;line-height:1.35;font-weight:500">Онлайн-встреча с врачом-сeксологом: почему уходит желание, даже когда любишь, и что с этим делать.</div>
 <div class="card" style="margin-top:50px;display:flex;gap:30px;align-items:center">
  <img src="angelina-big.jpg" style="width:160px;height:160px;border-radius:50%;object-fit:cover;border:6px solid {BLUE}">
  <div style="font-size:36px;line-height:1.3"><b>Ангелина Прыткова</b><br>врач-сeксолог, клиника «Наше время»</div>
 </div>
 <div class="h" style="font-size:56px;margin-top:50px;color:{BLUE}">12 ноября · 18:30 МСК</div>
 <div style="margin-top:20px;font-size:36px;color:#3A4A5C">Вопросы — анонимно · запись останется у вас</div>
 <div class="hand" style="font-size:74px;margin-top:40px;color:{RED};transform:rotate(-3deg)">записаться ↓</div>
</div>""")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
