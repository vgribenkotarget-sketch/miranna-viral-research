// Synthesizes the UI sound effects used by the Reel.
// External SFX CDNs are blocked by this environment's egress policy, so the
// clicks / pops / error buzz are generated here as plain 16-bit mono WAVs.
import { writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const SR = 44100;
const OUT = new URL("../public/sfx/", import.meta.url).pathname;
mkdirSync(OUT, { recursive: true });

const wav = (samples) => {
  const data = Buffer.alloc(samples.length * 2);
  samples.forEach((s, i) => {
    const v = Math.max(-1, Math.min(1, s));
    data.writeInt16LE(Math.round(v * 32767), i * 2);
  });
  const header = Buffer.alloc(44);
  header.write("RIFF", 0);
  header.writeUInt32LE(36 + data.length, 4);
  header.write("WAVE", 8);
  header.write("fmt ", 12);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(1, 22);
  header.writeUInt32LE(SR, 24);
  header.writeUInt32LE(SR * 2, 28);
  header.writeUInt16LE(2, 32);
  header.writeUInt16LE(16, 34);
  header.write("data", 36);
  header.writeUInt32LE(data.length, 40);
  return Buffer.concat([header, data]);
};

const build = (seconds, fn) => {
  const n = Math.round(seconds * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) out[i] = fn(i / SR, i, n) || 0;
  // gentle fade-out on the last 4 ms so nothing clicks at the tail
  const fade = Math.min(Math.round(0.004 * SR), n);
  for (let i = 0; i < fade; i++) out[n - 1 - i] *= i / fade;
  return out;
};

const decay = (t, tau) => Math.exp(-t / tau);
const noise = () => Math.random() * 2 - 1;

// one-pole low-pass, used to take the fizz off white noise
const lowpass = (arr, cutoff) => {
  const a = Math.exp((-2 * Math.PI * cutoff) / SR);
  let prev = 0;
  return arr.map((v) => (prev = v * (1 - a) + prev * a));
};

const sounds = {
  // single keystroke in the search field
  key: build(0.06, (t) =>
    (noise() * 0.5 + Math.sin(2 * Math.PI * 2200 * t) * 0.5) * decay(t, 0.008) * 0.55,
  ),
  // sticker popping onto the page
  pop: build(0.14, (t) => {
    const f = 380 + 900 * (1 - decay(t, 0.03));
    return Math.sin(2 * Math.PI * f * t) * decay(t, 0.035) * 0.6;
  }),
  // mouse click on a product
  click: build(0.08, (t) =>
    (noise() * 0.7 + Math.sin(2 * Math.PI * 1600 * t) * 0.3) * decay(t, 0.006) * 0.7,
  ),
  // product flying into the cart
  swoosh: build(0.3, (t, i, n) => {
    const bell = Math.sin(Math.PI * (i / n)) ** 1.6;
    return noise() * bell * 0.45;
  }),
  // added-to-cart confirmation
  cart: build(0.4, (t) =>
    (Math.sin(2 * Math.PI * 1318.5 * t) * 0.6 + Math.sin(2 * Math.PI * 1975.5 * t) * 0.4) *
    decay(t, 0.09) *
    0.5,
  ),
  // hard failure buzz: three gated low pulses
  error: build(0.75, (t) => {
    const gate = t % 0.2 < 0.13 && t < 0.62 ? 1 : 0;
    const square = Math.sign(Math.sin(2 * Math.PI * 124 * t)) * 0.5;
    const sub = Math.sin(2 * Math.PI * 62 * t) * 0.5;
    return (square + sub) * gate * decay(t, 0.9) * 0.55;
  }),
  // soft resolve under the payoff card
  chime: build(1.1, (t) =>
    (Math.sin(2 * Math.PI * 523.25 * t) * 0.45 +
      Math.sin(2 * Math.PI * 659.25 * t) * 0.32 +
      Math.sin(2 * Math.PI * 987.77 * t) * 0.23) *
    decay(t, 0.34) *
    0.42,
  ),
};

sounds.swoosh = lowpass(Array.from(sounds.swoosh), 2600);

for (const [name, samples] of Object.entries(sounds)) {
  const file = join(OUT, `${name}.wav`);
  writeFileSync(file, wav(Array.from(samples)));
  console.log(name, `${(Array.from(samples).length / SR).toFixed(2)}s`);
}
