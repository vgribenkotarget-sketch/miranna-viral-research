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
await p.setContent(`<html><head><meta charset=utf-8></head><body style="margin:0;background:transparent">
<div id="post" style="width:760px;font-family:sans-serif;text-align:center;color:#fff">
 <div style="font:700 46px sans-serif;text-shadow:0 2px 6px #0008;margin-bottom:6px">Пост:</div>
 <div style="background:rgba(40,40,40,.62);border-radius:10px;padding:16px 70px 18px 26px;position:relative;font:500 38px/1.3 sans-serif">
  Мне скучно. Напишите самую дичь, которую вы делали для своего здоровья
  <div style="position:absolute;right:16px;top:14px;font:400 30px sans-serif">❤️</div>
  <div style="position:absolute;right:14px;bottom:12px;font:400 20px sans-serif;color:#ddd">14,8 тыс.</div></div></div>
<div id="hdr" style="width:1080px;text-align:center;font:800 54px sans-serif;color:#fff;padding:10px">КОММЕНТЫ 💅</div>
</body></html>`);
await (await p.$('#post')).screenshot({ path: `${D}/cards/post.png`, omitBackground: true });
await (await p.$('#hdr')).screenshot({ path: `${D}/cards/hdr.png`, omitBackground: true });
await b.close();
