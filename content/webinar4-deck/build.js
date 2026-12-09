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

(async () => {
  // 1 — обложка
  {
    const s = slide(K, null, 1);
    T(s, 'ОНЛАЙН-ВСТРЕЧА 04 · 26 НОЯБРЯ', 56, 46, 500, 20, { font: FS, size: 8, color: LIME, cs: 3 });
    T(s, 'Как обследоваться, если ничего не болит', 56, 130, 700, 200, { font: FNX, size: 38, color: WHITE, ls: 1.1 });
    T(s, 'Скрининг и профилактика онкологических заболеваний', 56, 340, 660, 72, { font: FM, size: 20, color: PALE });
    T(s, 'Шило Полина Сергеевна', 56, 448, 680, 32, { font: FX, size: 18, color: WHITE });
    T(s, ['Врач-онколог, клиника Лахта, Санкт-Петербург', 'Исполнительный директор Высшей школы онкологии', 'Выпускница программы Гарвардской школы медицины по исследованиям', 'Победитель рейтинга Forbes 30 до 30'].map((t, i, a) => ({ text: t, options: { breakLine: i < a.length - 1 } })),
      56, 492, 700, 140, { size: 14, color: 'C9CCD8', ls: 1.25 });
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
    const w = colW(3);
    metric(s, '1 из 6', 'смертей в мире связана с онкологическими заболеваниями', colX(3, 0), TOP, w, MAINB - TOP);
    metric(s, '№ 2', 'причина смерти (на первом месте – сердечно-сосудистые заболевания)', colX(3, 1), TOP, w, MAINB - TOP, 'blue');
    metric(s, '≈40%', 'случаев рака в России выявляют НЕ на ранней стадии', colX(3, 2), TOP, w, MAINB - TOP);
    await note(s, 'Возможность полного излечения зависит от вида опухоли и стадии', 'lime', 'Info');
  }
  // 4
  {
    const s = slide(C, 'Что повышает риск рака', 4);
    const w = colW(2);
    card(s, colX(2, 0), TOP, w, BOT - TOP); card(s, colX(2, 1), TOP, w, BOT - TOP, BLUE);
    await ic(s, 'Ban', colX(2, 0) + 24, TOP + 24, 48, PALE, BLUE); T(s, 'Изменить нельзя', colX(2, 0) + 88, TOP + 24, 400, 48, { font: FX, size: 22, valign: 'middle' });
    await ic(s, 'Target', colX(2, 1) + 24, TOP + 24, 48, LIME, INK); T(s, 'Можно повлиять', colX(2, 1) + 88, TOP + 24, 400, 48, { font: FX, size: 22, color: WHITE, valign: 'middle' });
    await rows(s, [{ i: 'Hourglass', b: 'Возраст', t: ' – главный фактор риска: чем старше, тем выше риск' }, { i: 'Dna', b: 'Наследственность', t: ' – примерно 5–10% всех случаев рака связаны с унаследованными мутациями' }, { i: 'UserRound', b: 'Пол', t: '' }],
      colX(2, 0) + 24, TOP + 96, w - 48, BOT - TOP - 120, { fill: BG, size: 17 });
    await rows(s, [{ i: 'Cigarette', b: 'Образ жизни', t: ' – курение, алкоголь, лишний вес, мало движения' }, { i: 'Bug', b: 'Инфекции', t: ' – ВПЧ, гепатиты B и C, Helicobacter pylori' }, { i: 'Sun', b: 'Окружающая среда', t: ' – ультрафиолет, радон, ионизирующее излучение, загрязнённый воздух' }],
      colX(2, 1) + 24, TOP + 96, w - 48, BOT - TOP - 120, { size: 17 });
  }
  // 5
  {
    const s = slide(C, 'А есть вообще вариант не заболеть?', 5);
    const lw = 380;
    card(s, X0, TOP, lw, BOT - TOP, BLUE);
    T(s, 'Увы, заболеть может кто угодно', X0 + 32, TOP + 32, lw - 64, 64, { font: FS, size: 18, color: PALE });
    T(s, '4 из 10', X0 + 32, TOP + 128, lw - 64, 80, { font: FN, bold: true, size: 50, color: LIME, valign: 'middle' });
    T(s, 'случаев рака можно предотвратить', X0 + 32, TOP + 216, lw - 64, 72, { font: FS, size: 20, color: WHITE });
    ill(s, 'shield', X0 + lw - 32 - 140, BOT - 32 - 140, 140);
    const it = [['Отказ от курения, алкоголя', 'Ban'], ['Поддерживать вес в пределах нормальных значений', 'Scale'], ['Здоровая диета – ежедневное употребление овощей и фруктов', 'Salad'], ['Достаточная физическая активность', 'Footprints'],
      ['Вакцинироваться от ВПЧ и гепатита В', 'Syringe'], ['Лечить гепатит С и Helicobacter pylori', 'Pill'], ['Избегать УФ излучения и пользоваться кремами с SPF', 'Sun']];
    const rx = X0 + lw + G, rw = CW - lw - G, w = colW(2, rw), h = (BOT - TOP - 3 * 16) / 4;
    const size = fitSize(it.map((q) => q[0]), FS, 16, w - 100, h - 24, 13);
    for (let i = 0; i < 8; i++) {
      const x = colX(2, i < 4 ? 0 : 1, rx, rw), y = TOP + (i % 4) * (h + 16);
      if (i === 7) { card(s, x, y, w, h, LIME); ill(s, 'seedling', x + (w - 88) / 2, y + (h - 88) / 2, 88); continue; }
      card(s, x, y, w, h); await ic(s, it[i][1], x + 20, y + (h - 48) / 2, 48); T(s, it[i][0], x + 84, y, w - 100, h, { font: FS, size, valign: 'middle' });
    }
  }
  // 6
  {
    const s = slide(C, 'Курение и алкоголь', 6);
    const w = colW(2);
    for (const [k, num, lab, art, its, ics] of [
      [0, '80–90%', 'смертей от рака лёгкого связаны с курением', 'cigarette', ['Курение повышает риск более 15 видов рака', 'Бросить никогда не поздно: через 10 лет риск смерти от рака лёгкого снижается примерно вдвое', 'Кальян и сигары – тоже курение'], ['TriangleAlert', 'TrendingDown', 'Wind']],
      [1, '0', 'безопасной дозы алкоголя, если говорить о раке, нет', 'wine_glass', ['Алкоголь связан как минимум с 7 видами рака, в том числе молочной железы и толстой кишки', 'Риск растёт с каждой порцией – и вино здесь не исключение'], ['TriangleAlert', 'TrendingDown']]]) {
      const x = colX(2, k);
      card(s, x, TOP, w, 184, BLUE);
      T(s, num, x + 32, TOP + 24, w - 210, 72, { font: FN, bold: true, size: 44, color: LIME, valign: 'middle' });
      T(s, lab, x + 32, TOP + 104, w - 210, 64, { font: FS, size: 17, color: WHITE });
      ill(s, art, x + w - 32 - 128, TOP + 28, 128);
      await rows(s, its.map((t, i) => ({ i: ics[i], t })), x, TOP + 184 + G, w, BOT - TOP - 184 - G, { size: 14, gap: 12 });
    }
  }
  // 7
  {
    const s = slide(C, 'Вес, движение, еда', 7);
    const cols = [['Вес', 'Scale', 'Лишний вес связан как минимум с 13 видами рака: толстой кишки, молочной железы после менопаузы, эндометрия, почки, печени, поджелудочной железы', 'bar_chart'],
      ['Движение', 'Footprints', '150–300 минут умеренной нагрузки в неделю. Снижает риск рака толстой кишки, молочной железы, эндометрия', 'running_shoe'],
      ['Еда', 'Salad', 'Каждый день овощи, фрукты, цельнозерновые. Меньше колбасы, сосисок, бекона – переработанное мясо доказанно повышает риск рака кишки', 'broccoli']];
    const w = colW(3), h = MAINB - TOP;
    const size = fitSize(cols.map((c) => c[2]), F, 18, w - 64, h - 168, 13);
    for (let i = 0; i < 3; i++) {
      const x = colX(3, i); card(s, x, TOP, w, h);
      ill(s, cols[i][3], x + w - 32 - 100, TOP + 24, 100);
      await ic(s, cols[i][1], x + 32, TOP + 32, 52);
      T(s, cols[i][0], x + 32, TOP + 100, w - 180, 40, { font: FX, size: 24, color: BLUE, valign: 'middle' });
      T(s, cols[i][2], x + 32, TOP + 152, w - 64, h - 176, { size });
    }
    await note(s, 'БАДы и «антиоксиданты» рак не предотвращают. Бета-каротин в таблетках у курильщиков даже повышал риск рака лёгкого', 'pink', 'Pill');
  }
  // 8
  {
    const s = slide(C, 'Инфекции, солнце и радон', 8);
    const lw = 640, rx = X0 + lw + G, rw = CW - lw - G;
    T(s, 'ИНФЕКЦИИ', X0, TOP - 4, 400, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    T(s, 'ОКРУЖАЮЩАЯ СРЕДА', rx, TOP - 4, 400, 20, { font: FS, size: 10, color: BLUE, cs: 3 });
    await rows(s, [{ i: 'Syringe', t: 'ВПЧ → рак шейки матки, ротоглотки, анального канала → прививка' }, { i: 'Syringe', t: 'Гепатит B → рак печени → прививка' },
      { i: 'TestTube', t: 'Гепатит C → рак печени → хотя бы раз в жизни сдать анализ. Лечение излечивает более 95%' }, { i: 'Pill', t: 'Helicobacter pylori → рак желудка → лечение снижает риск' }], X0, TOP + 24, lw, BOT - TOP - 24, { size: 16 });
    await rows(s, [{ i: 'Sun', t: 'Солнце: SPF 30+, тень в полдень, без ожогов. Солярий – доказанный канцероген' }, { i: 'House', t: 'Радон – вторая причина рака лёгкого после курения. Проветривать, в частном доме измерить уровень' },
      { i: 'Radiation', t: 'Рентген и КТ – только по показаниям' }], rx, TOP + 24, rw, BOT - TOP - 24, { size: 16 });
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
    const w = colW(2);
    for (const [k, fill, t, d, icn] of [[0, BLUE, 'Скрининг', 'Выявление бессимптомного онкологического заболевания', 'Search'], [1, WHITE, 'Ранняя диагностика', 'Выявление заболевания, когда симптомы уже есть', 'Stethoscope']]) {
      const x = colX(2, k), dark = fill === BLUE; card(s, x, TOP, w, MAINB - TOP, fill);
      await ic(s, icn, x + 40, TOP + 40, 64, dark ? WHITE : PALE, BLUE);
      T(s, t, x + 40, TOP + 160, w - 80, 56, { font: FX, size: 32, color: dark ? WHITE : INK, valign: 'middle' });
      T(s, d, x + 40, TOP + 232, w - 80, 140, { font: FM, size: 22, color: dark ? PALE : INK });
    }
    await note(s, 'Основной смысл — продление жизни, уменьшение смертности', 'lime', 'HeartPulse');
  }
  // 16
  {
    const s = slide(C, 'Определимся с терминологией', 16);
    const lw = 760; card(s, X0, TOP, lw, MAINB - TOP);
    T(s, 'Скрининг каждого вида рака состоит из набора обследований, которые показали свою эффективность в научных исследованиях', X0 + 48, TOP, lw - 96, MAINB - TOP, { font: FX, size: 28, valign: 'middle', ls: 1.2 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP, PALE, { shadow: false });
    ill(s, 'microscope', rx + 32, TOP + 32, 130);
    T(s, 'Например, маммография при раке молочной железы', rx + 32, TOP + 190, rw - 64, MAINB - TOP - 222, { font: FS, size: 22, valign: 'bottom' });
    await note(s, 'Под эффективностью мы подразумеваем снижение смертности', 'blue', 'TrendingDown');
  }
  // 17, 18 — список слева, справа карточка (на 18 в ней вопрос)
  for (const n of [17, 18]) {
    const s = slide(C, 'Скрининг – на что?', n);
    const lw = 620, it = ['Рак толстой кишки', 'Рак предстательной железы', 'Рак легкого', 'Рак молочной железы', 'Рак шейки матки'];
    const rh = (BOT - TOP - 4 * 12) / 5;
    for (let i = 0; i < 5; i++) {
      const y = TOP + i * (rh + 12); card(s, X0, y, lw, rh);
      T(s, String(i + 1).padStart(2, '0'), X0 + 28, y, 70, rh, { font: FN, bold: true, size: 22, color: BLUE, valign: 'middle' });
      T(s, it[i], X0 + 104, y, lw - 132, rh, { font: FX, size: 22, valign: 'middle' });
    }
    const rx = X0 + lw + G, rw = CW - lw - G;
    if (n === 17) { card(s, rx, TOP, rw, BOT - TOP, BLUE); ill(s, 'microscope', rx + (rw - 260) / 2, TOP + (BOT - TOP - 260) / 2, 260); }
    else {
      card(s, rx, TOP, rw, BOT - TOP, PINK);
      ill(s, 'red_question_mark', rx + rw - 40 - 120, TOP + 40, 120);
      T(s, 'Почему скрининг есть не на все онкологические заболевания?', rx + 40, TOP + 200, rw - 80, BOT - TOP - 240, { font: FNX, size: 26, valign: 'bottom', ls: 1.15 });
    }
  }
  // 19
  {
    const s = slide(C, 'Программы скрининга. Всё очень сложно', 19);
    await tiles(s, [{ i: 'FlaskConical', n: '1', t: 'Огромные длительные исследования, которые подтверждают эффективность скрининга – конкретного вида обследований для конкретного вида рака!', fill: BLUE },
      { i: 'Users', n: '2', t: 'Выбор групп населения, где скрининг работает лучше всего – «групп риска»' }, { i: 'Hospital', n: '3', t: 'Внедрение скрининговых программ на уровне государства, информирование населения' }], 3, X0, TOP, CW, BOT - TOP, { size: 22, font: FS });
  }
  // 20
  {
    const s = slide(C, 'Скрининг рака толстой кишки', 20);
    const lw = 340; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    T(s, '45–75 лет', X0 + 32, TOP + 32, lw - 64, 60, { font: FN, bold: true, size: 30, color: LIME, valign: 'middle' });
    T(s, 'Всем', X0 + 32, TOP + 104, lw - 64, 40, { font: FS, size: 22, color: WHITE });
    ill(s, 'microscope', X0 + lw - 32 - 140, MAINB - 32 - 140, 140);
    const rx = X0 + lw + G, rw = CW - lw - G, rh = (MAINB - TOP - 2 * 16) / 3;
    const rowsT = [['Колоноскопия', '1 раз в 10 лет', 'Scan'], ['Иммунохимический анализ кала на скрытую кровь', '1 раз в год', 'TestTube'], ['Гибкая сигмоскопия', '1 раз в 5 лет или в 10 лет + ежегодный анализ кала', 'Scan']];
    for (let i = 0; i < 3; i++) {
      const y = TOP + i * (rh + 16); card(s, rx, y, rw, rh);
      await ic(s, rowsT[i][2], rx + 20, y + (rh - 48) / 2, 48);
      T(s, rowsT[i][0], rx + 84, y, 400, rh, { font: FS, size: 18, valign: 'middle' });
      T(s, rowsT[i][1], rx + 508, y, rw - 532, rh, { font: FX, size: 18, color: BLUE, valign: 'middle' });
    }
    await note(s, 'В диспансеризации: анализ кала в 40–64 года — раз в 2 года, в 65–75 лет — ежегодно', 'pale', 'Hospital');
  }
  // 21
  {
    const s = slide(C, 'Скрининг рака толстой кишки', 21);
    const lw = 340; card(s, X0, TOP, lw, MAINB - TOP);
    T(s, '45–75 лет', X0 + 32, TOP + 32, lw - 64, 60, { font: FN, bold: true, size: 30, color: BLUE, valign: 'middle' });
    T(s, 'Всем', X0 + 32, TOP + 104, lw - 64, 40, { font: FS, size: 22 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP, BLUE);
    T(s, '15–50%', rx + 40, TOP + 60, 520, 110, { font: FN, bold: true, size: 64, color: LIME, valign: 'bottom' });
    T(s, 'снижение смертности в зависимости от метода и программы скрининга', rx + 40, TOP + 196, 500, 120, { font: FS, size: 22, color: WHITE });
    ill(s, 'bar_chart', rx + rw - 40 - 220, TOP + (MAINB - TOP - 220) / 2, 220);
    await note(s, 'Если анализ кала положительный, нужна колоноскопия', 'lime', 'ArrowRight');
  }
  // 22
  {
    const s = slide(C, 'Скрининг рака шейки матки', 22);
    const lw = 440; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    T(s, '21–29 лет', X0 + 32, TOP + 32, lw - 64, 60, { font: FN, bold: true, size: 32, color: LIME, valign: 'middle' });
    T(s, 'Онкоцитология по Папаниколау (Pap-тест) — 1 раз в 3 года', X0 + 32, TOP + 120, lw - 64, 140, { font: FS, size: 22, color: WHITE });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP);
    T(s, '30–65 лет', rx + 32, TOP + 32, 400, 60, { font: FN, bold: true, size: 32, color: BLUE, valign: 'middle' });
    await rows(s, [{ i: 'TestTube', t: 'Тест на ВПЧ — 1 раз в 5 лет' }, { i: 'TestTube', t: 'Или Pap-тест + ВПЧ — 1 раз в 5 лет' }, { i: 'TestTube', t: 'Или Pap-тест — 1 раз в 3 года' }], rx + 24, TOP + 116, rw - 48, MAINB - TOP - 140, { fill: BG, size: 18, gap: 12 });
    await note(s, 'В диспансеризации: мазок с шейки матки в 18–64 года — 1 раз в 3 года', 'pale', 'Hospital');
  }
  await effect(23, 'Скрининг рака шейки матки', 'почти 80%', 'снижение смертности', 'Возраст начала и метод скрининга различаются в разных рекомендациях', 'bar_chart');
  // 24
  {
    const s = slide(C, 'Вклад в будущее', 24);
    const lw = 660; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    T(s, 'почти на 90%', X0 + 40, TOP + 48, lw - 80, 90, { font: FN, bold: true, size: 44, color: LIME, valign: 'middle' });
    T(s, 'ниже риск рака шейки матки у привитых до 17 лет', X0 + 40, TOP + 160, lw - 260, 120, { font: FS, size: 22, color: WHITE });
    ill(s, 'syringe', X0 + lw - 40 - 160, MAINB - 40 - 160, 160);
    await rows(s, [{ i: 'Baby', t: 'Вакцинацию можно начинать с 9 лет' }, { i: 'Syringe', t: 'Число доз зависит от возраста начала вакцинации и иммунного статуса' }], X0 + lw + G, TOP, CW - lw - G, MAINB - TOP, { size: 19 });
    await note(s, 'После вакцинации скрининг необходимо продолжать', 'lime', 'Repeat');
  }
  await screenCard(25, 'Скрининг рака молочной железы', { age: 'С 40 лет', who: '', icon: 'Scan', what: 'Маммография', freq: '1 раз в 2 года', disp: 'В диспансеризации: маммография в 40–75 лет — раз в 2 года', art: 'spiral_calendar' });
  await effect(26, 'Скрининг рака молочной железы', '15–35%', 'снижение смертности от рака молочной железы', 'Маммография проводится с рекомендованными интервалами', 'red_heart');
  await screenCard(27, 'Скрининг рака легкого', { age: '50–80 лет', who: 'Курящим и бросившим курить', icon: 'Scan', what: 'Низкодозная КТ', freq: '1 раз в год', extra: 'Стаж от 20 пачко-лет: например, пачка в день в течение 20 лет', disp: 'В диспансеризации: КТ лёгких — на втором этапе по показаниям', art: 'cigarette' });
  await effect(28, 'Скрининг рака легкого', '≈20%', 'снижение смертности от рака лёгкого', 'Скрининг показан людям с высоким риском, а не всем подряд', 'stethoscope');
  await screenCard(29, 'Скрининг рака предстательной железы', { age: '55–69 лет', who: 'После обсуждения с врачом', icon: 'TestTube', what: 'Анализ крови на ПСА (простатспецифический антиген)', freq: 'Как часто повторять — врач решает по результату', disp: 'В диспансеризации: ПСА в 45, 50, 55, 60 и 64 года', art: 'test_tube' });
  // 30
  {
    const s = slide(C, 'Почему «после обсуждения с врачом»?', 30);
    const w = colW(3);
    metric(s, '−13%', 'смертность от рака предстательной железы за 23 года наблюдения', colX(3, 0), TOP, w, MAINB - TOP);
    metric(s, '456', 'мужчин нужно пригласить на скрининг, чтобы предотвратить 1 смерть', colX(3, 1), TOP, w, MAINB - TOP, 'blue');
    metric(s, '12', 'дополнительных диагнозов рака на одну предотвращённую смерть', colX(3, 2), TOP, w, MAINB - TOP);
    await note(s, 'Часть выявленных опухолей никогда бы не навредила – это гипердиагностика', 'pink', 'TriangleAlert');
  }
  question(31, 'Как вы думаете, является ли флюорография подходящим методом скрининга рака легкого?');
  // 32
  {
    const s = slide(C, 'Специфичные обследования', 32);
    const w = colW(2);
    for (const [k, t, fill] of [[0, 'Флюорография НЕ является методом скрининга рака лёгкого – потому что по результатам научных исследований НЕ снижает смертность от рака лёгкого', BLUE], [1, 'Рентген грудной клетки НЕ является методом скрининга по той же причине', WHITE]]) {
      const x = colX(2, k), dark = fill === BLUE; card(s, x, TOP, w, BOT - TOP, fill);
      await ic(s, 'CircleX', x + 40, TOP + 40, 64, dark ? WHITE : PALE, BLUE);
      T(s, t, x + 40, TOP + 136, w - 80, BOT - TOP - 176, { font: FX, size: 26, color: dark ? WHITE : INK, ls: 1.2 });
    }
  }
  question(33, 'Если маммография – это хороший скрининг рака молочной железы, то можно начать обследоваться когда угодно?');
  statement(34, 'Специфичная «группа риска»!', 'Обследование нужно начинать с такого возраста, для которого была показана эффективность скрининга', 'bullseye');
  question(35, 'Если маммография – это хороший скрининг рака молочной железы, то можно обследоваться сколь угодно часто?');
  statement(36, 'Специфичная кратность наблюдения', 'Обследование нужно выполнять с той кратностью, с которой была показана эффективность в исследованиях', 'spiral_calendar');
  divider(37, 'Немного философии доказательной медицины', 'open_book');
  // 38
  {
    const s = slide(C, 'Баланс вреда и пользы – ключевой принцип', 38);
    const lw = 420, mw = 260, rw = CW - lw - mw - 2 * G;
    card(s, X0, TOP, lw, BOT - TOP, BLUE);
    await ic(s, 'CircleCheck', X0 + 32, TOP + 32, 52, WHITE, BLUE); T(s, 'Польза', X0 + 100, TOP + 32, 300, 52, { font: FX, size: 26, color: WHITE, valign: 'middle' });
    T(s, 'Случаи выявленного онкологического заболевания на более ранней стадии', X0 + 32, TOP + 120, lw - 64, 200, { font: FS, size: 24, color: WHITE });
    const mx = X0 + lw + G; card(s, mx, TOP, mw, BOT - TOP); ill(s, 'balance_scale', mx + 20, TOP + (BOT - TOP - 220) / 2, 220);
    const rx = mx + mw + G; card(s, rx, TOP, rw, BOT - TOP);
    await ic(s, 'CircleX', rx + 32, TOP + 32, 52, PINK, INK); T(s, 'Вред', rx + 100, TOP + 32, 300, 52, { font: FX, size: 26, valign: 'middle' });
    await rows(s, [{ i: 'TriangleAlert', t: 'Вред от обследований' }, { i: 'Layers', t: 'Гипердиагностика' }, { i: 'Timer', t: 'Тревожное ожидание результатов' }, { i: 'Coins', t: 'Потраченные деньги' }], rx + 24, TOP + 108, rw - 48, BOT - TOP - 132, { fill: BG, size: 17, icbg: PINK, icfg: INK, gap: 12 });
  }
  // 39
  {
    const s = slide(C, 'Баланс вреда и пользы', 39);
    const lw = 760; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    T(s, 'Польза должна превышать вред', X0 + 48, TOP, lw - 96, MAINB - TOP, { font: FNX, size: 38, color: WHITE, valign: 'middle', ls: 1.15 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP); ill(s, 'balance_scale', rx + (rw - 280) / 2, TOP + (MAINB - TOP - 280) / 2, 280);
    await note(s, 'Никакое исследование не стоит делать просто так', 'lime', 'Ban');
  }
  divider(40, 'История из жизни', 'speech_balloon');
  // 41 (заголовок в две строки — сетка ниже)
  {
    const s = slide(C, 'Несколько популярных примеров того, что НЕ является скринингом', 41);
    await tiles(s, [{ i: 'TestTube', t: 'Сдать анализ на кучу онкомаркеров' }, { i: 'Scan', t: 'МРТ всего тела' }, { i: 'Scan', t: 'УЗИ всего тела' }, { i: 'Scan', t: 'Флюорография для выявления рака легкого' }, { i: 'Dna', t: '«Генетические тесты»' }, { i: 'Droplet', t: 'Анализы крови, которые «ищут все виды рака сразу»' }],
      3, X0, 190, CW, BOT - 190, { size: 22, icbg: PINK, icfg: INK, x: true });
  }
  // 42
  {
    const s = slide(C, 'Анализ крови на «все виды рака сразу»?', 42);
    const lw = 420; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    ill(s, 'test_tube', X0 + lw - 32 - 130, TOP + 32, 130);
    T(s, 'NHS-Galleri', X0 + 32, TOP + 196, lw - 64, 56, { font: FNX, size: 30, color: LIME, valign: 'middle' });
    T(s, 'Великобритания, более 140 000 человек', X0 + 32, TOP + 264, lw - 64, 80, { font: FS, size: 19, color: WHITE });
    await rows(s, [{ i: 'CircleX', t: 'Главная цель не достигнута: запущенных стадий (III–IV) не стало меньше' }, { i: 'Percent', t: 'Положительный результат подтверждается раком примерно в половине случаев' }, { i: 'CircleHelp', t: 'Данных о снижении смертности нет' }], X0 + lw + G, TOP, CW - lw - G, MAINB - TOP, { size: 18 });
    await note(s, 'Пока это эксперимент, а не скрининг', 'pink', 'FlaskConical');
  }
  // 43 — скриншоты вписаны в карточки целиком
  {
    const s = slide(C, 'Примеры коммерческих чекапов', 43);
    const lw = 420, pad = 20;
    const fit = (x, y, w, h, iw, ih, f) => { const k = Math.min((w - 2 * pad) / iw, (h - 2 * pad) / ih); const ww = iw * k, hh = ih * k; s.addImage({ path: path.join(D, f), x: p(x + (w - ww) / 2), y: p(y + (h - hh) / 2), w: p(ww), h: p(hh) }); };
    card(s, X0, TOP, lw, BOT - TOP); fit(X0, TOP, lw, BOT - TOP, 665, 870, 'src/image2.png');
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, BOT - TOP); fit(rx, TOP, rw, BOT - TOP, 1040, 828, 'src/image3.png');
  }
  divider(44, 'А если рак был у родственников?', 'dna');
  // 45
  {
    const s = slide(C, 'Когда стоит заподозрить наследственный рак', 45);
    const lw = 880;
    await rows(s, [{ i: 'Hourglass', t: 'Рак у близкого родственника в молодом возрасте (до 50 лет)' }, { i: 'Users', t: 'Несколько родственников с раком по одной линии' },
      { i: 'Ribbon', t: 'Рак яичников, поджелудочной железы, рак грудной железы у мужчины или метастатический рак предстательной железы у кого-то в семье' },
      { i: 'Layers', t: 'Несколько разных опухолей у одного человека' }, { i: 'Dna', t: 'У родственника нашли мутацию (например, BRCA1/2 или синдром Линча)' }], X0, TOP, lw, BOT - TOP, { size: 18, gap: 12 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, BOT - TOP, BLUE); ill(s, 'dna', rx + (rw - 220) / 2, TOP + (BOT - TOP - 220) / 2, 220);
  }
  // 46
  {
    const s = slide(C, 'Что делать?', 46);
    await tiles(s, [{ i: 'Stethoscope', n: '1', t: 'Начать с консультации онколога или врача-генетика: он решит, нужен ли тест и какой', fill: BLUE },
      { i: 'TriangleAlert', n: '2', t: 'Тест «по слюне» из интернета ≠ медицинское генетическое исследование. Он проверяет лишь часть вариантов генов, и «чистый» результат не означает, что мутации нет' },
      { i: 'CalendarCheck', n: '3', t: 'Если мутацию нашли – обследования начинают раньше и проводят чаще' }], 3, X0, TOP, CW, BOT - TOP, { size: 22, font: FS });
  }
  // 47
  {
    const s = slide(C, 'Повышенный риск – другой план', 47);
    const head = { fontFace: FS, fontSize: 12, color: WHITE, charSpacing: 2, fill: { color: BLUE }, valign: 'middle' };
    const cell = (t, b) => ({ text: t, options: { fontFace: b ? FX : F, fontSize: 18, color: INK, fill: { color: WHITE }, valign: 'middle' } });
    s.addTable([
      [{ text: 'СИТУАЦИЯ', options: head }, { text: 'ЧТО МЕНЯЕТСЯ', options: head }],
      [cell('Рак толстой кишки у родителя, брата, сестры или ребёнка', true), cell('Колоноскопия с 40 лет или на 10 лет раньше возраста, в котором заболел родственник')],
      [cell('Мутация BRCA1/2', true), cell('МРТ молочных желёз ежегодно с 25 лет, с 30 лет – МРТ + маммография. Обсудить профилактические операции')],
      [cell('Синдром Линча', true), cell('Колоноскопия каждые 1–2 года с 20–25 лет')],
    ], { x: p(X0), y: p(TOP), w: p(CW), colW: [p(440), p(728)], rowH: [p(52), p(150), p(150), p(138)], margin: [p(10), p(28), p(10), p(28)], border: { type: 'solid', color: LINE, pt: 1 } });
  }
  // 48
  {
    const s = slide(C, 'Тревожные симптомы', 48);
    const it = [['Необъяснимое похудение', 'Scale'], ['Кровь в стуле, моче или мокроте', 'Droplet'], ['Кровянистые выделения после менопаузы или между менструациями', 'Droplet'], ['Новое уплотнение – в молочной железе или в другом месте', 'Search'],
      ['Кашель или осиплость дольше 3 недель', 'Wind'], ['Затруднённое глотание', 'CircleAlert'], ['Родинка изменила форму, цвет или размер, кровоточит', 'Eye'], ['Стойкое изменение стула', 'Repeat'], ['Незаживающая язва', 'Bandage']];
    const w = colW(3), h = (BOT - TOP - 2 * G) / 3;
    const size = fitSize(it.map((q) => q[0]), FS, 18, w - 104, h - 24, 13);
    for (let i = 0; i < 9; i++) {
      const x = colX(3, i % 3), y = TOP + Math.floor(i / 3) * (h + G); card(s, x, y, w, h);
      await ic(s, it[i][1], x + 20, y + (h - 48) / 2, 48, PINK, INK);
      T(s, it[i][0], x + 84, y, w - 104, h, { font: FS, size, valign: 'middle' });
    }
  }
  // 49
  {
    const s = slide(C, 'Скрининг – для тех, кого ничего не беспокоит', 49);
    const lw = 860; card(s, X0, TOP, lw, MAINB - TOP, BLUE);
    T(s, 'Если симптом есть – идём к врачу сейчас, а не ждём планового обследования', X0 + 48, TOP, lw - 96, MAINB - TOP, { font: FNX, size: 32, color: WHITE, valign: 'middle', ls: 1.15 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP); ill(s, 'stethoscope', rx + (rw - 220) / 2, TOP + (MAINB - TOP - 220) / 2, 220);
    await note(s, 'Чаще всего причина окажется не в раке. Но разобраться должен врач', 'pale', 'Info');
  }
  // 50
  {
    const s = slide(C, 'План обследований', 50);
    const head = (t) => ({ text: t, options: { fontFace: FS, fontSize: 12, color: WHITE, charSpacing: 2, fill: { color: BLUE }, valign: 'middle' } });
    const c = (t, o = {}) => ({ text: t, options: { fontFace: o.f || F, fontSize: 16, color: o.c || INK, fill: { color: o.bg || WHITE }, valign: 'middle' } });
    const R = [['21–29', 'Женщины', 'Pap-тест', '1 раз в 3 года'], ['30–65', 'Женщины', 'Тест на ВПЧ (или Pap-тест + ВПЧ)', '1 раз в 5 лет'], ['40–74', 'Женщины', 'Маммография', '1 раз в 2 года'],
      ['45–75', 'Все', 'Анализ кала на скрытую кровь или колоноскопия', '1 раз в год или 1 раз в 10 лет'], ['50–80', 'Курящие и бросившие, от 20 пачко-лет', 'Низкодозовая КТ легких', '1 раз в год'], ['55–69', 'Мужчины', 'ПСА – после разговора с врачом', 'По решению врача']];
    s.addTable([[head('ВОЗРАСТ'), head('КОМУ'), head('ЧТО'), head('КАК ЧАСТО')], ...R.map((r, i) => [c(r[0], { f: FN, c: BLUE, bg: i % 2 ? BG : WHITE }), c(r[1], { bg: i % 2 ? BG : WHITE }), c(r[2], { f: FS, bg: i % 2 ? BG : WHITE }), c(r[3], { bg: i % 2 ? BG : WHITE })])],
      { x: p(X0), y: p(TOP), w: p(CW), colW: [p(150), p(330), p(420), p(268)], rowH: [p(52), ...R.map(() => p(73))], margin: [p(6), p(20), p(6), p(20)], border: { type: 'solid', color: LINE, pt: 1 } });
  }
  // 51
  {
    const s = slide(C, 'Что ещё важно', 51);
    await tiles(s, [{ i: 'Dna', t: 'Рак у близких родственников – обсудить с врачом более ранний старт обследований и консультацию генетика' }, { i: 'TriangleAlert', t: 'Тревожные симптомы – к врачу сразу, не дожидаясь скрининга' },
      { i: 'ShieldCheck', t: 'Профилактика: не курить, ограничить алкоголь, двигаться, следить за весом, прививки от ВПЧ и гепатита В', fill: BLUE }, { i: 'UserRound', t: 'После 75 лет решение о продолжении скрининга принимается индивидуально' }], 2, X0, TOP, CW, BOT - TOP, { size: 21, font: FS });
  }
  // 52
  {
    const s = slide(C, 'Как лечат рак', 52);
    const lw = 880;
    await rows(s, [{ i: 'Hospital', t: 'Операция, лучевая терапия и системное лечение остаются важнейшими методами' }, { i: 'Pill', t: 'Системное лечение теперь включает разные классы препаратов' }, { i: 'Crosshair', t: 'Выбор зависит от заболевания, стадии и биомаркеров' }], X0, TOP, lw, BOT - TOP, { size: 21 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, BOT - TOP, BLUE); ill(s, 'pill', rx + (rw - 220) / 2, TOP + (BOT - TOP - 220) / 2, 220);
  }
  // 53
  {
    const s = slide(C, 'Хирургия, облучение и лекарственная терапия', 53);
    const lw = 420; card(s, X0, TOP, lw, MAINB - TOP);
    T(s, 'ЛОКАЛЬНОЕ ЛЕЧЕНИЕ', X0 + 24, TOP + 24, 380, 20, { font: FS, size: 11, color: BLUE, cs: 3 });
    await rows(s, [{ i: 'Hospital', t: 'Операция' }, { i: 'Radiation', t: 'Лучевая терапия' }], X0 + 24, TOP + 60, lw - 48, MAINB - TOP - 84, { fill: BG, size: 20 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP, BLUE);
    T(s, 'СИСТЕМНОЕ ЛЕЧЕНИЕ', rx + 24, TOP + 24, 380, 20, { font: FS, size: 11, color: LIME, cs: 3 });
    await tiles(s, [{ i: 'Pill', t: 'Химиотерапия' }, { i: 'Pill', t: 'Гормонотерапия и другие препараты' }, { i: 'Crosshair', t: 'Таргетная терапия' }, { i: 'ShieldCheck', t: 'Иммунотерапия' }], 2, rx + 24, TOP + 60, rw - 48, MAINB - TOP - 84, { size: 20, gap: 16, row: true });
    await note(s, 'Во многих ситуациях методы сочетают', 'lime', 'Layers');
  }
  await steps(54, 'Таргетная терапия', ['Изменение в опухоли', 'Подбор мишени', 'Препарат'], ['Microscope', 'Crosshair', 'Pill'], ['Воздействует на конкретные молекулярные механизмы опухоли', 'Для части лекарств важно наличие определённого биомаркера'], 'bullseye');
  await steps(55, 'Иммунотерапия', ['Т-клетка', 'Блокада «тормоза»', 'Атака опухоли'], ['ShieldCheck', 'Ban', 'Zap'], ['Помогает иммунной системе распознавать и атаковать опухоль', 'Ингибиторы PD-1 / PD-L1 снимают тормозящие сигналы'], 'shield');
  // 56
  {
    const s = slide(C, 'Почему иммунотерапия помогает не всем?', 56);
    const lw = 880;
    await rows(s, [{ i: 'Microscope', t: 'Опухоли различаются по иммунологической среде' }, { i: 'Crosshair', t: 'Некоторые биомаркеры позволяют лучше отбирать пациентов' }, { i: 'TriangleAlert', t: 'Возможны иммунные нежелательные явления' }], X0, TOP, lw, MAINB - TOP, { size: 20 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP); ill(s, 'thinking_face', rx + (rw - 200) / 2, TOP + (MAINB - TOP - 200) / 2, 200);
    await note(s, 'Это не «укрепление иммунитета»', 'pink', 'CircleX');
  }
  await steps(57, 'Антитело-лекарственные конъюгаты (ADC)', ['Антитело', 'Мишень опухоли', 'Доставка препарата'], ['ShieldCheck', 'Crosshair', 'Package'], ['Антитело связывается с мишенью на опухолевой клетке', 'К антителу присоединено цитотоксическое вещество'], 'bullseye');
  await steps(58, 'CAR-T: модифицированные иммунные клетки', ['Т-клетки', 'Модификация', 'Возврат пациенту'], ['Users', 'Dna', 'Undo2'], ['Т-клетки модифицируют для распознавания опухолевой мишени', 'CAR-T применяется при ряде B-клеточных лимфом и лейкозов'], 'dna');
  // 59
  {
    const s = slide(C, 'Персонализированные вакцины против рака', 59);
    const lw = 620;
    await rows(s, [{ i: 'Microscope', t: 'По опухоли определяют потенциальные антигены' }, { i: 'Crosshair', t: 'Вакцина должна направить иммунный ответ на опухолевые клетки' }], X0, TOP, lw, MAINB - TOP, { size: 20 });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, MAINB - TOP, BLUE);
    T(s, 'INTerpath-001', rx + 40, TOP + 40, rw - 80, 56, { font: FNX, size: 28, color: LIME, valign: 'middle' });
    T(s, 'III фаза при меланоме: вакцина + пембролизумаб после удаления опухоли', rx + 40, TOP + 120, rw - 240, 200, { font: FS, size: 21, color: WHITE });
    ill(s, 'syringe', rx + rw - 40 - 140, MAINB - 40 - 140, 140);
    await note(s, 'Данные об общей выживаемости ещё не зрелые', 'pale', 'Hourglass');
  }
  // 60
  {
    const s = slide(C, 'Профилактические и лечебные вакцины', 60);
    const w = colW(2);
    for (const [k, fill, t, its, art] of [[0, BLUE, 'Профилактические', ['ВПЧ, гепатит B', 'Предотвращают инфекцию и связанные с ней опухоли'], 'shield'], [1, WHITE, 'Лечебные', ['Направлены против существующей опухоли', 'Исследуются для конкретных заболеваний и ситуаций'], 'microscope']]) {
      const x = colX(2, k), dark = fill === BLUE; card(s, x, TOP, w, BOT - TOP, fill);
      ill(s, art, x + w - 32 - 110, TOP + 24, 110);
      T(s, t, x + 32, TOP + 40, w - 200, 56, { font: FX, size: 28, color: dark ? WHITE : INK, valign: 'middle' });
      await rows(s, its.map((q, i) => ({ i: i ? 'ShieldCheck' : 'Syringe', t: q })), x + 24, TOP + 160, w - 48, BOT - TOP - 184, { fill: dark ? WHITE : BG, size: 20 });
    }
  }
  // 61
  {
    const s = slide(C, 'Жидкостная биопсия и ctDNA', 61);
    card(s, X0, TOP, CW, 80, BLUE);
    await ic(s, 'Droplet', X0 + 16, TOP + 16, 48, WHITE, BLUE);
    T(s, 'Опухолевую ДНК можно находить в крови', X0 + 84, TOP, CW - 120, 80, { font: FX, size: 22, color: WHITE, valign: 'middle' });
    const ty = TOP + 80 + 32;
    T(s, 'ВОЗМОЖНЫЕ ПРИМЕНЕНИЯ', X0, ty, 500, 20, { font: FS, size: 11, color: BLUE, cs: 3 });
    const lw = 808, rx = X0 + lw + G, rw = CW - lw - G;
    T(s, 'ЧТО ВАЖНО', rx, ty, 400, 20, { font: FS, size: 11, color: 'C2389F', cs: 3 });
    await tiles(s, [{ i: 'Dna', t: 'Молекулярный профиль' }, { i: 'Activity', t: 'Мониторинг' }, { i: 'Search', t: 'Минимальная остаточная болезнь' }], 3, X0, ty + 32, lw, BOT - ty - 32, { size: 20, vb: true });
    await tiles(s, [{ i: 'TriangleAlert', t: 'Не все назначения на основе ctDNA уже улучшают исходы', fill: PINK }], 1, rx, ty + 32, rw, BOT - ty - 32, { size: 20, icbg: WHITE, icfg: INK, vb: true });
  }
  // 62
  {
    const s = slide(C, 'Оптимальный план', 62);
    const it = [['ShieldCheck', 'Снизить модифицируемые факторы риска'], ['CalendarCheck', 'Определить подходящие по возрасту скрининговые исследования'], ['Dna', 'Уточнить семейную историю и специальные факторы риска'], ['Stethoscope', 'Обращаться к врачу при новых симптомах']];
    await tiles(s, it.map((q, i) => ({ i: q[0], n: String(i + 1).padStart(2, '0'), t: q[1], fill: i === 3 ? BLUE : WHITE })), 4, X0, TOP, CW, BOT - TOP, { size: 26, vb: true });
  }
  divider(63, 'Как в этом всём разобраться?', 'compass');
  // 64
  {
    const s = slide(C, 'Тест SCREEN фонда «Не напрасно»', 64);
    T(s, 'Персональные рекомендации по профилактике и ранней диагностике рака', X0, 120, 1000, 28, { font: FM, size: 16, color: MUT, valign: 'middle' });
    const st = ['Пройдите тест', 'Получите рекомендации и график обследований', 'Обратитесь к эксперту, если остались вопросы'], ics = ['Smartphone', 'CalendarCheck', 'MessageCircle'];
    const w = 300, y0 = 168, h = MAINB - y0;
    for (let i = 0; i < 3; i++) {
      const x = X0 + i * (w + 30), dark = i === 0; card(s, x, y0, w, h, dark ? BLUE : WHITE);
      T(s, String(i + 1), x + 28, y0 + 28, 60, 56, { font: FN, bold: true, size: 32, color: dark ? LIME : BLUE, valign: 'middle' });
      await ic(s, ics[i], x + w - 28 - 52, y0 + 28, 52, dark ? WHITE : PALE, BLUE);
      T(s, st[i], x + 28, y0 + 120, w - 56, h - 148, { font: FX, size: 22, color: dark ? WHITE : INK, valign: 'bottom' });
      if (i < 2) s.addImage({ data: await icon('ArrowRight', BLUE), x: p(x + w + 2), y: p(y0 + h / 2 - 13), w: p(26), h: p(26) });
    }
    const ax = X0 + 3 * (w + 30) - 10, aw = X0 + CW - ax; card(s, ax, y0, aw, h, LIME); ill(s, 'mobile_phone', ax + (aw - 150) / 2, y0 + (h - 150) / 2, 150);
    await note(s, 'Тест учитывает возраст и факторы риска, в том числе наследственность', 'pale', 'Dna');
  }
  // 65
  {
    const s = slide(C, 'Пройдите тест SCREEN', 65);
    const lw = 760; card(s, X0, TOP, lw, BOT - TOP, BLUE);
    T(s, 'Получите рекомендации и график обследований', X0 + 48, TOP + 48, lw - 96, 150, { font: FNX, size: 32, color: WHITE, ls: 1.15 });
    T(s, 'nenaprasno.ru/screen', X0 + 48, TOP + 240, lw - 96, 56, { font: FX, size: 28, color: LIME, valign: 'middle' });
    await ic(s, 'Smartphone', X0 + 48, BOT - 48 - 56, 56, WHITE, BLUE);
    T(s, 'Наведите камеру телефона на QR-код', X0 + 124, BOT - 48 - 56, 500, 56, { font: FS, size: 18, color: PALE, valign: 'middle' });
    const rx = X0 + lw + G, rw = CW - lw - G; card(s, rx, TOP, rw, BOT - TOP);
    s.addImage({ path: path.join(D, 'src/image4.png'), x: p(rx + (rw - 330) / 2), y: p(TOP + (BOT - TOP - 330) / 2), w: p(330), h: p(330) });
  }
  await plan(66);
  divider(67, 'Скрининг спасает жизни', 'red_heart');
  // 68
  {
    const s = slide(K, null, 68);
    T(s, 'Спасибо за внимание!', 56, 150, 720, 150, { font: FNX, size: 42, color: WHITE, ls: 1.1 });
    T(s, 'Ваши вопросы', 56, 320, 600, 56, { font: FX, size: 30, color: LIME, valign: 'middle' });
    s.addImage({ path: path.join(D, 'polina-sq.jpg'), x: p(56), y: p(468), w: p(120), h: p(120), rounding: true });
    T(s, 'Шило Полина Сергеевна', 200, 474, 520, 36, { font: FX, size: 20, color: WHITE, valign: 'middle' });
    T(s, '@doc_shilo', 200, 516, 520, 30, { font: FS, size: 17, color: PALE, valign: 'middle' });
    T(s, 'doc-shilo.ru', 200, 550, 520, 30, { font: FS, size: 17, color: PALE, valign: 'middle' });
    card(s, 840, 150, 384, 438, WHITE, { shadow: false });
    s.addImage({ path: path.join(D, 'src/image5.png'), x: p(840 + 32), y: p(150 + (438 - 320) / 2), w: p(320), h: p(320) });
  }
  await pres.writeFile({ fileName: OUT });
  console.log('ok', OUT, pres.slides.length);
})();
