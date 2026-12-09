// node render.mjs — banner.html -> noborders-1080.png (1080x1080) и noborders.png (800x800)
import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
for (const [w, scale, out] of [[1080, 1, 'noborders-1080.png'], [1080, 800 / 1080, 'noborders.png']]) {
  const p = await b.newPage({ viewport: { width: w, height: w }, deviceScaleFactor: scale });
  await p.goto('file://' + path.join(dir, 'banner.html')); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(dir, out) }); await p.close();
}
await b.close();
