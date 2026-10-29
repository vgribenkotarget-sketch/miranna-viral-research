"""Памятка после встречи №02 «Как разговаривать с врачом, чтобы быть услышанной» -> handout.html (A4).
Текст спикера дословно из src/original.pdf — меняем только вёрстку. node render.mjs -> PDF, verify.py сверяет текст."""
import pathlib

HERE = pathlib.Path(__file__).parent

CSS = """
:root{--ink:#14151C;--blue:#3D6AE8;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD;--mut:#6B6F80;--line:#E3E8F5}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Golos Text',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#ccc}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff;padding:22mm 16mm 18mm;page-break-after:always;break-after:page}
.pg:last-child{page-break-after:auto;break-after:auto}
.top{position:absolute;left:16mm;right:16mm;top:9mm;display:flex;justify-content:space-between;align-items:center;font:500 7.5pt 'JetBrains Mono',monospace;letter-spacing:.2em;color:var(--blue);text-transform:uppercase}
.top .br{display:flex;align-items:center;gap:7px;color:var(--ink);font:700 10pt 'Golos Text';letter-spacing:0;text-transform:none}
.top img{width:18px;height:18px;border-radius:4px}
.foot{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between;font:500 7pt 'JetBrains Mono',monospace;color:var(--mut);letter-spacing:.1em}
p{font-size:11pt;line-height:1.5}
/* обложка-шапка */
.hero{background:var(--blue);color:#fff;border-radius:18px;padding:9mm 9mm 8mm;position:relative;overflow:hidden}
.hero .lbl{display:inline-block;background:var(--lime);color:var(--ink);font:700 8.5pt 'Golos Text';padding:4px 11px;border-radius:999px}
.hero h1{font:800 25pt/1.06 'Golos Text';letter-spacing:-.02em;margin-top:5mm;max-width:150mm}
.hero h1 .hl{font:600 30pt/1 'Caveat',cursive;color:var(--lime);letter-spacing:0}
.hero .meta{margin-top:5mm;display:flex;align-items:center;gap:10px;font-size:9pt;color:var(--pale)}
.hero .meta img{width:34px;height:34px;border-radius:50%;object-fit:cover;border:2px solid #fff}
.hero .meta b{color:#fff}
.hero .ring{position:absolute;right:-18mm;top:-18mm;width:62mm;height:62mm;border-radius:50%;border:12mm solid rgba(255,255,255,.08)}
.toc{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:5mm}
.toc div{background:var(--bg);border-radius:12px;padding:3.2mm 3.8mm;font-size:8.6pt;line-height:1.3}
.toc b{display:block;font:700 13pt 'Unbounded',sans-serif;color:var(--blue);margin-bottom:1.2mm}
/* ошибка */
.err{display:flex;align-items:flex-start;gap:5mm;margin:7mm 0 3.5mm}
.err .n{flex:none;width:17mm;height:17mm;border-radius:14px;background:var(--pink);display:flex;align-items:center;justify-content:center;font:800 19pt 'Unbounded',sans-serif}
.err .k{font:500 7.5pt 'JetBrains Mono',monospace;letter-spacing:.2em;color:var(--blue);text-transform:uppercase}
.err h2{font:800 16.5pt/1.15 'Golos Text';letter-spacing:-.01em;margin-top:1.4mm}
.lead{margin-bottom:3mm}
.tips-h{display:flex;align-items:center;gap:8px;font:700 11pt 'Golos Text';margin:4.5mm 0 2.5mm}
.tips-h:before{content:'';width:14px;height:14px;border-radius:4px;background:var(--lime);border:2px solid var(--ink)}
.tip{position:relative;border:1.5px solid var(--line);border-radius:14px;padding:3.6mm 4.5mm 3.6mm 13mm;margin-bottom:2.6mm}
.tip .i{position:absolute;left:4mm;top:3.8mm;width:6mm;height:6mm;border-radius:50%;background:var(--blue);color:#fff;font:700 8pt 'Golos Text';display:flex;align-items:center;justify-content:center}
.tip p{font-size:10.7pt;line-height:1.48}
.ex{margin-top:2.4mm;background:var(--bg);border-radius:12px 12px 12px 3px;padding:3mm 4mm}
.ex p{font-size:10.2pt;line-height:1.45}
.ex .say{font:600 12.5pt 'Caveat',cursive;color:var(--blue);display:block;margin-bottom:.6mm}
.q3{display:flex;flex-direction:column;gap:3mm;margin:5mm 0 5mm}
.q3 div{display:flex;align-items:center;gap:4mm;background:var(--lime);border-radius:12px;padding:4.2mm 5mm;font:700 11.6pt/1.3 'Golos Text'}
.q3 b{flex:none;font:800 13pt 'Unbounded',sans-serif;width:7mm}
.note{background:var(--pale);border-radius:14px;padding:5.5mm 6mm}
.note p{font-size:11pt}
.cta{position:absolute;left:16mm;right:16mm;bottom:17mm;background:var(--ink);color:#fff;border-radius:16px;padding:6mm 7mm;display:flex;justify-content:space-between;align-items:flex-end;gap:6mm}
.ck{font:500 7.5pt 'JetBrains Mono',monospace;letter-spacing:.14em;color:var(--lime);text-transform:uppercase}
.ct{font:800 15pt/1.15 'Golos Text';margin-top:2.5mm}
.cs{font-size:9.5pt;color:var(--pale);margin-top:1.5mm}
.cl{flex:none;background:var(--lime);color:var(--ink);font:700 10pt 'Golos Text';padding:2.5mm 4.5mm;border-radius:999px}
.cite{margin-top:5mm;padding-top:3.5mm;border-top:1.5px solid var(--line);font-size:8.6pt;line-height:1.45;color:var(--mut);font-style:italic}
"""

