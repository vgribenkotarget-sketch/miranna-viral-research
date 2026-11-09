"""Сторис: новый раздел «Мифы» в сообществе «Холодный душ» (t.me/holoddush). Стиль «штампы на льду»:
ледяной голубой фон, крупный шрифт, красный штамп «МИФ», синий штамп «ДАННЫЕ».
Мифы — выжимки постов из раздела:
1) «Интервальное голодание — особый способ сжигать жир»: 99 РКИ, 6582 человека — худеют примерно так же,
   как при обычном снижении калорий (BMJ 2025, Semnani-Azad et al.).
2) «Чтобы похудеть, надо сесть на диету»: в мета-анализе 29 исследований больше половины сброшенного веса
   возвращалось за 2 года, к 5 годам — больше 80% (Anderson et al., AJCN 2001)."""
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


S = {}
S[1] = page(f"""<div class="wrap" style="top:230px">
 <div class="lab">Новое в «Холодном душе»</div>
 <div class="h" style="font-size:96px;margin-top:24px">Открыли раздел <span style="color:{BLUE}">«Мифы»</span></div>
 <div class="tg" style="margin-top:56px">
  <div class="top"><div class="av emo">🚿</div><div><div style="font-size:40px;font-weight:700">Холодный душ</div><div style="font-size:28px;color:#7C8896;margin-top:4px">сообщество в Telegram</div></div></div>
  {row("📰", "Протоколы", 420)}
  {row("🎤", "Интро", 300)}
  {row("📅", "Ивенты", 360)}
  {row("💬", "Чат сообщества", 460)}
  {row("🔮", "Мифы", 0, True, "Миф «Интервальное голодание — особый способ сжигать жир»")}
  {row("📱", "Технологии", 380)}
  {row("📚", "Книги", 320)}
 </div>
</div>
<div class="hand" style="position:absolute;left:760px;top:1150px;font-size:76px;color:{RED};transform:rotate(-6deg);z-index:5">новое! ↓</div>""")

S[2] = page(f"""<div class="wrap">
 <div class="lab">Как это устроено</div>
 <div class="h" style="font-size:84px;margin-top:24px">Одна популярная фраза — и что о ней говорят данные</div>
 <div style="margin-top:70px;display:flex;flex-direction:column;gap:26px">
  <div class="card" style="display:flex;gap:30px;align-items:center"><div class="big" style="font-size:90px">1</div><div style="font-size:42px;line-height:1.3;font-weight:600">Берём то, что все повторяют</div></div>
  <div class="card" style="display:flex;gap:30px;align-items:center"><div class="big" style="font-size:90px">2</div><div style="font-size:42px;line-height:1.3;font-weight:600">Проверяем по крупным исследованиям</div></div>
  <div class="card" style="display:flex;gap:30px;align-items:center"><div class="big" style="font-size:90px">3</div><div style="font-size:42px;line-height:1.3;font-weight:600">Объясняем коротко и простым языком</div></div>
 </div>
 <div class="hand" style="font-size:70px;margin-top:60px;color:{BLUE};transform:rotate(-3deg)">например →</div>
</div>""")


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


S[3] = myth(1, "Интервальное голодание — особый способ сжигать жир", "99",
            "исследований: с голоданием худеют примерно так же, как при обычном снижении калорий",
            "Это самый крупный анализ на сегодня: 6 582 человека, две трети — женщины.",
            "BMJ, 2025 · подробности — в «Холодном душе»")
S[4] = myth(2, "Чтобы похудеть, надо сесть на диету", "80%",
            "сброшенного веса возвращалось через 5 лет после временной диеты",
            "А больше половины — уже за 2 года. Это данные мета-анализа 29 исследований.",
            "Anderson et al., AJCN, 2001 · подробности — в «Холодном душе»")

S[5] = page(f"""<div class="wrap">
 <div class="lab">Приходите</div>
 <div class="h" style="font-size:92px;margin-top:24px">Мифы проще разбирать <span style="color:{BLUE}">вместе</span></div>
 <div style="margin-top:50px;font-size:44px;line-height:1.35;font-weight:500">В «Холодном душе» мы проверяем популярные фразы по исследованиям и объясняем простым языком.</div>
 <div style="margin-top:36px;font-size:44px;line-height:1.35;font-weight:700">Бесплатно. Без воды и запугиваний.</div>
 <div class="hand" style="font-size:76px;margin-top:70px;color:{BLUE};transform:rotate(-3deg)">вступить — по ссылке ↓</div>
</div>
<div class="emo" style="position:absolute;right:90px;top:1180px;font-size:180px;transform:rotate(10deg)">🚿</div>""")

S[6] = page(f"""<div class="wrap">
 <div class="stamp" style="color:{RED};transform:rotate(-6deg)">МИФ?</div>
 <div class="h" style="font-size:100px;margin-top:50px">Какой миф разобрать следующим?</div>
 <div style="margin-top:50px;font-size:44px;line-height:1.35;font-weight:500">Пишите фразу, которую давно хотите проверить. Самые частые разберём в «Холодном душе».</div>
 <div class="hand" style="font-size:76px;margin-top:60px;color:{BLUE};transform:rotate(-3deg)">пишите здесь ↓</div>
</div>""")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
