import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, interpolate, Easing, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";

for (const s of ["cyrillic", "latin"]) loadFont({ family: "Caveat", url: staticFile(`fonts/Caveat-700-${s}.woff2`), weight: "400 700" });
for (const s of ["cyrillic", "latin"]) loadFont({ family: "JBM", url: staticFile(`fonts/JetBrainsMono-800-${s}.woff2`), weight: "800" });

// "Upside Down" ~106.9 BPM at 30 fps
const B = (30 * 60) / 106.9;
const BAR = 4 * B;
const AUDIO_OFFSET = 7;
export const STORY_TOTAL = Math.round(14 * BAR);

const INK = "#1C1B22", ORANGE = "#F06034", BLUE = "#2F5BD8", PINK = "#FDB8F6", LIME = "#D4FF3A", PAPER = "#F7F3EC";
const HAND = "Caveat", MONO = "JBM";
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const popE = Easing.bezier(0.34, 1.56, 0.64, 1);
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const io = (f: number, a: number[], b: number[], e = ease) => interpolate(f, a, b, { ...cl, easing: e });

/* ---------- textures & doodles ---------- */
const Paper: React.FC<{ color?: string }> = ({ color = PAPER }) => (
  <AbsoluteFill style={{ background: color }}>
    <svg width="1080" height="1920" style={{ position: "absolute", opacity: 0.35 }}>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" /><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.4  0 0 0 0 0.35  0 0 0 0.18 0" /></filter>
      <rect width="1080" height="1920" filter="url(#grain)" />
    </svg>
  </AbsoluteFill>
);

// Draw-on stroke: dash offset driven by frame.
const draw = (f: number, start: number, len = 14) => ({ strokeDasharray: 1000, strokeDashoffset: io(f, [start, start + len], [1000, 0]) });

const Heart: React.FC<{ x: number; y: number; s?: number; c?: string; at?: number }> = ({ x, y, s = 1, c = BLUE, at = 0 }) => {
  const f = useCurrentFrame();
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible" }} width={160 * s} height={140 * s} viewBox="0 0 160 140">
      <path d="M80 128 C 20 88, 4 52, 26 24 C 46 2, 74 12, 80 38 C 88 10, 120 0, 138 24 C 158 54, 132 92, 80 128 Z" fill="none" stroke={c} strokeWidth={5} strokeLinecap="round" pathLength={1000} style={draw(f, at, 16)} />
    </svg>
  );
};

const Rays: React.FC<{ x: number; y: number; s?: number; at?: number; rot?: number }> = ({ x, y, s = 1, at = 0, rot = 0 }) => {
  const f = useCurrentFrame();
  const lines = [[0, 0, 70, -40], [10, 40, 100, 30], [0, 85, 80, 115], [-20, -55, 20, -120], [-30, 120, 10, 175]];
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", transform: `rotate(${rot}deg) scale(${s})` }} width="200" height="200">
      {lines.map(([a, b, c2, d], i) => <line key={i} x1={a} y1={b} x2={c2} y2={d} stroke={ORANGE} strokeWidth={7} strokeLinecap="round" pathLength={1000} style={draw(f, at + i * 2, 8)} />)}
    </svg>
  );
};

const Flower: React.FC<{ x: number; y: number; s?: number; at?: number; rot?: number }> = ({ x, y, s = 1, at = 0, rot = 0 }) => {
  const f = useCurrentFrame();
  const k = io(f, [at, at + 10], [0, 1], popE);
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", transform: `rotate(${rot + (1 - k) * -40}deg) scale(${s * k})`, transformOrigin: "100px 100px" }} width="200" height="200" viewBox="0 0 200 200">
      {[0, 72, 144, 216, 288].map((r) => (
        <path key={r} transform={`rotate(${r} 100 100)`} d="M100 96 C 72 70, 74 18, 100 14 C 128 18, 128 70, 100 96 Z" fill={PINK} stroke={ORANGE} strokeWidth={4} />
      ))}
      <circle cx="100" cy="100" r="17" fill={ORANGE} />
    </svg>
  );
};

