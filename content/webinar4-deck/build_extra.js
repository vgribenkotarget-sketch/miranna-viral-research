// Дополнительные слайды к деке вебинара 04 (8 шт.) — та же система, что build.js; текст спикера из extra/source-extra.pptx без изменений.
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
const NOTES = JSON.parse(fs.readFileSync(path.join(D, 'extra', 'notes.json'), 'utf8'));
const OUT = process.argv[2] || path.join(D, 'extra', 'miranna-skrining-shilo-dop-slaidy.pptx');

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
  let size = o.size || 13.5; const ls = o.ls || 1.12; const min = o.min || 12;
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


// ---------- сетка (design-pack: единая рабочая область, отступы кратны 8, один кегль в сетке) ----------
const X0 = 56, CW = 1168, TOP = 150, BOT = 640, G = 20, NOTE_Y = 568, MAINB = 548;
// общий кегль для набора текстов: самый крупный, при котором влезают все
function fitSize(texts, face, size, w, h, min = 12, ls = 1.12) {
  for (let s = size; s >= min; s -= 0.5) if (texts.every((t) => { const m = measure(t, face, s, w, ls); return m.h <= h && m.fitsWords; })) return s;
  return min;
}
const colX = (n, i, x = X0, w = CW, g = G) => x + i * ((w - g * (n - 1)) / n + g);
const colW = (n, w = CW, g = G) => (w - g * (n - 1)) / n;

// плашка-вывод внизу
async function note(s, text, v = 'lime', iconName = 'Check', y = NOTE_Y) {
  const fill = { lime: LIME, blue: BLUE, pink: PINK, ink: INK, pale: PALE }[v]; const dark = v === 'blue' || v === 'ink';
  card(s, X0, y, CW, 72, fill);
  await ic(s, iconName, X0 + 16, y + 14, 44, dark ? WHITE : INK, dark ? BLUE : (v === 'lime' ? LIME : v === 'pink' ? PINK : PALE));
  T(s, text, X0 + 80, y, CW - 104, 72, { font: FX, size: 17, color: dark ? WHITE : INK, valign: 'middle' });
}
// строки «иконка слева + текст», делят высоту h поровну, общий кегль
async function rows(s, items, x, y, w, h, o = {}) {
  const n = items.length, g = o.gap ?? 16, rh = (h - g * (n - 1)) / n, tw = w - 104;
  const runs = items.map((it) => (it.b ? [{ text: it.b, options: { fontFace: FX } }, { text: it.t }] : it.t));
  const size = fitSize(runs, items.some((i) => i.b) ? FX : (o.font || F), o.size || 17, tw, rh - 24, 13);
  for (let i = 0; i < n; i++) {
    const yy = y + i * (rh + g);
    card(s, x, yy, w, rh, o.fill || WHITE);
    await ic(s, items[i].i, x + 20, yy + (rh - 48) / 2, 48, o.icbg || PALE, o.icfg || BLUE);
    T(s, runs[i], x + 84, yy, tw, rh, { valign: 'middle', size, font: o.font || F, color: o.color || INK });
  }
}
// плитки: иконка сверху, текст под ней (одна линия верха у всех), общий кегль
async function tiles(s, items, cols, x, y, w, h, o = {}) {
  const n = items.length, rowsN = Math.ceil(n / cols), g = o.gap ?? G;
  const tw = colW(cols, w, g), th = (h - g * (rowsN - 1)) / rowsN;
  const size = o.row ? fitSize(items.map((i) => i.t), o.font || FX, o.size || 20, tw - 104, th - 24, 13) : fitSize(items.map((i) => i.t), o.font || FX, o.size || 20, tw - 48, th - 112, 13);
  for (let i = 0; i < n; i++) {
    const it = items[i]; const xx = colX(cols, i % cols, x, w, g), yy = y + Math.floor(i / cols) * (th + g);
    const fill = it.fill || o.fill || WHITE, dark = fill === BLUE || fill === INK;
    card(s, xx, yy, tw, th, fill);
    if (it.art) { ill(s, it.art, xx + (tw - Math.min(tw, th) * 0.7) / 2, yy + (th - Math.min(tw, th) * 0.7) / 2, Math.min(tw, th) * 0.7); continue; }
    if (o.row) { await ic(s, it.i, xx + 20, yy + (th - 48) / 2, 48, dark ? WHITE : (o.icbg || PALE), dark ? BLUE : (o.icfg || BLUE)); T(s, it.t, xx + 84, yy, tw - 104, th, { font: o.font || FX, size, color: dark ? WHITE : INK, valign: 'middle' }); continue; }
    await ic(s, it.i, xx + 24, yy + 24, 52, dark ? WHITE : (o.icbg || PALE), dark ? BLUE : (o.icfg || BLUE));
    if (it.n) T(s, it.n, xx + tw - 104, yy + 24, 80, 52, { font: FN, bold: true, size: 26, color: dark ? LIME : PALE, align: 'right', valign: 'middle' });
    if (o.x) s.addImage({ data: await icon('X', RED), x: p(xx + tw - 60), y: p(yy + 34), w: p(32), h: p(32) });
    T(s, it.t, xx + 24, yy + 96, tw - 48, th - 120, { font: o.font || FX, size, color: dark ? WHITE : INK, valign: o.vb ? 'bottom' : 'top' });
  }
}
// метрика: число + подпись, блок по центру карточки
function metric(s, num, label, x, y, w, h, v = 'white', o = {}) {
  const fill = { white: WHITE, blue: BLUE, lime: LIME, pale: PALE }[v];
  card(s, x, y, w, h, fill);
  const nc = v === 'blue' ? LIME : v === 'lime' ? INK : BLUE, tc = v === 'blue' ? WHITE : INK;
  const ns = fitSize([num], FN, o.ns || 54, w - 64, 999, 24, 1.0);
  const nh = ns / 0.75 * 1.25;
  const ls = label ? fitSize([label], FS, o.ls || 20, w - 64, h - nh - 80, 13) : 0;
  const lh = label ? measure(label, FS, ls, w - 64, 1.12).h : 0;
  const top = y + (h - nh - (label ? 16 + lh : 0)) / 2;
  T(s, num, x + 32, top, w - 64, nh, { font: FN, bold: true, size: ns, color: nc, valign: 'middle', ls: 1.0 });
  if (label) T(s, label, x + 32, top + nh + 16, w - 64, lh + 8, { font: FS, size: ls, color: tc });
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
  const cols = 3, rowsN = 4, w = colW(cols), h = (BOT - TOP - G * (rowsN - 1)) / rowsN;
  const size = fitSize(PLAN.map((q) => q[0]), FS, 16, w - 104, h - 24, 13);
  for (let i = 0; i < 12; i++) {
    const x = colX(cols, i % cols), y = TOP + Math.floor(i / cols) * (h + G);
    if (i === 11) { card(s, x, y, w, h, LIME); ill(s, 'clipboard', x + (w - 84) / 2, y + (h - 84) / 2, 84); continue; }
    card(s, x, y, w, h);
    await ic(s, PLAN[i][1], x + 20, y + (h - 48) / 2, 48);
    T(s, PLAN[i][0], x + 84, y, w - 104, h, { font: FS, size, valign: 'middle' });
  }
}

