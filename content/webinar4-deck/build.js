// Дека вебинара 04 «Как обследоваться, если ничего не болит» (Полина Шило) в стиле Miranna -> miranna-skrining-shilo.pptx
// Текст спикера не переписан (правка только опечаток, см. FIXES в README.md). Заметки спикера перенесены из source.pptx (notes.json).
// Стиль: как у дек вебинаров 02–03 (deck.css): фон F5F7FD, белые карточки, синий 3D6AE8, лайм D4FF3A, розовый FDB8F6,
// Golos Text + Unbounded (шрифты в fonts/ — их нужно установить, чтобы PPTX выглядел как PDF).
// Иконки — Lucide (react-icons/lu), 3D-иллюстрации — Microsoft Fluent Emoji 3D (MIT, ill/LICENSE.txt).
// node build.js  (модули: NODE_PATH=<папка с node_modules: pptxgenjs react react-dom react-icons sharp>)
const path = require('path');
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const React = require('react');
const RDS = require('react-dom/server');
const lu = require('react-icons/lu');
const sharp = require('sharp');

const D = __dirname;
const NOTES = JSON.parse(fs.readFileSync(path.join(D, 'notes.json'), 'utf8'));
const OUT = process.argv[2] || path.join(D, 'miranna-skrining-shilo.pptx');

// ---------- токены ----------
const INK = '14151C', BLUE = '3D6AE8', PALE = 'D6E2FC', PINK = 'FDB8F6', LIME = 'D4FF3A', BG = 'F5F7FD', MUT = '6B6F80', LINE = 'E3E8F5', WHITE = 'FFFFFF', RED = 'E5484D';
const F = 'Golos Text', FM = 'Golos Text Medium', FS = 'Golos Text SemiBold', FX = 'Golos Text ExtraBold', FN = 'Unbounded', FNX = 'Unbounded ExtraBold';
const p = (v) => v / 96;               // холст 1280×720 px = 13.333×7.5 in
const pt = (px) => Math.round(px * 0.75 * 10) / 10;

// ---------- иконки ----------
const ICON = {};
async function icon(name, color, px = 128) {
  const key = name + color + px;
  if (ICON[key]) return ICON[key];
  const C = lu['Lu' + name];
  if (!C) throw new Error('нет иконки ' + name);
  const svg = RDS.renderToStaticMarkup(React.createElement(C, { size: px, color: '#' + color, strokeWidth: 2 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return (ICON[key] = 'image/png;base64,' + buf.toString('base64'));
}
const ILL = (f) => path.join(D, 'ill', f + '.png');

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE';
pres.title = 'Как обследоваться, если ничего не болит — Полина Шило';
pres.author = 'Биохакинг-клуб Miranna';
pres.theme = { headFontFace: FX, bodyFontFace: F };

// ---------- макеты (layouts) ----------
const kick = (color) => ({ text: { text: 'MIRANNA · БИОХАКИНГ-КЛУБ', options: { x: p(56), y: p(26), w: p(400), h: p(20), fontFace: FS, fontSize: 8, color, charSpacing: 3, margin: 0 } } });
const logo = { image: { x: p(1194), y: p(22), w: p(30), h: p(30), path: path.join(D, 'logo.png') } };
pres.defineSlideMaster({
  title: 'Miranna — контент', background: { color: BG },
  objects: [kick(BLUE), logo,
    { placeholder: { options: { name: 'title', type: 'title', x: p(56), y: p(62), w: p(1120), h: p(64), fontFace: FX, fontSize: 30, color: INK, valign: 'top', align: 'left', margin: 0 }, text: '' } }],
  slideNumber: { x: p(1160), y: p(684), w: p(64), h: p(18), fontFace: F, fontSize: 8, color: MUT, align: 'right' },
});
pres.defineSlideMaster({
  title: 'Miranna — синий', background: { color: BLUE },
  objects: [kick(LIME), logo,
    { placeholder: { options: { name: 'title', type: 'title', x: p(80), y: p(230), w: p(720), h: p(260), fontFace: FNX, fontSize: 36, color: WHITE, valign: 'middle', align: 'left', margin: 0 }, text: '' } }],
  slideNumber: { x: p(1160), y: p(684), w: p(64), h: p(18), fontFace: F, fontSize: 8, color: PALE, align: 'right' },
});
pres.defineSlideMaster({
  title: 'Miranna — тёмный', background: { color: INK },
  objects: [kick(LIME), logo],
  slideNumber: { x: p(1160), y: p(684), w: p(64), h: p(18), fontFace: F, fontSize: 8, color: MUT, align: 'right' },
});

// ---------- примитивы ----------
const shadow = () => ({ type: 'outer', color: '1E2D6E', opacity: 0.08, blur: 14, offset: 5, angle: 90 });
function card(s, x, y, w, h, fill = WHITE, opt = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(x), y: p(y), w: p(w), h: p(h), rectRadius: p(opt.r ?? 20), fill: { color: fill },
    line: opt.line ? { color: opt.line, width: 1 } : { type: 'none' }, shadow: fill === WHITE && opt.shadow !== false ? shadow() : undefined });
}
// ---------- замер текста по метрикам шрифтов: текст не должен выходить за коробку ----------
const ot = require('opentype.js');
const FONTFILE = { [F]: 'GolosText-Regular', [FM]: 'GolosText-Medium', [FS]: 'GolosText-SemiBold', [FX]: 'GolosText-ExtraBold', [FN]: 'Unbounded-Bold', [FNX]: 'Unbounded-ExtraBold' };
const FONTS = {};
const font = (face) => FONTS[face] || (FONTS[face] = (() => { const b = fs.readFileSync(path.join(D, 'fonts', FONTFILE[face] + '.ttf')); return ot.parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); })());
function measure(text, face, sizePt, width, ls) {
  const px = sizePt / 0.75, f = font(face); const W = width * 0.94; // запас: PowerPoint и LibreOffice переносят чуть по-разному
  const paras = Array.isArray(text) ? text.reduce((acc, r) => { acc[acc.length - 1] += r.text; if (r.options && r.options.breakLine) acc.push(''); return acc; }, ['']) : String(text).split('\n');
  let lines = 0, maxWord = 0;
  for (const para of paras) {
    let cur = 0, n = 1;
    for (const w of para.split(' ')) {
      const ww = f.getAdvanceWidth(w, px), sp = f.getAdvanceWidth(' ', px); maxWord = Math.max(maxWord, ww);
      if (cur && cur + sp + ww > W) { n++; cur = ww; } else cur += (cur ? sp : 0) + ww;
    }
    lines += n;
  }
  return { h: lines * px * 1.2 * ls, fitsWords: maxWord <= W };
}
function T(s, text, x, y, w, h, o = {}) {
  const face = Array.isArray(text) && text.some((r) => r.options && r.options.fontFace === FX) ? FX : (o.font || F);
  let size = o.size || 13.5; const ls = o.ls || 1.12; const min = o.min || 10;
  while (size > min) { const m = measure(text, face, size, w, ls); if (m.h <= h && m.fitsWords) break; size -= 0.5; }
  s.addText(text, { x: p(x), y: p(y), w: p(w), h: p(h), isTextBox: true, margin: 0, fontFace: o.font || F, fontSize: size, color: o.color || INK,
    bold: o.bold, italic: o.italic, align: o.align || 'left', valign: o.valign || 'top', lineSpacingMultiple: o.ls || 1.12, charSpacing: o.cs, paraSpaceAfter: o.psa, fit: 'none' });
}
async function ic(s, name, x, y, d = 40, bg = PALE, fg = BLUE) {
  if (bg) s.addShape(pres.shapes.OVAL, { x: p(x), y: p(y), w: p(d), h: p(d), fill: { color: bg }, line: { type: 'none' } });
  const k = d * 0.5;
  s.addImage({ data: await icon(name, fg), x: p(x + (d - k) / 2), y: p(y + (d - k) / 2), w: p(k), h: p(k) });
}
const ill = (s, f, x, y, w) => s.addImage({ path: ILL(f), x: p(x), y: p(y), w: p(w), h: p(w) });
function slide(master, title, n) {
  const s = pres.addSlide({ masterName: master });
  if (title) s.addText(title, { placeholder: 'title' });
  if (NOTES[n - 1]) s.addNotes(NOTES[n - 1]);
  return s;
}
const C = 'Miranna — контент', B = 'Miranna — синий', K = 'Miranna — тёмный';

