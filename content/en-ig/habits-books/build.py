"""EN Instagram carousel «Your January resolutions start failing in November» — 4 habit summaries from the Miranna library.
Books: Good Habits, Bad Habits (Wendy Wood, new, 08:39), Atomic Habits (James Clear, 18:42), Tiny Experiments (Anne-Laure Le Cunff, 6:32),
The Let Them Theory (Mel Robbins, 19:49). Durations from the Miranna catalog / summary cards.
Covers: Miranna summary thumbnails (covers/*.jpg, from the Miranna YouTube channel); Wendy Wood card is recreated in the same template (no cover file yet).
Fact: ~43% of everyday actions are done habitually (Wood, Quinn & Kashy, JPSP 2002 — the diary studies behind the book).
python3 build.py && node render.mjs -> slide-NN.png (1080x1350)."""
import os, pathlib
LI = os.environ.get('LI') == '1'   # LI=1 — версия для LinkedIn-документа: без нижней строки (счётчик страниц даёт LinkedIn) -> li-slide-NN.html
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, CREAM = "#1D1B19", "#F6F1E8"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(rgba(0,0,0,.035) 1px,transparent 1px) 0 0/22px 22px}}
.top{{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.12em;color:#8A8277}}
.top img{{width:52px;height:52px;border-radius:12px}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.05}}
.note{{position:absolute;padding:44px 46px;box-shadow:0 24px 40px rgba(60,40,10,.18);font-family:'Caveat',cursive;font-weight:600;line-height:1.05;color:#1D1B19}}
.note:before{{content:'';position:absolute;left:50%;top:-20px;width:150px;height:40px;margin-left:-75px;background:rgba(255,255,255,.6);transform:rotate(-3deg)}}
.y{{background:#FFE36B}}.p{{background:#FFB3C7}}.b{{background:#A9D8FF}}.g{{background:#B8E8B0}}
.strike{{text-decoration:line-through;text-decoration-color:#E5484D;text-decoration-thickness:6px}}
.body{{position:absolute;left:72px;right:72px;font-size:38px;line-height:1.38;font-weight:500;color:#3A362F}}
.chip{{display:inline-flex;align-items:center;gap:12px;background:{INK};color:#fff;border-radius:999px;padding:14px 26px;font-size:28px;font-weight:600}}
.num{{position:absolute;right:72px;font-family:'Unbounded';font-weight:800;font-size:150px;color:rgba(29,27,25,.08)}}
.card{{position:absolute;border-radius:28px;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.16)}}
.foot{{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8A8277}}
"""
TOP = '<div class="top"><span>MIRANNA · BOOK SUMMARIES</span><img src="logo.png"></div>'


def page(n, body, total=6):
    foot = '' if LI else f'<div class="foot"><span>{"swipe →" if n < total else "link in bio"}</span><span>{n}/{total}</span></div>'
    inner = f"{TOP}{body}{foot}"
    if LI:   # безопасная зона LinkedIn: ~130 px сверху и ~175 px снизу закрыты интерфейсом — ужимаем содержимое, фон остаётся
        inner = f'<div style="position:absolute;inset:0;transform:translateY(-10px) scale(.78);transform-origin:50% 50%">{inner}</div>'
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{inner}</body></html>"


def thumb(src, x, y, w, rot=0):
    h = int(w * 9 / 16)
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:url({src}) center/cover"></div>'


def wood_card(x, y, w, rot=0):
    s = w / 1280
    return f"""<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{int(w * 9 / 16)}px;transform:rotate({rot}deg);
 background:linear-gradient(120deg,#F6D865,#F2B256);font-family:'Golos Text'">
 <div style="position:absolute;left:{60*s}px;top:{50*s}px;display:flex;gap:{24*s}px;align-items:center">
  <div style="width:{110*s}px;height:{110*s}px;border-radius:{22*s}px;background:#fff;display:flex;align-items:center;justify-content:center;font-family:'Noto Color Emoji';font-size:{60*s}px">🎧</div>
  <div style="font-size:{48*s}px;line-height:1.05">Book<br>summary</div></div>
 <div style="position:absolute;left:{60*s}px;top:{250*s}px;font-size:{44*s}px">Wendy Wood</div>
 <div style="position:absolute;left:{60*s}px;top:{320*s}px;font-size:{84*s}px;font-weight:700;line-height:1.02;width:{700*s}px">Good Habits,<br>Bad Habits</div>
 <div style="position:absolute;left:{60*s}px;top:{560*s}px;font-size:{44*s}px">◷ 08:39 min</div>
 <div style="position:absolute;right:{70*s}px;top:{90*s}px;width:{360*s}px;height:{540*s}px;background:#fff;box-shadow:0 {10*s}px {30*s}px rgba(0,0,0,.2);
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{30*s}px">
  <div style="background:#F7EA4A;color:#E04E2A;font-family:'Caveat';font-weight:600;font-size:{64*s}px;padding:{10*s}px {20*s}px;transform:rotate(-2deg)">GOOD HABITS,</div>
  <div style="background:#C9A77E;color:#1D1B19;font-family:'Caveat';font-weight:600;font-size:{64*s}px;padding:{10*s}px {20*s}px;transform:rotate(2deg)">BAD HABITS</div>
  <div style="font-size:{26*s}px;letter-spacing:.2em">WENDY WOOD</div></div>
</div>"""


S = {}
S[1] = page(1, f"""<div style="position:absolute;left:72px;right:72px;top:170px">
 <div class="h" style="font-size:94px">Start next year’s habits now. Make them&nbsp;stick.</div>
 <div style="font-size:42px;line-height:1.35;font-weight:500;margin-top:36px;color:#3A362F">4 books, one simple idea each</div>
</div>
<div class="note y" style="left:70px;top:740px;width:480px;transform:rotate(-6deg);font-size:70px"><span class="strike">gym 5x a week</span></div>
<div class="note p" style="left:590px;top:770px;width:420px;transform:rotate(4deg);font-size:70px"><span class="strike">no sugar. ever.</span></div>
<div class="note b" style="left:90px;top:1000px;width:460px;transform:rotate(-2deg);font-size:70px"><span class="strike">read 50 books</span></div>
<svg style="position:absolute;left:560px;top:1010px" width="200" height="170" viewBox="0 0 200 170"><path d="M10 30 C 70 10, 140 40, 160 120" fill="none" stroke="#E5484D" stroke-width="9" stroke-linecap="round"/><path d="M128 100 L162 128 L178 86" fill="none" stroke="#E5484D" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="position:absolute;right:72px;top:1150px;background:#1D1B19;color:#fff;border-radius:999px;padding:24px 36px;font-size:36px;font-weight:700;transform:rotate(-2deg);box-shadow:0 16px 30px rgba(0,0,0,.2)">4 books that work →</div>""")


def book(n, card, color, rot, idea, body, minutes, author_title, new=False):
    badge = '<span class="chip" style="background:#1FA463;margin-right:14px">NEW</span>' if new else ""
    return page(n, f"""{card}
<div class="note {color}" style="left:90px;top:640px;width:900px;transform:rotate({rot}deg);font-size:76px">{idea}</div>
<div class="body" style="top:900px">{body}</div>
<div style="position:absolute;left:72px;top:1150px">{badge}<span class="chip">▶ {minutes} · {author_title}</span></div>""")


S[2] = book(2, wood_card(150, 160, 780, -2), "y", -2,
            "Stop relying on willpower. Change the setup.",
            "About 43% of what we do each day runs on autopilot. So make the good thing easier and the bad thing harder: shoes by the door, phone in another room.",
            "8:39", "Wendy Wood", new=True)
S[3] = book(3, thumb("covers/i3B1TCRVY_Y.jpg", 150, 160, 780, 2), "p", 1.5,
            "Make it so small<br>you can’t say no.",
            "Two minutes of stretching beats the hour-long workout you never start. Repeat it until it becomes part of who you are.",
            "18:42", "James Clear")
S[4] = book(4, thumb("covers/NQQWUjqL1-4.jpg", 150, 160, 780, -2), "b", -1.5,
            "Swap the goal for a 30-day experiment.",
            "“I will write for 20 minutes a day for 30 days.” Then look at what happened and decide. No failure, just data.",
            "6:32", "Anne-Laure Le Cunff")
S[5] = book(5, thumb("covers/NN_JX_-mB3Y.jpg", 150, 160, 780, 2), "g", 2,
            "Let them. Then let me.",
            "Stop spending your energy on what others think of your plan. Spend it on your next step.",
            "19:49", "Mel Robbins")
S[6] = page(6, f"""<div style="position:absolute;left:72px;right:72px;top:160px">
 <div class="h" style="font-size:84px">Pick one. Start this week, not January&nbsp;1.</div>
</div>
{wood_card(72, 470, 450, -2)}{thumb("covers/i3B1TCRVY_Y.jpg", 558, 470, 450, 2)}
{thumb("covers/NQQWUjqL1-4.jpg", 72, 760, 450, 1.5)}{thumb("covers/NN_JX_-mB3Y.jpg", 558, 760, 450, -1.5)}
<div class="note y" style="left:150px;top:1080px;width:780px;transform:rotate(-1.5deg);font-size:54px;padding:30px 40px">Which one first? Comment 1–4 👇</div>""")

for n, h in S.items():
    (D / f"{'li-slide' if LI else 'slide'}-{n:02d}.html").write_text(h)