TOP = ('<div class="top"><span class="br"><img src="logo.png">miranna</span>'
       '<span>Биохакинг-клуб · встреча №02</span></div>')

def foot(n, total=3):
    return f'<div class="foot"><span>ПАМЯТКА · КАК РАЗГОВАРИВАТЬ С ВРАЧОМ</span><span>{n}/{total}</span></div>'

def tip(i, text, example=None, say="Например:"):
    ex = ""
    if example:
        ex = f'<div class="ex"><p><span class="say">{say}</span>{example}</p></div>'
    return f'<div class="tip"><span class="i">{i}</span><p>{text}</p>{ex}</div>'

def err(n, kick, title):
    return (f'<div class="err"><div class="n">{n}</div><div><div class="k">{kick}</div>'
            f'<h2>{title}</h2></div></div>')

P1 = f"""<section class="pg">{TOP}
<div class="hero"><div class="ring"></div>
  <span class="lbl">Памятка</span>
  <h1>Как разговаривать с врачом, <span class="hl">чтобы быть услышанной</span></h1>
  <div class="meta"><img src="valeria-sq.jpg"><span>Материалы встречи №02 · <b>Валерия Метальникова</b>, врач-гинеколог</span></div>
</div>
<div class="toc">
  <div><b>01</b>«Меня даже ни о чем не спросили»</div>
  <div><b>02</b>«Врач много говорил, но я ничего не поняла»</div>
  <div><b>03</b>«Врач не предложил альтернативы»</div>
</div>
{err("1", "Ошибка раз", "«Меня даже ни о чем не спросили»")}
<p class="lead">Врачи чаще всего ведут расспрос через конкретные вопросы, требующие короткого односложного ответа, например: «когда это произошло?», «вы принимали лекарства?», «есть ли аллергии?». Может показаться, что врачу нужна только эта конкретная информация, и что надо терпеливо ждать, пока зададут все вопросы и не лезть со своими рассказами и описаниями. Особенно если врач в этот момент на вас не смотрит, а заполняет документы или что-то изучает на экране компьютера. На самом деле для постановки диагноза врачам нужно очень много информации. В том числе им важно услышать, как вы бы описали симптом, какова история возникновения и развития этого симптома и даже что вы по этому поводу думаете. Они не умеют приглашать вас делиться информацией, но вы можете помочь.</p>
<div class="tips-h">Практические советы:</div>
{tip(1, "Постарайтесь как можно раньше коротко перечислить списком все симптомы, проблемы или вопросы, с которыми вы пришли на прием или которые накопили для врача, ожидая его на обходе в больнице.",
     "«Меня беспокоит сильная боль во время менструации, и еще мне хотелось бы с вами обсудить объем кровопотери, думаю, у меня анемия. Я сдала анализы, но они пока все еще в работе».")}
{foot(1)}</section>"""

