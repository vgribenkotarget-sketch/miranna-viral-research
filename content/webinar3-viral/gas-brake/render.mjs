// node render.mjs [--preview] — index.html (window.render(t)) -> кадры -> reel-gas-brake.mp4 (FFMPEG=путь)
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const FPS = 30, DUR = 16;
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.join(dir, 'index.html')); await p.evaluate(() => document.fonts.ready);
if (process.argv.includes('--preview')) {
  for (const t of [1, 5, 7.5, 11.5, 14]) { await p.evaluate(x => window.render(x), t); await p.screenshot({ path: path.join(dir, `prev-${t}.png`) }); }
} else {
  const tmp = path.join(dir, '.frames'); rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp);
  for (let f = 0; f < FPS * DUR; f++) { await p.evaluate(x => window.render(x), f / FPS); await p.screenshot({ path: path.join(tmp, `f${String(f).padStart(4, '0')}.png`) }); }
  execFileSync(process.env.FFMPEG, ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, 'f%04d.png'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', path.join(dir, 'reel-gas-brake.mp4')]);
  rmSync(tmp, { recursive: true, force: true });
}
await b.close();
