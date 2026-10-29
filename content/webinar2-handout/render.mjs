// node render.mjs — handout.html -> pamyatka-vrach.pdf (A4) + проверка переполнения страниц
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const p = await b.newPage();
await p.goto('file://' + path.join(dir, 'handout.html')); await p.evaluate(() => document.fonts.ready);
const over = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((s, i) => {
  const foot = s.querySelector('.foot').getBoundingClientRect().top;
  const last = [...s.children].filter(c => !c.classList.contains('foot') && !c.classList.contains('top')).pop().getBoundingClientRect().bottom;
  return `стр.${i + 1}: низ контента ${Math.round(last - s.getBoundingClientRect().top)}px, подвал ${Math.round(foot - s.getBoundingClientRect().top)}px`;
}));
console.log(over.join('\n'));
await p.pdf({ path: path.join(dir, 'pamyatka-vrach.pdf'), format: 'A4', printBackground: true });
await b.close();
