import React from "react";
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
/** Keep a dash with the word before it, and short words (не, в, на, а) with the word after. */
const nb = (t: string) =>
  t.replace(/ —/g, "\u00A0—").replace(/(^|\s)([А-Яа-яЁё]{1,2}) /g, "$1$2\u00A0");

/*
 * «Осенняя прогулка по маминым фразам» — walking-through-slides carousel.
 * Cream ground, lowercase marker handwriting: the phrase in ink, what mum
 * said would happen in orange. Hand-drawn marks (outline around the walker,
 * stars, a tail pointing at the object) are Miranna blue.
 *
 * One 7560×1350 panorama cut into seven 1080×1350 (4:5) slides. Each slide
 * is its own clip in which the same woman walks in at the left edge and out
 * at the right, past the object the phrase is about. Text never crosses a
 * slide edge.
 */

export const SLIDE_W = 1080;
export const SLIDE_H = 1350;
export const SLIDES = 7;
export const PANO_W = SLIDE_W * SLIDES;

const B = {
  blue: "#2F4FEB",
  blueSoft: "#DDE4FF",
  blueMid: "#9FB0F7",
  ink: "#0E1430",
  cream: "#F4EEE6",
  sand: "#E9DFD1",
  orange: "#E98A3B",
  rust: "#C4552C",
  ochre: "#E2B33C",
  white: "#FFFFFF",
};

const FLOOR = 1262;
const GIRL_H = 740;

/** [plain part, accent part] — the accent is what mum said would happen. */
const PHRASES: [string, string][] = [
  ["Не сиди на холодном —", "детей не будет!"],
  ["С мокрой головой не выходи —", "менингит будет!"],
  ["Не сиди близко к телевизору —", "зрение испортишь!"],
  ["Суп надо есть\nкаждый день,", "а то желудок испортишь!"],
  ["Не грызи семечки —", "аппендицит будет!"],
  ["Не читай в темноте —", "зрение посадишь!"],
  ["Бутерброды —", "это не еда!"],
];

/* ---- flat props, drawn at slide coordinates ------------------------------ */

const LEAF = [B.orange, B.rust, B.ochre, "#B8743A"];

const Leaf: React.FC<{ x: number; y: number; r: number; s: number; c: string }> = ({ x, y, r, s, c }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
    <path d="M 0 -30 Q 22 -16 18 6 Q 12 24 0 32 Q -12 24 -18 6 Q -22 -16 0 -30 Z" fill={c} />
    <path d="M 0 -24 L 0 30" stroke="rgba(14,20,48,0.25)" strokeWidth={2.5} />
  </g>
);

const Bench: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x} y={FLOOR - 250} width={300} height={26} rx={8} fill={B.blue} />
    <rect x={x} y={FLOOR - 210} width={300} height={26} rx={8} fill={B.blue} />
    <rect x={x - 10} y={FLOOR - 150} width={320} height={28} rx={8} fill={B.blue} />
    <rect x={x + 26} y={FLOOR - 122} width={16} height={122} fill={B.ink} />
    <rect x={x + 258} y={FLOOR - 122} width={16} height={122} fill={B.ink} />
    {/* frost */}
    {[40, 140, 230].map((dx, i) => (
      <g key={i} stroke={B.white} strokeWidth={4} strokeLinecap="round" transform={`translate(${x + dx} ${FLOOR - 170})`}>
        <path d="M -12 0 L 12 0 M 0 -12 L 0 12 M -8 -8 L 8 8 M 8 -8 L -8 8" />
      </g>
    ))}
    <Leaf x={x + 90} y={FLOOR - 158} r={70} s={0.8} c={B.orange} />
    <Leaf x={x + 200} y={FLOOR - 160} r={-40} s={0.8} c={B.ochre} />
  </g>
);

