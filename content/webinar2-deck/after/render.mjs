// node render.mjs — about.html -> about.pdf (1920x1080) + about.png
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
await p.goto('file://' + path.join(dir, 'about.html')); await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: path.join(dir, 'about.png') });
await p.pdf({ path: path.join(dir, 'about.pdf'), width: '1920px', height: '1080px', printBackground: true });
await b.close();