// естественная история: hl = 'all' | индекс выделенного этапа (0..3), cap — подпись (у всех слайдов карточка одной высоты)
async function history(n, hl, cap) {
  const s = slide(C, 'Естественная история течения заболевания', n);
  card(s, X0, TOP, CW, MAINB - TOP);
  const L = 88, R = 1192, DV = 640, Y = 300;
  const xs = [176, 376, 552, 744, 1008];
  const lab = ['Факторы риска', 'Предопухолевые изменения (предрак)', 'Появление опухоли', 'Появление симптомов', 'Рост опухоли, метастазирование'];
  const lsz = fitSize(lab, FS, 14, 168, 88, 12);
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(L), y: p(Y - 6), w: p(DV - L - 8), h: p(12), rectRadius: p(6), fill: { color: PALE }, line: { type: 'none' } });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: p(DV + 8), y: p(Y - 6), w: p(R - DV - 40), h: p(12), rectRadius: p(6), fill: { color: PINK }, line: { type: 'none' } });
  s.addShape(pres.shapes.LINE, { x: p(R - 40), y: p(Y), w: p(36), h: 0, line: { color: INK, width: 2, endArrowType: 'triangle' } });
  s.addShape(pres.shapes.LINE, { x: p(DV), y: p(TOP + 24), w: 0, h: p(MAINB - TOP - 48), line: { color: MUT, width: 1.25, dashType: 'dash' } });
  for (let i = 0; i < 5; i++) {
    s.addShape(pres.shapes.OVAL, { x: p(xs[i] - 11), y: p(Y - 11), w: p(22), h: p(22), fill: { color: i < 3 ? BLUE : INK }, line: { color: WHITE, width: 3 } });
    T(s, lab[i], xs[i] - 84, 180, 168, 96, { font: FS, size: lsz, align: 'center', valign: 'bottom' });
  }
  T(s, 'Нет симптомов', L, 320, 300, 28, { font: FX, size: 14, color: BLUE });
  T(s, 'Есть симптомы', DV + 24, 320, 300, 28, { font: FX, size: 14, color: 'C2389F' });
  const bw = (DV - L - 24 - G) / 2;
  const st = [['Первичная профилактика', L, 'ShieldCheck'], ['Скрининг', L + bw + G, 'Search'], ['Ранняя диагностика', DV + 24, 'Stethoscope'], ['Поздняя диагностика', DV + 24 + bw + G, 'Hospital']];
  for (let i = 0; i < 4; i++) {
    const on = hl === 'all' || hl === i; const [t, x, icn] = st[i];
    const fill = on ? (i < 2 ? BLUE : (i === 2 ? PINK : INK)) : BG;
    card(s, x, 368, bw, 152, fill, { shadow: false });
    await ic(s, icn, x + 20, 388, 44, on ? WHITE : LINE, on ? (i === 2 ? 'C2389F' : (i < 2 ? BLUE : INK)) : MUT);
    T(s, t, x + 20, 448, bw - 40, 60, { font: FX, size: 17, color: on ? (i === 2 ? INK : WHITE) : MUT, valign: 'bottom' });
  }
  if (cap) await note(s, cap, hl === 2 ? 'pink' : 'blue', hl === 0 ? 'ShieldCheck' : hl === 1 ? 'Search' : 'Stethoscope');
}

