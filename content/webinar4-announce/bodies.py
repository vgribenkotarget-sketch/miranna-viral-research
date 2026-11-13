
# ---- вебинар 04: «Рак: что правда опасно» · Полина Шило · 26 ноября 18:30 ----
# Факт на карточке 2: ВОЗ, информационный бюллетень «Рак» — «30–50% случаев рака можно предотвратить,
# избегая факторов риска и применяя существующие научно обоснованные стратегии профилактики».
ICON["sun"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></svg>'
ICON["tree"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="2.5"/><circle cx="5.5" cy="18" r="2.5"/><circle cx="18.5" cy="18" r="2.5"/><path d="M12 7.5v4M5.5 15.5v-2h13v2"/></svg>'

C1 = page(CSS[1], f"""
<div class="arch"><img src="polina-4.jpg" style="object-position:50% 20%;transform:scale(1.35);transform-origin:50% 22%"></div><div class="t1"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>Онлайн-встреча с врачом · Вебинар 04</span>
<h1>Рак: что<br><em>правда опасно</em></h1>
<div class="sub">Сковородки, гель-лак, родинки, ВПЧ и&nbsp;наследственность — что требует внимания, а&nbsp;что нет</div>
</div>
<div class="left">
<div class="who"><b>Полина<br>Шило</b><span><strong>Врач-онколог</strong>, автор «Не&nbsp;страшной книги о&nbsp;раке»</span></div>
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>26 ноября, 18:30</b><span>по Москве · онлайн</span></div></div>
</div>
""")

C2 = page(CSS[2] + ".big{font-size:230px !important}", f"""
<div class="pad">
{brand(2, "var(--peri)", "#fff")}
<div class="myth">«Раз ничего не болит —<br>можно не думать»</div>
<span class="mlabel">Это миф</span>
<div class="big">30–50%</div>
<div class="txt">случаев рака можно предотвратить, если избегать факторов риска и использовать проверенные меры профилактики. <b>Многое — в ваших руках.</b></div>
<div class="src">Всемирная организация здравоохранения, информационный бюллетень «Рак».</div>
</div>
""")

C3 = page(CSS[3] + ".r{grid-template-columns:330px 1fr !important}.r .num.s{font-size:38px}", f"""
<div class="pad">
{brand(3, "var(--peri)", "#fff")}
<h2>Три задачи, которые<br><em>постоянно путают</em></h2>
<div class="list">
 <div class="r"><div class="num s">Снижение<br>риска</div><p>Привычки и решения, которые влияют на вероятность заболеть. <b>Это то, что в ваших руках</b></p></div>
 <div class="r"><div class="num s">Скрининг</div><p>Проверка, когда ничего не беспокоит. <b>Не «всё подряд»</b>, а то, что обсуждают в вашем возрасте</p></div>
 <div class="r"><div class="num s">Обследо&shy;вание</div><p>Когда что-то уже изменилось — <b>повод записаться к врачу</b>, а не ждать</p></div>
</div>
<div class="cta"><div><b>Что из этого про вас прямо сейчас — разберёт врач-онколог</b><span>26 ноября · листайте дальше</span></div><div class="arr"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#D4FF3A" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>
</div>
""")

YOU = ["Прочитали новость про сковородки и мембранную одежду — и не знаете, выбрасывать или это очередная страшилка",
       "Откладываете гель-лак и солярий «на всякий случай», но где настоящий риск — непонятно",
       "Мажетесь SPF только в отпуске или уверены, что не сгораете — значит, крем не нужен",
       "У мамы или бабушки был рак, и кажется, что вы следующая",
       "Заметили, что родинка изменилась, и который месяц решаете, идти ли к врачу",
       "Хочется «провериться на всё», но непонятно, с чего начать и к кому идти"]
C4 = page(CSS[4] + ".it{grid-template-columns:70px 1fr !important;padding:22px 0 !important}.it p{font-size:32px !important}.ck{width:46px;height:46px;border-radius:14px;background:var(--lime);display:grid;place-items:center;font-weight:800;font-size:26px;margin-top:2px}", f"""
<div class="pad">
{brand(4)}
<h2>Узнаёте<br><em>себя?</em></h2>
<div class="list">{''.join(f'<div class="it"><div class="ck">✓</div><p>{t}</p></div>' for t in YOU)}</div>
<div class="qa"><div class="ic">{ICON['heart']}</div><p>Тогда эта встреча для вас. Час с онкологом вместо бесконечной ленты новостей</p></div>
</div>
""")

PROG = [("Если ничего не болит —", "с чего вообще начинается профилактика"),
        ("Сковородки и мембрана:", "что значит новость о PFAS и нужно ли срочно менять посуду и куртку"),
        ("Солнце, солярий и лампа для гель-лака", "— что реально влияет на риск. SPF без фанатизма"),
        ("Родинки:", "какие изменения — повод к врачу и нужно ли удалять крупные"),
        ("Сахар, «антираковые» диеты, витамины и детоксы:", "профилактика или маркетинг"),
        ("Прививка от ВПЧ после 25 и наследственность:", "что важно знать и какие сведения о родственниках собрать"),
        ("Как проверяться, чтобы не проверять всё:", "какие скрининги обсуждают в 25, 35 и 45 лет")]
C5 = page(CSS[4] + "h2{font-size:76px !important;margin-top:50px !important}.list{margin-top:26px !important}.it{padding:17px 0 !important;grid-template-columns:76px 1fr !important}.it p{font-size:30px !important}.it .n{font-size:32px !important}", f"""
<div class="pad">
{brand(5)}
<h2>Что разберёт<br><em>онколог на встрече</em></h2>
<div class="list">{''.join(f'<div class="it"><div class="n">{i:02d}</div><p><b>{a}</b> {b}</p></div>' for i, (a, b) in enumerate(PROG, 1))}</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>15 минут — на ваши вопросы онкологу. Можно анонимно</p></div>
</div>
""")

C6 = page(CSS[5], f"""
<div class="pad">
{brand(6, "#fff", "var(--lime)")}
<h2>С чем<br><em>уйдёте</em></h2>
<div class="lead">Без списка анализов «на всякий случай», без рекламы чекапов и без запугивания. <b>Только понятный план.</b></div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['map']}</div><b>Схема маршрута</b><p>Нет жалоб — одно, изменилась родинка — другое, необычный результат — третье</p></div>
 <div class="c"><div class="ic">{ICON['tree']}</div><b>Семейная карта</b><p>Кто из родственников болел, чем и в каком возрасте — и с каким вопросом идти к врачу</p></div>
 <div class="c"><div class="ic">{ICON['sun']}</div><b>Правила для кожи</b><p>Когда SPF правда нужен и какие изменения родинок нельзя откладывать</p></div>
 <div class="c"><div class="ic">{ICON['check']}</div><b>Список для врача</b><p>Что уточнить про прививки и последнее обследование</p></div>
</div>
<div class="keep">★ Что в быту можно оставить как есть — и перестать об этом думать</div>
</div>
""")

C7 = page(CSS[7].replace("photo-pouf.webp", "polina-1.jpg").replace("center 38%/cover", "center 30%/cover") + ".q{margin-top:auto;border-left:6px solid var(--lime);padding:6px 0 6px 26px;font-size:28px;line-height:1.35;font-style:italic;color:#2A2C38}", f"""
<div class="hero"></div>
<div class="brandw"><div class="brand" style="color:var(--ink)"><div class="l"><img src="logo.png"><span>MIRANNA</span></div><span style="opacity:.7">7/8</span></div></div>
<div class="panel"><span class="lbl">Ведёт встречу</span>
<div class="name">Полина Шило</div><div class="role">Врач-онколог, Санкт-Петербург · исполнительный директор Высшей школы онкологии</div>
<div class="h3">Почему ей можно доверять</div>
<ul class="bio">
 <li><b>Автор «Не страшной книги о раке»</b> — о том, как разбираться в медицинской информации и не терять голову от новостей</li>
 <li><b>Гарвардская медицинская школа</b> (программа GCSRT), магистратура ИТМО Public Health Sciences, экзамен ESMO</li>
 <li><b>Учит врачей читать исследования:</b> Высшая школа онкологии выпустила более 140 врачей</li>
 <li><b>Forbes «30 до 30»</b>, Merit Award ASCO, премия Bold by Veuve Clicquot</li>
</ul>
<div class="q">«Моя задача — помочь разобраться в сложной информации простым языком: без запугивания и без потери смысла»</div>
</div>
""")

C8 = page(CSS[8], f"""
<div class="deco"></div>
<div class="pad">
{brand(8, "#fff", "var(--lime)")}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>26 ноября, 18:30 по Москве</b><span>Вебинар 04 Биохакинг-клуба Miranna</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн в Zoom</b><span>45 минут разбора + 15 минут вопросов, можно анонимно · запись остаётся у вас</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Ссылка —<br>в шапке профиля</div></div>
</div>
""")

for i, html in enumerate([C1, C2, C3, C4, C5, C6, C7, C8], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")