const Star: React.FC<{ x: number; y: number; s?: number; at?: number; c?: string }> = ({ x, y, s = 1, at = 0, c = ORANGE }) => {
  const f = useCurrentFrame();
  const k = io(f, [at, at + 8], [0, 1], popE);
  return (
    <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", transform: `scale(${s * k}) rotate(${f * 1.5}deg)` }} width="80" height="80" viewBox="-40 -40 80 80">
      <path d="M0 -36 L8 -8 L36 0 L8 8 L0 36 L-8 8 L-36 0 L-8 -8 Z" fill={c} />
    </svg>
  );
};

const Tape: React.FC<{ x: number; y: number; w?: number; rot?: number }> = ({ x, y, w = 260, rot = -4 }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, height: 70, background: "rgba(212,255,58,.78)", transform: `rotate(${rot}deg)`, boxShadow: "0 2px 6px rgba(0,0,0,.08)",
    clipPath: "polygon(2% 0,98% 4%,100% 30%,97% 55%,100% 80%,97% 100%,3% 96%,0 70%,3% 45%,0 18%)" }} />
);

const Hand: React.FC<{ x: number; y: number; size?: number; c?: string; at?: number; rot?: number; w?: number; children: React.ReactNode }> = ({ x, y, size = 72, c = BLUE, at = 0, rot = 0, w = 900, children }) => {
  const f = useCurrentFrame();
  const t = io(f, [at, at + 14], [0, 100]);
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, fontFamily: HAND, fontWeight: 700, fontSynthesis: "none", fontVariationSettings: "'wght' 700", fontSize: size, lineHeight: 1.05, color: c, transform: `rotate(${rot}deg)`,
      clipPath: `inset(-20% ${100 - t}% -20% -5%)` }}>{children}</div>
  );
};

