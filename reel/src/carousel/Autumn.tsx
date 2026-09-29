import React from "react";
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
/** Keep a dash with the word before it, and short words (не, в, на, а) with the word after. */
export const nb = (t: string) =>
  t.replace(/ —/g, "\u00A0—").replace(/(^|\s)([А-Яа-яЁё]{1,2}) /g, "$1$2\u00A0");

/*
 * «Осенняя прогулка по маминым фразам» — walking-through-slides carousel.
 * Cream ground, lowercase marker handwriting: the phrase in ink, what mum
 * said would happen in orange. Hand-drawn marks (outline around the walker,
 * stars, the kicker underline) are Miranna blue. Objects, leaves and the
 * ground are cut-out stock photos (Pexels), see tools/make_autumn_props.py.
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

export const B = {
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

/* ---- photo props ------------------------------------------------------- */

export const P = (n: string) => staticFile(`autumn/props/${n}.png`);
const LEAVES = [1, 2, 3, 4, 5].map((k) => P(`leaf${k}`));

/** A cut-out standing on the floor: centre x, width, how far its base sinks below FLOOR. */
const Prop: React.FC<{ src: string; x: number; w?: number; h?: number; sink?: number; flip?: boolean; shadow?: number }> = ({
  src,
  x,
  w,
  h,
  sink = 0,
  flip,
  shadow = 0.5,
}) => (
  <>
    <div
      style={{
        position: "absolute",
        left: x - (w ?? h ?? 300) * 0.55 * shadow,
        top: FLOOR + sink - 16,
        width: (w ?? h ?? 300) * 1.1 * shadow,
        height: 30,
        borderRadius: "50%",
        background: "radial-gradient(closest-side, rgba(40,24,10,0.38), rgba(40,24,10,0))",
      }}
    />
    <Img
      src={src}
      style={{
        position: "absolute",
        left: x,
        top: FLOOR + sink,
        width: w,
        height: h,
        transform: `translate(-50%, -100%)${flip ? " scaleX(-1)" : ""}`,
      }}
    />
  </>
);

/** A photographed leaf; `turn` spins it in 3D so it flutters as it falls. */
export const PhotoLeaf: React.FC<{ x: number; y: number; r: number; size: number; k: number; turn?: number }> = ({ x, y, r, size, k, turn = 0 }) => (
  <Img
    src={LEAVES[k % LEAVES.length]}
    style={{
      position: "absolute",
      left: x - size / 2,
      top: y - size / 2,
      width: size,
      transform: `rotate(${r}deg) scaleX(${Math.sign(Math.cos(turn)) * Math.max(0.3, Math.abs(Math.cos(turn)))})`,
    }}
  />
);

/* ---- type: handwritten marker ------------------------------------------ */

loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-cyr.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-latin.woff2") });
export const HAND = "Pangolin, sans-serif";

/* One text accent (the consequence, in the girl's orange); every drawn mark —
 * outline, stars, the tail to the object — is Miranna blue. Ink for the rest. */
export const ACCENT = "#D9621E";
export const DOODLE = B.blue;

/** Marker edge: a light displacement so the type doesn't look typeset. */
export const RoughDefs: React.FC = () => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id="marker" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves={2} seed={3} />
      <feDisplacementMap in="SourceGraphic" scale={3.2} />
    </filter>
  </svg>
);

