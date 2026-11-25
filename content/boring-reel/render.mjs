import { createRequire } from 'module'; import { execFileSync } from 'child_process';
const require = createRequire(import.meta.url);
const { chromium } = require(require('path').join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
import { fileURLToPath } from 'url';
import path from 'path';
const D = path.dirname(fileURLToPath(import.meta.url));
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await p.goto('file://' + D + '/cards/cards.html');
for (const el of await p.$$('.c')) {
  const id = await el.getAttribute('id');
  await el.screenshot({ path: `${D}/cards/${id}.png`, omitBackground: true });
}
// плашка поста и заголовок «Комменты»
await p.goto('file://' + D + '/cards/post.html');
await (await p.$('#post')).screenshot({ path: `${D}/cards/post.png`, omitBackground: true });
await (await p.$('#hdr')).screenshot({ path: `${D}/cards/hdr.png`, omitBackground: true });
await b.close();