// Wavy hand-drawn frame around content.
const Wavy: React.FC<{ x: number; y: number; w: number; h: number; at?: number; rot?: number; children: React.ReactNode }> = ({ x, y, w, h, at = 0, rot = 0, children }) => {
  const f = useCurrentFrame();
  const k = io(f, [at, at + 12], [0, 1]);
  const pad = 46, amp = 16, step = 46;
  let d = "";
  const W = w + 2 * pad, H = h + 2 * pad;
  for (let px = 0; px <= W; px += step) d += `${px === 0 ? "M" : "L"}${px} ${pad / 2 + (Math.round(px / step) % 2 ? amp : -amp)} `;
  for (let py = 0; py <= H; py += step) d += `L${W - pad / 2 + (Math.round(py / step) % 2 ? amp : -amp)} ${py} `;
  for (let px = W; px >= 0; px -= step) d += `L${px} ${H - pad / 2 + (Math.round(px / step) % 2 ? amp : -amp)} `;
  for (let py = H; py >= 0; py -= step) d += `L${pad / 2 + (Math.round(py / step) % 2 ? amp : -amp)} ${py} `;
  return (
    <div style={{ position: "absolute", left: x - pad, top: y - pad, width: W, height: H, transform: `rotate(${rot}deg) scale(${0.85 + 0.15 * k})`, opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute", overflow: "visible" }}>
        <path d={d} fill="none" stroke={BLUE} strokeWidth={14} strokeLinejoin="round" strokeLinecap="round" />
      </svg>
      <div style={{ position: "absolute", left: pad, top: pad, width: w, height: h, overflow: "hidden", outline: `6px solid ${BLUE}` }}>{children}</div>
    </div>
  );
};

const Clip: React.FC<{ v: string; from: number; origin?: string; zoom?: number }> = ({ v, from, origin = "50% 50%", zoom = 1 }) => (
  <OffthreadVideo src={staticFile(`clips/${v}.mp4`)} muted trimBefore={Math.round(from * 30)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${zoom})`, transformOrigin: origin }} />
);

// Swaps clips inside a box on given frames.
const Swaps: React.FC<{ items: [number, string, number, string?][] }> = ({ items }) => {
  const f = useCurrentFrame();
  return <>{items.map(([at, v, from, o], i) => {
    const end = items[i + 1]?.[0] ?? 99999;
    if (f < at - 8 || f >= end) return null;
    return <Sequence key={i} from={Math.round(at)} layout="none"><AbsoluteFill style={{ opacity: f >= at ? 1 : 0 }}><Clip v={v} from={from} origin={o} /></AbsoluteFill></Sequence>;
  })}</>;
};

const Seq: React.FC<{ dir: string; prefix: string; start: number; n: number; speed?: number; style: React.CSSProperties }> = ({ dir, prefix, start, n, speed = 1, style }) => {
  const f = useCurrentFrame();
  const i = Math.max(0, Math.min(n - 1, Math.floor((f - start) * speed)));
  return <Img src={staticFile(`${dir}/${prefix}${String(i).padStart(3, "0")}.png`)} style={{ position: "absolute", ...style }} />;
};

const Plate: React.FC<{ dark?: boolean }> = ({ dark = true }) => (
  <div style={{ position: "absolute", top: 90, left: 70, display: "flex", alignItems: "center", gap: 14 }}>
    <Img src={staticFile("logo.png")} style={{ width: 52, height: 52, borderRadius: 14 }} />
    <span style={{ fontFamily: MONO, fontWeight: 800, fontSize: 24, letterSpacing: "0.12em", color: dark ? INK : "#fff" }}>ПАРТНЁР MAMA FEST 2026</span>
  </div>
);

/* ---------- scene 1: calendar ---------- */
const Calendar: React.FC = () => {
  const f = useCurrentFrame();
  const z = io(f, [0, 30], [1.3, 1]);
  const girl = io(f, [B * 1.6, B * 1.6 + 14], [0, 1], popE);
  const cell = 460, gx = 540 - 1.5 * cell, gy = 160;
  const nums: [number, number, string][] = [[0, 0, "27"], [1, 0, "28"], [2, 0, "29"], [0, 1, "3"], [1, 1, "4"], [2, 1, "5"], [0, 2, "10"], [1, 2, "11"], [2, 2, "12"]];
  const cx = gx + cell, cy = gy + cell; // today's cell
  return (
    <AbsoluteFill>
      <Paper color="#FBFAF7" />
      <AbsoluteFill style={{ transform: `rotate(-7deg) scale(${z})`, transformOrigin: "50% 45%" }}>
        <svg width="1600" height="1700" style={{ position: "absolute", left: gx - 300, top: gy - 300, overflow: "visible" }}>
          {[0, 1, 2, 3, 4, 5].map((i) => <line key={"h" + i} x1={0} y1={300 + (i - 0) * cell} x2={1600} y2={300 + i * cell} stroke={INK} strokeWidth={4} pathLength={1000} style={draw(f, i * 2, 16)} />)}
          {[0, 1, 2, 3].map((i) => <line key={"v" + i} x1={300 + i * cell} y1={0} x2={300 + i * cell} y2={1700} stroke={INK} strokeWidth={4} pathLength={1000} style={draw(f, 4 + i * 2, 16)} />)}
        </svg>
        {nums.map(([c, r, n]) => (
          <div key={n} style={{ position: "absolute", left: gx + (c + 1) * cell - (n.length > 1 ? 82 : 56), top: gy + r * cell + 18, fontFamily: MONO, fontWeight: 800, fontSize: n === "4" ? 0 : 40, color: INK, opacity: io(f, [8, 16], [0, 1]) }}>{n}</div>
        ))}
        <div style={{ position: "absolute", left: cx + 26, top: cy + 26, fontFamily: MONO, fontWeight: 800, fontSize: 60, lineHeight: 1.0, color: INK, clipPath: `inset(0 ${100 - io(f, [12, 26], [0, 100])}% 0 0)` }}>
          MAMA<br />FEST<br />ДЕНЬ!
        </div>
        <div style={{ position: "absolute", left: cx + cell - 190, top: cy + 14, width: 170, textAlign: "right", fontFamily: MONO, fontWeight: 800, color: ORANGE, opacity: io(f, [14, 22], [0, 1]) }}>
          <div style={{ fontSize: 110, lineHeight: 0.9 }}>4</div><div style={{ fontSize: 30 }}>ОКТ 2026</div>
        </div>
        <Hand x={gx + 175} y={cy + 110} size={48} at={30} c={INK} w={280} rot={2}>собрать<br />сумку малыша</Hand>
        <Hand x={gx + 2 * cell + 26} y={cy + 120} size={48} at={36} c={INK} w={420} rot={-2}>рассказать<br />подругам!!</Hand>
        <Hand x={gx + 175} y={cy + cell + 100} size={48} at={40} c={BLUE} w={280} rot={-3}>Бишкек ·<br />Технопарк</Hand>
        <Heart x={gx + 190} y={cy + 270} s={0.7} at={34} />
        <Rays x={cx + cell - 20} y={cy - 60} at={24} />
        <svg style={{ position: "absolute", left: cx + cell - 175, top: cy + 2, overflow: "visible" }} width="170" height="170">
          <ellipse cx="85" cy="78" rx="88" ry="80" fill="none" stroke={ORANGE} strokeWidth={6} pathLength={1000} style={draw(f, 18, 14)} />
        </svg>
      </AbsoluteFill>
      {/* the girl wakes up and pops out of "4 October" */}
      <div style={{ position: "absolute", left: -40, top: 780, width: 860, height: 820, transform: `translateY(${(1 - girl) * 220}px) scale(${0.35 + 0.65 * girl}) rotate(${(1 - girl) * -8 + 4}deg)`, transformOrigin: "50% 100%", opacity: girl > 0 ? 1 : 0 }}>
        <Seq dir="wake" prefix="w" start={Math.round(B * 1.6)} n={108} style={{ left: 0, top: 0, width: 860 }} />
        <Tape x={480} y={-24} w={260} rot={-5} />
      </div>
      <Hand x={80} y={1560} size={96} at={Math.round(B * 2.6)} c={INK} rot={-4} w={950}>сегодня тот самый день ♡</Hand>
    </AbsoluteFill>
  );
};

/* ---------- scene 2: the Mama Fest door ---------- */
const Door: React.FC = () => {
  const f = useCurrentFrame();
  const open = io(f, [B * 1.0, B * 1.0 + 16], [0, 1], Easing.bezier(0.6, 0, 0.2, 1));
  const walkStart = Math.round(B * 1.4);
  const w = io(f, [walkStart, Math.round(BAR * 2) - 4], [0, 1], Easing.bezier(0.4, 0, 0.9, 0.7));
  const dx = 290, dy = 520, dw = 500, dh = 900;
  const leaf = (side: "l" | "r") => (
    <div style={{ position: "absolute", left: side === "l" ? 0 : dw / 2, top: 0, width: dw / 2, height: dh, transformOrigin: side === "l" ? "0% 50%" : "100% 50%",
      transform: `perspective(1400px) rotateY(${(side === "l" ? -1 : 1) * 105 * open}deg)`, background: LIME, border: `6px solid ${INK}`, borderRadius: 6, boxSizing: "border-box" }}>
      {[40, 480].map((t) => <div key={t} style={{ position: "absolute", left: 30, right: 30, top: t, height: t === 40 ? 400 : 360, border: `5px solid ${INK}`, borderRadius: 14, background: "#E8FFA0" }} />)}
      {[[70, 120], [140, 220], [60, 300], [150, 560], [80, 660], [140, 760]].map(([x, y], i) => (
        <svg key={i} style={{ position: "absolute", left: x, top: y }} width="56" height="50" viewBox="0 0 160 140"><path d="M80 128 C 20 88, 4 52, 26 24 C 46 2, 74 12, 80 38 C 88 10, 120 0, 138 24 C 158 54, 132 92, 80 128 Z" fill={ORANGE} /></svg>
      ))}
      <div style={{ position: "absolute", top: dh / 2 - 20, [side === "l" ? "right" : "left"]: 18, width: 16, height: 46, borderRadius: 8, background: INK } as React.CSSProperties} />
    </div>
  );
  return (
    <AbsoluteFill>
      {/* striped wallpaper + floor */}
      <AbsoluteFill style={{ background: `repeating-linear-gradient(90deg, #FFD9F7 0 46px, #FFF2FC 46px 92px)` }} />
      <Paper color="transparent" />
      <svg width="1080" height="560" style={{ position: "absolute", top: 1360 }}>
        <rect width="1080" height="560" fill="#F3E7D6" />
        {Array.from({ length: 12 }).map((_, i) => <line key={i} x1={540 + (i - 6) * 40} y1={0} x2={540 + (i - 6) * 210} y2={560} stroke="#C9B49A" strokeWidth={3} />)}
        {[60, 160, 300, 470].map((y) => <line key={y} x1={0} y1={y} x2={1080} y2={y} stroke="#C9B49A" strokeWidth={2} />)}
      </svg>
      <Plate />
      {/* doorway: the festival inside */}
      <div style={{ position: "absolute", left: dx, top: dy, width: dw, height: dh, overflow: "hidden", background: "#fff" }}>
        <AbsoluteFill style={{ filter: "blur(3px) brightness(1.08)" }}><Clip v="IMG_8382" from={0.5} zoom={1.5} /></AbsoluteFill>
      </div>
      {/* frame + sign */}
      <div style={{ position: "absolute", left: dx - 40, top: dy - 40, width: dw + 80, height: dh + 40, border: `10px solid ${INK}`, borderBottom: "none", borderRadius: "40px 40px 0 0", boxShadow: "inset 0 0 0 16px #fff" }} />
      <div style={{ position: "absolute", left: dx + 20, top: dy - 175, width: dw - 40, padding: "18px 0", textAlign: "center", background: "#fff", border: `6px solid ${INK}`, borderRadius: 20, transform: "rotate(-3deg)" }}>
        <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 58, color: INK, lineHeight: 1 }}>MAMA FEST</div>
        <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 52, color: ORANGE, lineHeight: 1.1 }}>2026</div>
      </div>
      <Flower x={dx - 230} y={dy + 60} s={0.8} at={6} rot={-10} />
      <Flower x={dx + dw + 40} y={dy + 260} s={0.65} at={10} rot={20} />
      <Flower x={dx - 200} y={dy + 640} s={0.6} at={14} />
      <div style={{ position: "absolute", left: dx, top: dy, width: dw, height: dh }}>{leaf("l")}{leaf("r")}</div>
      {/* she walks in, towards the camera */}
      {f >= walkStart && (
        <div style={{ position: "absolute", left: 540, top: dy + dh, transform: `translate(-50%, -100%) translateY(${w * 900}px) scale(${0.62 + w * 2.4})`, transformOrigin: "50% 100%" }}>
          <Seq dir="walk" prefix="k" start={walkStart} n={108} style={{ position: "relative", width: 560, height: 630 }} />
        </div>
      )}
      <Hand x={90} y={175} size={80} at={4} c={INK} rot={-3} w={900}>добро пожаловать ↓</Hand>
    </AbsoluteFill>
  );
};