/** A five-point star drawn in one go, ends not quite meeting. */
export const Star: React.FC<{ x: number; y: number; r: number; rot?: number; seed: string }> = ({ x, y, r, rot = 0, seed }) => {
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

/** Two doodle stars per slide [x, y, r], clear of the phrase. */
const STARS: [number, number, number][][] = [
  [[930, 150, 30], [990, 230, 18]],
  [[940, 110, 28], [990, 190, 17]],
  [[960, 110, 28], [1000, 190, 17]],
  [[960, 110, 28], [1000, 190, 17]],
  [[940, 110, 28], [990, 190, 17]],
  [[950, 110, 28], [990, 190, 17]],
  [[950, 110, 28], [990, 190, 17]],
];

/** Hand-drawn wavy underline, drawn on in the first frames. */
const Underline: React.FC<{ x: number; y: number; w: number }> = ({ x, y, w }) => {
  const frame = useCurrentFrame();
  const draw = Math.min(1, Math.max(0, (frame - 6) / 12));
  const d = `M ${x} ${y + 4} C ${x + w * 0.25} ${y - 6}, ${x + w * 0.45} ${y + 10}, ${x + w * 0.7} ${y + 2} S ${x + w * 0.95} ${y - 4}, ${x + w} ${y + 3}`;
  return (
    <path d={d} fill="none" stroke={DOODLE} strokeWidth={7} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
  );
};

/** Small signature on a cream paper tag lying on the leaves, bottom right of every slide. */
const Tag: React.FC<{ slide: number }> = ({ slide }) => (
  <div
    style={{
      position: "absolute",
      left: slide * SLIDE_W + SLIDE_W - 84 - 170,
      top: 1268,
      width: 170,
      height: 54,
      background: B.cream,
      borderRadius: 6,
      transform: "rotate(-3deg)",
      boxShadow: "0 3px 8px rgba(40,24,10,0.35)",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      fontFamily: HAND,
      fontSize: 34,
      color: B.blue,
      filter: "url(#marker)",
    }}
  >
    Miranna
  </div>
);

/** Underline under «маминым фразам» on the cover: x, y, width (tuned to Pangolin at 48 px). */
const KICK_UL = [520, 162, 330];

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
export const LOOP_FROM = 62;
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
  // leaves lying along the ragged top edge of the leaf-litter strip
  const ground = Array.from({ length: 90 }, (_, i) => ({
    x: random(`gx${i}`) * PANO_W,
    y: FLOOR + 4 + random(`gy${i}`) * 26,
    r: random(`gr${i}`) * 360,
    size: 46 + random(`gs${i}`) * 34,
    k: i,
  }));
  const air = Array.from({ length: 42 }, (_, i) => ({
    x: random(`ax${i}`) * PANO_W,
    y: 560 + random(`ay${i}`) * 560,
    r: random(`ar${i}`) * 360,
    size: 58 + random(`as${i}`) * 40,
    k: i + 2,
    ph: random(`ap${i}`) * 6,
  }));
  const f = video ? frame : 0;

  return (
    <AbsoluteFill style={{ width: PANO_W, height: SLIDE_H, background: B.cream }}>
      <RoughDefs />
      <Img src={P("ground")} style={{ position: "absolute", left: 0, top: FLOOR - 40, width: PANO_W, height: 150 }} />
      {ground.map((l, i) => (
        <PhotoLeaf key={i} {...l} />
      ))}

      <Prop src={P("bench")} x={X(0, 790)} w={520} sink={14} />
      <Img src={P("puddle")} style={{ position: "absolute", left: X(1, 790) - 250, top: FLOOR - 8, width: 500 }} />
      <Prop src={P("tv")} x={X(2, 800)} h={440} sink={12} shadow={0.8} />
      <Prop src={P("soup")} x={X(3, 810)} w={330} sink={22} />
      <Img src={P("seeds")} style={{ position: "absolute", left: X(4, 700) - 160, top: FLOOR - 30, width: 320 }} />
      <Prop src={P("pigeon")} x={X(4, 790)} w={250} sink={16} flip />
      <Prop src={P("pigeon")} x={X(4, 950)} w={200} sink={10} />
      <Prop src={P("lamp")} x={X(5, 790)} h={410} sink={12} shadow={0.7} />
      <Prop src={P("sandwich")} x={X(6, 810)} w={380} sink={26} />

      {!video &&
        GIRLS.map((g) => (
          <Img
            key={g.slide}
            src={staticFile(g.src)}
            style={{ position: "absolute", height: GIRL_H, left: X(g.slide, g.x), top: FLOOR + 10 - GIRL_H, transform: "translateX(-50%)" }}
          />
        ))}
      {video && <Walker slide={walkSlide} offset={0} />}

      {air.map((l, i) => (
        <PhotoLeaf
          key={i}
          k={l.k}
          size={l.size}
          x={l.x + Math.sin((f + i * 11) / 14) * 16}
          y={l.y + f * (1.1 + (i % 3) * 0.4)}
          r={l.r + f * (i % 2 ? 1.6 : -1.6)}
          turn={l.ph + f / (10 + (i % 4) * 3)}
        />
      ))}

      {/* cover: kicker with "маминым фразам" underlined, then the first phrase as the one big thing */}
      <div style={{ position: "absolute", left: 84, top: 96, fontFamily: HAND, fontSize: 48, filter: "url(#marker)" }}>
        <span style={{ color: "rgba(14,20,48,0.6)" }}>осенняя прогулка по </span>
        <span style={{ color: B.ink }}>маминым фразам</span>
      </div>
      <Phrase slide={0} plain={PHRASES[0][0]} accent={PHRASES[0][1]} size={104} top={200} />

      {PHRASES.slice(1).map(([plain, accent], i) => (
        <Phrase key={i} slide={i + 1} plain={plain} accent={accent} size={plain.length > 24 ? 76 : 86} top={150} />
      ))}

      <svg viewBox={`0 0 ${PANO_W} ${SLIDE_H}`} width={PANO_W} height={SLIDE_H} style={{ position: "absolute", inset: 0 }}>
        <Underline x={KICK_UL[0]} y={KICK_UL[1]} w={KICK_UL[2]} />
        {STARS.map((st, i) => st.map(([x, y, r], k) => <Star key={`${i}-${k}`} x={X(i, x)} y={y} r={r} rot={k * 17} seed={`st${i}${k}`} />))}
      </svg>
      {PHRASES.map((_, i) => (
        <Tag key={i} slide={i} />
      ))}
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
