import React from "react";
import { AbsoluteFill, Easing, random, Sequence, useCurrentFrame } from "remotion";
import { BANGS, Era2007, Face, HAIR_BACK } from "./Era2007";
import { CREAM, Cut, Defs, drop, INK, Newsprint, Ransom, wob } from "./kit";

/* ======================================================================
 * The route: a kids'-magazine board game ("ходилка") snaking down the page.
 * Rows run left→right, right→left, joined by half-turns.
 * ==================================================================== */

const ROWS = [730, 960, 1190, 1420, 1650];
const R = (ROWS[1] - ROWS[0]) / 2;
const X0 = 150;
const X1 = 930;
const ROW = X1 - X0;
const TURN = Math.PI * R;
const LENGTH = ROWS.length * ROW + (ROWS.length - 1) * TURN;

/** Point and heading at distance s along the route. */
const at = (s: number) => {
  let rest = Math.max(0, Math.min(LENGTH, s));
  for (let r = 0; r < ROWS.length; r++) {
    const ltr = r % 2 === 0;
    if (rest <= ROW) {
      return { x: ltr ? X0 + rest : X1 - rest, y: ROWS[r], a: ltr ? 0 : 180 };
    }
    rest -= ROW;
    if (rest <= TURN) {
      const t = rest / R;
      const side = ltr ? 1 : -1;
      const cx = ltr ? X1 : X0;
      return {
        x: cx + side * R * Math.sin(t),
        y: ROWS[r] + R - R * Math.cos(t),
        a: ltr ? (t * 180) / Math.PI : 180 - (t * 180) / Math.PI,
      };
    }
    rest -= TURN;
  }
  return { x: X1, y: ROWS[ROWS.length - 1], a: 0 };
};

export const YEARS = [2005, 2007, 2010, 2012, 2013, 2014, 2015, 2018, 2023, 2026];
export const STOP_S = YEARS.map((_, i) => (i * LENGTH) / (YEARS.length - 1));
export const STOPS = STOP_S.map(at);
export const STOP_R = 60;

/** The board is drawn in page units and shown scaled into the Reels safe
 * zone (y 700-1475, x 224-856) so the hook title fits above it. */
export const BOARD = { k: 0.62, ox: 540 - 540 * 0.62, oy: 700 - 590 * 0.62 };
export const boardPt = (p: { x: number; y: number }) => ({ x: BOARD.ox + p.x * BOARD.k, y: BOARD.oy + p.y * BOARD.k });
export const BoardBox: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div style={{ position: "absolute", inset: 0, transformOrigin: "0 0", transform: `translate(${BOARD.ox}px, ${BOARD.oy}px) scale(${BOARD.k})` }}>
    {children}
  </div>
);

const CELL_STEP = 60;
const CELL_COLORS = [CREAM, "#F2C230", "#E8B4B8", CREAM, "#F4EFE4", "#F2C230", "#C8322B"];
/* ---- stop icons: small cut-outs, drawn around (0,0) ------------------- */

export type IconFn = (year: number) => React.ReactNode;