/* ---------- scene 3: doodle photo-dump ---------- */
// Full-screen festival footage, cut on the beat, a few drawn elements on top, no caption.
const Full: React.FC<{ items: [number, string, number, string?][]; deco: React.ReactNode }> = ({ items, deco }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Swaps items={items} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 18%)" }} />
    {deco}
    <Plate dark={false} />
  </AbsoluteFill>
);

const Scribble: React.FC<{ at?: number }> = ({ at = 0 }) => {
  const f = useCurrentFrame();
  return (
    <svg width="1080" height="1920" style={{ position: "absolute", left: 0, top: 0 }}>
      <rect x="40" y="200" width="1000" height="1660" rx="40" fill="none" stroke={LIME} strokeWidth={10} strokeDasharray="2 26" strokeLinecap="round" opacity={io(f, [at, at + 8], [0, 1])} />
    </svg>
  );
};

const Dump1: React.FC = () => (
  <AbsoluteFill>
    <Paper />
    <Plate />
    <Wavy x={150} y={300} w={780} h={1040} rot={-2}>
      <Swaps items={[[0, "IMG_8379", 1.4], [B, "IMG_8385", 3.0], [B * 2, "IMG_8382", 0.2], [B * 3, "IMG_8383", 1.8]]} />
    </Wavy>
    <Flower x={-30} y={240} s={0.9} at={4} rot={-15} />
    <Flower x={850} y={1180} s={0.8} at={B} rot={25} />
    <Star x={900} y={230} s={1.2} at={B * 2} />
    <Hand x={90} y={1460} size={92} at={6} c={INK} rot={-3}>самое тёплое событие</Hand>
    <Hand x={210} y={1560} size={92} at={14} c={BLUE} rot={-3}>для мам и малышей</Hand>
  </AbsoluteFill>
);

