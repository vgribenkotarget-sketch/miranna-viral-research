// node render.mjs [out.pdf] — deck.html -> PDF: каждый слайд печатается отдельно (без разрывов сеток при печати),
// затем страницы склеиваются (merge.py). PREVIEW=1 — PNG-превью снимаются с готового PDF.
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const root = execFileSync('npm', ['root', '-g']).toString().trim();
const { chromium } = require(path.join(root, 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const out = process.argv[2] || path.join(dir, 'miranna-perimenopause-metalnikova.pdf');
const tmp = path.join(dir, '.pages'); rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp);
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
await page.emulateMedia({ media: 'screen' });
await page.goto('file://' + path.join(dir, 'deck.html'));
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(500);
const n = await page.locator('section.s').count();
for (let i = 0; i < n; i++) {
  await page.evaluate((k) => document.querySelectorAll('section.s').forEach((s, j) => { s.style.display = j === k ? '' : 'none'; }), i);
  await page.pdf({ path: path.join(tmp, `${String(i + 1).padStart(2, '0')}.pdf`), width: '1280px', height: '720px', printBackground: true, pageRanges: '1' });
}
await browser.close();
execFileSync('python3', [path.join(dir, 'merge.py'), tmp, out, process.env.PREVIEW ? path.join(dir, 'preview') : ''], { stdio: 'inherit' });
rmSync(tmp, { recursive: true, force: true });
