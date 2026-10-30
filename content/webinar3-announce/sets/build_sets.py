"""Три набора карточек анонса вебинара 03 с новой карточкой «Удовольствие для себя» и сквозной нумерацией:
ig (Instagram, маскировка), tg (наш канал и «Холодный душ», без маскировки, «Ссылка — в посте»), angelina (канал Ангелины).
python3 sets/build_sets.py -> HTML рядом с карточками (set-*.html) -> PNG в sets/<набор>/"""
import json, pathlib, re, subprocess
A = pathlib.Path(__file__).resolve().parent.parent
SETS = {
    "ig": ["card-1-final.html", "card-2.html", "card-3.html", "card-4.html", "self-pleasure/card-ig.html",
           "card-5.html", "card-6.html", "card-7.html", "card-8.html"],
    "tg": ["card-1-final.html", "card-2.html", "card-3.html", "card-4.html", "self-pleasure/card-tg.html",
           "card-5.html", "card-6.html", "card-7.html", "card-8-tg.html"],
    "angelina": ["tg-angelina/card-1.html", "tg-angelina/card-2.html", "self-pleasure/card-tg.html",
                 "tg-angelina/card-3.html", "tg-angelina/card-4.html", "tg-angelina/card-5.html"],
}
NAMES = {"card-1-final.html": "oblozhka", "card-2.html": "mif", "card-3.html": "nauka", "card-4.html": "chto-razberem",
         "self-pleasure/card-ig.html": "udovolstvie-dlya-sebya", "self-pleasure/card-tg.html": "udovolstvie-dlya-sebya",
         "card-5.html": "s-chem-ujdete", "card-6.html": "bonus", "card-7.html": "spiker", "card-8.html": "kak-popast",
         "card-8-tg.html": "kak-popast", "tg-angelina/card-1.html": "oblozhka", "tg-angelina/card-2.html": "chto-razberem",
         "tg-angelina/card-3.html": "s-chem-ujdete", "tg-angelina/card-4.html": "bonus", "tg-angelina/card-5.html": "kak-popast"}
JOBS = []
for key, files in SETS.items():
    out = A / "sets" / key; out.mkdir(parents=True, exist_ok=True)
    T = len(files)
    for n, f in enumerate(files, 1):
        h = (A / f).read_text()
        h = h.replace('src="../', 'src="').replace("url(../", "url(")
        h = re.sub(r'(<span style="opacity:\.7">)\d+/\d+(</span>)', rf'\g<1>{n}/{T}\g<2>', h, count=1)
        if key != "ig":
            h = h.replace("сeкс", "секс").replace("Сeкс", "Секс").replace("оргaзм", "оргазм")
        tmp = A / f"set-{key}-{n:02d}.html"; tmp.write_text(h)
        png = out / f"w03-{key}-{n:02d}-{NAMES[f]}.png"
        JOBS.append([str(tmp), str(png)])
    print(key, T)

(A / "sets" / "jobs.json").write_text(json.dumps(JOBS))
subprocess.run(["node", str(A / "sets" / "shot.mjs"), str(A / "sets" / "jobs.json")], check=True)