// строки-карточки «иконка + текст» (label — жирное начало до тире)
async function rows(s, items, x, y, w, rowH, gap, o = {}) {
  for (let i = 0; i < items.length; i++) {
    const it = items[i]; const yy = y + i * (rowH + gap);
    card(s, x, yy, w, rowH, o.fill || WHITE);
    await ic(s, it.i, x + 18, yy + (rowH - 40) / 2, 40, o.icbg || PALE, o.icfg || BLUE);
    const runs = it.b ? [{ text: it.b, options: { fontFace: FX } }, { text: it.t }] : it.t;
    T(s, runs, x + 74, yy, w - 92, rowH, { valign: 'middle', size: o.size || 13.5, color: o.color || INK });
  }
}
// метрика: число + подпись
function metric(s, num, label, x, y, w, h, v = 'white', o = {}) {
  const fill = { white: WHITE, blue: BLUE, lime: LIME, pale: PALE }[v];
  card(s, x, y, w, h, fill);
  const nc = v === 'blue' ? LIME : v === 'lime' ? INK : BLUE; const tc = v === 'blue' ? WHITE : INK;
  T(s, num, x + 28, y + 28, w - 56, o.nh || 70, { font: FN, bold: true, size: o.ns || 40, color: nc, valign: 'top' });
  T(s, label, x + 28, y + 28 + (o.nh || 70) + 10, w - 56, h - (o.nh || 70) - 66, { size: o.ls || 14, color: tc });
}
// плашка-вывод внизу
async function note(s, text, y = 600, v = 'lime', iconName = 'Check') {
  const fill = { lime: LIME, blue: BLUE, pink: PINK, ink: INK, pale: PALE }[v];
  card(s, 56, y, 1168, 64, fill);
  await ic(s, iconName, 72, y + 12, 40, v === 'blue' || v === 'ink' ? WHITE : INK, v === 'blue' || v === 'ink' ? BLUE : (v === 'lime' ? LIME : PINK));
  T(s, text, 128, y, 1070, 64, { font: FX, size: 15, color: v === 'blue' || v === 'ink' ? WHITE : INK, valign: 'middle' });
}

// ---------- повторяющиеся слайды ----------
const PLAN = [
  ['Почему это важно', 'HeartPulse'], ['Что повышает риск рака: на что можно повлиять, а на что нет?', 'Scale'],
  ['Как протекает болезнь, если в нее не вмешиваться?', 'Route'], ['Что такое скрининг? А ранняя диагностика?', 'Search'],
  ['Как, собственно, обследоваться?', 'Stethoscope'], ['А как НЕ стоит обследоваться?', 'Ban'],
  ['А если рак был у родственников?', 'Dna'], ['Когда идти к врачу, не дожидаясь скрининга?', 'TriangleAlert'],
  ['Что изменилось в лечении рака?', 'FlaskConical'], ['Мой план обследований', 'CalendarCheck'],
  ['Сервис по подбору скрининговых исследований', 'Smartphone'],
];
async function plan(n) {
  const s = slide(C, 'План', n);
  const W = 278, H = 150, G = 18, X0 = 56, Y0 = 146;
  for (let i = 0; i < 12; i++) {
    const x = X0 + (i % 4) * (W + G), y = Y0 + Math.floor(i / 4) * (H + G);
    if (i === 11) { card(s, x, y, W, H, LIME); ill(s, 'clipboard', x + W / 2 - 55, y + 20, 110); continue; }
    card(s, x, y, W, H);
    await ic(s, PLAN[i][1], x + 20, y + 20, 36);
    T(s, PLAN[i][0], x + 20, y + 70, W - 40, H - 88, { font: FS, size: 13 });
  }
}

// естественная история: hl = 'all' | индекс выделенного этапа (0..3), cap — подпись
async function history(n, hl, cap) {
  const s = slide(C, 'Естественная история течения заболевания', n);
  card(s, 56, 150, 1168, cap ? 380 : 450);
  const L = 110, R = 1170, Y = 300;
  const xs = [190, 400, 610, 820, 1030];
  const lab = ['Факторы риска', 'Предопухолевые изменения (предрак)', 'Появление опухоли', 'Появление симптомов', 'Рост опухоли, метастазирование'];
  // зоны без симптомов / с симптомами
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(L), y: p(Y - 6), w: p(605), h: p(12), rectRadius: p(6), fill: { color: PALE }, line: { type: 'none' } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(715), y: p(Y - 6), w: p(R - 715), h: p(12), rectRadius: p(6), fill: { color: PINK }, line: { type: 'none' } });
  s.addShape(pres.shapes.LINE, { x: p(R - 10), y: p(Y), w: p(40), h: 0, line: { color: INK, width: 2, endArrowType: 'triangle' } });
  s.addShape(pres.shapes.LINE, { x: p(715), y: p(176), w: 0, h: p(cap ? 330 : 400), line: { color: MUT, width: 1.25, dashType: 'dash' } });
  for (let i = 0; i < 5; i++) {
    s.addShape(pres.shapes.OVAL, { x: p(xs[i] - 11), y: p(Y - 11), w: p(22), h: p(22), fill: { color: i < 3 ? BLUE : INK }, line: { color: WHITE, width: 3 } });
    T(s, lab[i], xs[i] - 95, 186, 190, 90, { font: FS, size: 12.5, align: 'center', valign: 'bottom' });
  }
  T(s, 'Нет симптомов', 120, 324, 300, 24, { font: FX, size: 13, color: BLUE });
  T(s, 'Есть симптомы', 735, 324, 300, 24, { font: FX, size: 13, color: 'C2389F' });
  const st = [['Первичная профилактика', 110, 280, 'ShieldCheck'], ['Скрининг', 400, 300, 'Search'], ['Ранняя диагностика', 735, 210, 'Stethoscope'], ['Поздняя диагностика', 960, 210, 'Hospital']];
  for (let i = 0; i < 4; i++) {
    const on = hl === 'all' || hl === i; const [t, x, w, icn] = st[i];
    const fill = on ? (i < 2 ? BLUE : (i === 2 ? PINK : INK)) : BG;
    card(s, x, 372, w, 120, fill, { shadow: false });
    await ic(s, icn, x + 16, 388, 36, on ? WHITE : LINE, on ? (i === 2 ? 'C2389F' : (i < 2 ? BLUE : INK)) : MUT);
    T(s, t, x + 16, 432, w - 32, 50, { font: FX, size: 14, color: on ? (i === 2 ? INK : WHITE) : MUT });
  }
  if (cap) await note(s, cap, 556, hl === 2 ? 'pink' : 'blue', hl === 0 ? 'ShieldCheck' : hl === 1 ? 'Search' : 'Stethoscope');
}