const Icon: React.FC<{ year: number }> = ({ year }) => {
  switch (year) {
    case 2005: // cheese: zero points
      return (
        <>
          <Cut d="M -40 22 L 40 22 L 40 -4 L -34 -26 Z" fill="url(#gold)" edge={5} />
          <circle cx={-6} cy={4} r={7} fill="#C98F14" />
          <circle cx={20} cy={10} r={5} fill="#C98F14" />
          <circle cx={24} cy={-6} r={4} fill="#C98F14" />
        </>
      );
    case 2007: // butterfly belt
      return (
        <>
          <Cut d="M -46 -10 L 46 -10 L 46 12 L -46 12 Z" fill="#1A1A1A" edge={4} />
          <Cut d="M -4 0 Q -26 -30 -40 -18 Q -48 0 -34 16 Q -16 24 -4 6 Z" fill="url(#blue)" edge={4} />
          <Cut d="M 4 0 Q 26 -30 40 -18 Q 48 0 34 16 Q 16 24 4 6 Z" fill="url(#blue)" edge={4} />
          <rect x={-6} y={-14} width={12} height={28} fill="#A7A39B" />
        </>
      );
    case 2010: // cling film roll
      return (
        <>
          <Cut d="M -30 -8 L 38 18 L 30 34 L -38 8 Z" fill="#DDEEF6" edge={4} opacity={0.9} />
          <Cut d="M -42 -24 L 30 -24 L 30 4 L -42 4 Z" fill="#BFDDEE" edge={5} />
          <ellipse cx={30} cy={-10} rx={7} ry={14} fill="#8FB9D4" />
          <path d="M -34 -18 L 20 -18" stroke="#fff" strokeWidth={4} opacity={0.8} />
        </>
      );
    case 2012: // eggs, protein
      return (
        <>
          <Cut d="M -20 -30 Q 2 -30 4 2 Q 4 26 -20 26 Q -44 26 -44 2 Q -42 -30 -20 -30 Z" fill="#FBF7EE" edge={5} />
          <Cut d="M 22 -20 Q 42 -20 44 8 Q 44 30 22 30 Q 0 30 0 8 Q 2 -20 22 -20 Z" fill="url(#slipper)" edge={5} />
        </>
      );
    case 2013: // celery juice
      return (
        <>
          <Cut d="M 16 -44 L 30 -46 L 20 30 L 8 30 Z" fill="#8DBF4A" edge={4} />
          <Cut d="M -30 -24 L 22 -24 L 14 38 L -22 38 Z" fill="#6FA83A" edge={5} />
          <path d="M -12 -24 L -2 -50" stroke="#C8322B" strokeWidth={6} strokeLinecap="round" />
        </>
      );
    case 2014: // goji
      return (
        <>
          {[
            [-22, -10],
            [0, -18],
            [22, -8],
            [-12, 12],
            [12, 12],
            [0, 30],
          ].map(([x, y], i) => (
            <Cut key={i} d={`M ${x - 9} ${y} Q ${x} ${y - 16} ${x + 9} ${y} Q ${x} ${y + 16} ${x - 9} ${y} Z`} fill="#D8342A" edge={4} />
          ))}
        </>
      );
    case 2015: // marathon chat
      return (
        <>
          <Cut d="M -24 -42 L 24 -42 Q 30 -42 30 -36 L 30 38 Q 30 44 24 44 L -24 44 Q -30 44 -30 38 L -30 -36 Q -30 -42 -24 -42 Z" fill="#1A1A1A" edge={5} />
          <rect x={-22} y={-32} width={44} height={64} fill="#DCE8F2" />
          <rect x={-18} y={-26} width={28} height={9} rx={4} fill="#fff" />
          <rect x={-10} y={-12} width={28} height={9} rx={4} fill="#9FD37C" />
          <rect x={-18} y={2} width={24} height={9} rx={4} fill="#fff" />
          <circle cx={28} cy={-40} r={14} fill="#FF3B30" stroke={CREAM} strokeWidth={3} />
          <text x={28} y={-35} textAnchor="middle" fontFamily="Golos" fontWeight={900} fontSize={13} fill="#fff">
            99+
          </text>
        </>
      );
    case 2018: // clock
      return (
        <>
          <circle cx={0} cy={0} r={38} fill={CREAM} stroke="#C8322B" strokeWidth={8} />
          <path d="M 0 0 L 0 -26 M 0 0 L 18 8" stroke={INK} strokeWidth={6} strokeLinecap="round" />
          {[0, 90, 180, 270].map((a) => (
            <rect key={a} x={-2} y={-34} width={4} height={8} fill={INK} transform={`rotate(${a})`} />
          ))}
        </>
      );
    case 2023: // pen + "natural" jar
      return (
        <>
          <Cut d="M -40 26 L 16 -40 L 28 -30 L -28 36 Z" fill="#F4F6F8" edge={4} />
          <path d="M 10 -33 L 22 -23" stroke="#2B4C9B" strokeWidth={12} />
          <Cut d="M 8 2 L 42 2 L 42 42 L 8 42 Z" fill="#C9781E" edge={4} />
          <rect x={6} y={-6} width={38} height={10} fill="#3A7A3A" />
        </>
      );
    default: // 2026: same promises, new words
      return (
        <text x={0} y={30} textAnchor="middle" fontFamily="RubikMono" fontSize={84} fill="#C8322B" stroke={CREAM} strokeWidth={6} paintOrder="stroke">
          ?
        </text>
      );
  }
};

