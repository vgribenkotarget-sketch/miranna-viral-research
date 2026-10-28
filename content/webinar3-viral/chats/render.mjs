// node render.mjs — chat-N.html -> chat-N.png (1080x1350)
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readdirSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const f of readdirSync(dir).filter(f => /^chat-\d+\.html$/.test(f)).sort()) {
  await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
}
await b.close();