// вопрос залу (синий слайд)
function question(n, text) {
  const s = slide(B, null, n);
  T(s, text, 80, 210, 820, 300, { font: FNX, size: 30, color: WHITE, valign: 'top', ls: 1.15 });
  s.addShape(pres.shapes.OVAL, { x: p(900), y: p(180), w: p(330), h: p(330), fill: { color: '5A82EE' }, line: { type: 'none' } });
  ill(s, 'red_question_mark', 960, 240, 210);
}
// разделитель (синий слайд с 3D-иллюстрацией)
function divider(n, text, art) {
  const s = slide(B, null, n);
  s.addText(text, { placeholder: 'title' });
  s.addShape(pres.shapes.OVAL, { x: p(840), y: p(170), w: p(380), h: p(380), fill: { color: '5A82EE' }, line: { type: 'none' } });
  ill(s, art, 905, 235, 250);
}
// скрининг: возраст + кому + метод + частота
async function screenCard(n, title, o) {
  const s = slide(C, title, n);
  metric(s, o.age, o.who, 56, 150, 360, 260, 'blue', { ns: 30, nh: 50, ls: 15 });
  card(s, 436, 150, 788, 260);
  await ic(s, o.icon, 464, 178, 48);
  T(s, o.what, 528, 178, 670, 100, { font: FX, size: 20, valign: 'middle' });
  if (o.freq) { card(s, 464, 300, 732, 84, PALE, { shadow: false }); await ic(s, 'Repeat', 480, 322, 40, WHITE, BLUE); T(s, o.freq, 536, 300, 640, 84, { font: FS, size: 15, valign: 'middle' }); }
  if (o.extra) T(s, o.extra, 528, 290, 670, 100, { size: 14, color: MUT });
  await note(s, o.disp, 430, 'pale', 'Hospital');
  if (o.art) ill(s, o.art, 1040, 486, 150);
}
// большая цифра эффекта
async function effect(n, title, num, label, foot, art) {
  const s = slide(C, title, n);
  card(s, 56, 150, 760, 400, BLUE);
  T(s, num, 96, 200, 700, 150, { font: FN, bold: true, size: 60, color: LIME, valign: 'bottom' });
  T(s, label, 96, 370, 680, 120, { font: FS, size: 22, color: WHITE });
  card(s, 836, 150, 388, 400);
  ill(s, art, 900, 220, 260);
  await note(s, foot, 576, 'pale', 'Info');
}
// утверждение (одна мысль)
async function statement(n, title, text, o = {}) {
  const s = slide(C, title, n);
  card(s, 56, 160, 1168, o.h || 300, o.fill || WHITE);
  if (o.art) ill(s, o.art, 960, 180 + ((o.h || 300) - 220) / 2 - 20, 220);
  T(s, text, 96, 160, o.art ? 820 : 1080, o.h || 300, { font: FX, size: o.size || 26, color: o.fill === BLUE ? WHITE : INK, valign: 'middle', ls: 1.18 });
  return s;
}