// вопрос залу (синий слайд)
function question(n, text) {
  const s = slide(B, null, n);
  T(s, text, 80, 170, 760, 380, { font: FNX, size: 30, color: WHITE, valign: 'middle', ls: 1.15 });
  s.addShape(pres.shapes.OVAL, { x: p(880), y: p(190), w: p(340), h: p(340), fill: { color: '5A82EE' }, line: { type: 'none' } });
  ill(s, 'red_question_mark', 940, 250, 220);
}
// разделитель (синий слайд с 3D-иллюстрацией)
function divider(n, text, art) {
  const s = slide(B, null, n);
  s.addText(text, { placeholder: 'title' });
  s.addShape(pres.shapes.OVAL, { x: p(840), y: p(170), w: p(380), h: p(380), fill: { color: '5A82EE' }, line: { type: 'none' } });
  ill(s, art, 905, 235, 250);
}
// скрининг: возраст + кому | метод + частота (+ доп. плашка) ; диспансеризация внизу
async function screenCard(n, title, o) {
  const s = slide(C, title, n);
  const lw = 400;
  card(s, X0, TOP, lw, MAINB - TOP, BLUE);
  T(s, o.age, X0 + 32, TOP + 32, lw - 64, 64, { font: FN, bold: true, size: 34, color: LIME, valign: 'middle', ls: 1.0 });
  if (o.who) T(s, o.who, X0 + 32, TOP + 112, lw - 64, 90, { font: FS, size: 20, color: WHITE });
  if (o.art) ill(s, o.art, X0 + lw - 32 - 150, MAINB - 32 - 150, 150);
  const rx = X0 + lw + G, rw = CW - lw - G;
  card(s, rx, TOP, rw, MAINB - TOP);
  await ic(s, o.icon, rx + 32, TOP + 32, 56);
  T(s, o.what, rx + 32, TOP + 104, rw - 64, 96, { font: FX, size: 26 });
  const plates = [[o.freq, 'Repeat'], ...(o.extra ? [[o.extra, 'Info']] : [])];
  const ph = 88, py0 = MAINB - 32 - plates.length * ph - (plates.length - 1) * 16;
  for (let i = 0; i < plates.length; i++) {
    const yy = py0 + i * (ph + 16);
    card(s, rx + 32, yy, rw - 64, ph, PALE, { shadow: false });
    await ic(s, plates[i][1], rx + 52, yy + 20, 48, WHITE, BLUE);
    T(s, plates[i][0], rx + 116, yy, rw - 172, ph, { font: FS, size: 18, valign: 'middle' });
  }
  await note(s, o.disp, 'pale', 'Hospital');
}
// большая цифра эффекта
async function effect(n, title, num, label, foot, art) {
  const s = slide(C, title, n);
  const lw = 760;
  card(s, X0, TOP, lw, MAINB - TOP, BLUE);
  T(s, num, X0 + 40, TOP + 80, lw - 80, 120, { font: FN, bold: true, size: 64, color: LIME, valign: 'bottom', ls: 1.0 });
  T(s, label, X0 + 40, TOP + 224, lw - 80, 120, { font: FS, size: 24, color: WHITE });
  card(s, X0 + lw + G, TOP, CW - lw - G, MAINB - TOP);
  ill(s, art, X0 + lw + G + (CW - lw - G - 260) / 2, TOP + (MAINB - TOP - 260) / 2, 260);
  await note(s, foot, 'pale', 'Info');
}
// одна мысль крупно
function statement(n, title, text, art) {
  const s = slide(C, title, n);
  card(s, X0, TOP, CW, BOT - TOP);
  ill(s, art, X0 + CW - 48 - 300, TOP + (BOT - TOP - 300) / 2, 300);
  T(s, text, X0 + 56, TOP, CW - 56 - 400, BOT - TOP, { font: FX, size: 32, valign: 'middle', ls: 1.18 });
}
// шаги 1-2-3 + пояснения
async function steps(n, title, st, ics, foot, art) {
  const s = slide(C, title, n);
  const w = 300, h = 270;
  for (let i = 0; i < 3; i++) {
    const x = X0 + i * (w + 30), dark = i === 2; card(s, x, TOP, w, h, dark ? BLUE : WHITE);
    T(s, String(i + 1), x + 28, TOP + 28, 60, 56, { font: FN, bold: true, size: 32, color: dark ? LIME : BLUE, valign: 'middle' });
    await ic(s, ics[i], x + w - 28 - 52, TOP + 28, 52, dark ? WHITE : PALE, BLUE);
    T(s, st[i], x + 28, TOP + 120, w - 56, h - 148, { font: FX, size: 22, color: dark ? WHITE : INK, valign: 'bottom' });
    if (i < 2) s.addImage({ data: await icon('ArrowRight', BLUE), x: p(x + w + 2), y: p(TOP + h / 2 - 13), w: p(26), h: p(26) });
  }
  const ax = X0 + 3 * (w + 30) - 10, aw = X0 + CW - ax; card(s, ax, TOP, aw, h, LIME); ill(s, art, ax + (aw - 150) / 2, TOP + (h - 150) / 2, 150);
  await rows(s, foot.map((t) => ({ i: 'Info', t })), X0, TOP + h + G, CW, BOT - TOP - h - G, { size: 18 });
}