const Puddle: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <ellipse cx={x} cy={FLOOR + 18} rx={200} ry={38} fill={B.blueMid} />
    <ellipse cx={x} cy={FLOOR + 18} rx={200} ry={38} fill="none" stroke={B.blueMid} strokeWidth={4} />
    <path d={`M ${x - 120} ${FLOOR + 12} q 40 -8 80 0 M ${x + 10} ${FLOOR + 28} q 50 -8 100 0`} stroke={B.white} strokeWidth={5} fill="none" strokeLinecap="round" />
    <Leaf x={x + 90} y={FLOOR + 14} r={80} s={0.7} c={B.rust} />
    {/* rain drops */}
    {[[-140, -420], [-40, -520], [60, -440], [150, -560], [0, -330]].map(([dx, dy], i) => (
      <path key={i} d={`M ${x + dx} ${FLOOR + dy} q 10 16 0 24 q -10 -8 0 -24 Z`} fill={B.blue} />
    ))}
  </g>
);

const Tv: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <path d={`M ${x - 40} ${FLOOR - 330} L ${x - 90} ${FLOOR - 410} M ${x + 30} ${FLOOR - 330} L ${x + 80} ${FLOOR - 420}`} stroke={B.ink} strokeWidth={6} strokeLinecap="round" />
    <rect x={x - 150} y={FLOOR - 330} width={300} height={230} rx={34} fill={B.blue} />
    <rect x={x - 124} y={FLOOR - 306} width={190} height={180} rx={26} fill={B.blueSoft} />
    {Array.from({ length: 9 }, (_, i) => (
      <rect key={i} x={x - 124} y={FLOOR - 300 + i * 20} width={190} height={5} fill={B.white} opacity={0.7} />
    ))}
    <circle cx={x + 104} cy={FLOOR - 270} r={14} fill={B.cream} />
    <circle cx={x + 104} cy={FLOOR - 226} r={14} fill={B.cream} />
    <rect x={x - 100} y={FLOOR - 100} width={200} height={16} rx={6} fill={B.ink} />
    <rect x={x - 90} y={FLOOR - 84} width={14} height={84} fill={B.ink} />
    <rect x={x + 76} y={FLOOR - 84} width={14} height={84} fill={B.ink} />
  </g>
);

const Thermos: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x - 60} y={FLOOR - 300} width={100} height={300} rx={28} fill={B.blue} />
    <rect x={x - 54} y={FLOOR - 340} width={88} height={48} rx={14} fill={B.ink} />
    <rect x={x - 60} y={FLOOR - 210} width={100} height={22} fill={B.blueMid} />
    <path d={`M ${x + 70} ${FLOOR - 120} L ${x + 180} ${FLOOR - 120} L ${x + 168} ${FLOOR} L ${x + 82} ${FLOOR} Z`} fill={B.white} />
    <ellipse cx={x + 125} cy={FLOOR - 120} rx={55} ry={12} fill={B.ochre} />
    <g stroke={B.blueMid} strokeWidth={7} fill="none" strokeLinecap="round">
      <path d={`M ${x + 105} ${FLOOR - 145} q -22 -34 0 -68 t 0 -64`} />
      <path d={`M ${x + 148} ${FLOOR - 148} q 20 -32 0 -64 t 0 -60`} />
    </g>
  </g>
);

const Pigeon: React.FC<{ x: number; flip?: boolean; peck?: boolean }> = ({ x, flip, peck }) => (
  <g transform={`translate(${x} ${FLOOR}) scale(${flip ? -1 : 1} 1)`}>
    <path d="M -70 -46 Q -46 -104 12 -94 Q 58 -86 70 -46 Q 46 -10 -34 -10 Q -82 -16 -70 -46 Z" fill="#9C9AA6" />
    <path d="M -40 -60 Q -10 -76 30 -60 Q 0 -40 -40 -60 Z" fill="#7E7C88" />
    <path d={peck ? "M 36 -70 Q 74 -46 80 -10 Q 58 -18 46 -34 Z" : "M 46 -94 Q 80 -128 98 -104 Q 96 -80 66 -76 Z"} fill="#8A8894" />
    {!peck && <circle cx={84} cy={-106} r={5} fill={B.ink} />}
    <path d="M -12 -10 L -16 4 M 12 -10 L 16 4" stroke={B.orange} strokeWidth={5} strokeLinecap="round" />
  </g>
);

