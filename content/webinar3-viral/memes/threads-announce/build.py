"""Анонс вебинара 03 для Threads мемом «экран блокировки» (по мему 3 из ../build.py), 1080x1350.
Иерархия: 1) заголовок «Моё либидо в 21:00…» 2) уведомления 3) водяной знак. Большие часы убраны — время уже в заголовке.
Два варианта: a — заголовок на светлой плашке сверху, b — заголовок на лаймовом стикере. node ../render.mjs не нужен: sh render.sh"""
import pathlib
HERE = pathlib.Path(__file__).parent
NOTIF = [("📅", "Календарь", "сейчас", "Свидание с мужем · 21:00"),
         ("💬", "Рабочий чат", "2 мин", "Глянь до утра, пожалуйста 🙏"),
         ("🏫", "Родительский чат", "5 мин", "Завтра нужен костюм снежинки"),
         ("❤️", "Здоровье", "15 мин", "Сон прошлой ночью: 5 ч 12 мин"),
         ("✅", "Напоминания", "1 ч", "Записаться к врачу. Опять"),
         ("💬", "Любимый", "сейчас", "Ну что, сегодня? 😏")]
stack = "".join(f'<div class="n"><div class="ic">{i}</div><div class="tx"><div class="h"><b>{a}</b><span>{w}</span></div><div>{m}</div></div></div>' for i, a, w, m in NOTIF)
BASE = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:#14151C;
background:linear-gradient(160deg,#3D6AE8 0%,#7B5CD6 55%,#FDB8F6 100%)}
.n{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.82);border-radius:32px;padding:24px 28px}
.ic{width:66px;height:66px;border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;flex:none}
.tx{flex:1;font-size:31px;line-height:1.25}
.h{display:flex;justify-content:space-between;font-size:28px}.h span{color:#6B6F80}
.stack{position:absolute;left:56px;right:56px;display:flex;flex-direction:column;gap:16px}
.date{position:absolute;left:0;right:0;text-align:center;color:#fff;font-size:30px;font-weight:600;opacity:.85}
.wm{position:absolute;right:44px;bottom:30px;display:flex;align-items:center;gap:10px;font:600 24px 'Inter';color:#fff;opacity:.8}
.wm img{width:32px;height:32px;border-radius:8px}
.hl{font-weight:800;letter-spacing:-.03em;line-height:1}
.t21{background:#D4FF3A;color:#14151C;border-radius:16px;padding:0 14px;display:inline-block}
"""
def page(css, body):
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='../fonts.css'>"
            f"<style>{BASE}{css}</style></head><body>{body}<div class='wm'><img src='../logo.png'>miranna</div></body></html>")

A = page("""
.head{position:absolute;left:0;right:0;top:0;background:#fff;padding:64px 64px 52px;border-radius:0 0 48px 48px;box-shadow:0 20px 50px rgba(20,21,28,.22)}
.head .hl{font-size:100px}
.head .sub{margin-top:20px;font-size:54px;font-weight:700;color:#3D6AE8;letter-spacing:-.01em}
""", f"""
<div class="head"><div class="hl">Моё либидо<br>в&nbsp;<span class="t21">21:00</span></div>
<div class="sub">пытается пробиться через это:</div></div>
<div class="stack" style="top:450px">{stack}</div>
""")

B = page("""
.st{position:absolute;left:50px;right:50px;top:60px;background:#D4FF3A;border-radius:34px;padding:42px 46px;transform:rotate(-2deg);box-shadow:0 22px 50px rgba(20,21,28,.28)}
.st .hl{font-size:94px}
.st .sub{margin-top:16px;font-size:50px;font-weight:700}
.st .t21{background:#14151C;color:#D4FF3A}
.st ~ .stack .n{padding:18px 26px}
""", f"""
<div class="st"><div class="hl">Моё либидо<br>в&nbsp;<span class="t21">21:00</span></div>
<div class="sub">пытается пробиться через это:</div></div>
<div class="stack" style="top:440px">{stack}</div>
""")
(HERE / "meme-a.html").write_text(A)
(HERE / "meme-b.html").write_text(B)
print("ok")
