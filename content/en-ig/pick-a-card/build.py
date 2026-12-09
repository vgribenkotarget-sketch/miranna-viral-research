"""EN Instagram carousel «Pick a card» — energy boosts from 3 Miranna summaries (1080x1350).
Topic research: frequent fatigue 20% women vs 13% men (CDC NCHS, 2024 NHIS). Positive, game-style hook: pick a face-down card.
Books: Forever Strong (Dr. Gabrielle Lyon, 3:46) · Next Level (Dr. Stacy T. Sims, 12:52) · The Let Them Theory (Mel Robbins, 19:49).
python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, CREAM, NAVY, GOLD = "#1D1B19", "#F6F1E8", "#22306E", "#F2C55A"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(rgba(0,0,0,.035) 1px,transparent 1px) 0 0/22px 22px}}
.top{{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.12em;color:#8A8277}}
.top img{{width:52px;height:52px;border-radius:12px}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.05}}
.abs{{position:absolute}}
.back{{position:absolute;width:290px;height:460px;border-radius:30px;background:{NAVY};border:10px solid #fff;box-shadow:0 26px 44px rgba(30,30,60,.28);overflow:hidden}}
.back:before{{content:'';position:absolute;inset:16px;border:3px solid {GOLD};border-radius:18px}}
.back .n{{position:absolute;left:0;right:0;top:150px;text-align:center;font-family:'Unbounded';font-weight:800;font-size:150px;line-height:1;color:{GOLD}}}
.back img{{position:absolute}}
.face{{position:absolute;border-radius:36px;border:12px solid #fff;box-shadow:0 26px 44px rgba(30,30,60,.22);overflow:hidden}}
.chip{{display:inline-flex;align-items:center;gap:12px;background:{INK};color:#fff;border-radius:999px;padding:14px 26px;font-size:28px;font-weight:600;white-space:nowrap}}
.try{{position:absolute;left:72px;right:72px;background:#fff;border-radius:26px;padding:26px 32px;font-size:32px;line-height:1.35;box-shadow:0 12px 30px rgba(60,40,10,.08)}}
.try b{{display:block;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.12em;color:#8A8277;font-weight:500;margin-bottom:8px}}
.thumb{{position:absolute;border-radius:22px;box-shadow:0 16px 30px rgba(0,0,0,.16);background-size:cover;background-position:center}}
.foot{{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8A8277}}
"""
TOP = '<div class="top"><span>MIRANNA · BOOK SUMMARIES</span><img src="logo.png"></div>'
TOTAL = 5
def page(n, body):
    foot = f'<div class="foot"><span>{"swipe →" if n < TOTAL else "link in bio"}</span><span>{n}/{TOTAL}</span></div>'
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{TOP}{body}{foot}</body></html>"

def back(n, x, y, rot):
    return f'''<div class="back" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)">
 <img src="ic/crescent_moon_3d.png" style="left:34px;top:34px;width:58px"><img src="ic/star_3d.png" style="right:34px;bottom:34px;width:52px">
 <img src="ic/sparkles_3d.png" style="right:38px;top:40px;width:44px"><div class="n">{n}</div></div>'''

S = {}
S[1] = page(1, f'''
<div class="abs h" style="left:72px;top:150px;font-size:118px">Pick a card.</div>
<div class="abs" style="left:72px;top:300px;width:880px;font-size:44px;line-height:1.3;font-weight:500;color:#3A362F">Your energy boost for tomorrow is behind&nbsp;it&nbsp;✨</div>
{back(1, 90, 520, -8)}{back(2, 395, 490, 0)}{back(3, 700, 520, 8)}
<div class="abs" style="left:0;right:0;top:1110px;text-align:center"><span class="chip">Remember your number. Swipe →</span></div>''')

CARDS = [
    (1, "#FFE36B", "cooking_3d.png", "The Protein Morning", "Start with protein, not just coffee.",
     "Dr. Gabrielle Lyon calls muscle your organ of longevity, and protein at every meal is how you feed it. Breakfast is the easiest place to start.",
     "Eggs, Greek yogurt or cottage cheese before the first latte.", "_aI10PrpgT0", "3:46", "Dr. Gabrielle Lyon · Forever Strong"),
    (2, "#A9D8FF", "running_shoe_3d.png", "The Move Break", "Energy is made, not found.",
     "Dr. Stacy T. Sims makes the case for short, hard bursts of movement. They take minutes, not hours.",
     "Swap one scroll break for 5 minutes of stairs or a brisk walk.", "Hd1W9_Ds4Hw", "12:52", "Dr. Stacy T. Sims · Next Level"),
    (3, "#FFB3C7", "dove_3d.png", "The Let Them Card", "Not all tired is physical.",
     "Mel Robbins on the energy we spend replaying what others think of us. Let them. Then spend that energy on yourself.",
     "Catch one replay in your head, say “let them” and move on.", "NN_JX_-mB3Y", "19:49", "Mel Robbins · The Let Them Theory"),
]
for n, col, ic, name, head, body, tr, cov, dur, who in CARDS:
    S[n + 1] = page(n + 1, f'''
<div class="face" style="left:72px;top:150px;width:330px;height:470px;background:{col};transform:rotate(-4deg)">
 <div style="position:absolute;left:0;right:0;top:26px;text-align:center;font-family:'JetBrains Mono';font-size:22px;letter-spacing:.16em;color:{INK}">CARD {n}</div>
 <img src="ic/{ic}" style="position:absolute;left:55px;top:90px;width:220px">
 <div style="position:absolute;left:20px;right:20px;bottom:30px;text-align:center;font-family:'Unbounded';font-weight:700;font-size:30px;line-height:1.1">{name}</div></div>
<div class="abs h" style="left:460px;top:200px;width:550px;font-size:56px">{head}</div>
<div class="abs" style="left:72px;top:680px;right:72px;font-size:36px;line-height:1.38;font-weight:500;color:#3A362F">{body}</div>
<div class="try" style="top:900px"><b>TRY IT TOMORROW</b>{tr}</div>
<div class="thumb" style="left:72px;top:1090px;width:220px;height:124px;background-image:url(covers/{cov}.jpg)"></div>
<div class="abs" style="left:320px;top:1120px"><span class="chip">▶ {dur} · {who}</span></div>''')

S[5] = page(5, f'''
<div class="abs h" style="left:72px;top:160px;width:936px;font-size:88px">Which card did you get?</div>
<div class="abs" style="left:72px;top:390px;width:900px;font-size:42px;line-height:1.35;font-weight:500;color:#3A362F">Comment 1, 2 or 3 👇<br>And send this to the friend<br>who needs card&nbsp;3&nbsp;😉</div>
<div class="thumb" style="left:72px;top:620px;width:440px;height:248px;background-image:url(covers/_aI10PrpgT0.jpg);transform:rotate(-2deg)"></div>
<div class="thumb" style="left:568px;top:620px;width:440px;height:248px;background-image:url(covers/Hd1W9_Ds4Hw.jpg);transform:rotate(2deg)"></div>
<div class="thumb" style="left:320px;top:920px;width:440px;height:248px;background-image:url(covers/NN_JX_-mB3Y.jpg);transform:rotate(-1deg)"></div>
<div class="abs" style="left:0;right:0;top:1218px;text-align:center"><span class="chip">All 3 summaries are in the Miranna app</span></div>''')

for n, html in S.items():
    (D / f"slide-{n:02d}.html").write_text(html)
