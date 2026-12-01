# Voice note #2 — "Estrogen Matters" (Bluming & Tavris). Only the 2002 history + "decide with a doctor". No efficacy claims.
SRC = "/tmp/claude-0/-home-user-miranna-viral-research/008fd90e-e7da-5c1f-9fba-9d8621e9a5d3/scratchpad/vn/estrogen_matters.mp4"
SEGS = [(32.85, 38.95), (76.85, 97.10), (494.65, 508.25)]
hook = ["Why are women", "afraid of HRT?"]
who = "Dr. Avrum Bluming & Dr. Carol Tavris"; initials = "EM"; book = "Estrogen Matters"; full = "8:29"; num = 4
reply = "Okay. Writing down my questions for my doctor 📝"
CHUNKS = [
 (32.90, 36.34, "Why are so many women afraid of hormone therapy?"), (37.40, 38.90, "Look back at July 2002."),
 (76.92, 79.70, "The media fallout was an avalanche"), (79.74, 80.90, "of terrifying headlines."), (81.72, 85.70, "“HRT linked to breast cancer.”"),
 (87.08, 90.38, "Millions of women, already frightened,"), (90.38, 92.70, "dropped their prescriptions immediately."),
 (92.88, 95.90, "Prescriptions fell by up to 70%"), (96.18, 97.05, "in a very short time."),
 (494.70, 497.40, "If you are navigating menopause:"), (498.16, 499.80, "review your symptoms,"), (499.86, 501.20, "look at the absolute risks,"),
 (501.44, 504.80, "and find a doctor who looks at the full evidence,"), (505.64, 508.20, "not a single study from 2002."),
]
CUES = [
 dict(t=32.85, mood="skeptic", beat="listen", x=250),
 dict(t=37.40, mood="wide", beat="listen", x=250, prop="cal"),
 dict(t=76.92, mood="wide", beat="readPanic", x=250, paper="HRT PANIC!"),
 dict(t=81.72, mood="wide", beat="rain", x=250, paper="HRT PANIC!"),
 dict(t=87.08, mood="sad", beat="readPanic", x=250, paper="HRT PANIC!"),
 dict(t=92.88, mood="wide", beat="readPanic", x=250, paper="HRT PANIC!", prop="down70"),
 dict(t=494.70, mood="skeptic", beat="crumple", x=250, paper="HRT PANIC!"),
 dict(t=498.16, mood="smile", beat="writeQs", x=250),
]
set = "sofa"; total = 4
cover = "covers/estrogen.jpg"; bin = 420
NOTES = [(498.30, "my symptoms"), (499.90, "my absolute risks"), (501.60, "the full evidence")]
