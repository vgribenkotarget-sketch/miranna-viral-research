import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate } from "remotion";
import { BLUE, CREAM, Cut, Defs, INK, LIME, useStep, wob, drop } from "./kit";
import { Girl, POSE, type Mood, type Pose } from "./girl";
import { BEATS, Bin, QNote, type Cue2 } from "./beats";

/*
 * «Voice notes from doctors» — EN Instagram reel series 1080×1920.
 * Each episode: a set (kitchen / gym / desk / sofa), the paper heroine busy with an action,
 * a voice note = real audio of the Miranna summary of a doctor's book, big captions,
 * reactions on cues. Series badge + episode counter on top, next-episode teaser at the end.
 */

export type Chunk = [number, number, string];
export type Act = "phone" | "walk" | "eat" | "lift" | "read" | "type" | "search" | "jump" | "shrug" | "nod";
export type Cue = Cue2 & { act?: Act };
export type VoiceCfg = {
  audio: string; dur: number; hook: string[]; who: string; book: string; full: string; initials: string;
  chunks: Chunk[]; cues: Cue[]; reply: string; num: number; total?: number; set?: string; next?: string; cover?: string; bin?: number; notes?: [number, string][];
};
const FPS = 30, END = 4.2, T0 = 0.6;
export const voiceFrames = (c: VoiceCfg) => Math.round((c.dur + END + T0) * FPS);
const OUTFIT = { top: "url(#lilac)", bottom: "url(#jeans)", shoe: "url(#slipper)" };
import { FOOT, SC } from "./beats";

/* ---------- hand items ---------- */
const Phone: React.FC = () => (
  <g transform="translate(-34 -112)">
    <Cut d="M 8 0 L 60 0 Q 68 0 68 8 L 68 112 Q 68 120 60 120 L 8 120 Q 0 120 0 112 L 0 8 Q 0 0 8 0 Z" fill={INK} edge={7} />
    <path d="M 7 12 L 61 12 L 61 104 L 7 104 Z" fill="#9CC0F5" />
    <path d="M 16 50 L 52 50 M 16 62 L 44 62" stroke="#3D6AE8" strokeWidth={6} strokeLinecap="round" />
  </g>
);
const Bell: React.FC = () => (
  <g><Cut d="M -50 -18 L -30 -18 L -30 18 L -50 18 Z" fill={INK} edge={5} /><Cut d="M 30 -18 L 50 -18 L 50 18 L 30 18 Z" fill={INK} edge={5} /><path d="M -30 0 L 30 0" stroke="#77736C" strokeWidth={12} /></g>
);
const Fork: React.FC = () => (<g><path d="M 0 0 L 0 -90 M -12 -90 L -12 -120 M 0 -90 L 0 -124 M 12 -90 L 12 -120" stroke="#9AA0AE" strokeWidth={8} strokeLinecap="round" /><circle cx={4} cy={-126} r={14} fill="url(#mint)" /></g>);
const Keys: React.FC = () => (<g><circle r={22} fill="none" stroke="#C9A23A" strokeWidth={8} /><path d="M 18 14 L 70 46 M 52 34 L 46 46 M 62 40 L 58 50" stroke="#C9A23A" strokeWidth={9} strokeLinecap="round" /></g>);
const Paper: React.FC<{ line: string; x: number; y: number }> = ({ line, x, y }) => (
  <g transform={`translate(${x - 160} ${y}) rotate(-4)`}>
    <Cut d="M 0 0 L 320 0 L 320 220 L 0 220 Z" fill="url(#paperW)" />
    <text x={160} y={58} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={30} fill="#D8392F">{line}</text>
    <path d="M 24 96 L 296 96 M 24 124 L 296 124 M 24 152 L 210 152 M 24 180 L 260 180" stroke="#B8B2A4" strokeWidth={8} strokeLinecap="round" />
  </g>
);