/* ---- the game piece: our heroine on a stand --------------------------- */

const Token: React.FC<{ x: number; y: number; lift: number }> = ({ x, y, lift }) => (
  <g transform={`translate(${x} ${y - lift}) scale(0.42) translate(-770 -1040)`}>
    <Cut d="M 690 1030 L 850 1030 L 880 1080 L 660 1080 Z" fill="#C8322B" edge={10} />
    <Cut d={HAIR_BACK} fill="url(#hair)" edge={14} />
    <Cut d="M 670 1030 Q 676 976 720 970 L 820 970 Q 864 976 870 1030 Z" fill="url(#pink)" edge={14} />
    <Face look={0} wide={false} chew={false} />
    <Cut d={BANGS} fill="url(#hair)" edge={10} />
  </g>
);

/* ---- the whole board as one page ------------------------------------- */

/** A board for any list of years: stops spread evenly along the route. */
export type BoardLook = { sheet: [string, string]; route: string; cells: string[] };
const LOOK01: BoardLook = { sheet: ["#9CC6E4", "#7FB0D6"], route: "#2B4C9B", cells: CELL_COLORS };

export const makeBoard = (years: number[], icon: IconFn, look: BoardLook = LOOK01) => {
  const stopS = years.map((_, i) => (i * LENGTH) / (years.length - 1));
  const stops = stopS.map(at);
  const cells = Array.from({ length: Math.floor(LENGTH / CELL_STEP) + 1 }, (_, i) => i * CELL_STEP)
    .filter((s) => stopS.every((ss) => Math.abs(ss - s) > STOP_R + 26))
    .map((s, i) => ({ s, ...at(s), color: look.cells[i % look.cells.length] }));
  const sky = `sky-${look.sheet[0].slice(1)}`;
  const before = (i: number) => cells.filter((c) => c.s < stopS[i]).length;

  /** Frame-driven reveal: cells lay down one per frame from `from`. */
  const Board: React.FC<{ from: number; token: { s: number; lift: number } | null }> = ({ from, token }) => {
    const frame = useCurrentFrame();
    const laid = (frame - from) * 1.25;
    const s = Math.floor(frame / 3);
    const route = Array.from({ length: 200 }, (_, i) => at((i / 199) * LENGTH))
      .map((p, i) => `${i ? "L" : "M"} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`)
      .join(" ");
    const pos = token ? at(token.s) : null;
    return (
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <defs>
          <pattern id={sky} width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
            <rect width="11" height="11" fill={look.sheet[0]} />
            <circle cx="5.5" cy="5.5" r="2.2" fill={look.sheet[1]} />
          </pattern>
        </defs>
        {/* The board sheet, torn out of a kids' magazine and pasted on the news page. */}
        <g transform={`rotate(-1.2 540 1210) translate(${wob("sheet", s, 1)} 0)`}>
          <Cut
            d="M 34 590 L 180 604 L 330 586 L 520 600 L 700 588 L 880 602 L 1046 592 L 1052 1830 L 860 1818 L 640 1834 L 420 1820 L 220 1836 L 28 1824 Z"
            fill={`url(#${sky})`}
            edge={12}
          />
        </g>
        <path d={route} stroke={look.route} strokeWidth={72} fill="none" strokeLinejoin="round" opacity={0.28} />
        {cells.map((c, i) =>
          i < laid ? (
            <g key={i} transform={`translate(${c.x} ${c.y}) rotate(${c.a + wob(`c${i}`, 0, 5)})`}>
              <Cut d="M -22 -24 L 22 -24 L 22 24 L -22 24 Z" fill={c.color} edge={5} />
            </g>
          ) : null,
        )}
        {stops.map((p, i) => {
          const k = drop(frame, from + Math.ceil(before(i) / 1.25));
          if (k === null) return null;
          return (
            <g key={years[i]} transform={`translate(${p.x} ${p.y - 200 * k}) rotate(${-10 * k + wob(`st${i}`, s, 2)})`}>
              <circle r={STOP_R} fill={CREAM} stroke="#C8322B" strokeWidth={9} />
              <circle r={STOP_R + 10} fill="none" stroke={CREAM} strokeWidth={8} />
              {icon(years[i])}
            </g>
          );
        })}
        {pos && <Token x={pos.x} y={pos.y - 34} lift={token!.lift} />}
      </svg>
    );
  };

  /** Years as ransom stickers next to each stop, in page coordinates. */
  const YearLabels: React.FC<{ from: number }> = ({ from }) => (
    <>
      {stops.map((p, i) => (
        <Ransom
          key={years[i]}
          lines={[String(years[i])]}
          at={from + Math.ceil(before(i) / 1.25) + 4}
          rate={1}
          size={58}
          seed={`lbl${years[i]}`}
          style={{ left: p.x - 150, width: 300, top: p.y + STOP_R + 10 }}
        />
      ))}
    </>
  );

  /** Token hops from stop i to stop i+1 in H arcs. */
  const hop = (frame: number, t: number, i: number, H = 4, per = 6) => {
    if (frame < t) return { s: stopS[i], lift: 0 };
    const k = Math.min(H, (frame - t) / per);
    const n = Math.floor(k);
    const within = Math.floor(((k - n) * per) / 2) / (per / 2);
    const s = stopS[i] + ((stopS[i + 1] - stopS[i]) * Math.min(H, n + within)) / H;
    const lift = n >= H ? 0 : Math.sin(within * Math.PI) * 60;
    return { s, lift };
  };

  return { stopS, stops, Board, YearLabels, hop };
};

