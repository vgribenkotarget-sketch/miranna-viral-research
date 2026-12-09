// node render.mjs — slide-NN.html -> slide-NN.png (1080×1350); playwright из глобальных пакетов npm
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readdirSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
for (const f of readdirSync(dir).filter(f => new RegExp('^' + (process.env.LI === '1' ? 'li-slide' : 'slide') + '-\\d+\\.html$').test(f)).sort()) {
  await page.goto('file://' + path.join(dir, f));
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
}
await browser.close();