/* ---------- props that drop next to her ---------- */
const PROPS: Record<string, React.ReactNode> = {
  brain: (<g><Cut d="M -70 10 Q -80 -60 -20 -66 Q 0 -90 30 -70 Q 80 -70 76 -10 Q 96 30 50 54 Q 20 80 -20 60 Q -70 66 -70 10 Z" fill="url(#pink)" /><path d="M -40 -20 Q -10 -40 10 -10 Q 30 20 50 -10 M -30 20 Q 0 0 20 30" stroke="#B5487A" strokeWidth={6} fill="none" strokeLinecap="round" /></g>),
  scale: (<g><Cut d="M -80 -50 L 80 -50 L 90 60 L -90 60 Z" fill="url(#paperW)" /><path d="M -40 -10 A 40 40 0 0 1 40 -10" stroke={INK} strokeWidth={6} fill="none" /><path d="M 0 -10 L 22 -34" stroke="#D8392F" strokeWidth={7} strokeLinecap="round" /></g>),
  moon: (<g><Cut d="M 30 -70 A 72 72 0 1 0 60 50 A 56 56 0 1 1 30 -70 Z" fill="url(#yellow)" /></g>),
  heart: (<g><Cut d="M 0 60 L -64 -4 Q -90 -40 -56 -64 Q -24 -80 0 -44 Q 24 -80 56 -64 Q 90 -40 64 -4 Z" fill="url(#red)" /></g>),
  book: (<g transform="rotate(-8)"><Cut d="M -70 -90 L 70 -90 L 70 90 L -70 90 Z" fill="url(#blue)" /><path d="M -46 -50 L 46 -50 M -46 -26 L 30 -26" stroke="#fff" strokeWidth={8} strokeLinecap="round" /></g>),
  bolt: (<g><Cut d="M 10 -80 L -46 10 L -4 10 L -20 80 L 46 -14 L 4 -14 Z" fill="url(#yellow)" /></g>),
  check: (<g><circle r={64} fill="url(#mint)" stroke={CREAM} strokeWidth={9} /><path d="M -28 0 L -6 24 L 32 -22" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>),
  muscle: (<g><Cut d="M -60 40 Q -70 -20 -20 -40 Q 10 -80 40 -50 Q 70 -30 50 0 Q 80 20 60 50 Z" fill="url(#skin)" /></g>),
  cal: (<g><Cut d="M -90 -80 L 90 -80 L 90 90 L -90 90 Z" fill="url(#paperW)" /><path d="M -90 -80 L 90 -80 L 90 -36 L -90 -36 Z" fill="#D8392F" /><text y={-46} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={28} fill="#fff">JULY</text><text y={46} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={52} fill={INK}>2002</text></g>),
  down70: (<g><Cut d="M -100 -80 L 100 -80 L 100 90 L -100 90 Z" fill="url(#paperW)" /><path d="M -70 -50 L -10 0 L 20 -20 L 70 50" stroke="#D8392F" strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" /><path d="M 44 52 L 72 52 L 72 24" stroke="#D8392F" strokeWidth={12} fill="none" strokeLinecap="round" /><text x={-10} y={78} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={34} fill="#D8392F">−70%</text></g>),
  question: (<g><circle r={62} fill="#fff" stroke={CREAM} strokeWidth={9} /><text y={28} textAnchor="middle" fontFamily="Unbounded" fontWeight={800} fontSize={80} fill={BLUE}>?</text></g>),
};

/* ---------- sets ---------- */
const Set: React.FC<{ kind?: string; laptop?: number }> = ({ kind, laptop = 1 }) => {
  if (kind === "kitchen") return (<g>
    <Cut d="M 600 1020 L 1000 1020 L 1000 1260 L 600 1260 Z" fill="url(#mint)" />
    <Cut d="M 620 1040 L 790 1040 L 790 1240 L 620 1240 Z" fill="url(#paperW)" edge={6} /><Cut d="M 810 1040 L 980 1040 L 980 1240 L 810 1240 Z" fill="url(#paperW)" edge={6} />
    <Cut d="M 560 1500 L 1040 1500 L 1040 1540 L 560 1540 Z" fill="url(#wood)" /><Cut d="M 580 1540 L 1020 1540 L 1020 1832 L 580 1832 Z" fill="url(#paperW)" />
    <Cut d="M 820 1440 Q 820 1384 876 1384 L 960 1384 Q 1010 1384 1010 1440 L 1010 1500 L 820 1500 Z" fill="url(#red)" />
  </g>);
  if (kind === "gym") return (<g>
    <Cut d="M 640 960 L 1000 960 L 1000 1560 L 640 1560 Z" fill="#DCE6F7" />
    <path d="M 690 1010 L 790 1120 M 740 1010 L 860 1140" stroke="#fff" strokeWidth={12} strokeLinecap="round" opacity={0.8} />
    <Cut d="M 40 1800 L 1040 1800 L 1040 1832 L 40 1832 Z" fill="url(#blue)" edge={5} />
    {[0, 1, 2].map((i) => <g key={i} transform={`translate(${700 + i * 110} 1730)`}><Bell /></g>)}
  </g>);
  if (kind === "desk") return (<g>
    <Cut d="M 560 1420 L 1040 1420 L 1040 1460 L 560 1460 Z" fill="url(#wood)" />
    <path d="M 600 1460 L 600 1832 M 1000 1460 L 1000 1832" stroke="#855630" strokeWidth={18} />
    {laptop > 0.05 ? (<g transform={`translate(0 ${1420 * (1 - laptop)}) scale(1 ${laptop})`}><Cut d="M 670 1250 L 940 1250 L 920 1420 L 690 1420 Z" fill={INK} edge={7} /><path d="M 695 1270 L 915 1270 L 900 1400 L 710 1400 Z" fill="#9CC0F5" /></g>) : null}
    <Cut d="M 650 1406 L 960 1406 L 960 1420 L 650 1420 Z" fill={INK} edge={5} />
    <Cut d="M 960 1300 L 1020 1300 L 1000 1420 L 980 1420 Z" fill="url(#yellow)" />
  </g>);
  if (kind === "sofa") return (<g>
    <Cut d="M 500 1480 Q 500 1400 580 1400 L 940 1400 Q 1020 1400 1020 1480 L 1020 1700 L 500 1700 Z" fill="url(#pink)" />
    <Cut d="M 480 1600 L 1040 1600 L 1040 1760 L 480 1760 Z" fill="url(#pink)" />
    <path d="M 520 1760 L 520 1830 M 1000 1760 L 1000 1830" stroke="#855630" strokeWidth={16} />
    <path d="M 120 1830 L 120 1250" stroke="#77736C" strokeWidth={10} /><Cut d="M 40 1250 L 200 1250 L 160 1150 L 80 1150 Z" fill="url(#yellow)" />
  </g>);
  return null;
};

/* ---------- top: series badge ---------- */
const Series: React.FC<{ c: VoiceCfg }> = ({ c }) => {
  const total = c.total ?? 4;
  return (
    <div style={{ position: "absolute", left: 56, right: 56, top: 92, display: "flex", alignItems: "center", gap: 14 }}>
      <div style={{ background: LIME, color: INK, fontFamily: "Unbounded", fontWeight: 800, fontSize: 28, padding: "14px 22px", borderRadius: 16, transform: "rotate(-2deg)", boxShadow: "0 10px 24px rgba(20,21,28,.12)", whiteSpace: "nowrap" }}>
        Voice notes from doctors
      </div>
      <div style={{ background: BLUE, color: "#fff", fontFamily: "Unbounded", fontWeight: 800, fontSize: 28, padding: "14px 20px", borderRadius: 16, transform: "rotate(2deg)", whiteSpace: "nowrap" }}>Ep. {c.num}</div>
      <div style={{ display: "flex", gap: 7, marginLeft: "auto" }}>
        {Array.from({ length: total }, (_, i) => (
          <div key={i} style={{ width: 20, height: 20, borderRadius: 10, background: i + 1 === c.num ? BLUE : i + 1 < c.num ? "#9DB3F0" : "#D9DEEC" }} />
        ))}
      </div>
    </div>
  );
};

const VoiceBubble: React.FC<{ c: VoiceCfg }> = ({ c }) => {
  const f = useCurrentFrame(); const t = f / FPS;
  const k = drop(f, 2) ?? 1;
  const prog = Math.min(1, Math.max(0, (t - T0) / c.dur));
  const bars = 34;
  return (
    <div style={{ position: "absolute", left: 56, right: 56, top: 420, transform: `translateY(${-120 * k}px) rotate(-1deg)`,
      background: "#fff", borderRadius: 34, padding: "24px 28px", boxShadow: "0 22px 50px rgba(20,21,28,.14)", display: "flex", gap: 22, alignItems: "center" }}>
      <div style={{ width: 92, height: 92, flex: "none", borderRadius: "50%", background: BLUE, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center",
        fontFamily: "Unbounded", fontWeight: 800, fontSize: 32 }}>{c.initials}</div>
      <div style={{ flex: 1, minWidth: 0 }}>
        <div style={{ fontFamily: "Golos", fontWeight: 800, fontSize: 32, color: INK }}>Miranna 🎧 <span style={{ fontWeight: 500, color: "#7A7C8C", fontSize: 25 }}>book summary</span></div>
        <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 10 }}>
          <div style={{ width: 52, height: 52, borderRadius: "50%", background: BLUE, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}>
            <svg width="22" height="24" viewBox="0 0 22 24">{prog < 1 && t > T0 ? <><rect x="2" y="2" width="6" height="20" rx="2" fill="#fff" /><rect x="14" y="2" width="6" height="20" rx="2" fill="#fff" /></> : <path d="M 3 2 L 21 12 L 3 22 Z" fill="#fff" />}</svg>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 5, height: 56, flex: 1 }}>
            {Array.from({ length: bars }, (_, i) => {
              const on = i / bars < prog;
              const base = 12 + 38 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.6));
              const live = on && Math.abs(i / bars - prog) < 0.06 ? 1 + 0.35 * Math.sin(f * 0.9 + i) : 1;
              return <div key={i} style={{ width: 8, height: base * live, borderRadius: 4, background: on ? BLUE : "#C9D2EE" }} />;
            })}
          </div>
          <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 25, color: "#7A7C8C", flex: "none" }}>
            0:{String(Math.max(0, Math.round(c.dur - prog * c.dur))).padStart(2, "0")}
          </div>
        </div>
        <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 23, color: "#7A7C8C", marginTop: 8, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>“{c.book}” · {c.who}</div>
      </div>
    </div>
  );
};

