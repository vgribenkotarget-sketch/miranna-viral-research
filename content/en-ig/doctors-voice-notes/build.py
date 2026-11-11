"""EN Instagram carousel «5 voice notes from women's health doctors» — idea 3 (what 5 doctors want you to know after 35).
Concept: each doctor «sends a voice note» = the Miranna audio summary (real durations from the summary cards), with a short transcript.
Light messenger UI, one blue accent, readable type (headline 64-72, transcript 40, meta 22-26).
Doctors / summaries (Miranna library): Dr. Lisa Mosconi — The Menopause Brain (11:53); Dr. Stacy T. Sims — Next Level (12:52);
Dr. Gabrielle Lyon — Forever Strong (3:46); Dr. Mary Claire Haver — The Galveston Diet (6:53); Dr. Aviva Romm — Hormone Intelligence (15:44).
Takeaways follow the catalog descriptions and the Nutrition Myths for Women protocol; lifestyle framing only, no medical claims.
python3 build.py && node render.mjs -> slide-NN.png (1080x1350)."""
import pathlib, random
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, MUTED, BLUE, BG = "#1C2330", "#7C8594", "#2F5BEA", "#EEF1F6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.emo{{font-family:'Noto Color Emoji'}}
.ava{{border-radius:10px;background-size:auto 118%;background-position:88% 50%;flex:none;border:3px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.1)}}
.hdr{{position:absolute;left:0;right:0;top:0;height:170px;background:#fff;display:flex;align-items:center;gap:22px;padding:40px 64px 0;box-shadow:0 1px 0 #E3E6EC}}
.hdr .back{{font-size:44px;color:{BLUE};margin-right:6px}}
.name{{font-size:32px;font-weight:700}}.sub{{font-size:22px;color:{MUTED};margin-top:4px}}
.voice{{background:#fff;border-radius:34px 34px 34px 10px;padding:28px 32px;display:flex;align-items:center;gap:24px;box-shadow:0 8px 24px rgba(28,35,48,.06)}}
.pbtn{{width:84px;height:84px;border-radius:50%;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;flex:none;padding-left:6px}}
.wave{{display:flex;gap:6px;align-items:center;height:80px;flex:1}}.wave i{{width:7px;border-radius:4px;background:#B9C6F5;display:block}}.wave i.p{{background:{BLUE}}}
.dur{{font-size:26px;font-weight:600;color:{MUTED};flex:none}}
.tr{{background:#fff;border-radius:10px 34px 34px 34px;padding:34px 38px;box-shadow:0 8px 24px rgba(28,35,48,.06)}}
.trl{{font-size:20px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{MUTED}}}
.trt{{font-size:40px;line-height:1.32;font-weight:600;margin-top:14px}}
.me{{background:{BLUE};color:#fff;border-radius:34px 34px 10px 34px;padding:22px 30px;font-size:30px;font-weight:600;display:inline-block}}
.time{{font-size:20px;color:{MUTED};margin-top:10px}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:{MUTED};font-weight:500}}
.foot img{{width:40px;height:40px;border-radius:10px}}
"""
TOTAL = 7


def page(n, body):
    foot = (f'<div class="foot"><span>{"Swipe →" if n < TOTAL else "Link in bio"}</span><img src="logo.png">'
            f'<span>{n}/{TOTAL}</span></div>')
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{foot}</body></html>"


def wave(seed, played=0.0, n=34):
    r = random.Random(seed)
    return "".join(f'<i class="{"p" if k < n * played else ""}" style="height:{r.randint(14, 76)}px"></i>' for k in range(n))


def ava(t, s):
    return f'<div class="ava" style="width:{int(s*0.72)}px;height:{s}px;background-image:url(covers/{t}.jpg)"></div>'


def note(n, who, book, thumb, dur, text, reply):
    return page(n, f"""<div class="hdr"><span class="back">‹</span>{ava(thumb, 92)}<div><div class="name">{who}</div><div class="sub">{book} · voice note</div></div></div>
<div style="position:absolute;left:64px;right:64px;top:240px">
 <div class="time" style="text-align:center;margin:0 0 26px">Today</div>
 <div class="voice" style="width:860px">{'<div class="pbtn">▶</div>'}<div class="wave">{wave(n, 0.35)}</div><div class="dur">{dur}</div></div>
 <div class="tr" style="margin-top:18px;width:900px"><div class="trl">Transcript · the main idea</div><div class="trt">{text}</div></div>
 <div style="text-align:right;margin-top:34px"><div class="me">{reply}</div><div class="time">Read</div></div>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:120px;background:#fff;border-radius:28px;padding:22px;display:flex;gap:26px;align-items:center;box-shadow:0 8px 24px rgba(28,35,48,.06)">
 <div style="width:300px;height:169px;border-radius:16px;background:url(covers/{thumb}.jpg) center/cover;flex:none"></div>
 <div style="font-size:26px;line-height:1.4"><b>Full summary · {dur}</b><br>{book}<br><span style="display:inline-block;margin-top:10px;background:{BLUE};color:#fff;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:700">▶ Listen in Miranna</span></div>
</div>""")


DOCS = [
    ("Dr. Lisa Mosconi", "The Menopause Brain", "rp2DfGCmEgo", "11:53",
     "Brain fog in your 40s is real. Your brain is adapting to new hormones, and sleep, movement and stress care help it adapt.", "So it’s not just me 🙏"),
    ("Dr. Stacy T. Sims", "Next Level", "Hd1W9_Ds4Hw", "12:52",
     "After 40, lift heavy and add short, hard sprints. Long, slow cardio alone won’t keep your muscles strong.", "Saving this for the gym 💪"),
    ("Dr. Gabrielle Lyon", "Forever Strong", "_aI10PrpgT0", "3:46",
     "Muscle is your organ of longevity. Protein at every meal and strength training are how you protect it.", "Adding eggs to breakfast 🍳"),
    ("Dr. Mary Claire Haver", "The Galveston Diet", "i8J5BWkXTiE", "6:53",
     "Don’t just eat less. Eat more fiber and protein, and fewer ultra-processed foods.", "Okay, that I can do 🥗"),
    ("Dr. Aviva Romm", "Hormone Intelligence", "IqTHjtWZ-Fs", "15:44",
     "Your cycle is a vital sign. Track it like you track your sleep or your steps.", "Downloading a tracker now 📅"),
]

S = {}
rows = "".join(f"""<div style="display:flex;gap:22px;align-items:center;padding:22px 0;border-bottom:1px solid #E3E6EC">{ava(t, 84)}
 <div style="flex:1"><div style="font-size:30px;font-weight:700">{w}</div><div style="font-size:24px;color:{MUTED};margin-top:4px">🎤 Voice note · {d}</div></div>
 <div style="width:34px;height:34px;border-radius:50%;background:{BLUE};color:#fff;font-size:20px;font-weight:700;display:flex;align-items:center;justify-content:center">1</div></div>"""
               for w, b, t, d, _, _ in DOCS)
S[1] = page(1, f"""<div style="position:absolute;left:64px;right:64px;top:80px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:64px;line-height:1.12;letter-spacing:-.02em">5 voice notes from women’s health doctors</div>
 <div style="font-size:32px;line-height:1.4;color:#4A5262;margin-top:20px">What they want you to know after 35</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:430px;background:#fff;border-radius:36px;padding:14px 36px;box-shadow:0 16px 40px rgba(28,35,48,.08)">{rows}</div>""")
for i, (w, b, t, d, txt, rep) in enumerate(DOCS, start=2):
    S[i] = note(i, w, b, t, d, txt, rep)
S[7] = page(7, f"""<div style="position:absolute;left:64px;right:64px;top:110px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:64px;line-height:1.12;letter-spacing:-.02em">Which one would you play first?</div>
 <div style="font-size:32px;line-height:1.45;color:#4A5262;margin-top:22px">Tell us the doctor’s name in the comments.</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:480px;display:flex;justify-content:space-between">{''.join(ava(t, 160) for _, _, t, _, _, _ in DOCS)}</div>
<div style="position:absolute;left:64px;right:64px;top:720px" class="voice"><div class="pbtn">▶</div><div class="wave">{wave(99, 0.0, 40)}</div><div class="dur">5 notes</div></div>
<div style="position:absolute;left:64px;right:64px;top:900px;background:{BLUE};color:#fff;border-radius:28px;padding:38px 42px">
 <div style="font-size:36px;font-weight:700;line-height:1.3">The full summaries are in Miranna.</div>
 <div style="font-size:28px;line-height:1.4;opacity:.85;margin-top:8px">Listen on your commute. Save this for later.</div>
</div>""")

for n, h in S.items():
    (D / f"slide-{n:02d}.html").write_text(h)