const Framed: React.FC<{ x: number; y: number; w: number; h: number; rot: number; at: number; children: React.ReactNode }> = ({ x, y, w, h, rot, at, children }) => {
  const f = useCurrentFrame();
  const k = io(f, [at, at + 10], [0, 1], popE);
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h, borderRadius: 26, overflow: "hidden", border: `12px solid ${ORANGE}`, transform: `rotate(${rot}deg) scale(${k})`, boxShadow: "0 18px 40px rgba(0,0,0,.12)" }}>{children}</div>
  );
};

const Dump2: React.FC = () => (
  <AbsoluteFill>
    <Paper color="#FFF6FD" />
    <Plate />
    <Framed x={70} y={300} w={620} h={760} rot={-5} at={0}><Clip v="IMG_8391" from={1.0} origin="90% 40%" zoom={1.6} /></Framed>
    <Framed x={420} y={900} w={600} h={720} rot={4} at={B}><Clip v="IMG_8393" from={4.0} origin="95% 45%" zoom={1.6} /></Framed>
    <Hand x={90} y={1130} size={78} at={B * 2} c={INK} rot={-4} w={360}>психологи<br />и эксперты</Hand>
    <svg style={{ position: "absolute", left: 210, top: 1340 }} width="220" height="140"><path d="M10 10 C 60 120, 140 120, 200 70 M 170 60 L 202 68 L 190 100" fill="none" stroke={BLUE} strokeWidth={7} strokeLinecap="round" /></svg>
    <Star x={940} y={330} at={B * 1.5} c={BLUE} />
    <Heart x={760} y={300} s={0.8} at={B * 2} c={ORANGE} />
  </AbsoluteFill>
);