P2 = f"""<section class="pg">{TOP}
{tip(2, "На вопрос «когда это началось?» или «когда это произошло», расскажите тезисно историю проблемы с момента, когда она возникла. Соблюдайте хронологию событий. Идя к врачу, отрепетируйте эту историю, чтобы на приеме это получилось быстро и гладко.",
     "«Менструации всегда были болезненные, но последнее время начали волновать сильнее: раньше боль была на 5/10 и мне помогала одна таблетка Нурофена, а сейчас нет. Я прочитала несколько постов на эту тему и думаю, что у меня может быть эндометриоз. Есть еще другие симптомы, которые я тоже отследила. Например, стреляющие боли во время дефекации».")}
{tip(3, "Смело делитесь своими мыслями и страхами:",
     "«Я беспокоюсь, что проблема могла усугубиться, и что я ее запустила. Если нужна операция, я готова, но слышала, что можно справиться гормональной терапией».", say="")}
{err("2", "Ошибка два", "«Врач много говорил, но я ничего не поняла»")}
<p class="lead">Врачи не очень хорошо умеют объяснять так, чтобы было понятно и можно было хоть что-то запомнить. Они как будто читают лекцию на выбранную ими тему на языке, который им понятен, в темпе, который им комфортен. Но пациенту часто нужны другая тема, другой язык и другой темп – и часто другое количество информации. Вот что вы можете сделать:</p>
{tip("✓", "Перебивайте, когда что-то непонятно или нужна другая информация. Перебивать, казалось бы, невежливо, но врачи на самом деле очень благодарны за вопросы. Им скучно и утомительно всем объяснять одно и то же, а ваши вопросы дают им ощущение, что они не зря стараются. Чтобы вежливо перебить, назовите врача по имени. Когда врач обращается к вам за вопросами, перечислите все, что вас интересует, сразу. Это поможет структурировать разговор и ничего не пропустить.")}
{foot(2)}</section>"""

P3 = f"""<section class="pg">{TOP}
{err("3", "Ошибка три", "«Врач не предложил альтернативы»")}
<p class="lead">Парадоксальным образом, врачи одновременно хотят, чтобы пациенты брали ответственность за свое здоровье, и берут принятие решений полностью на себя. Очень часто для решения проблемы существует несколько вариантов. Но когда врачи учатся, с них всегда спрашивают один самый правильный вариант лечения, не приглашая к рассуждениям о том, каковы обстоятельства или пожелания конкретного пациента. То, что врачи не обсуждают с вами разные варианты – скорее привычка, чем установка. Поэтому не стесняйтесь задавать эти три вопроса:</p>
<div class="q3">
  <div><b>1.</b>Какие есть еще варианты в моем случае?</div>
  <div><b>2.</b>Каковы плюсы и минусы каждого варианта?</div>
  <div><b>3.</b>Какова вероятность, что эти плюсы и минусы реализуются в моем случае?</div>
</div>
<div class="note"><p>Вы покажете, что подходите к принятию решений ответственно На все вышеуказанные действия некоторые врачи могут отреагировать с раздражением. Не стоит этого боятся: стоит, если это возможно, поменять врача. После прохождения программы “Школы гинекологии” вы точно будете в курсе всех доказанных методов терапии и сможете легко вступать в диалог.</p></div>
<div class="cite">Текст адаптирован на основании статьи Анны Сонькиной-Дорман, создателя Школы медицинской коммуникации «СоОбщение»</div>
<div class="cta"><div><div class="ck">Следующая встреча клуба · 12 ноября, 18:30 МСК</div>
<div class="ct">«Я тебя люблю, но секса не хочу»</div><div class="cs">Ангелина Прыткова, врач-сексолог · онлайн</div></div>
<a class="cl" href="https://club.miranna.io/pochemu-propalo-zhelanie" style="text-decoration:none">club.miranna.io</a></div>
{foot(3)}</section>"""

html = (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'>"
        f"<style>{CSS}</style></head><body>{P1}{P2}{P3}</body></html>")
(HERE / "handout.html").write_text(html)
print("ok")
