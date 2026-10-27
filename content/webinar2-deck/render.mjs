// node render.mjs [out.pdf] — deck.html -> PDF (+ PNG-превью при PREVIEW=1); playwright из глобальных пакетов npm
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const root = execFileSync('npm', ['root', '-g']).toString().trim();
const { chromium } = require(path.join(root, 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const out = process.argv[2] || path.join(dir, 'miranna-perimenopause-metalnikova.pdf');
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
await page.goto('file://' + path.join(dir, 'deck.html'));
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(500);
await page.pdf({ path: out, width: '1280px', height: '720px', printBackground: true });
if (process.env.PREVIEW) {
  const pv = path.join(dir, 'preview'); mkdirSync(pv, { recursive: true });
  const n = await page.locator('section.s').count();
  for (let i = 0; i < n; i++) await page.locator('section.s').nth(i).screenshot({ path: path.join(pv, `p-${String(i + 1).padStart(2, '0')}.png`) });
}
await browser.close();