// ---------- дополнительные слайды ----------
const CB = 508, NY = 524, SY = 612;
function sources(s, items) {
  T(s, [{ text: 'Источники: ', options: { fontFace: FS } }, { text: items.join(' · ') }], X0, SY, CW, 40, { size: 10.5, color: MUT, valign: 'top' });
}
// карточка «заголовок + текст» (+ иконка или 3D)
async function qcard(s, x, y, w, h, head, text, o = {}) {
  const fill = o.fill || WHITE, dark = fill === BLUE;
  card(s, x, y, w, h, fill);
  if (o.art) ill(s, o.art, x + w - 32 - 96, y + 24, 96);
  else await ic(s, o.icon || 'Info', x + 32, y + 32, 52, dark ? WHITE : PALE, BLUE);
  const hx = o.art ? x + 32 : x + 100, hw = o.art ? w - 64 - 110 : w - 132;
  T(s, head, hx, y + 32, hw, 56, { font: FX, size: o.hsize || 21, color: dark ? WHITE : INK, valign: 'middle' });
  const ty = y + 112, th = h - 112 - 28;
  const size = o.tsize || fitSize([text], F, o.size || 17, w - 64, th, 13);
  T(s, text, x + 32, ty, w - 64, th, { size, color: dark ? WHITE : INK });
}
async function pair(n, title, a, b, noteText, noteV, noteIcon, src) {
  const s = slide(C, title, n);
  const w = colW(2);
  const tsize = fitSize([a[1], b[1]], F, 18, w - 64, CB - TOP - 140, 13);
  await qcard(s, colX(2, 0), TOP, w, CB - TOP, a[0], a[1], { ...a[2], tsize });
  await qcard(s, colX(2, 1), TOP, w, CB - TOP, b[0], b[1], { ...b[2], tsize });
  await note(s, noteText, noteV, noteIcon, NY);
  sources(s, src);
  return s;
}
// метрика слева + 2 карточки
async function metricPlus(n, title, m, a, b, src, sub) {
  const s = slide(C, title, n);
  if (sub) T(s, sub, X0, 118, CW, 28, { font: FS, size: 16, color: BLUE, valign: 'middle' });
  const top = sub ? TOP + 10 : TOP, lw = 340, h = SY - 24 - top;
  card(s, X0, top, lw, h, BLUE);
  T(s, m[0], X0 + 32, top + 32, lw - 64, 70, { font: FN, bold: true, size: 40, color: LIME, valign: 'middle' });
  T(s, m[1], X0 + 32, top + 110, lw - 64, 56, { font: FS, size: 18, color: WHITE });
  T(s, m[2], X0 + 32, top + 176, lw - 64, h - 176 - (m[3] ? 150 : 32), { size: fitSize([m[2]], FM, 17, lw - 64, h - 176 - (m[3] ? 150 : 32), 14), font: FM, color: PALE });
  if (m[3]) ill(s, m[3], X0 + lw - 32 - 120, top + h - 32 - 120, 120);
  const rx = X0 + lw + G, rw = CW - lw - G, w = colW(2, rw);
  const hsize = fitSize([a[0], b[0]], FX, 20, w - 132, 56, 14), tsize = fitSize([a[1], b[1]], F, 18, w - 64, h - 140, 13);
  await qcard(s, colX(2, 0, rx, rw), top, w, h, a[0], a[1], { ...a[2], hsize, tsize });
  await qcard(s, colX(2, 1, rx, rw), top, w, h, b[0], b[1], { ...b[2], hsize, tsize });
  sources(s, src);
}

