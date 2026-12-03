import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1920 } });
await p.goto('file://' + path.join(dir, 'kit2.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const out={n1:'09-oblozhka-shary-1200x630.png',n2:'10-oblozhka-shary-bez-teksta-1200x630.png',n3:'11-kvadrat-shary-1080x1080.png',n4:'12-post-shary-1080x1350.png',n5:'13-stories-shary-1080x1920.png'};
for (const [id,f] of Object.entries(out)) await (await p.$('#'+id)).screenshot({ path: path.join(dir, f) });
await b.close();