const DEFAULT = makeBoard(YEARS, (year) => <Icon year={year} />);
export const Board = DEFAULT.Board;
export const YearLabels = DEFAULT.YearLabels;

/* ======================================================================
 * Hook title, pasted over the board in the first seconds.
 * ==================================================================== */

const Strip: React.FC<{ text: string; at: number; top: number; rot: number }> = ({ text, at: t, top, rot }) => {
  const frame = useCurrentFrame();
  if (frame < t) return null;
  const pop = frame - t < 2 ? 1.15 : 1;
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, display: "flex", justifyContent: "center" }}>
      <div
        style={{
          transform: `rotate(${rot}deg) scale(${pop})`,
          background: CREAM,
          color: INK,
          fontFamily: "PTSerif",
          fontWeight: 700,
          fontSize: 50,
          padding: "10px 26px 8px",
          clipPath: "polygon(0 6%, 22% 0, 51% 5%, 78% 0, 100% 4%, 99% 96%, 70% 100%, 40% 95%, 12% 100%, 1% 94%)",
          filter: "drop-shadow(3px 5px 0 rgba(29,22,12,0.3))",
          letterSpacing: 1,
        }}
      >
        {text}
      </div>
    </div>
  );
};

/** Red marker loop drawn round the key word, re-traced every few frames. */
const Marker: React.FC<{ at: number; cx: number; cy: number; rx: number; ry: number }> = ({ at: t, cx, cy, rx, ry }) => {
  const frame = useCurrentFrame();
  if (frame < t) return null;
  const drawn = Math.min(1, Math.floor((frame - t) / 2) / 4);
  const b = Math.floor(frame / 3);
  const pts = Array.from({ length: 60 }, (_, i) => {
    const a = -Math.PI * 0.9 + (i / 59) * Math.PI * 2.25;
    const j = 1 + (random(`mk${b}-${Math.floor(i / 6)}`) - 0.5) * 0.04;
    return `${i ? "L" : "M"} ${(cx + Math.cos(a) * rx * j * (1 + i * 0.0015)).toFixed(1)} ${(cy + Math.sin(a) * ry * j).toFixed(1)}`;
  }).join(" ");
  return (
    <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <path
        d={pts}
        fill="none"
        stroke="#D8262E"
        strokeWidth={10}
        strokeLinecap="round"
        strokeLinejoin="round"
        pathLength={1}
        strokeDasharray="1 1"
        strokeDashoffset={1 - drawn}
        opacity={0.92}
      />
    </svg>
  );
};

