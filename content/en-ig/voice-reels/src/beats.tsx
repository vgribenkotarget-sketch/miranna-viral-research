import React from "react";
import { BLUE, CREAM, Cut, INK, wob } from "./kit";
import { POSE, type Mood, type P, type Pose } from "./girl";

/*
 * Story beats for «Voice notes from doctors». Each beat is a small scene the heroine plays
 * (eat cake → bin it → salad; tiny pink dumbbell → heavy squats; lost keys → coffee → close laptop;
 * HRT PANIC paper → crumple → write questions). Poses are tweened (smoothstep) instead of toggled,
 * time is quantised on twos for the paper stop-motion feel.
 */

export const FOOT = 1830, SC = 1.0;
const clamp = (v: number) => Math.max(0, Math.min(1, v));
export const ss = (a: number, b: number, v: number) => { const k = clamp((v - a) / (b - a)); return k * k * (3 - 2 * k); };
const osc = (lt: number, period: number) => 0.5 - 0.5 * Math.cos((2 * Math.PI * Math.max(0, lt)) / period);
const mp = (a: P, b: P, k: number): P => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
export const mix = (a: Pose, b: Pose, k: number): Pose => ({
  dy: a.dy + (b.dy - a.dy) * k,
  la: [mp(a.la[0], b.la[0], k), mp(a.la[1], b.la[1], k)], ra: [mp(a.ra[0], b.ra[0], k), mp(a.ra[1], b.ra[1], k)],
  ll: [mp(a.ll[0], b.ll[0], k), mp(a.ll[1], b.ll[1], k)], rl: [mp(a.rl[0], b.rl[0], k), mp(a.rl[1], b.rl[1], k)],
});
const arms = (base: Pose, la?: [P, P], ra?: [P, P], dy?: number): Pose => ({ ...base, la: la ?? base.la, ra: ra ?? base.ra, dy: dy ?? base.dy });
/** girl-space point → world */
export const W = (x: number, p: P, face = 1): P => [x + face * (p[0] - 770) * SC, FOOT + (p[1] - 1640) * SC];

/* ---------- extra poses ---------- */
const S = POSE.stand;
const LA_DOWN = S.la, RA_DOWN = S.ra;
const LA_PLATE: [P, P] = [[640, 1160], [712, 1150]];
const RA_REST: [P, P] = [[920, 1170], [866, 1150]];
const RA_BITE: [P, P] = [[930, 1110], [806, 934]];
const RA_CHEEK: [P, P] = [[920, 1080], [846, 930]];
const LA_TIP: [P, P] = [[590, 1090], [520, 1060]];
const READ_LA: [P, P] = [[630, 1150], [690, 1090]], READ_RA: [P, P] = [[910, 1150], [850, 1090]];
const RA_CURL_DN: [P, P] = [[910, 1150], [900, 1290]], RA_CURL_UP: [P, P] = [[912, 1150], [880, 1040]];
const RA_UP_LOOK: [P, P] = [[930, 1080], [870, 950]];
const RA_THROW_BACK: [P, P] = [[960, 1100], [1010, 1190]], RA_THROW: [P, P] = [[960, 990], [1040, 880]];
const BELLS_UP: Pose = arms(S, [[620, 1150], [680, 1150]], [[920, 1150], [860, 1150]]);
const BELLS_SQ: Pose = { ...POSE.squat, dy: 150, la: [[610, 1300], [680, 1310]], ra: [[930, 1300], [860, 1310]] };
const BEND: Pose = { ...POSE.squat, dy: 190, la: [[640, 1380], [660, 1560]], ra: [[900, 1380], [880, 1560]] };
const POCKETS: Pose = arms(S, [[620, 1140], [690, 1230]], [[920, 1140], [850, 1230]]);
const LA_YAWN: [P, P] = [[640, 1070], [736, 912]];
const TYPE_LA: [P, P] = [[700, 1170], [930, 1200]], TYPE_RA: [P, P] = [[930, 1160], [1010, 1200]];
const WRITE_LA: [P, P] = [[640, 1160], [720, 1110]], WRITE_RA: [P, P] = [[910, 1170], [820, 1100]];

