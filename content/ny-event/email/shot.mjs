import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch();
for (const [w, n] of [[700, 'preview-v2-desktop.png'], [390, 'preview-v2-mobile.png']]) {
  const p = await b.newPage({ viewport: { width: w, height: 900 } });
  await p.goto('file://' + path.join(dir, '_preview.html')); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(dir, n), fullPage: true }); }
await b.close();