(async () => {
  // 1 — обложка
  {
    const s = slide(K, null, 1);
    T(s, 'ОНЛАЙН-ВСТРЕЧА 04 · 26 НОЯБРЯ', 56, 46, 500, 20, { font: FS, size: 8, color: LIME, cs: 3 });
    T(s, 'Как обследоваться, если ничего не болит', 56, 150, 700, 200, { font: FNX, size: 38, color: WHITE, ls: 1.1 });
    T(s, 'Скрининг и профилактика онкологических заболеваний', 56, 360, 640, 70, { font: FM, size: 18, color: PALE });
    T(s, 'Шило Полина Сергеевна', 56, 470, 640, 30, { font: FX, size: 15, color: WHITE });
    T(s, ['Врач-онколог, клиника Лахта, Санкт-Петербург', 'Исполнительный директор Высшей школы онкологии', 'Выпускница программы Гарвардской школы медицины по исследованиям', 'Победитель рейтинга Forbes 30 до 30'].map((t, i, a) => ({ text: t, options: { breakLine: i < a.length - 1 } })),
      56, 506, 680, 120, { size: 11.5, color: 'B9BDCC', ls: 1.3 });
    s.addShape(pres.shapes.OVAL, { x: p(790), y: p(110), w: p(440), h: p(440), fill: { color: BLUE }, line: { type: 'none' } });
    s.addImage({ path: path.join(D, 'polina-sq.jpg'), x: p(820), y: p(140), w: p(380), h: p(380), rounding: true });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(1150), y: p(100), w: p(70), h: p(70), rectRadius: p(16), rotate: 12, fill: { color: LIME }, line: { type: 'none' } });
    s.addShape(pres.shapes.OVAL, { x: p(1180), y: p(540), w: p(34), h: p(34), fill: { color: PINK }, line: { type: 'none' } });
    s.addShape(pres.shapes.OVAL, { x: p(800), y: p(590), w: p(22), h: p(22), fill: { color: BLUE }, line: { type: 'none' } });
  }
  await plan(2);
  // 3
  {
    const s = slide(C, 'Почему это важно', 3);
    metric(s, '1 из 6', 'смертей в мире связана с онкологическими заболеваниями', 56, 150, 376, 300, 'white', { ns: 44, ls: 16 });
    metric(s, '№ 2', 'причина смерти (на первом месте – сердечно-сосудистые заболевания)', 452, 150, 376, 300, 'blue', { ns: 44, ls: 16 });
    metric(s, '≈40%', 'случаев рака в России выявляют НЕ на ранней стадии', 848, 150, 376, 300, 'white', { ns: 44, ls: 16 });
    await note(s, 'Возможность полного излечения зависит от вида опухоли и стадии', 480, 'lime', 'Info');
  }
  // 4
  {
    const s = slide(C, 'Что повышает риск рака', 4);
    card(s, 56, 150, 574, 470); card(s, 650, 150, 574, 470, BLUE);
    await ic(s, 'Ban', 84, 176, 44, PALE, BLUE); T(s, 'Изменить нельзя', 142, 176, 400, 44, { font: FX, size: 20, valign: 'middle' });
    await ic(s, 'Target', 678, 176, 44, LIME, INK); T(s, 'Можно повлиять', 736, 176, 400, 44, { font: FX, size: 20, color: WHITE, valign: 'middle' });
    await rows(s, [{ i: 'Hourglass', b: 'Возраст', t: ' – главный фактор риска: чем старше, тем выше риск' }, { i: 'Dna', b: 'Наследственность', t: ' – примерно 5–10% всех случаев рака связаны с унаследованными мутациями' }, { i: 'UserRound', b: 'Пол', t: '' }],
      80, 244, 526, 108, 14, { fill: BG });
    await rows(s, [{ i: 'Cigarette', b: 'Образ жизни', t: ' – курение, алкоголь, лишний вес, мало движения' }, { i: 'Bug', b: 'Инфекции', t: ' – ВПЧ, гепатиты B и C, Helicobacter pylori' }, { i: 'Sun', b: 'Окружающая среда', t: ' – ультрафиолет, радон, ионизирующее излучение, загрязнённый воздух' }],
      674, 244, 526, 108, 14, { fill: WHITE });
  }
  // 5
  {
    const s = slide(C, 'А есть вообще вариант не заболеть?', 5);
    card(s, 56, 150, 380, 500, BLUE);
    T(s, 'Увы, заболеть может кто угодно', 88, 180, 320, 70, { font: FS, size: 16, color: PALE });
    T(s, '4 из 10', 88, 290, 330, 90, { font: FN, bold: true, size: 50, color: LIME });
    T(s, 'случаев рака можно предотвратить', 88, 390, 300, 70, { font: FS, size: 18, color: WHITE });
    ill(s, 'shield', 270, 500, 130);
    const it = [['Отказ от курения, алкоголя', 'Ban'], ['Поддерживать вес в пределах нормальных значений', 'Scale'], ['Здоровая диета – ежедневное употребление овощей и фруктов', 'Salad'], ['Достаточная физическая активность', 'Footprints'],
      ['Вакцинироваться от ВПЧ и гепатита В', 'Syringe'], ['Лечить гепатит С и Helicobacter pylori', 'Pill'], ['Избегать УФ излучения и пользоваться кремами с SPF', 'Sun']];
    for (let i = 0; i < it.length; i++) {
      const col = i < 4 ? 0 : 1, r = i < 4 ? i : i - 4; const x = 456 + col * 394, y = 150 + r * 128;
      card(s, x, y, 374, 112); await ic(s, it[i][1], x + 18, y + 20, 40); T(s, it[i][0], x + 18, y + 66, 340, 44, { font: FS, size: 12.5 });
    }
    card(s, 850, 534, 374, 112, LIME); ill(s, 'seedling', 990, 538, 100);
  }
  // 6
  {
    const s = slide(C, 'Курение и алкоголь', 6);
    for (const [x, num, lab, art, its, ics] of [
      [56, '80–90%', 'смертей от рака лёгкого связаны с курением', 'cigarette', ['Курение повышает риск более 15 видов рака', 'Бросить никогда не поздно: через 10 лет риск смерти от рака лёгкого снижается примерно вдвое', 'Кальян и сигары – тоже курение'], ['TriangleAlert', 'TrendingDown', 'Wind']],
      [650, '0', 'безопасной дозы алкоголя, если говорить о раке, нет', 'wine_glass', ['Алкоголь связан как минимум с 7 видами рака, в том числе молочной железы и толстой кишки', 'Риск растёт с каждой порцией – и вино здесь не исключение'], ['TriangleAlert', 'TrendingDown']]]) {
      card(s, x, 150, 574, 200, BLUE);
      T(s, num, x + 30, 176, 360, 80, { font: FN, bold: true, size: 48, color: LIME });
      T(s, lab, x + 30, 266, 360, 70, { font: FS, size: 15, color: WHITE });
      ill(s, art, x + 410, 176, 140);
      await rows(s, its.map((t, i) => ({ i: ics[i], t })), x, 366, 574, 84, 10, { size: 13 });
    }
  }
  // 7
  {
    const s = slide(C, 'Вес, движение, еда', 7);
    const cols = [['Вес', 'Scale', 'Лишний вес связан как минимум с 13 видами рака: толстой кишки, молочной железы после менопаузы, эндометрия, почки, печени, поджелудочной железы'],
      ['Движение', 'Footprints', '150–300 минут умеренной нагрузки в неделю. Снижает риск рака толстой кишки, молочной железы, эндометрия'],
      ['Еда', 'Salad', 'Каждый день овощи, фрукты, цельнозерновые. Меньше колбасы, сосисок, бекона – переработанное мясо доказанно повышает риск рака кишки']];
    const arts = ['bar_chart', 'running_shoe', 'broccoli'];
    for (let i = 0; i < 3; i++) {
      const x = 56 + i * 396; card(s, x, 150, 376, 390);
      ill(s, arts[i], x + 250, 160, 110);
      await ic(s, cols[i][1], x + 26, 178, 48);
      T(s, cols[i][0], x + 26, 240, 300, 34, { font: FX, size: 20, color: BLUE });
      T(s, cols[i][2], x + 26, 286, 326, 240, { size: 14 });
    }
    await note(s, 'БАДы и «антиоксиданты» рак не предотвращают. Бета-каротин в таблетках у курильщиков даже повышал риск рака лёгкого', 560, 'pink', 'Pill');
  }
  // 8
  {
    const s = slide(C, 'Инфекции, солнце и радон', 8);
    T(s, 'ИНФЕКЦИИ', 56, 146, 400, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    T(s, 'ОКРУЖАЮЩАЯ СРЕДА', 690, 146, 400, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    await rows(s, [{ i: 'Syringe', t: 'ВПЧ → рак шейки матки, ротоглотки, анального канала → прививка' }, { i: 'Syringe', t: 'Гепатит B → рак печени → прививка' },
      { i: 'TestTube', t: 'Гепатит C → рак печени → хотя бы раз в жизни сдать анализ. Лечение излечивает более 95%' }, { i: 'Pill', t: 'Helicobacter pylori → рак желудка → лечение снижает риск' }], 56, 176, 614, 104, 12, { size: 13 });
    await rows(s, [{ i: 'Sun', t: 'Солнце: SPF 30+, тень в полдень, без ожогов. Солярий – доказанный канцероген' }, { i: 'House', t: 'Радон – вторая причина рака лёгкого после курения. Проветривать, в частном доме измерить уровень' },
      { i: 'Radiation', t: 'Рентген и КТ – только по показаниям' }], 690, 176, 534, 104, 12, { size: 13 });
    card(s, 690, 524, 534, 104, LIME); ill(s, 'sun', 900, 528, 96);
  }
  await plan(9);
  await history(10, 'all');
  await history(11, 0, 'Чтобы заболевание не появилось в принципе');
  await history(12, 1, 'Выявление бессимптомного заболевания');
  await history(13, 2, 'Когда симптомы уже есть');
  await history(14, 3);
  // 15
  {
    const s = slide(C, 'Определимся с терминологией', 15);
    for (const [x, fill, t, d, icn] of [[56, BLUE, 'Скрининг', 'Выявление бессимптомного онкологического заболевания', 'Search'], [650, WHITE, 'Ранняя диагностика', 'Выявление заболевания, когда симптомы уже есть', 'Stethoscope']]) {
      card(s, x, 150, 574, 300, fill);
      await ic(s, icn, x + 32, 182, 56, fill === BLUE ? WHITE : PALE, BLUE);
      T(s, t, x + 32, 260, 500, 44, { font: FX, size: 26, color: fill === BLUE ? WHITE : INK });
      T(s, d, x + 32, 316, 500, 100, { font: FM, size: 17, color: fill === BLUE ? PALE : INK });
    }
    await note(s, 'Основной смысл — продление жизни, уменьшение смертности', 474, 'lime', 'HeartPulse');
  }
  // 16
  {
    const s = slide(C, 'Определимся с терминологией', 16);
    card(s, 56, 150, 760, 250);
    T(s, 'Скрининг каждого вида рака состоит из набора обследований, которые показали свою эффективность в научных исследованиях', 92, 150, 690, 250, { font: FX, size: 22, valign: 'middle', ls: 1.2 });
    card(s, 836, 150, 388, 250, PALE, { shadow: false });
    ill(s, 'microscope', 870, 168, 96);
    T(s, 'Например, маммография при раке молочной железы', 870, 280, 330, 100, { font: FS, size: 15 });
    await note(s, 'Под эффективностью мы подразумеваем снижение смертности', 424, 'blue', 'TrendingDown');
  }
  // 17, 18
  for (const n of [17, 18]) {
    const s = slide(C, 'Скрининг – на что?', n);
    const it = ['Рак толстой кишки', 'Рак предстательной железы', 'Рак легкого', 'Рак молочной железы', 'Рак шейки матки'];
    for (let i = 0; i < 5; i++) {
      const x = 56 + i * 237; card(s, x, 150, 217, 220);
      T(s, String(i + 1).padStart(2, '0'), x + 24, 172, 100, 40, { font: FN, bold: true, size: 24, color: BLUE });
      T(s, it[i], x + 24, 250, 180, 100, { font: FX, size: 14.5, valign: 'bottom' });
    }
    if (n === 18) await note(s, 'Почему скрининг есть не на все онкологические заболевания?', 400, 'pink', 'CircleHelp');
  }
  // 19
  {
    const s = slide(C, 'Программы скрининга. Всё очень сложно', 19);
    const it = [['FlaskConical', 'Огромные длительные исследования, которые подтверждают эффективность скрининга – конкретного вида обследований для конкретного вида рака!'],
      ['Users', 'Выбор групп населения, где скрининг работает лучше всего – «групп риска»'], ['Hospital', 'Внедрение скрининговых программ на уровне государства, информирование населения']];
    for (let i = 0; i < 3; i++) {
      const x = 56 + i * 396; card(s, x, 150, 376, 340, i === 0 ? BLUE : WHITE);
      await ic(s, it[i][0], x + 28, 178, 56, i === 0 ? WHITE : PALE, BLUE);
      T(s, String(i + 1), x + 300, 176, 50, 50, { font: FN, bold: true, size: 30, color: i === 0 ? LIME : PALE, align: 'right' });
      T(s, it[i][1], x + 28, 260, 320, 210, { font: FS, size: 16, color: i === 0 ? WHITE : INK });
    }
    ill(s, 'hourglass_not_done', 1090, 520, 120);
  }
  // 20
  {
    const s = slide(C, 'Скрининг рака толстой кишки', 20);
    metric(s, '45–75 лет', 'Всем', 56, 150, 340, 210, 'blue', { ns: 28, nh: 46, ls: 18 });
    const rowsT = [['Колоноскопия', '1 раз в 10 лет'], ['Иммунохимический анализ кала на скрытую кровь', '1 раз в год'], ['Гибкая сигмоскопия', '1 раз в 5 лет или в 10 лет + ежегодный анализ кала']];
    for (let i = 0; i < 3; i++) {
      const y = 150 + i * 76; card(s, 416, y, 808, 64);
      await ic(s, ['Scan', 'TestTube', 'Scan'][i], 432, y + 12, 40);
      T(s, rowsT[i][0], 488, y, 380, 64, { font: FS, size: 14, valign: 'middle' });
      T(s, rowsT[i][1], 890, y, 316, 64, { font: FX, size: 14, color: BLUE, valign: 'middle' });
    }
    await note(s, 'В диспансеризации: анализ кала в 40–64 года — раз в 2 года, в 65–75 лет — ежегодно', 386, 'pale', 'Hospital');
    ill(s, 'microscope', 1080, 480, 130);
  }
  // 21
  {
    const s = slide(C, 'Скрининг рака толстой кишки', 21);
    metric(s, '45–75 лет', 'Всем', 56, 150, 340, 210, 'white', { ns: 28, nh: 46, ls: 18 });
    card(s, 416, 150, 808, 210, BLUE);
    T(s, '15–50%', 452, 176, 400, 90, { font: FN, bold: true, size: 56, color: LIME });
    T(s, 'снижение смертности в зависимости от метода и программы скрининга', 452, 276, 560, 70, { font: FS, size: 16, color: WHITE });
    ill(s, 'bar_chart', 1050, 180, 150);
    await note(s, 'Если анализ кала положительный, нужна колоноскопия', 386, 'lime', 'ArrowRight');
  }
  // 22
  {
    const s = slide(C, 'Скрининг рака шейки матки', 22);
    card(s, 56, 150, 440, 330, BLUE);
    T(s, '21–29 лет', 88, 176, 380, 60, { font: FN, bold: true, size: 32, color: LIME });
    T(s, 'Онкоцитология по Папаниколау (Pap-тест) — 1 раз в 3 года', 88, 256, 380, 120, { font: FS, size: 18, color: WHITE });
    card(s, 516, 150, 708, 330);
    T(s, '30–65 лет', 548, 176, 380, 60, { font: FN, bold: true, size: 32, color: BLUE });
    await rows(s, [{ i: 'TestTube', t: 'Тест на ВПЧ — 1 раз в 5 лет' }, { i: 'TestTube', t: 'Или Pap-тест + ВПЧ — 1 раз в 5 лет' }, { i: 'TestTube', t: 'Или Pap-тест — 1 раз в 3 года' }], 540, 250, 660, 64, 10, { fill: BG, size: 14 });
    await note(s, 'В диспансеризации: мазок с шейки матки в 18–64 года — 1 раз в 3 года', 504, 'pale', 'Hospital');
  }
  await effect(23, 'Скрининг рака шейки матки', 'почти 80%', 'снижение смертности', 'Возраст начала и метод скрининга различаются в разных рекомендациях', 'bar_chart');
  // 24
  {
    const s = slide(C, 'Вклад в будущее', 24);
    card(s, 56, 150, 640, 400, BLUE);
    T(s, 'почти на 90%', 92, 190, 580, 100, { font: FN, bold: true, size: 38, color: LIME });
    T(s, 'ниже риск рака шейки матки у привитых до 17 лет', 92, 310, 520, 90, { font: FS, size: 20, color: WHITE });
    ill(s, 'syringe', 520, 400, 140);
    await rows(s, [{ i: 'Baby', t: 'Вакцинацию можно начинать с 9 лет' }, { i: 'Syringe', t: 'Число доз зависит от возраста начала вакцинации и иммунного статуса' }], 716, 150, 508, 140, 20, { size: 15 });
    await note(s, 'После вакцинации скрининг необходимо продолжать', 576, 'lime', 'Repeat');
  }
  await screenCard(25, 'Скрининг рака молочной железы', { age: 'С 40 лет', who: '', icon: 'Scan', what: 'Маммография', freq: '1 раз в 2 года', disp: 'В диспансеризации: маммография в 40–75 лет — раз в 2 года', art: 'spiral_calendar' });
  await effect(26, 'Скрининг рака молочной железы', '15–35%', 'снижение смертности от рака молочной железы', 'Маммография проводится с рекомендованными интервалами', 'red_heart');
  await screenCard(27, 'Скрининг рака легкого', { age: '50–80 лет', who: 'Курящим и бросившим курить', icon: 'Scan', what: 'Низкодозная КТ', freq: '1 раз в год', disp: 'В диспансеризации: КТ лёгких — на втором этапе по показаниям', art: 'cigarette' });
  {
    // стаж — дополнительная карточка к слайду 27
    const s = pres.slides[pres.slides.length - 1];
    card(s, 56, 520, 360, 120, PALE, { shadow: false });
    T(s, 'Стаж от 20 пачко-лет: например, пачка в день в течение 20 лет', 80, 520, 320, 120, { font: FS, size: 14, valign: 'middle' });
  }
  await effect(28, 'Скрининг рака легкого', '≈20%', 'снижение смертности от рака лёгкого', 'Скрининг показан людям с высоким риском, а не всем подряд', 'stethoscope');
  await screenCard(29, 'Скрининг рака предстательной железы', { age: '55–69 лет', who: 'После обсуждения с врачом', icon: 'TestTube', what: 'Анализ крови на ПСА (простатспецифический антиген)', freq: 'Как часто повторять — врач решает по результату', disp: 'В диспансеризации: ПСА в 45, 50, 55, 60 и 64 года', art: 'test_tube' });
  // 30
  {
    const s = slide(C, 'Почему «после обсуждения с врачом»?', 30);
    metric(s, '−13%', 'смертность от рака предстательной железы за 23 года наблюдения', 56, 150, 376, 300, 'white', { ns: 48, ls: 16 });
    metric(s, '456', 'мужчин нужно пригласить на скрининг, чтобы предотвратить 1 смерть', 452, 150, 376, 300, 'blue', { ns: 48, ls: 16 });
    metric(s, '12', 'дополнительных диагнозов рака на одну предотвращённую смерть', 848, 150, 376, 300, 'white', { ns: 48, ls: 16 });
    await note(s, 'Часть выявленных опухолей никогда бы не навредила – это гипердиагностика', 476, 'pink', 'TriangleAlert');
  }
  question(31, 'Как вы думаете, является ли флюорография подходящим методом скрининга рака легкого?');
  // 32
  {
    const s = slide(C, 'Специфичные обследования', 32);
    for (const [x, t, fill] of [[56, 'Флюорография НЕ является методом скрининга рака лёгкого – потому что по результатам научных исследований НЕ снижает смертность от рака лёгкого', BLUE], [650, 'Рентген грудной клетки НЕ является методом скрининга по той же причине', WHITE]]) {
      card(s, x, 150, 574, 360, fill);
      await ic(s, 'CircleX', x + 32, 182, 56, fill === BLUE ? WHITE : PINK, fill === BLUE ? BLUE : INK);
      T(s, t, x + 32, 262, 500, 230, { font: FX, size: 20, color: fill === BLUE ? WHITE : INK, ls: 1.2 });
    }
  }
  question(33, 'Если маммография – это хороший скрининг рака молочной железы, то можно начать обследоваться когда угодно?');
  {
    const s = await statement(34, 'Специфичная «группа риска»!', 'Обследование нужно начинать с такого возраста, для которого была показана эффективность скрининга', { art: 'bullseye' });
  }
  question(35, 'Если маммография – это хороший скрининг рака молочной железы, то можно обследоваться сколь угодно часто?');
  await statement(36, 'Специфичная кратность наблюдения', 'Обследование нужно выполнять с той кратностью, с которой была показана эффективность в исследованиях', { art: 'spiral_calendar' });
  divider(37, 'Немного философии доказательной медицины', 'open_book');
  // 38
  {
    const s = slide(C, 'Баланс вреда и пользы – ключевой принцип', 38);
    card(s, 56, 150, 440, 470, BLUE);
    await ic(s, 'CircleCheck', 88, 182, 48, WHITE, BLUE); T(s, 'Польза', 150, 182, 300, 48, { font: FX, size: 24, color: WHITE, valign: 'middle' });
    T(s, 'Случаи выявленного онкологического заболевания на более ранней стадии', 88, 262, 380, 150, { font: FS, size: 20, color: WHITE });
    card(s, 516, 150, 250, 470); ill(s, 'balance_scale', 531, 275, 220);
    card(s, 786, 150, 438, 470);
    await ic(s, 'CircleX', 814, 182, 48, PINK, INK); T(s, 'Вред', 876, 182, 300, 48, { font: FX, size: 24, valign: 'middle' });
    await rows(s, [{ i: 'TriangleAlert', t: 'Вред от обследований' }, { i: 'Layers', t: 'Гипердиагностика' }, { i: 'Timer', t: 'Тревожное ожидание результатов' }, { i: 'Coins', t: 'Потраченные деньги' }], 810, 252, 390, 78, 10, { fill: BG, size: 14, icbg: PINK, icfg: INK });
  }
  // 39
  {
    const s = slide(C, 'Баланс вреда и пользы', 39);
    card(s, 56, 150, 760, 330, BLUE);
    T(s, 'Польза должна превышать вред', 96, 150, 680, 330, { font: FNX, size: 34, color: WHITE, valign: 'middle', ls: 1.15 });
    card(s, 836, 150, 388, 330); ill(s, 'balance_scale', 900, 185, 260);
    await note(s, 'Никакое исследование не стоит делать просто так', 504, 'lime', 'Ban');
  }
  divider(40, 'История из жизни', 'speech_balloon');
  // 41
  {
    const s = slide(C, 'Несколько популярных примеров того, что НЕ является скринингом', 41);
    const it = [['Сдать анализ на кучу онкомаркеров', 'TestTube'], ['МРТ всего тела', 'Scan'], ['УЗИ всего тела', 'Scan'], ['Флюорография для выявления рака легкого', 'Scan'], ['«Генетические тесты»', 'Dna'], ['Анализы крови, которые «ищут все виды рака сразу»', 'Droplet']];
    for (let i = 0; i < 6; i++) {
      const x = 56 + (i % 3) * 396, y = 186 + Math.floor(i / 3) * 216; card(s, x, y, 376, 196);
      await ic(s, it[i][1], x + 26, y + 26, 52, PINK, INK);
      s.addImage({ data: await icon('X', RED), x: p(x + 318), y: p(y + 26), w: p(30), h: p(30) });
      T(s, it[i][0], x + 26, y + 96, 320, 84, { font: FX, size: 17, valign: 'top' });
    }
  }
  // 42
  {
    const s = slide(C, 'Анализ крови на «все виды рака сразу»?', 42);
    card(s, 56, 150, 400, 332, BLUE);
    ill(s, 'test_tube', 316, 166, 120);
    T(s, 'NHS-Galleri', 88, 290, 340, 60, { font: FNX, size: 28, color: LIME });
    T(s, 'Великобритания, более 140 000 человек', 88, 360, 330, 70, { font: FS, size: 16, color: WHITE });
    await rows(s, [{ i: 'CircleX', t: 'Главная цель не достигнута: запущенных стадий (III–IV) не стало меньше' }, { i: 'Percent', t: 'Положительный результат подтверждается раком примерно в половине случаев' }, { i: 'CircleHelp', t: 'Данных о снижении смертности нет' }], 476, 150, 748, 100, 16, { size: 15 });
    await note(s, 'Пока это эксперимент, а не скрининг', 506, 'pink', 'FlaskConical');
    // плашка-вывод уже, справа: сдвиг на ширину правой колонки
  }
  // 43
  {
    const s = slide(C, 'Примеры коммерческих чекапов', 43);
    card(s, 56, 140, 420, 520); { const h = 488, w = h * 665 / 870; s.addImage({ path: path.join(D, 'src/image2.png'), x: p(56 + (420 - w) / 2), y: p(156), w: p(w), h: p(h) }); }
    card(s, 496, 140, 728, 520); { const w = 688, h = w * 828 / 1040; s.addImage({ path: path.join(D, 'src/image3.png'), x: p(516), y: p(140 + (520 - h) / 2), w: p(w), h: p(h) }); }
  }
  divider(44, 'А если рак был у родственников?', 'dna');
  // 45
  {
    const s = slide(C, 'Когда стоит заподозрить наследственный рак', 45);
    await rows(s, [{ i: 'Hourglass', t: 'Рак у близкого родственника в молодом возрасте (до 50 лет)' }, { i: 'Users', t: 'Несколько родственников с раком по одной линии' },
      { i: 'Ribbon', t: 'Рак яичников, поджелудочной железы, рак грудной железы у мужчины или метастатический рак предстательной железы у кого-то в семье' },
      { i: 'Layers', t: 'Несколько разных опухолей у одного человека' }, { i: 'Dna', t: 'У родственника нашли мутацию (например, BRCA1/2 или синдром Линча)' }], 56, 150, 900, 86, 10, { size: 14.5 });
    card(s, 976, 150, 248, 470, BLUE); ill(s, 'dna', 1000, 290, 200);
  }
  // 46
  {
    const s = slide(C, 'Что делать?', 46);
    const it = [['Stethoscope', 'Начать с консультации онколога или врача-генетика: он решит, нужен ли тест и какой', BLUE], ['TriangleAlert', 'Тест «по слюне» из интернета ≠ медицинское генетическое исследование. Он проверяет лишь часть вариантов генов, и «чистый» результат не означает, что мутации нет', WHITE], ['CalendarCheck', 'Если мутацию нашли – обследования начинают раньше и проводят чаще', WHITE]];
    for (let i = 0; i < 3; i++) {
      const x = 56 + i * 396; card(s, x, 150, 376, 440, it[i][2]);
      T(s, String(i + 1), x + 300, 172, 50, 50, { font: FN, bold: true, size: 30, color: it[i][2] === BLUE ? LIME : PALE, align: 'right' });
      await ic(s, it[i][0], x + 28, 178, 56, it[i][2] === BLUE ? WHITE : PALE, BLUE);
      T(s, it[i][1], x + 28, 262, 320, 310, { font: FS, size: 16, color: it[i][2] === BLUE ? WHITE : INK });
    }
  }
  // 47
  {
    const s = slide(C, 'Повышенный риск – другой план', 47);
    const head = { fontFace: FS, fontSize: 11, color: BLUE, charSpacing: 2, fill: { color: WHITE } };
    const cell = (t, b) => ({ text: t, options: { fontFace: b ? FX : F, fontSize: 14, color: INK, fill: { color: WHITE }, valign: 'middle' } });
    s.addTable([
      [{ text: 'СИТУАЦИЯ', options: head }, { text: 'ЧТО МЕНЯЕТСЯ', options: head }],
      [cell('Рак толстой кишки у родителя, брата, сестры или ребёнка', true), cell('Колоноскопия с 40 лет или на 10 лет раньше возраста, в котором заболел родственник')],
      [cell('Мутация BRCA1/2', true), cell('МРТ молочных желёз ежегодно с 25 лет, с 30 лет – МРТ + маммография. Обсудить профилактические операции')],
      [cell('Синдром Линча', true), cell('Колоноскопия каждые 1–2 года с 20–25 лет')],
    ], { x: p(56), y: p(150), w: p(1168), colW: [p(420), p(748)], rowH: [p(50), p(110), p(110), p(90)], margin: [p(10), p(24), p(10), p(24)], border: { type: 'solid', color: LINE, pt: 1 } });
    ill(s, 'clipboard', 1100, 540, 110);
  }
  // 48
  {
    const s = slide(C, 'Тревожные симптомы', 48);
    const it = [['Необъяснимое похудение', 'Scale'], ['Кровь в стуле, моче или мокроте', 'Droplet'], ['Кровянистые выделения после менопаузы или между менструациями', 'Droplet'], ['Новое уплотнение – в молочной железе или в другом месте', 'Search'],
      ['Кашель или осиплость дольше 3 недель', 'Wind'], ['Затруднённое глотание', 'CircleAlert'], ['Родинка изменила форму, цвет или размер, кровоточит', 'Eye'], ['Стойкое изменение стула', 'Repeat'], ['Незаживающая язва', 'Bandage']];
    for (let i = 0; i < 9; i++) {
      const x = 56 + (i % 3) * 396, y = 150 + Math.floor(i / 3) * 160; card(s, x, y, 376, 144);
      await ic(s, it[i][1], x + 22, y + 22, 44, PINK, INK);
      T(s, it[i][0], x + 22, y + 76, 336, 60, { font: FS, size: 14 });
    }
  }
  // 49
  {
    const s = slide(C, 'Скрининг – для тех, кого ничего не беспокоит', 49);
    card(s, 56, 150, 900, 300, BLUE);
    T(s, 'Если симптом есть – идём к врачу сейчас, а не ждём планового обследования', 96, 150, 820, 300, { font: FNX, size: 30, color: WHITE, valign: 'middle', ls: 1.15 });
    card(s, 976, 150, 248, 300); ill(s, 'stethoscope', 1000, 200, 200);
    await note(s, 'Чаще всего причина окажется не в раке. Но разобраться должен врач', 474, 'pale', 'Info');
  }
  // 50
  {
    const s = slide(C, 'План обследований', 50);
    const head = (t) => ({ text: t, options: { fontFace: FS, fontSize: 11, color: WHITE, charSpacing: 2, fill: { color: BLUE } } });
    const c = (t, o = {}) => ({ text: t, options: { fontFace: o.f || F, fontSize: 13, color: o.c || INK, fill: { color: o.bg || WHITE }, valign: 'middle' } });
    const R = [['21–29', 'Женщины', 'Pap-тест', '1 раз в 3 года'], ['30–65', 'Женщины', 'Тест на ВПЧ (или Pap-тест + ВПЧ)', '1 раз в 5 лет'], ['40–74', 'Женщины', 'Маммография', '1 раз в 2 года'],
      ['45–75', 'Все', 'Анализ кала на скрытую кровь или колоноскопия', '1 раз в год или 1 раз в 10 лет'], ['50–80', 'Курящие и бросившие, от 20 пачко-лет', 'Низкодозовая КТ легких', '1 раз в год'], ['55–69', 'Мужчины', 'ПСА – после разговора с врачом', 'По решению врача']];
    s.addTable([[head('ВОЗРАСТ'), head('КОМУ'), head('ЧТО'), head('КАК ЧАСТО')], ...R.map((r, i) => [c(r[0], { f: FN, c: BLUE, bg: i % 2 ? BG : WHITE }), c(r[1], { bg: i % 2 ? BG : WHITE }), c(r[2], { f: FS, bg: i % 2 ? BG : WHITE }), c(r[3], { bg: i % 2 ? BG : WHITE })])],
      { x: p(56), y: p(146), w: p(1168), colW: [p(150), p(330), p(420), p(268)], rowH: [p(46), ...R.map(() => p(72))], margin: [p(6), p(20), p(6), p(20)], border: { type: 'solid', color: LINE, pt: 1 } });
  }
  // 51
  {
    const s = slide(C, 'Что ещё важно', 51);
    const it = [['Dna', 'Рак у близких родственников – обсудить с врачом более ранний старт обследований и консультацию генетика'], ['TriangleAlert', 'Тревожные симптомы – к врачу сразу, не дожидаясь скрининга'],
      ['ShieldCheck', 'Профилактика: не курить, ограничить алкоголь, двигаться, следить за весом, прививки от ВПЧ и гепатита В'], ['UserRound', 'После 75 лет решение о продолжении скрининга принимается индивидуально']];
    for (let i = 0; i < 4; i++) {
      const x = 56 + (i % 2) * 594, y = 150 + Math.floor(i / 2) * 236; card(s, x, y, 574, 216, i === 2 ? BLUE : WHITE);
      await ic(s, it[i][0], x + 28, y + 28, 52, i === 2 ? WHITE : PALE, BLUE);
      T(s, it[i][1], x + 28, y + 100, 510, 100, { font: FS, size: 16, color: i === 2 ? WHITE : INK });
    }
  }
  // 52
  {
    const s = slide(C, 'Как лечат рак', 52);
    await rows(s, [{ i: 'Hospital', t: 'Операция, лучевая терапия и системное лечение остаются важнейшими методами' }, { i: 'Pill', t: 'Системное лечение теперь включает разные классы препаратов' }, { i: 'Crosshair', t: 'Выбор зависит от заболевания, стадии и биомаркеров' }], 56, 150, 880, 120, 18, { size: 17 });
    card(s, 956, 150, 268, 396, BLUE); ill(s, 'pill', 990, 270, 200);
  }
  // 53
  {
    const s = slide(C, 'Хирургия, облучение и лекарственная терапия', 53);
    card(s, 56, 150, 440, 400);
    T(s, 'ЛОКАЛЬНОЕ ЛЕЧЕНИЕ', 84, 176, 380, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    await rows(s, [{ i: 'Hospital', t: 'Операция' }, { i: 'Radiation', t: 'Лучевая терапия' }], 80, 210, 392, 76, 12, { fill: BG, size: 16 });
    card(s, 516, 150, 708, 400, BLUE);
    T(s, 'СИСТЕМНОЕ ЛЕЧЕНИЕ', 544, 176, 380, 20, { font: FS, size: 10, color: LIME, cs: 3 });
    const it = [['Pill', 'Химиотерапия'], ['Pill', 'Гормонотерапия и другие препараты'], ['Crosshair', 'Таргетная терапия'], ['ShieldCheck', 'Иммунотерапия']];
    for (let i = 0; i < 4; i++) {
      const x = 540 + (i % 2) * 336, y = 210 + Math.floor(i / 2) * 150; card(s, x, y, 324, 136);
      await ic(s, it[i][0], x + 18, y + 18, 40); T(s, it[i][1], x + 18, y + 66, 290, 60, { font: FX, size: 15 });
    }
    await note(s, 'Во многих ситуациях методы сочетают', 572, 'lime', 'Layers');
  }
  // шаги 1-2-3 (54, 55, 57, 58)
  async function steps(n, title, st, ics, foot, art) {
    const s = slide(C, title, n);
    for (let i = 0; i < 3; i++) {
      const x = 56 + i * 330; card(s, x, 150, 300, 230, i === 2 ? BLUE : WHITE);
      T(s, String(i + 1), x + 26, 170, 60, 50, { font: FN, bold: true, size: 30, color: i === 2 ? LIME : BLUE });
      await ic(s, ics[i], x + 226, 172, 48, i === 2 ? WHITE : PALE, BLUE);
      T(s, st[i], x + 26, 260, 250, 100, { font: FX, size: 20, color: i === 2 ? WHITE : INK, valign: 'bottom' });
      if (i < 2) s.addImage({ data: await icon('ArrowRight', BLUE), x: p(x + 302), y: p(250), w: p(26), h: p(26) });
    }
    card(s, 1046, 150, 178, 230, LIME); ill(s, art, 1060, 190, 150);
    await rows(s, foot.map((t) => ({ i: 'Info', t })), 56, 404, 1168, 76, 12, { size: 15 });
  }
  await steps(54, 'Таргетная терапия', ['Изменение в опухоли', 'Подбор мишени', 'Препарат'], ['Microscope', 'Crosshair', 'Pill'], ['Воздействует на конкретные молекулярные механизмы опухоли', 'Для части лекарств важно наличие определённого биомаркера'], 'bullseye');
  await steps(55, 'Иммунотерапия', ['Т-клетка', 'Блокада «тормоза»', 'Атака опухоли'], ['ShieldCheck', 'Ban', 'Zap'], ['Помогает иммунной системе распознавать и атаковать опухоль', 'Ингибиторы PD-1 / PD-L1 снимают тормозящие сигналы'], 'shield');
  // 56
  {
    const s = slide(C, 'Почему иммунотерапия помогает не всем?', 56);
    await rows(s, [{ i: 'Microscope', t: 'Опухоли различаются по иммунологической среде' }, { i: 'Crosshair', t: 'Некоторые биомаркеры позволяют лучше отбирать пациентов' }, { i: 'TriangleAlert', t: 'Возможны иммунные нежелательные явления' }], 56, 150, 880, 100, 16, { size: 17 });
    card(s, 956, 150, 268, 332); ill(s, 'thinking_face', 990, 216, 200);
    await note(s, 'Это не «укрепление иммунитета»', 506, 'pink', 'CircleX');
  }
  await steps(57, 'Антитело-лекарственные конъюгаты (ADC)', ['Антитело', 'Мишень опухоли', 'Доставка препарата'], ['ShieldCheck', 'Crosshair', 'Package'], ['Антитело связывается с мишенью на опухолевой клетке', 'К антителу присоединено цитотоксическое вещество'], 'bullseye');
  await steps(58, 'CAR-T: модифицированные иммунные клетки', ['Т-клетки', 'Модификация', 'Возврат пациенту'], ['Users', 'Dna', 'Undo2'], ['Т-клетки модифицируют для распознавания опухолевой мишени', 'CAR-T применяется при ряде B-клеточных лимфом и лейкозов'], 'dna');
  // 59
  {
    const s = slide(C, 'Персонализированные вакцины против рака', 59);
    await rows(s, [{ i: 'Microscope', t: 'По опухоли определяют потенциальные антигены' }, { i: 'Crosshair', t: 'Вакцина должна направить иммунный ответ на опухолевые клетки' }], 56, 150, 620, 120, 16, { size: 16 });
    card(s, 696, 150, 528, 256, BLUE);
    T(s, 'INTerpath-001', 728, 180, 460, 50, { font: FNX, size: 24, color: LIME });
    T(s, 'III фаза при меланоме: вакцина + пембролизумаб после удаления опухоли', 728, 250, 340, 130, { font: FS, size: 17, color: WHITE });
    ill(s, 'syringe', 1080, 270, 120);
    await note(s, 'Данные об общей выживаемости ещё не зрелые', 430, 'pale', 'Hourglass');
  }
  // 60
  {
    const s = slide(C, 'Профилактические и лечебные вакцины', 60);
    for (const [x, fill, t, its, art] of [[56, BLUE, 'Профилактические', ['ВПЧ, гепатит B', 'Предотвращают инфекцию и связанные с ней опухоли'], 'shield'], [650, WHITE, 'Лечебные', ['Направлены против существующей опухоли', 'Исследуются для конкретных заболеваний и ситуаций'], 'microscope']]) {
      card(s, x, 150, 574, 470, fill);
      ill(s, art, x + 440, 166, 110);
      T(s, t, x + 32, 186, 400, 44, { font: FX, size: 24, color: fill === BLUE ? WHITE : INK });
      await rows(s, its.map((q, i) => ({ i: i ? 'ShieldCheck' : 'Syringe', t: q })), x + 24, 300, 526, 110, 16, { fill: fill === BLUE ? WHITE : BG, size: 16 });
    }
  }
  // 61
  {
    const s = slide(C, 'Жидкостная биопсия и ctDNA', 61);
    card(s, 56, 140, 1168, 84, BLUE);
    await ic(s, 'Droplet', 76, 162, 40, WHITE, BLUE);
    T(s, 'Опухолевую ДНК можно находить в крови', 132, 140, 1000, 84, { font: FX, size: 20, color: WHITE, valign: 'middle' });
    T(s, 'ВОЗМОЖНЫЕ ПРИМЕНЕНИЯ', 56, 248, 500, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    const it = [['Dna', 'Молекулярный профиль'], ['Activity', 'Мониторинг'], ['Search', 'Минимальная остаточная болезнь']];
    for (let i = 0; i < 3; i++) { const x = 56 + i * 250; card(s, x, 278, 234, 190); await ic(s, it[i][0], x + 22, 300, 48); T(s, it[i][1], x + 22, 366, 200, 90, { font: FX, size: 16 }); }
    T(s, 'ЧТО ВАЖНО', 816, 248, 400, 20, { font: FS, size: 10, color: 'C2389F', cs: 3 });
    card(s, 816, 278, 408, 190, PINK);
    await ic(s, 'TriangleAlert', 838, 300, 48, WHITE, INK);
    T(s, 'Не все назначения на основе ctDNA уже улучшают исходы', 838, 366, 360, 90, { font: FX, size: 16 });
    ill(s, 'test_tube', 1090, 500, 120);
  }
  // 62
  {
    const s = slide(C, 'Оптимальный план', 62);
    const it = [['ShieldCheck', 'Снизить модифицируемые факторы риска'], ['CalendarCheck', 'Определить подходящие по возрасту скрининговые исследования'], ['Dna', 'Уточнить семейную историю и специальные факторы риска'], ['Stethoscope', 'Обращаться к врачу при новых симптомах']];
    for (let i = 0; i < 4; i++) {
      const x = 56 + i * 296; card(s, x, 150, 276, 330, i === 3 ? BLUE : WHITE);
      T(s, String(i + 1).padStart(2, '0'), x + 24, 172, 100, 40, { font: FN, bold: true, size: 24, color: i === 3 ? LIME : BLUE });
      await ic(s, it[i][0], x + 200, 170, 52, i === 3 ? WHITE : PALE, BLUE);
      T(s, it[i][1], x + 24, 280, 230, 180, { font: FX, size: 18, color: i === 3 ? WHITE : INK, valign: 'bottom' });
    }
    card(s, 56, 504, 1168, 116, LIME); ill(s, 'compass', 584, 508, 108);
  }
  divider(63, 'Как в этом всём разобраться?', 'compass');
  // 64
  {
    const s = slide(C, 'Тест SCREEN фонда «Не напрасно»', 64);
    T(s, 'Персональные рекомендации по профилактике и ранней диагностике рака', 56, 126, 1000, 30, { font: FM, size: 16, color: MUT });
    const st = ['Пройдите тест', 'Получите рекомендации и график обследований', 'Обратитесь к эксперту, если остались вопросы'];
    const ics = ['Smartphone', 'CalendarCheck', 'MessageCircle'];
    for (let i = 0; i < 3; i++) {
      const x = 56 + i * 330; card(s, x, 176, 300, 300, i === 0 ? BLUE : WHITE);
      T(s, String(i + 1), x + 26, 198, 60, 50, { font: FN, bold: true, size: 30, color: i === 0 ? LIME : BLUE });
      await ic(s, ics[i], x + 226, 200, 48, i === 0 ? WHITE : PALE, BLUE);
      T(s, st[i], x + 26, 300, 250, 150, { font: FX, size: 19, color: i === 0 ? WHITE : INK, valign: 'bottom' });
      if (i < 2) s.addImage({ data: await icon('ArrowRight', BLUE), x: p(x + 302), y: p(312), w: p(26), h: p(26) });
    }
    card(s, 1046, 176, 178, 300, LIME); ill(s, 'mobile_phone', 1060, 250, 150);
    await note(s, 'Тест учитывает возраст и факторы риска, в том числе наследственность', 500, 'pale', 'Dna');
  }
  // 65
  {
    const s = slide(C, 'Пройдите тест SCREEN', 65);
    card(s, 56, 150, 760, 470, BLUE);
    T(s, 'Получите рекомендации и график обследований', 96, 190, 680, 140, { font: FNX, size: 30, color: WHITE, ls: 1.15 });
    T(s, 'nenaprasno.ru/screen', 96, 380, 680, 50, { font: FX, size: 24, color: LIME });
    await ic(s, 'Smartphone', 96, 500, 52, WHITE, BLUE);
    T(s, 'Наведите камеру телефона на QR-код', 164, 500, 400, 52, { font: FS, size: 16, color: PALE, valign: 'middle' });
    card(s, 836, 150, 388, 470);
    s.addImage({ path: path.join(D, 'src/image4.png'), x: p(870), y: p(205), w: p(320), h: p(320) });
  }
  await plan(66);
  divider(67, 'Скрининг спасает жизни', 'red_heart');
  // 68
  {
    const s = slide(K, null, 68);
    T(s, 'Спасибо за внимание!', 56, 130, 720, 150, { font: FNX, size: 40, color: WHITE });
    T(s, 'Ваши вопросы', 56, 310, 600, 50, { font: FX, size: 26, color: LIME });
    s.addImage({ path: path.join(D, 'polina-sq.jpg'), x: p(56), y: p(420), w: p(110), h: p(110), rounding: true });
    T(s, 'Шило Полина Сергеевна', 190, 424, 500, 34, { font: FX, size: 17, color: WHITE });
    T(s, '@doc_shilo', 190, 464, 500, 28, { font: FS, size: 15, color: PALE });
    T(s, 'doc-shilo.ru', 190, 496, 500, 28, { font: FS, size: 15, color: PALE });
    card(s, 860, 150, 364, 364, WHITE, { shadow: false });
    s.addImage({ path: path.join(D, 'src/image5.png'), x: p(892), y: p(182), w: p(300), h: p(300) });
  }
  await pres.writeFile({ fileName: OUT });
  console.log('ok', OUT, pres.slides.length);
})();