/* ---------- items ---------- */
export const Plate: React.FC<{ cake?: number; tilt?: number }> = ({ cake = 1, tilt = 0 }) => (
  <g transform={`translate(46 -10) rotate(${tilt})`}>
    <ellipse cx={0} cy={0} rx={78} ry={20} fill="#fff" stroke={CREAM} strokeWidth={6} />
    {cake > 0 && <g transform={`scale(${0.5 + 0.5 * cake})`}><Cut d="M -40 -10 L 40 -10 L 30 -70 Z" fill="url(#pink)" edge={5} /><path d="M -34 -26 L 34 -26" stroke="#fff" strokeWidth={7} /><circle cx={30} cy={-74} r={10} fill="#D8392F" /></g>}
  </g>
);
const CakeBit: React.FC = () => (<g><Cut d="M -36 0 L 36 0 L 26 -56 Z" fill="url(#pink)" edge={5} /><circle cx={26} cy={-60} r={9} fill="#D8392F" /></g>);
export const Fork: React.FC<{ bite?: boolean }> = ({ bite }) => (
  <g transform="rotate(-20)"><path d="M 0 10 L 0 -70 M -10 -70 L -10 -96 M 0 -70 L 0 -100 M 10 -70 L 10 -96" stroke="#9AA0AE" strokeWidth={7} strokeLinecap="round" />
    {bite && <path d="M -14 -104 L 14 -104 L 8 -126 Z" fill="url(#pink)" stroke={CREAM} strokeWidth={4} />}</g>
);
export const Bin: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} 1832)`}>
    <Cut d="M -70 -170 L 70 -170 L 58 0 L -58 0 Z" fill="url(#grey)" />
    <path d="M -40 -140 L -34 -24 M 0 -140 L 0 -24 M 40 -140 L 34 -24" stroke="#77736C" strokeWidth={7} strokeLinecap="round" />
    <Cut d="M -82 -186 L 82 -186 L 82 -166 L -82 -166 Z" fill="url(#grey)" edge={5} />
  </g>
);
const Booklet: React.FC<{ line: string }> = ({ line }) => (
  <g transform="rotate(-3)">
    <Cut d="M -150 -110 L 150 -110 L 150 100 L -150 100 Z" fill="url(#paperW)" />
    <text x={0} y={-56} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={27} fill="#D8392F">{line}</text>
    <g transform="translate(-30 20) scale(.6)"><circle r={36} fill="none" stroke={INK} strokeWidth={9} /><path d="M 26 -26 L 52 -52 M 34 -52 L 52 -52 L 52 -34" stroke={INK} strokeWidth={9} fill="none" strokeLinecap="round" /></g>
    <path d="M 20 0 L 120 0 M 20 30 L 100 30 M 20 60 L 120 60" stroke="#B8B2A4" strokeWidth={8} strokeLinecap="round" />
  </g>
);
const Bowl: React.FC = () => (<Cut d="M -110 -40 L 110 -40 Q 100 40 0 46 Q -100 40 -110 -40 Z" fill="url(#blue)" />);
const VEG = [
  <g key="c" transform="rotate(30)"><Cut d="M -12 -60 L 12 -60 L 0 30 Z" fill="#F08A2C" edge={5} /><path d="M -6 -60 L -14 -84 M 0 -60 L 0 -88 M 6 -60 L 14 -84" stroke="#3E9A5A" strokeWidth={7} strokeLinecap="round" /></g>,
  <g key="b"><path d="M 0 30 L 0 -10" stroke="#3E9A5A" strokeWidth={14} strokeLinecap="round" /><circle cx={-18} cy={-18} r={22} fill="#4FAF6A" stroke={CREAM} strokeWidth={5} /><circle cx={16} cy={-22} r={24} fill="#4FAF6A" stroke={CREAM} strokeWidth={5} /><circle cx={0} cy={-38} r={22} fill="#4FAF6A" stroke={CREAM} strokeWidth={5} /></g>,
  <g key="t"><circle r={30} fill="url(#red)" stroke={CREAM} strokeWidth={6} /><path d="M -10 -28 L 0 -36 L 10 -28" stroke="#3E9A5A" strokeWidth={6} fill="none" strokeLinecap="round" /></g>,
];
export const BathScale: React.FC<{ x: number; k: number; step: number }> = ({ x, k, step }) => {
  const ang = -60 + 120 * k + (k > 0.9 ? wob("nd", step, 6) : 0);
  return (
    <g>
      <g transform={`translate(${x} 1832)`}><Cut d="M -150 -34 L 150 -34 L 140 0 L -140 0 Z" fill="url(#paperW)" edge={6} /></g>
      {/* big dial pops up next to her */}
      <g transform={`translate(${x + 300} 1480) scale(${0.4 + 0.6 * ss(0, 0.3, k * 3)})`}>
        <circle r={110} fill="#fff" stroke={CREAM} strokeWidth={10} />
        <path d="M -80 0 A 80 80 0 0 1 80 0" stroke="#E2DCCD" strokeWidth={18} fill="none" />
        <path d="M 30 -74 A 80 80 0 0 1 80 0" stroke="#D8392F" strokeWidth={18} fill="none" />
        <g transform={`rotate(${ang})`}><path d="M 0 0 L 0 -86" stroke={INK} strokeWidth={9} strokeLinecap="round" /></g>
        <circle r={14} fill={INK} />
      </g>
    </g>
  );
};
const PinkBell: React.FC<{ s?: number }> = ({ s = 0.9 }) => (
  <g transform={`scale(${s})`}><Cut d="M -50 -18 L -30 -18 L -30 18 L -50 18 Z" fill="url(#pink)" edge={5} /><Cut d="M 30 -18 L 50 -18 L 50 18 L 30 18 Z" fill="url(#pink)" edge={5} /><path d="M -30 0 L 30 0" stroke="#D66D98" strokeWidth={12} /></g>
);
export const HeavyBell: React.FC = () => (
  <g transform="scale(1.25)"><Cut d="M -86 -46 L -40 -46 L -40 46 L -86 46 Z" fill={INK} edge={6} /><Cut d="M 40 -46 L 86 -46 L 86 46 L 40 46 Z" fill={INK} edge={6} /><path d="M -40 0 L 40 0" stroke="#77736C" strokeWidth={18} /></g>
);
const Keys: React.FC = () => (<g transform="scale(1.7)"><circle r={22} fill="none" stroke="#C9A23A" strokeWidth={8} /><path d="M 18 14 L 70 46 M 52 34 L 46 46 M 62 40 L 58 50" stroke="#C9A23A" strokeWidth={9} strokeLinecap="round" /></g>);
const Mug: React.FC = () => (<g transform="translate(30 -30) scale(1.3)"><Cut d="M -34 -40 L 34 -40 L 30 40 L -30 40 Z" fill="url(#yellow)" edge={6} /><path d="M 34 -20 Q 62 -18 60 6 Q 58 24 32 22" stroke="#D8B23A" strokeWidth={9} fill="none" /></g>);
const Phone: React.FC = () => (
  <g transform="translate(-34 -112)"><Cut d="M 8 0 L 60 0 Q 68 0 68 8 L 68 112 Q 68 120 60 120 L 8 120 Q 0 120 0 112 L 0 8 Q 0 0 8 0 Z" fill={INK} edge={7} />
    <path d="M 7 12 L 61 12 L 61 104 L 7 104 Z" fill="#9CC0F5" /><path d="M 16 50 L 52 50 M 16 62 L 44 62" stroke="#3D6AE8" strokeWidth={6} strokeLinecap="round" /></g>
);
export const Newspaper: React.FC<{ line: string; crumple?: number }> = ({ line, crumple = 0 }) => {
  if (crumple >= 1) return <Ball />;
  const s = 1 - 0.75 * crumple;
  return (
    <g transform={`scale(${s}) rotate(${-3 + 30 * crumple})`}>
      <Cut d="M -170 -120 L 170 -120 L 170 110 L -170 110 Z" fill="url(#paperW)" />
      <text x={0} y={-62} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={40} fill="#D8392F">{line}</text>
      <path d="M -140 -30 L 140 -30" stroke={INK} strokeWidth={6} />
      <path d="M -140 0 L -10 0 M -140 26 L -10 26 M -140 52 L -40 52 M -140 78 L -10 78" stroke="#B8B2A4" strokeWidth={8} strokeLinecap="round" />
      <path d="M 10 0 L 140 0 L 140 80 L 10 80 Z" fill="#CFC6B4" />
    </g>
  );
};
const Ball: React.FC = () => (<g><circle r={44} fill="url(#paperW)" stroke={CREAM} strokeWidth={6} /><path d="M -26 -10 L 4 -24 L 20 4 M -20 18 L 10 10 L 26 26" stroke="#B8B2A4" strokeWidth={6} fill="none" strokeLinecap="round" /></g>);
const Pad: React.FC = () => (<g transform="translate(40 -20) rotate(-6)"><Cut d="M -70 -90 L 70 -90 L 70 90 L -70 90 Z" fill="url(#yellow)" edge={6} /><path d="M -46 -50 L 46 -50 M -46 -20 L 30 -20 M -46 10 L 46 10" stroke="#B88F22" strokeWidth={7} strokeLinecap="round" /></g>);
const Pencil: React.FC = () => (<g transform="rotate(35)"><Cut d="M -8 -90 L 8 -90 L 8 10 L 0 30 L -8 10 Z" fill="url(#yellow)" edge={4} /><path d="M -8 -90 L 8 -90 L 8 -76 L -8 -76 Z" fill="#F1A3C0" /></g>);

/** an object flying on an arc from a to b during [t0, t1] */
const Fly: React.FC<{ a: P; b: P; lt: number; t0: number; t1: number; h?: number; spin?: number; children: React.ReactNode }> = ({ a, b, lt, t0, t1, h = 260, spin = 360, children }) => {
  if (lt < t0 || lt > t1 + 0.05) return null;
  const k = clamp((lt - t0) / (t1 - t0));
  const x = a[0] + (b[0] - a[0]) * k, y = a[1] + (b[1] - a[1]) * k - h * 4 * k * (1 - k);
  return <g transform={`translate(${x} ${y}) rotate(${spin * k})`}>{children}</g>;
};

export type BeatCtx = { lt: number; x: number; step: number; mood: Mood; cue: Cue2; set?: string };
export type Cue2 = { t: number; mood: Mood; beat?: string; x?: number; prop?: string; look?: number; paper?: string; bin?: number; lines?: [number, string][]; tAbs?: number };
export type BeatOut = { pose: Pose; mood: Mood; handR?: React.ReactNode; handL?: React.ReactNode; dy?: number; look?: number; front?: React.ReactNode; back?: React.ReactNode; laptop?: number; face?: number; dx?: number };

export const BEATS: Record<string, (c: BeatCtx) => BeatOut> = {
  /* ---------- Ep1 kitchen ---------- */
  eatCake: ({ lt, mood }) => {
    const k = ss(0.15, 0.85, osc(lt, 1.8));
    return { pose: arms(S, LA_PLATE, [mp(RA_REST[0], RA_BITE[0], k), mp(RA_REST[1], RA_BITE[1], k)]), mood: k > 0.7 ? "chew" : mood,
      handL: <Plate cake={1 - Math.min(0.5, lt / 14)} />, handR: <Fork bite={k < 0.6} />, look: -2 };
  },
  scale: ({ lt, x, step, mood }) => {
    const up = ss(0, 0.4, lt), shock = ss(1.4, 1.9, lt);
    return { pose: arms(S, LA_PLATE, [mp(RA_REST[0], RA_CHEEK[0], shock), mp(RA_REST[1], RA_CHEEK[1], shock)]), dy: -26 * up,
      mood: shock > 0.5 ? "wide" : mood, handL: <Plate cake={0.6} />, back: <BathScale x={x} k={ss(0.5, 1.4, lt)} step={step} /> };
  },
  binCake: ({ lt, x, mood, cue }) => {
    const tip = ss(0.1, 0.5, lt);
    const la: [P, P] = [mp(LA_PLATE[0], LA_TIP[0], tip), mp(LA_PLATE[1], LA_TIP[1], tip)];
    const hand = W(x, la[1]);
    return { pose: arms(S, la, RA_DOWN), mood: lt > 1.0 ? "smile" : mood, look: -14,
      handL: <Plate cake={lt < 0.45 ? 0.6 : 0} tilt={-50 * tip} />,
      front: <Fly a={[hand[0] - 10, hand[1] - 40]} b={[cue.bin ?? 120, 1680]} lt={lt} t0={0.45} t1={0.95} h={120} spin={-200}><CakeBit /></Fly> };
  },
  manual: ({ lt, mood, cue }) => {
    const k = ss(0, 0.4, lt);
    return { pose: arms(S, [mp(LA_DOWN[0], READ_LA[0], k), mp(LA_DOWN[1], READ_LA[1], k)], [mp(RA_DOWN[0], READ_RA[0], k), mp(RA_DOWN[1], READ_RA[1], k)]),
      mood, look: 6, dy: 2 * Math.sin(lt * 3), front: k > 0.5 ? undefined : undefined, handR: undefined,
      handL: <g transform={`translate(70 70) scale(${0.3 + 0.7 * k})`}><Booklet line={cue.paper ?? "MALE MANUAL?"} /></g> };
  },
  salad: ({ lt, x, mood, cue }) => {
    const reach = ss(0, 0.4, lt) * (1 - ss(1.6, 2.0, lt));
    const ra: [P, P] = [mp(RA_REST[0], [950, 1140], reach), mp(RA_REST[1], [1010, 1150], reach)];
    const bowl: P = [x + 330, 1470];
    const bowlK = ss(0.1, 0.35, lt);
    return { pose: arms(S, LA_DOWN, ra), mood: lt > 0.8 ? "happy" : mood, look: 10,
      front: (<g>
        <Fly a={W(x, [700, 1150])} b={[cue.bin ?? 120, 1680]} lt={lt} t0={0} t1={0.55} h={200} spin={-300}><g transform="scale(.45)"><Booklet line={cue.paper ?? "MALE MANUAL?"} /></g></Fly>
        <g transform={`translate(${bowl[0]} ${bowl[1] - 240 * (1 - bowlK)})`}>
          {VEG.map((v, i) => { const t0 = 0.6 + i * 0.45; const kk = ss(t0, t0 + 0.25, lt); return lt < t0 ? null : <g key={i} transform={`translate(${-50 + i * 50} ${-40 - 260 * (1 - kk)})`}>{v}</g>; })}
          <Bowl />
        </g>
      </g>) };
  },
  listen: ({ lt, mood }) => ({ pose: POSE.hold, mood, handR: <Phone />, dy: 4 * Math.sin(lt * 4), look: -6 }),

  /* ---------- Ep2 gym ---------- */
  pinkCurl: ({ lt, mood }) => {
    const k = ss(0.1, 0.9, osc(lt, 1.6));
    return { pose: arms(S, LA_DOWN, [mp(RA_CURL_DN[0], RA_CURL_UP[0], k), mp(RA_CURL_DN[1], RA_CURL_UP[1], k)]), mood, handR: <PinkBell />, look: -4 };
  },
  inspectPink: ({ lt, mood }) => {
    const k = ss(0, 0.5, lt);
    return { pose: arms(S, LA_DOWN, [mp(RA_CURL_UP[0], RA_UP_LOOK[0], k), mp(RA_CURL_UP[1], RA_UP_LOOK[1], k)]), mood, handR: <g transform={`rotate(${8 * Math.sin(lt * 5)})`}><PinkBell s={0.9} /></g>, look: 14 };
  },
  tossPink: ({ lt, x, mood }) => {
    const back = ss(0, 0.35, lt), fwd = ss(0.35, 0.55, lt), rest = ss(1.0, 1.5, lt);
    let ra: [P, P] = [mp(RA_UP_LOOK[0], RA_THROW_BACK[0], back), mp(RA_UP_LOOK[1], RA_THROW_BACK[1], back)];
    ra = [mp(ra[0], RA_THROW[0], fwd), mp(ra[1], RA_THROW[1], fwd)];
    ra = [mp(ra[0], RA_DOWN[0], rest), mp(ra[1], RA_DOWN[1], rest)];
    const from = W(x, RA_THROW[1]);
    return { pose: arms(S, LA_DOWN, ra), mood: lt > 0.6 ? "happy" : mood, handR: lt < 0.5 ? <PinkBell /> : undefined, look: 10,
      front: <Fly a={from} b={[1200, 700]} lt={lt} t0={0.5} t1={1.2} h={200} spin={540}><PinkBell s={1} /></Fly> };
  },
  pickHeavy: ({ lt, mood }) => {
    const down = ss(0, 0.5, lt), up = ss(0.8, 2.2, lt);
    const pose = mix(mix(S, BEND, down), BELLS_UP, up);
    const bells = lt > 0.5;
    return { pose, mood: up > 0 && up < 1 ? "skeptic" : mood, handL: bells ? <HeavyBell /> : undefined, handR: bells ? <HeavyBell /> : undefined, dy: up > 0 && up < 1 ? wob("st", Math.floor(lt * 15), 3) : 0 };
  },
  heavySquat: ({ lt, mood }) => {
    const k = ss(0.05, 0.95, osc(lt, 2.6));
    return { pose: mix(BELLS_UP, BELLS_SQ, k), mood, handL: <HeavyBell />, handR: <HeavyBell /> };
  },

  /* ---------- Ep3 desk ---------- */
  searchKeys: ({ lt, mood }) => {
    const side = Math.sin(lt * 2.6);
    const k = ss(0.1, 0.9, osc(lt, 1.1));
    return { pose: mix(S, POCKETS, k), mood, look: 16 * side, face: side > 0 ? 1 : -1, dy: 0 };
  },
  foundKeys: ({ lt, mood }) => {
    const k = ss(0, 0.45, lt);
    return { pose: arms(S, LA_DOWN, [mp(RA_DOWN[0], RA_UP_LOOK[0], k), mp(RA_DOWN[1], RA_UP_LOOK[1], k)]), mood: lt > 0.4 ? "happy" : mood, look: 12,
      handR: <g transform={`rotate(${10 * Math.sin(lt * 7)})`}><Keys /></g> };
  },
  yawnCoffee: ({ lt, mood }) => {
    const cyc = lt % 4.2; // sip, then yawn
    const sip = ss(0.1, 0.6, cyc) * (1 - ss(1.4, 1.9, cyc));
    const yawn = ss(2.2, 2.6, cyc) * (1 - ss(3.4, 3.9, cyc));
    return { pose: arms(S, [mp(LA_DOWN[0], LA_YAWN[0], yawn), mp(LA_DOWN[1], LA_YAWN[1], yawn)], [mp(RA_REST[0], [940, 1060], sip), mp(RA_REST[1], [880, 980], sip)]),
      mood: yawn > 0.5 ? "wide" : sip > 0.6 ? "chew" : "tired", handR: <Mug />, look: -4 };
  },
  multitask: ({ lt, step }) => ({
    pose: arms(S, [TYPE_LA[0], [TYPE_LA[1][0] + wob("tl", step, 6), TYPE_LA[1][1] + wob("tl2", step, 5)]], [TYPE_RA[0], [TYPE_RA[1][0] + wob("tr", step, 6), TYPE_RA[1][1] + wob("tr2", step, 5)]]),
    mood: "tired", look: 14 - 26 * ss(0.4, 0.6, osc(lt, 1.8)),
    front: <g transform={`translate(${1000 + wob("ph", step, 6)} ${1395}) rotate(${-80 + wob("phr", step, 10)})`}><Phone /></g>,
  }),
  closeWalk: ({ lt, x, mood }) => {
    const close = ss(0, 0.45, lt);
    const walking = lt > 0.8;
    const ph = Math.floor(lt * 5) % 2 === 0;
    return { pose: walking ? (ph ? POSE.run1 : POSE.run2) : arms(S, LA_DOWN, [mp(TYPE_RA[0], RA_DOWN[0], close), mp(TYPE_RA[1], RA_DOWN[1], close)]),
      mood: walking ? "happy" : mood, laptop: 1 - close, face: walking ? -1 : 1, dx: walking ? -260 * (lt - 0.8) : 0, dy: walking && !ph ? -8 : 0 };
  },

  /* ---------- Ep4 sofa ---------- */
  readPanic: ({ lt, step, mood, cue }) => {
    const k = ss(0, 0.35, lt);
    const sh = mood === "wide" ? 3 : 1.5;
    return { pose: arms(S, [mp(LA_DOWN[0], READ_LA[0], k), mp(LA_DOWN[1], READ_LA[1], k)], [mp(RA_DOWN[0], READ_RA[0], k), mp(RA_DOWN[1], READ_RA[1], k)]),
      mood, look: 4, dy: wob("rp", step, sh),
      handL: <g transform={`translate(80 ${60 + wob("np", step, sh)}) scale(${0.3 + 0.7 * k})`}><Newspaper line={cue.paper ?? "HRT PANIC!"} /></g> };
  },
  rain: ({ lt, step, mood, cue }) => {
    const base = BEATS.readPanic({ lt: 1, step, mood, cue, x: 0 });
    const papers = [[150, 0.0, -18], [860, 0.5, 14], [620, 1.0, -8], [300, 1.6, 20], [940, 2.2, -12]] as const;
    return { ...base, back: (<g>{papers.map(([px, t0, r], i) => {
      const k = ss(t0, t0 + 0.6, lt); if (lt < t0) return null;
      return <g key={i} transform={`translate(${px} ${1000 + 700 * k + 30 * Math.sin(lt * 3 + i)}) rotate(${r + 20 * Math.sin(lt * 2 + i)}) scale(.55)`}><Newspaper line={i % 2 ? "PANIC!" : "2002"} /></g>;
    })}</g>) };
  },
  crumple: ({ lt, x, mood, cue }) => {
    const cr = ss(0, 0.6, lt), thr = ss(0.7, 0.95, lt), rest = ss(1.4, 1.8, lt);
    let ra: [P, P] = [mp(READ_RA[0], RA_THROW_BACK[0], thr), mp(READ_RA[1], RA_THROW_BACK[1], thr)];
    ra = [mp(ra[0], RA_DOWN[0], rest), mp(ra[1], RA_DOWN[1], rest)];
    const la: [P, P] = [mp(READ_LA[0], LA_DOWN[0], thr), mp(READ_LA[1], LA_DOWN[1], thr)];
    const hand = W(x, READ_RA[1]);
    return { pose: arms(S, la, ra), mood: lt > 1.2 ? "smile" : mood, look: 10,
      handL: lt < 0.7 ? <g transform="translate(80 60)"><Newspaper line={cue.paper ?? "HRT PANIC!"} crumple={cr} /></g> : undefined,
      front: <Fly a={hand} b={[cue.bin ?? 430, 1680]} lt={lt} t0={0.8} t1={1.35} h={220} spin={400}><Ball /></Fly> };
  },
  writeQs: ({ lt, step, mood }) => ({
    pose: arms(S, WRITE_LA, [WRITE_RA[0], [WRITE_RA[1][0] + 14 * Math.sin(lt * 9), WRITE_RA[1][1] + wob("wr", step, 4)]]), mood, look: 8,
    handL: <Pad />, handR: <Pencil />,
  }),
};

/* the big «my questions» note that fills in while she writes (Ep4) */
export const QNote: React.FC<{ lines: [number, string][]; t: number; step: number }> = ({ lines, t, step }) => (
  <g transform={`translate(560 1040) rotate(${2 + wob("qn", step, 0.4)})`}>
    <Cut d="M 0 0 L 470 0 L 470 330 L 0 330 Z" fill="url(#yellow)" />
    <text x={30} y={62} fontFamily="Caveat" fontWeight={600} fontSize={52} fill={INK}>Ask my doctor:</text>
    {lines.map(([at, s], i) => t < at ? null : (
      <g key={i} transform={`translate(30 ${124 + i * 70})`}>
        <path d="M 0 -14 L 12 0 L 34 -26" stroke={BLUE} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <text x={50} y={0} fontFamily="Caveat" fontWeight={600} fontSize={44} fill={INK}>{s.slice(0, Math.max(1, Math.floor((t - at) * 28)))}</text>
      </g>
    ))}
  </g>
);