const Seeds: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <path d={`M ${x - 40} ${FLOOR - 90} L ${x + 50} ${FLOOR - 110} L ${x + 20} ${FLOOR} Z`} fill={B.white} />
    <path d={`M ${x - 40} ${FLOOR - 90} L ${x + 50} ${FLOOR - 110}`} stroke={B.blue} strokeWidth={6} />
    {Array.from({ length: 18 }, (_, i) => (
      <ellipse key={i} cx={x + 40 + random(`sd${i}`) * 200} cy={FLOOR - 6 + random(`sy${i}`) * 30} rx={7} ry={4} fill={B.ink} transform={`rotate(${random(`sr${i}`) * 180} ${x + 140} ${FLOOR + 6})`} />
    ))}
  </g>
);

const Lamp: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <circle cx={x} cy={FLOOR - 420} r={150} fill={B.ochre} opacity={0.18} />
    <path d={`M ${x - 90} ${FLOOR - 430} L ${x + 90} ${FLOOR - 430} L ${x + 60} ${FLOOR - 540} L ${x - 60} ${FLOOR - 540} Z`} fill={B.ochre} />
    <rect x={x - 7} y={FLOOR - 430} width={14} height={300} fill={B.ink} />
    <rect x={x - 70} y={FLOOR - 140} width={140} height={20} rx={8} fill={B.ink} />
    {[0, 1, 2].map((k) => (
      <rect key={k} x={x - 150 + k * 6} y={FLOOR - 40 - k * 40} width={220 - k * 20} height={38} rx={6} fill={[B.blue, B.rust, B.blueMid][k]} />
    ))}
  </g>
);

const SandwichBag: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <path d={`M ${x - 100} ${FLOOR} L ${x - 90} ${FLOOR - 230} L ${x + 90} ${FLOOR - 230} L ${x + 100} ${FLOOR} Z`} fill="#C8A77C" />
    <path d={`M ${x - 90} ${FLOOR - 230} L ${x - 70} ${FLOOR - 250} L ${x + 70} ${FLOOR - 250} L ${x + 90} ${FLOOR - 230} Z`} fill="#B8966A" />
    <g transform={`translate(${x + 10} ${FLOOR - 250}) rotate(-12)`}>
      <path d="M -80 0 Q -84 -40 -30 -42 L 70 -42 Q 100 -40 92 0 Z" fill="#E7C08A" />
      <rect x={-86} y={-6} width={182} height={16} rx={6} fill="#6FAE4F" />
      <rect x={-84} y={8} width={178} height={14} rx={6} fill={B.rust} />
      <path d="M -82 20 L 92 20 Q 94 40 70 40 L -58 40 Q -84 40 -82 20 Z" fill="#E7C08A" />
    </g>
  </g>
);

/* ---- type: handwritten marker ------------------------------------------ */

loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-cyr.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-latin.woff2") });
const HAND = "Pangolin, sans-serif";

/* One text accent (the consequence, in the girl's orange); every drawn mark —
 * outline, stars, the tail to the object — is Miranna blue. Ink for the rest. */
const ACCENT = "#D9621E";
const DOODLE = B.blue;

/** Marker edge: a light displacement so the type doesn't look typeset. */
const RoughDefs: React.FC = () => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id="marker" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves={2} seed={3} />
      <feDisplacementMap in="SourceGraphic" scale={3.2} />
    </filter>
  </svg>
);