const Stamp: React.FC<{ at: number }> = ({ at: t }) => {
  const frame = useCurrentFrame();
  if (frame < t) return null;
  const k = frame - t;
  const scale = k < 2 ? 1.7 : k < 4 ? 0.94 : 1;
  return (
    <div style={{ position: "absolute", top: 610, right: 90, transform: `rotate(-8deg) scale(${scale})` }}>
      <div
        style={{
          border: "7px solid #C8322B",
          outline: "3px solid #C8322B",
          outlineOffset: 5,
          padding: "6px 18px 2px",
          fontFamily: "RubikMono",
          fontSize: 50,
          color: "#C8322B",
          background: "rgba(244,239,228,0.72)",
          maskImage: "radial-gradient(circle at 30% 40%, #000 60%, rgba(0,0,0,0.75) 80%)",
        }}
      >
        ВСПОМНИМ)
      </div>
    </div>
  );
};

/** Title pieces leave the page by hand, in three held positions. */
const leave = (frame: number, t: number, i: number) => {
  const k = Math.floor((frame - t - i * 2) / 2);
  if (k < 0) return "";
  const y = [-60, -300, -900][Math.min(k, 2)];
  return `translateY(${y}px) rotate(${(i % 2 ? 1 : -1) * 6 * Math.min(k + 1, 3)}deg)`;
};

export type HookText = { strip: string; l1: string; l2: string; s1?: number; s2?: number; markRx?: number };
const HOOK01: HookText = { strip: "КРАТКАЯ ИСТОРИЯ ТОГО,", l1: "КАК ХУДЕЛИ", l2: "МИЛЛЕНИАЛЫ" };

export const Hook: React.FC<{ out: number; t?: { kak: number; mil: number; mark: number; stamp: number }; text?: HookText }> = ({
  out,
  t = { kak: 5, mil: 18, mark: 40, stamp: 96 },
  text = HOOK01,
}) => {
  const frame = useCurrentFrame();
  return (
    <>
      <div style={{ position: "absolute", inset: 0, transform: leave(frame, out, 0) }}>
        <Strip text={text.strip} at={0} top={262} rot={-2} />
      </div>
      <div style={{ position: "absolute", inset: 0, transform: leave(frame, out, 1) }}>
        <Ransom lines={[text.l1]} at={t.kak} rate={1.2} size={text.s1 ?? 100} seed="hk1" style={{ top: 352, left: 0, right: 0 }} />
      </div>
      <div style={{ position: "absolute", inset: 0, transform: leave(frame, out, 2) }}>
        <Ransom lines={[text.l2]} at={t.mil} rate={1.5} size={text.s2 ?? 84} seed="hk3" style={{ top: 488, left: 0, right: 0 }} />
        <Marker at={t.mark} cx={540} cy={540} rx={text.markRx ?? 455} ry={84} />
      </div>
      <div style={{ position: "absolute", inset: 0, transform: leave(frame, out, 3) }}>
        <Stamp at={t.stamp} />
      </div>
    </>
  );
};

/* ======================================================================
 * Camera over the page. Moves are held on twos like everything else.
 * ==================================================================== */

export type Cam = { x: number; y: number; z: number };
export const FULL: Cam = { x: 540, y: 960, z: 1 };
const on = (i: number, z: number): Cam => {
  const half = 540 / z;
  return { x: Math.max(half, Math.min(1080 - half, STOPS[i].x)), y: STOPS[i].y + (z < 3 ? 60 : 0), z };
};

export type Key = { f: number; cam: Cam };
export const camAt = (keys: Key[], frame: number): Cam => {
  const f = Math.floor(frame / 2) * 2;
  const i = keys.findIndex((k) => k.f > f);
  if (i === -1) return keys[keys.length - 1].cam;
  if (i === 0) return keys[0].cam;
  const a = keys[i - 1];
  const b = keys[i];
  const t = Easing.inOut(Easing.cubic)((f - a.f) / (b.f - a.f));
  // Zoom interpolates in log space so it feels even at every scale.
  const z = Math.exp(Math.log(a.cam.z) + (Math.log(b.cam.z) - Math.log(a.cam.z)) * t);
  return { x: a.cam.x + (b.cam.x - a.cam.x) * t, y: a.cam.y + (b.cam.y - a.cam.y) * t, z };
};

