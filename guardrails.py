"""
Brand-safety guardrails — the automated stand-in for a human approval gate.

The weekly pipeline runs fully unattended, so these checks are the ONLY thing
between the model's output and a generated video. They enforce two hard rules
from CLAUDE.md:

  1. No banned AI cliché phrases in any caption/hook/script.
  2. No medical claims — Miranna has no doctors. Lifestyle / awareness angle only,
     never diagnosis, treatment, dosage, or clinical promises.

`is_brand_safe(text)` returns (ok, reasons). The pipeline drops any production
whose text fails, and logs why. Better to ship fewer videos than an unsafe one.
"""
import re

# --- Rule 4: banned AI-cliché phrases (CLAUDE.md) ---------------------------
BANNED_PHRASES = [
    "delve into", "it's worth noting", "in conclusion", "as an ai",
    "tapestry", "multifaceted", "comprehensive guide", "navigating the",
    "in today's world", "when it comes to", "unlock the secret", "game-changer",
    "elevate your", "look no further", "dive into", "the world of",
]

# --- Rule 1: medical-claim red flags (CLAUDE.md — "никакой медицины") -------
# Verbs/nouns that turn a lifestyle angle into a clinical claim. Conservative on
# purpose: a false positive just drops one item; a false negative ships risk.
MEDICAL_PATTERNS = [
    r"\bcure(s|d)?\b", r"\btreat(s|ed|ment|ing)?\b", r"\bheal(s|ed|ing)?\b",
    r"\bdiagnos(e|es|ed|is|tic)\b", r"\bdosage?\b", r"\b\d+\s?mg\b",
    r"\bprescri(be|bed|ption)\b", r"\bclinically proven\b", r"\bmedically proven\b",
    r"\bdisease(s)?\b", r"\bdisorder(s)?\b", r"\bsymptom(s)?\b",
    r"\bsupplement(s)?\b", r"\bhormone (therapy|replacement)\b",
    r"\bboost(s|ed)? your (estrogen|progesterone|cortisol|hormones?)\b",
    r"\breverse(s|d)?\b.*\b(aging|menopause|pcos|insulin)\b",
    r"\bfix(es|ed)? your (hormones?|gut|thyroid)\b",
]
MEDICAL_RE = [re.compile(p, re.I) for p in MEDICAL_PATTERNS]


def banned_hits(text):
    t = (text or "").lower()
    return [p for p in BANNED_PHRASES if p in t]


def medical_hits(text):
    t = text or ""
    return sorted({m.group(0).lower() for rx in MEDICAL_RE for m in rx.finditer(t)})


def is_brand_safe(*texts):
    """Check one or more strings together. Returns (ok: bool, reasons: list[str])."""
    joined = "\n".join(t for t in texts if t)
    reasons = []
    b = banned_hits(joined)
    if b:
        reasons.append("banned_phrase: " + ", ".join(sorted(set(b))))
    m = medical_hits(joined)
    if m:
        reasons.append("medical_claim: " + ", ".join(m))
    return (not reasons, reasons)


if __name__ == "__main__":
    # quick self-test
    for s in [
        "Three small habits that helped me feel steadier before my period.",
        "This cure will treat your hormone disorder — 500mg daily.",
        "Let's delve into the multifaceted tapestry of wellness.",
    ]:
        ok, why = is_brand_safe(s)
        print(f"{'OK ' if ok else 'BLOCK'} | {s}\n      -> {why}")