(async () => {
  // 1
  await metricPlus(1, 'Мифы про рак. Что обсуждают сейчас?',
    ['30 г', 'клетчатки в день', 'Ориентир для взрослого. Клетчатка помогает снизить риск рака толстой кишки. Её много в фасоли, овсянке и цельнозерновом хлебе.', 'broccoli'],
    ['Сахар «кормит» опухоль?', 'Глюкозу используют и здоровые, и опухолевые клетки. Исследования не показали, что опухоль уменьшается, если отказаться от сладкого.', { icon: 'CircleHelp' }],
    ['А если перейти на кетодиету?', 'Ни для кетодиеты, ни для «щелочной» диеты исследования у людей пока не показали снижения риска рака.', { icon: 'CircleHelp' }],
    ['WCRF · клетчатка и риск рака', 'NCI · сахар и рак', 'Cancer Research UK · диеты'], 'Существует ли «антираковая» диета?');
  // 2
  await pair(2, 'А что с колой без сахара?',
    ['Почему заговорили об аспартаме', 'Этот подсластитель есть в некоторых напитках без сахара. В 2023 году МАИР отнесло аспартам к возможным канцерогенам. Данные о связи с раком печени у людей были ограничены.', { icon: 'CircleHelp' }],
    ['Что выяснили в 2026 году', 'В исследовании 100 тысяч взрослых рак чуть чаще выявляли у тех, кто употреблял аспартам. Чёткого роста риска с увеличением дозы не увидели. Причина различий остаётся неясной.', { icon: 'Microscope', fill: BLUE }],
    'В примере ВОЗ в банке напитка 200–300 мг аспартама. Для человека весом 70 кг допустимое суточное потребление из всех источников — до 2 800 мг.', 'pale', 'Info',
    ['ВОЗ · оценка аспартама', 'J Nutr, 2026 · когортное исследование']);
  // 3
  await pair(3, 'А витамины и детокс помогают?',
    ['Витамин D', 'В исследовании VITAL за пять лет рак выявили у 6,1% участников, принимавших витамин D, и у 6,4% в группе плацебо. Убедительного снижения риска не показали.', { art: 'pill' }],
    ['Соковые «чистки» и детокс-чаи', 'Доказательств, что такие программы предотвращают рак, нет. Если в состав чая входит слабительное, оно может вызвать диарею и обезвоживание.', { art: 'teacup_without_handle' }],
    'Витамины назначают по конкретным показаниям, например для восполнения подтверждённого дефицита.', 'lime', 'Pill',
    ['NEJM · исследование VITAL', 'USPSTF · витамины', 'NIH · детокс-программы']);
  // 4
  await pair(4, 'Солнце и лампа для гель-лака',
    ['На солнце', 'Солнечный ультрафиолет повышает риск рака кожи. При УФ-индексе 3 и выше помогают тень, одежда и крем SPF 30+ с защитой от UVA и UVB на открытой коже.', { art: 'sun' }],
    ['В маникюрном салоне', 'Лампы для гель-лака, в том числе светодиодные (LED), обычно излучают UVA. Насколько обычный гель-маникюр меняет риск рака кожи у людей, пока неизвестно.', { icon: 'Sparkles', fill: BLUE }],
    'Перед маникюром можно нанести на кисти крем широкого спектра SPF 30+ или надеть тёмные непрозрачные перчатки с открытыми кончиками пальцев.', 'lime', 'Hand',
    ['ВОЗ · защита от солнца', 'Int J Dermatol · УФ-лампы', 'AAD · гель-маникюр']);
  // 5
  await pair(5, 'Опасна ли поцарапанная сковорода?',
    ['«Вечные химикаты»', 'PFAS — группа веществ, которые очень медленно разрушаются. Одно из них, PFOA, признано канцерогеном. Тефлоновое покрытие делают из другого вещества этой группы — PTFE.', { icon: 'FlaskConical' }],
    ['Царапина на покрытии', 'Если с едой проглотить мелкую частицу покрытия, она пройдёт через кишечник. При обычной готовке вреда для здоровья не ожидают.', { icon: 'CircleCheck', fill: BLUE }],
    'Не перегревайте пустую сковороду. При сильном нагреве покрытие выделяет вредные пары. Если покрытие отслаивается, сковороду пора заменить.', 'pink', 'Flame',
    ['МАИР · PFOA и PFOS', 'BfR · антипригарная посуда', 'MDHHS · уход за посудой']);
  // 6
  await pair(6, 'Можно ли носить мембранную куртку?',
    ['Что в ткани', 'В некоторых куртках PFAS входят в состав самой мембраны или водоотталкивающей пропитки. При производстве и стирке часть этих веществ попадает в окружающую среду.', { icon: 'Layers' }],
    ['Что известно о риске', 'Полимеры в покрытии прочно связаны с тканью и плохо проникают через кожу. Связь между ношением таких курток и раком у людей не установлена.', { icon: 'ShieldCheck', fill: BLUE }],
    'Куртку можно продолжать носить. При покупке новой можно выбрать модель без добавленных PFAS и в мембране, и в пропитке.', 'lime', 'Check',
    ['BfR · мембранная одежда', 'ЕАОС · PFAS в текстиле', 'KemI · выбор изделий']);
  // 7
  await metricPlus(7, 'Что нового про микропластик и рак?',
    ['379 тыс.', 'участников UK Biobank', 'В 2026 году исследователи сопоставили адреса участников с данными о микропластике в реках.', 'microscope'],
    ['Что обнаружили', 'В районах, где в речной воде нашли больше микропластика, у жителей чаще выявляли рак ободочной кишки, лёгкого и печени.', { icon: 'Search' }],
    ['Чего мы пока не знаем', 'Сколько частиц попало в организм каждого человека, не измеряли. Объяснить разницу могло и другое загрязнение. Выделить влияние самого микропластика пока не удалось.', { icon: 'CircleHelp' }],
    ['Cancer Control, 2026 · исследование UK Biobank', 'Environmental Health, 2026 · обзор исследований у людей']);
  // 8
  await metricPlus(8, 'В анализе нашли ВПЧ. Что дальше?',
    ['1–2 года', 'у большинства людей', 'За это время организм обычно сам справляется с вирусом папилломы человека.', 'shield'],
    ['Когда риск повышается', 'Если ВПЧ высокого риска сохраняется годами, в клетках шейки матки могут появиться предраковые изменения.', { icon: 'Hourglass' }],
    ['Что делать с результатом', 'Положительный тест на ВПЧ сам по себе не означает рак. Обсудите с гинекологом тип ВПЧ, цитологию и предыдущие анализы. В одних случаях достаточно повторить тест в назначенный срок, в других нужна кольпоскопия.', { icon: 'Stethoscope', fill: BLUE }],
    ['ВОЗ · ВПЧ и рак', 'NCI · что делать после положительного теста']);
  await pres.writeFile({ fileName: OUT });
  console.log('ok', OUT, pres.slides.length);
})();