/** A five-point star drawn in one go, ends not quite meeting. */
const Star: React.FC<{ x: number; y: number; r: number; rot?: number; seed: string }> = ({ x, y, r, rot = 0, seed }) => {
  const frame = useCurrentFrame();
  const boil = Math.floor(frame / 4);
  const j = (k: number) => (random(`${seed}${k}${boil}`) - 0.5) * r * 0.14;
  const pts = Array.from({ length: 11 }, (_, k) => {
    const a = ((k % 10) * Math.PI) / 5 - Math.PI / 2;
    const rr = k % 2 ? r * 0.44 : r;
    return [Math.cos(a) * rr + j(k), Math.sin(a) * rr + j(k + 20)];
  });
  pts[10] = [pts[10][0] + r * 0.12, pts[10][1] - r * 0.1];
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot + (random(`${seed}r${boil}`) - 0.5) * 6})`}>
      <path
        d={"M " + pts.map((q) => q.join(" ")).join(" L ")}
        fill="none"
        stroke={DOODLE}
        strokeWidth={6}
        strokeLinejoin="round"
        strokeLinecap="round"
      />
    </g>
  );
};

/** Hand-drawn tail from the phrase down to the thing mum was talking about. */
const Tail: React.FC<{ p: [number, number, number, number, number, number] }> = ({ p: [sx, sy, cx, cy, ex, ey] }) => {
  const frame = useCurrentFrame();
  const draw = Math.min(1, Math.max(0, (frame - 4) / 14));
  const ang = Math.atan2(ey - cy, ex - cx);
  const h = (da: number) => `${ex - 30 * Math.cos(ang + da)} ${ey - 30 * Math.sin(ang + da)}`;
  const st = { fill: "none", stroke: DOODLE, strokeWidth: 6, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  return (
    <g>
      <path d={`M ${sx} ${sy} Q ${cx} ${cy} ${ex} ${ey}`} {...st} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
      {draw >= 1 && <path d={`M ${h(0.5)} L ${ex} ${ey} L ${h(-0.45)}`} {...st} />}
    </g>
  );
};

const Phrase: React.FC<{ slide: number; plain: string; accent: string; size: number; top: number }> = ({
  slide,
  plain,
  accent,
  size,
  top,
}) => (
  <div style={{ position: "absolute", left: slide * SLIDE_W + 84, top, width: SLIDE_W - 168, filter: "url(#marker)" }}>
    <div style={{ fontFamily: HAND, fontSize: size, lineHeight: 1.04, color: B.ink, whiteSpace: "pre-line" }}>{nb(plain.toLowerCase())}</div>
    <div
      style={{
        marginTop: size * 0.16,
        fontFamily: HAND,
        fontSize: size * 1.12,
        lineHeight: 1.02,
        color: ACCENT,
        transform: "rotate(-2deg)",
        transformOrigin: "left center",
      }}
    >
      {nb(accent.toLowerCase())}
    </div>
  </div>
);

/** Per slide: the tail (start, control, end) from the phrase to the object, and two stars [x, y, r]. */
const DOODLES: { tail: [number, number, number, number, number, number]; stars: [number, number, number][] }[] = [
  { tail: [760, 640, 900, 720, 860, FLOOR - 290], stars: [[930, 150, 30], [990, 230, 18]] },
  { tail: [760, 500, 930, 700, 820, FLOOR - 70], stars: [[940, 110, 28], [880, 470, 18]] },
  { tail: [780, 500, 940, 620, 860, FLOOR - 440], stars: [[960, 110, 28], [1000, 190, 17]] },
  { tail: [800, 500, 960, 640, 830, FLOOR - 360], stars: [[960, 110, 28], [900, 470, 17]] },
  { tail: [620, 400, 760, 640, 660, FLOOR - 130], stars: [[940, 110, 28], [990, 190, 17]] },
  { tail: [780, 420, 960, 560, 860, FLOOR - 560], stars: [[950, 110, 28], [990, 190, 17]] },
  { tail: [560, 380, 820, 520, 830, FLOOR - 300], stars: [[950, 110, 28], [880, 400, 18]] },
];

/* ---- panorama ------------------------------------------------------------ */

const GIRLS: { slide: number; x: number; src: string }[] = [
  { slide: 0, x: 380, src: "autumn/g1.png" },
  { slide: 1, x: 420, src: "autumn/g2.png" },
  { slide: 2, x: 360, src: "autumn/g4.png" },
  { slide: 3, x: 380, src: "autumn/g3.png" },
  { slide: 4, x: 360, src: "autumn/g6.png" },
  { slide: 5, x: 380, src: "autumn/g5.png" },
  { slide: 6, x: 400, src: "autumn/g7.png" },
];

/*
 * Video mode: each slide is its own clip. The walker (a profile walk cut out
 * frame by frame and stabilised on her feet) enters at the left edge and
 * leaves at the right, so swiping hands her on to the next slide.
 * WALK_SPEED is matched to her stride so her planted foot does not skate.
 */
/* Frames 1–99 play once (one natural head turn around 19–58), then the walk
 * loops on 63–99, a clean-profile stride pair whose end matches its start. */
export const WALK_FRAMES = 99;
const LOOP_FROM = 62;
export const WALK_H = 760;
export const WALK_SPEED = 12.7; // px per frame at WALK_H, measured from the planted foot
export const WALK_W = 520; // stabilised canvas width at WALK_H
export const SLIDE_FRAMES = Math.ceil((SLIDE_W + WALK_W) / WALK_SPEED) + 8;

/* outline frames: the walk canvas (574×839) padded by 70 px on every side */
const OL_PAD = (70 * WALK_H) / 839;
const OL_K = (839 + 140) / 839;

const Walker: React.FC<{ slide: number; offset: number }> = ({ slide, offset }) => {
  const frame = useCurrentFrame();
  const x = slide * SLIDE_W - WALK_W / 2 + frame * WALK_SPEED;
  void offset;
  const n = (frame < WALK_FRAMES ? frame : LOOP_FROM + ((frame - WALK_FRAMES) % (WALK_FRAMES - LOOP_FROM))) + 1;
  return (
    <>
      <svg viewBox={`0 0 ${PANO_W} ${SLIDE_H}`} width={PANO_W} height={SLIDE_H} style={{ position: "absolute", inset: 0 }}>
        <ellipse cx={x} cy={FLOOR + 6} rx={150} ry={20} fill="rgba(14,20,48,0.16)" />
      </svg>
      <Img
        src={staticFile(`autumn/outline/${String(n).padStart(4, "0")}.png`)}
        style={{ position: "absolute", height: WALK_H * OL_K, left: x - WALK_W / 2 - OL_PAD, top: FLOOR + 10 - WALK_H - OL_PAD }}
      />
      <Img
        src={staticFile(`autumn/walk/${String(n).padStart(4, "0")}.png`)}
        style={{ position: "absolute", height: WALK_H, left: x - WALK_W / 2, top: FLOOR + 10 - WALK_H }}
      />
    </>
  );
};

export const AutumnPanorama: React.FC<{ walkSlide?: number }> = ({ walkSlide }) => {
  const video = walkSlide !== undefined;
  const frame = useCurrentFrame();
  const X = (slide: number, x: number) => slide * SLIDE_W + x;
  const ground = Array.from({ length: 170 }, (_, i) => ({
    x: random(`gx${i}`) * PANO_W,
    y: FLOOR + 10 + random(`gy${i}`) * 80,
    r: random(`gr${i}`) * 360,
    s: 0.6 + random(`gs${i}`) * 0.6,
    c: LEAF[i % 4],
  }));
  const air = Array.from({ length: 44 }, (_, i) => ({
    x: random(`ax${i}`) * PANO_W,
    y: 620 + random(`ay${i}`) * 520,
    r: random(`ar${i}`) * 360,
    s: 0.7 + random(`as${i}`) * 0.5,
    c: LEAF[(i + 1) % 4],
  }));

  return (
    <AbsoluteFill style={{ width: PANO_W, height: SLIDE_H, background: B.cream }}>
      <RoughDefs />
      <svg viewBox={`0 0 ${PANO_W} ${SLIDE_H}`} width={PANO_W} height={SLIDE_H} style={{ position: "absolute", inset: 0 }}>
        <rect x={0} y={FLOOR} width={PANO_W} height={SLIDE_H - FLOOR} fill={B.sand} />
        {ground.map((l, i) => (
          <Leaf key={i} {...l} />
        ))}
        <Bench x={X(0, 700)} />
        <Puddle x={X(1, 790)} />
        <Tv x={X(2, 810)} />
        <Thermos x={X(3, 790)} />
        <Seeds x={X(4, 640)} />
        <Pigeon x={X(4, 780)} peck />
        <Pigeon x={X(4, 940)} flip />
        <Lamp x={X(5, 820)} />
        <SandwichBag x={X(6, 820)} />
        {DOODLES.map((d, i) => {
          const [sx, sy, cx, cy, ex, ey] = d.tail;
          return <Tail key={i} p={[X(i, sx), sy, X(i, cx), cy, X(i, ex), ey]} />;
        })}
        {!video &&
          GIRLS.map((g) => (
            <ellipse key={g.slide} cx={X(g.slide, g.x)} cy={FLOOR + 6} rx={150} ry={20} fill="rgba(14,20,48,0.16)" />
          ))}
      </svg>

      {video && <Walker slide={walkSlide} offset={walkSlide * 17} />}
      {!video && GIRLS.map((g) => (
        <Img
          key={g.slide}
          src={staticFile(g.src)}
          style={{
            position: "absolute",
            height: GIRL_H,
            left: X(g.slide, g.x),
            top: FLOOR + 10 - GIRL_H,
            transform: "translateX(-50%)",
          }}
        />
      ))}

      <svg viewBox={`0 0 ${PANO_W} ${SLIDE_H}`} width={PANO_W} height={SLIDE_H} style={{ position: "absolute", inset: 0 }}>
        {air.map((l, i) => (
          <Leaf
            key={i}
            {...l}
            y={video ? l.y + frame * (1.2 + (i % 3) * 0.4) : l.y}
            x={video ? l.x + Math.sin((frame + i * 11) / 14) * 14 : l.x}
            r={video ? l.r + frame * (i % 2 ? 2 : -2) : l.r}
          />
        ))}
      </svg>

      {/* cover: small kicker, then the first phrase as the one big thing on the page */}
      <div
        style={{
          position: "absolute",
          left: 84,
          top: 104,
          fontFamily: HAND,
          fontSize: 40,
          color: "rgba(14,20,48,0.62)",
          filter: "url(#marker)",
        }}
      >
        осенняя прогулка по маминым фразам
      </div>
      <Phrase slide={0} plain={PHRASES[0][0]} accent={PHRASES[0][1]} size={104} top={196} />

      {PHRASES.slice(1).map(([plain, accent], i) => (
        <Phrase key={i} slide={i + 1} plain={plain} accent={accent} size={plain.length > 24 ? 76 : 86} top={150} />
      ))}

      <svg viewBox={`0 0 ${PANO_W} ${SLIDE_H}`} width={PANO_W} height={SLIDE_H} style={{ position: "absolute", inset: 0 }}>
        {DOODLES.map((d, i) =>
          d.stars.map(([x, y, r], k) => <Star key={`${i}-${k}`} x={X(i, x)} y={y} r={r} rot={k * 17} seed={`st${i}${k}`} />),
        )}
      </svg>
    </AbsoluteFill>
  );
};

/** One carousel slide as a clip: the panorama shifted to this slide, walker crossing it. */
export const AutumnSlide: React.FC<{ slide: number }> = ({ slide }) => (
  <AbsoluteFill style={{ overflow: "hidden", background: B.cream }}>
    <div style={{ position: "absolute", left: -slide * SLIDE_W, top: 0, width: PANO_W, height: SLIDE_H }}>
      <AutumnPanorama walkSlide={slide} />
    </div>
  </AbsoluteFill>
);