const Dump3a: React.FC = () => {
  const f = useCurrentFrame();
  const sticker = io(f, [0, 12], [0, 1], popE);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `repeating-linear-gradient(90deg, #FFD9F7 0 46px, #FFF2FC 46px 92px)` }} />
      <Paper color="transparent" />
      <Plate />
      <Img src={staticFile("st_8383_cut.png")} style={{ position: "absolute", left: 90, top: 380, width: 900, transform: `scale(${sticker}) rotate(${(1 - sticker) * 10 - 3}deg)` }} />
      <Tape x={360} y={350} w={300} rot={4} />
      <Flower x={-20} y={1300} s={0.9} at={6} />
      <Flower x={860} y={300} s={0.7} at={10} rot={30} />
      <Hand x={90} y={1460} size={92} at={8} c={INK} rot={-3}>мамы с малышами</Hand>
      <Hand x={330} y={1565} size={92} at={14} c={ORANGE} rot={-3}>от 0 до 3 лет</Hand>
    </AbsoluteFill>
  );
};

const Dump3b: React.FC = () => (
  <AbsoluteFill>
    <Paper />
    <Plate />
    <Wavy x={110} y={330} w={860} h={980} rot={2}>
      <Img src={staticFile("photos/IMG_8406.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "62% 40%", transform: "scale(1.5)", transformOrigin: "62% 38%" }} />
    </Wavy>
    <Star x={60} y={300} s={1.1} at={4} />
    <Star x={940} y={1250} s={0.9} at={8} c={BLUE} />
    <Hand x={80} y={1440} size={86} at={6} c={INK} rot={-3}>Miranna подарила мамам</Hand>
    <Hand x={150} y={1545} size={86} at={12} c={BLUE} rot={-3}>3 сессии с коучами ♡</Hand>
  </AbsoluteFill>
);

const Thanks: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Paper />
      <Flower x={720} y={260} s={1.2} at={2} rot={10} />
      <Flower x={-40} y={1380} s={1.0} at={6} rot={-20} />
      <Heart x={760} y={1250} s={1.1} at={10} c={ORANGE} />
      <Hand x={90} y={620} size={150} at={0} c={INK} rot={-4}>Спасибо,</Hand>
      <div style={{ position: "absolute", left: 90, top: 800, fontFamily: MONO, fontWeight: 800, fontSize: 112, lineHeight: 1, color: BLUE, clipPath: `inset(0 ${100 - io(f, [8, 22], [0, 100])}% 0 0)` }}>MAMA<br />SPACE!</div>
      <Hand x={90} y={1080} size={64} at={20} c={INK} rot={-2} w={900}>были рады стать партнёрами<br />Mama Fest 2026</Hand>
      <div style={{ position: "absolute", left: 90, top: 1300, display: "flex", alignItems: "center", gap: 16, opacity: io(f, [26, 34], [0, 1]) }}>
        <Img src={staticFile("logo.png")} style={{ width: 64, height: 64, borderRadius: 16 }} />
        <span style={{ fontFamily: "Golos", fontWeight: 700, fontSize: 36, color: INK }}>Miranna — приложение о женском здоровье</span>
      </div>
    </AbsoluteFill>
  );
};

