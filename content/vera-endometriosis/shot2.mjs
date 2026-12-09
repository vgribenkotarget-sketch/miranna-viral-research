import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const [file, out, img, W] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const p = await b.newPage({ viewport: { width: +W, height: 1600 }, deviceScaleFactor: 2 });
await p.route(/^https?:/, r => r.abort());
await p.goto('file://' + file, { waitUntil: 'load', timeout: 60000 }).catch(() => {});
const box = await p.evaluate(({ img }) => {
  const h1 = document.querySelector('h1');
  h1.innerText = 'Учёные раскрыли «идеальные» пропорции женского тела и почему Сидни Суини им соответствует';
  const im = [...document.querySelectorAll('img')].find(i => (i.alt || '').includes('Sydney'));
  im.src = img; im.removeAttribute('srcset'); im.style.width = '100%'; im.style.height = 'auto';
  return null;
}, { img: 'file://' + img });
await p.waitForTimeout(800);
const r = await p.evaluate(() => {
  const h1 = document.querySelector('h1').getBoundingClientRect();
  const im = [...document.querySelectorAll('img')].find(i => (i.alt || '').includes('Sydney')).getBoundingClientRect();
  const lg = [...document.querySelectorAll('img,svg,a')].filter(e => /logo/i.test((e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className) + ' ' + (e.alt || '') + ' ' + (e.id || ''))).map(e => e.getBoundingClientRect()).filter(x => x.width > 100);
  const date = [...document.querySelectorAll('*')].find(e => e.childElementCount < 3 && /Published/.test(e.textContent) && e.textContent.length < 80);
  return { h1: [h1.top, h1.bottom, h1.left, h1.right], logo: lg.map(x => [x.top, x.bottom, x.left, x.right]), date: date ? [date.getBoundingClientRect().top, date.getBoundingClientRect().bottom] : null };
});
console.log(JSON.stringify(r));
await p.screenshot({ path: out, fullPage: true });
await b.close();