const Captions: React.FC<{ c: VoiceCfg }> = ({ c }) => {
  const f = useCurrentFrame(); const t = f / FPS - T0;
  const cur = c.chunks.find(([s, e]) => t >= s && t < e + 0.15);
  if (!cur) return null;
  const local = (t - cur[0]) * FPS;
  const s = Math.floor(f / 2) * 2;
  const a = interpolate(local, [0, 4], [0.6, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 56, right: 56, top: 650, display: "flex", justifyContent: "center" }}>
      <div style={{ background: "#fff", color: INK, fontFamily: "Golos", fontWeight: 800, fontSize: 60, lineHeight: 1.15, textAlign: "center", padding: "18px 30px", borderRadius: 22,
        transform: `rotate(${wob(cur[2], s, 0.6)}deg) scale(${a})`, boxShadow: "0 12px 30px rgba(20,21,28,.14)", borderBottom: `8px solid ${LIME}` }}>{cur[2]}</div>
    </div>
  );
};

/* ---------- the heroine's action ---------- */
const act = (a: Act | undefined, f: number, mood: Mood): { pose: Pose; mood: Mood; handR?: React.ReactNode; handL?: React.ReactNode; dy: number } => {
  const ph = (n: number) => Math.floor(f / n) % 2 === 0;
  switch (a) {
    case "walk": return { pose: ph(6) ? POSE.run1 : POSE.run2, mood, dy: ph(6) ? 0 : -6 };
    case "eat": return { pose: ph(14) ? POSE.fork : POSE.plate, mood: ph(14) ? "chew" : mood, handR: ph(14) ? <Fork /> : undefined, dy: 0 };
    case "lift": return { pose: ph(16) ? POSE.squat : POSE.stand, mood, handR: <Bell />, handL: <Bell />, dy: 0 };
    case "read": return { pose: POSE.plate, mood, dy: ph(20) ? 0 : 3 };
    case "type": return { pose: POSE.plate, mood, dy: ph(4) ? 0 : 2 };
    case "search": return { pose: ph(10) ? POSE.shrug : POSE.stand, mood, dy: 0 };
    case "jump": return { pose: ph(8) ? POSE.jump : POSE.stand, mood: "happy", dy: 0 };
    case "shrug": return { pose: POSE.shrug, mood, dy: 0 };
    case "nod": return { pose: POSE.hold, mood, handR: <Phone />, dy: ph(8) ? 0 : 8 };
    default: return { pose: POSE.hold, mood, handR: <Phone />, dy: 0 };
  }
};