/** Token hops from stop i to stop i+1 in four arcs. */
export const hop = (frame: number, t: number, i: number, H = 4, per = 6) => {
  if (frame < t) return { s: STOP_S[i], lift: 0 };
  const k = Math.min(H, (frame - t) / per);
  const n = Math.floor(k);
  const within = Math.floor(((k - n) * per) / 2) / (per / 2);
  const s = STOP_S[i] + ((STOP_S[i + 1] - STOP_S[i]) * Math.min(H, n + within)) / H;
  const lift = n >= H ? 0 : Math.sin(within * Math.PI) * 60;
  return { s, lift };
};

/* ======================================================================
 * Proof: hook over the whole board → hop 2005→2007 → iris into the 2007
 * page → iris back out → hop to 2010.
 * ==================================================================== */

const ZIN = 4.2;
const T = {
  titleOut: 132,
  toStop0: 142,
  atStop0: 164,
  hop1: 170,
  atStop1: 196,
  zoomIn1: 208,
  iris1: 214,
  era: 214,
  eraLen: 184,
};
const ERA_END = T.era + T.eraLen;
const hop2 = ERA_END + 16;
export const MAP_PROTO = hop2 + 24 + 30;

const KEYS: Key[] = [
  { f: 0, cam: FULL },
  { f: T.toStop0, cam: FULL },
  { f: T.atStop0, cam: on(0, 2.3) },
  { f: T.hop1, cam: on(0, 2.3) },
  { f: T.hop1 + 24, cam: on(1, 2.3) },
  { f: T.zoomIn1, cam: on(1, 2.3) },
  { f: T.iris1, cam: on(1, ZIN) },
  { f: ERA_END, cam: on(1, ZIN) },
  { f: ERA_END + 12, cam: on(1, 2.3) },
  { f: hop2, cam: on(1, 2.3) },
  { f: hop2 + 24, cam: on(2, 2.3) },
  { f: hop2 + 38, cam: on(2, ZIN) },
];

const Iris: React.FC<{ open: number; close: number; children: React.ReactNode }> = ({ open, close, children }) => {
  const frame = useCurrentFrame();
  if (frame < open || frame >= close) return null;
  const seqOpen = [STOP_R * ZIN, 420, 800, 1300];
  const seqClose = [1300, 800, 420, STOP_R * ZIN];
  const r =
    frame >= close - 8
      ? seqClose[Math.min(3, Math.floor((frame - (close - 8)) / 2))]
      : seqOpen[Math.min(3, Math.floor((frame - open) / 2))];
  return (
    <AbsoluteFill style={{ clipPath: `circle(${r}px at 540px 960px)` }}>
      {children}
    </AbsoluteFill>
  );
};

export const MapProto: React.FC = () => {
  const frame = useCurrentFrame();
  const cam = camAt(KEYS, frame);
  const token =
    frame < 20
      ? null
      : frame < hop2
        ? hop(frame, T.hop1, 0)
        : hop(frame, hop2, 1);
  return (
    <AbsoluteFill style={{ background: "#DCD2BC", overflow: "hidden" }}>
      <AbsoluteFill
        style={{
          transformOrigin: "0 0",
          transform: `translate(540px, 960px) scale(${cam.z}) translate(${-cam.x}px, ${-cam.y}px)`,
        }}
      >
        <Newsprint seed="map" />
        <Board from={-12} token={token} />
        <YearLabels from={-12} />
      </AbsoluteFill>
      {frame < T.titleOut + 20 && <Hook out={T.titleOut} />}
      <Iris open={T.iris1} close={ERA_END}>
        <Sequence from={T.era} durationInFrames={T.eraLen} layout="none">
          <Era2007 next={false} />
        </Sequence>
      </Iris>
    </AbsoluteFill>
  );
};