const Whoosh: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#fff", opacity: interpolate(f, [0, 2, 7], [0, 0.85, 0], cl) }} />;
};

const H = B / 2;
const scenes: [number, React.ReactNode][] = [
  [2, <Calendar />],
  [2, <Door />],
  [1, <Full items={[[0, "IMG_8382", 2.4], [B, "IMG_8383", 0.4], [B * 2, "IMG_8381", 0.2], [B * 3, "IMG_8384", 1.4, "40% 40%"]]}
    deco={<><Flower x={-40} y={1580} s={1.1} at={4} rot={-15} /><Flower x={840} y={1660} s={0.8} at={B} rot={20} /><Star x={930} y={260} s={1.2} at={B * 2} c={LIME} /></>} />],
  [1, <Dump1 />],
  [1, <Full items={[[0, "IMG_8392", 0.3], [H, "IMG_8393", 0.4], [B, "IMG_8397", 2.0], [B + H, "IMG_8396", 1.0], [B * 2, "IMG_8392", 5.0], [B * 2 + H, "IMG_8391", 1.0], [B * 3, "IMG_8405", 26.0], [B * 3 + H, "IMG_8397", 4.6]]}
    deco={<><Scribble at={2} /><Star x={80} y={1700} at={6} c={LIME} /><Star x={960} y={1640} s={0.8} at={B * 2} c={PINK} /></>} />],
  [1, <Dump2 />],
  [1, <Full items={[[0, "IMG_8393", 3.8, "60% 60%"], [B, "IMG_8405", 9.4, "70% 80%"], [B * 2, "IMG_8405", 31.0], [B * 3, "IMG_8386", 0.1]]}
    deco={<><Heart x={760} y={1500} s={1.2} at={4} c={PINK} /><Heart x={90} y={300} s={0.7} at={B * 2} c={LIME} /></>} />],
  [1, <Dump3a />],
  [1, <Full items={[[0, "IMG_8401", 0.2, "35% 45%"], [B * 2, "IMG_8405", 1.5]]}
    deco={<><Flower x={860} y={1620} s={0.9} at={4} rot={10} /><Star x={60} y={1680} s={1.1} at={B} c={LIME} /></>} />],
  [1, <Dump3b />],
  [1, <Full items={[[0, "IMG_8405", 16.4, "50% 60%"], [B * 2, "IMG_8379", 0.5], [B * 2 + H, "IMG_8384", 0.2, "45% 40%"], [B * 3, "IMG_8383", 1.4], [B * 3 + H, "IMG_8382", 0.2]]}
    deco={<><Scribble at={2} /><Heart x={80} y={1560} s={1.0} at={B} c={PINK} /><Flower x={850} y={250} s={0.8} at={B * 2} rot={20} /></>} />],
  [1, <Thanks />],
];

export const Story: React.FC = () => {
  let bars = 0;
  return (
    <AbsoluteFill style={{ background: "#fff" }}>
      {[0, 1].map((k) => {
        const from = Math.round(k * 8 * BAR);
        const dur = k === 0 ? Math.round(8 * BAR) : STORY_TOTAL - from;
        return (
          <Sequence key={k} from={from} durationInFrames={dur}>
            <Audio src={staticFile("upside.wav")} trimBefore={AUDIO_OFFSET}
              volume={(fr) => interpolate(fr + from, [0, 4, STORY_TOTAL - 30, STORY_TOTAL], [0, 1, 1, 0], cl)} />
          </Sequence>
        );
      })}
      {scenes.map(([n, node], i) => {
        const from = Math.round(bars * BAR), to = Math.round((bars + n) * BAR);
        bars += n;
        return (
          <React.Fragment key={i}>
            <Sequence from={from} durationInFrames={to - from} premountFor={30}>{node}</Sequence>
            {i > 0 && <Sequence from={from} durationInFrames={8}><Whoosh /></Sequence>}
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