export const VoiceReel: React.FC<{ cfg: VoiceCfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame(); const step = useStep(); const t = step / FPS - T0;
  const endF = Math.round((T0 + c.dur) * FPS);
  const cues = c.cues;
  let ci = 0; cues.forEach((q, i) => { if (t >= q.t) ci = i; });
  const cue = cues[ci];
  const ended = f >= endF;
  const prevX = ci > 0 ? cues[ci - 1].x ?? 380 : cue.x ?? 380;
  const tgtX = cue.x ?? prevX;
  const walkDur = tgtX === prevX ? 0 : Math.max(0.5, Math.abs(tgtX - prevX) / 450);
  const kx = walkDur ? Math.min(1, Math.max(0, (t - cue.t) / walkDur)) : 1;
  let x = prevX + (tgtX - prevX) * kx;
  const moving = !ended && kx < 1;
  const lt = Math.max(0, t - cue.t - walkDur);
  const beatFn = cue.beat ? BEATS[cue.beat] : undefined;
  const B = !ended && !moving && beatFn ? beatFn({ lt, x, step, mood: cue.mood, cue: { ...cue, bin: c.bin } }) : undefined;
  const A = ended ? act("nod", step, "happy") : moving ? act("walk", step, cue.mood) : B ? { pose: B.pose, mood: B.mood, handR: B.handR, handL: B.handL, dy: B.dy ?? 0 } : act(cue.act, step, cue.mood);
  if (B?.dx) x += B.dx;
  const endX = 800;
  const gx = ended ? endX : x;
  const propAt = Math.round((T0 + cue.t) * FPS);
  const kp = drop(f, propAt) ?? 0;
  const facing = moving ? (tgtX < prevX ? -1 : 1) : B?.face ?? 1;
  // laptop state persists after it was closed
  const closedAt = cues.find((q) => q.beat === "closeWalk");
  const laptop = B?.laptop ?? (closedAt && t > closedAt.t + 0.5 ? 0 : 1);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)" }}>
      <Sequence from={Math.round(T0 * FPS)}><Audio src={staticFile(c.audio)} /></Sequence>
      <Series c={c} />
      {!ended && <div style={{ position: "absolute", left: 56, right: 56, top: 196, fontFamily: "Unbounded", fontWeight: 800, fontSize: 64, lineHeight: 1.08, color: INK }}>
        {c.hook.map((l, i) => <div key={i} style={{ color: i === c.hook.length - 1 ? BLUE : INK }}>{l}</div>)}
      </div>}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        {!ended && <Set kind={c.set} laptop={laptop} />}
        {!ended && c.bin !== undefined && <Bin x={c.bin} />}
        <path d="M 40 1832 L 1040 1832" stroke="rgba(20,21,28,.12)" strokeWidth={6} strokeLinecap="round" />
        {!ended && c.notes && t > (c.notes[0]?.[0] ?? 1e9) - 0.6 && <QNote lines={c.notes} t={t} step={step} />}
        {!ended && B?.back}
        {!ended && cue.prop && PROPS[cue.prop] && (
          <g transform={`translate(${(x > 540 ? 220 : 860) + wob("px", step, 1.2)} ${1120 - 220 * kp}) scale(1.3) rotate(${-12 * kp + wob("pr", step, 0.5)})`}>{PROPS[cue.prop]}</g>
        )}
        <g transform={`translate(${gx} 0) scale(${facing} 1) translate(${-gx} ${A.dy})`}>
          <Girl x={gx} foot={FOOT} scale={SC} pose={A.pose} outfit={OUTFIT} mood={A.mood} look={ended ? -10 : B?.look ?? cue.look ?? -6} handR={A.handR} handL={A.handL} />
        </g>
        {!ended && B?.front}
        {!ended && !B && !moving && cue.act === "read" && <Paper line={cue.paper ?? "NEWS"} x={x} y={1290} />}
      </svg>
      {!ended && <VoiceBubble c={c} />}
      {!ended && <Captions c={c} />}
      {ended && <Ending c={c} f={f} endF={endF} />}
    </AbsoluteFill>
  );
};

/* ---------- ending: reply + the real book cover + where to listen ---------- */
const Ending: React.FC<{ c: VoiceCfg; f: number; endF: number }> = ({ c, f, endF }) => {
  const k1 = drop(f, endF + 2) ?? 1, k2 = drop(f, endF + 10) ?? 1, k3 = drop(f, endF + 18) ?? 1;
  const seen = (d: number) => (f >= endF + d ? 1 : 0);
  return (
    <>
      <div style={{ position: "absolute", left: 56, right: 56, top: 196, fontFamily: "Unbounded", fontWeight: 800, fontSize: 52, lineHeight: 1.1, color: INK }}>
        The audio summary of this book is in <span style={{ color: BLUE }}>the Miranna app</span>
      </div>
      {c.cover && (
        <div style={{ position: "absolute", left: 70, top: 470, width: 400, transform: `translateY(${-200 * k2}px) rotate(-4deg)`, opacity: seen(10),
          borderRadius: 10, overflow: "hidden", boxShadow: "0 30px 60px rgba(20,21,28,.28)", border: "8px solid #fff" }}>
          <Img src={staticFile(c.cover)} style={{ width: "100%", display: "block" }} />
        </div>
      )}
      <div style={{ position: "absolute", left: 510, right: 56, top: 500, transform: `translateY(${-120 * k1}px) rotate(1.5deg)`, opacity: seen(2),
        background: BLUE, color: "#fff", fontFamily: "Golos", fontWeight: 800, fontSize: 38, lineHeight: 1.2, padding: "22px 26px", borderRadius: "30px 30px 30px 8px" }}>{c.reply}</div>
      <div style={{ position: "absolute", left: 510, right: 56, top: 760, opacity: seen(18), transform: `translateY(${-100 * k3}px)` }}>
        <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 28, color: "#55586A" }}>“{c.book}”</div>
        <div style={{ fontFamily: "Golos", fontWeight: 800, fontSize: 28, color: INK, marginTop: 6 }}>{c.who}</div>
        <div style={{ display: "inline-block", marginTop: 22, background: LIME, color: INK, fontFamily: "Golos", fontWeight: 800, fontSize: 32, padding: "14px 24px", borderRadius: 999 }}>▶ Listen · link in bio</div>
      </div>
      {c.next && (
        <div style={{ position: "absolute", left: 56, right: 560, top: 1150, fontFamily: "Golos", fontWeight: 800, fontSize: 32, color: INK, opacity: seen(36),
          background: "#fff", borderRadius: 22, padding: "16px 24px", transform: "rotate(-1deg)", boxShadow: "0 10px 24px rgba(20,21,28,.1)" }}>
          Next · Ep. {c.num + 1}: {c.next} →
        </div>
      )}
    </>
  );
};
