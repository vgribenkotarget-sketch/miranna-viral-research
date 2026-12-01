import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, interpolate } from "remotion";
import { BLUE, CREAM, Cut, Defs, INK, LIME, useStep, wob, drop } from "./kit";
import { Girl, POSE, type Mood, type Pose } from "./girl";

/*
 * «Voice notes from doctors» — EN Instagram reel 1080×1920.
 * The paper heroine gets a voice note: the real audio of a Miranna summary plays,
 * a messenger bubble shows the waveform, big captions follow the voice,
 * the heroine reacts on cues, paper props drop in. Ending: her reply + summary card.
 */

export type Chunk = [number, number, string]; // start, end (reel seconds), text
export type Cue = { t: number; mood: Mood; pose?: keyof typeof POSE; look?: number; prop?: string };
export type VoiceCfg = {
  audio: string; dur: number; // reel seconds of voice
  hook: string[]; who: string; book: string; full: string; initials: string;
  chunks: Chunk[]; cues: Cue[]; reply: string; num: number;
};
const FPS = 30, END = 3.6;
export const voiceFrames = (c: VoiceCfg) => Math.round((c.dur + END + 0.6) * FPS);
const OUTFIT = { top: "url(#lilac)", bottom: "url(#jeans)", shoe: "url(#slipper)" };
const T0 = 0.6; // voice starts after the notification pops

const Phone: React.FC = () => (
  <g transform="translate(-34 -112)">
    <Cut d="M 8 0 L 60 0 Q 68 0 68 8 L 68 112 Q 68 120 60 120 L 8 120 Q 0 120 0 112 L 0 8 Q 0 0 8 0 Z" fill={INK} edge={7} />
    <path d="M 7 12 L 61 12 L 61 104 L 7 104 Z" fill="#9CC0F5" />
    <path d="M 16 50 L 52 50 M 16 62 L 44 62" stroke="#3D6AE8" strokeWidth={6} strokeLinecap="round" />
  </g>
);

/* paper props, drawn around (0,0) */
const PROPS: Record<string, React.ReactNode> = {
  brain: (<g><Cut d="M -70 10 Q -80 -60 -20 -66 Q 0 -90 30 -70 Q 80 -70 76 -10 Q 96 30 50 54 Q 20 80 -20 60 Q -70 66 -70 10 Z" fill="url(#pink)" /><path d="M -40 -20 Q -10 -40 10 -10 Q 30 20 50 -10 M -30 20 Q 0 0 20 30" stroke="#B5487A" strokeWidth={6} fill="none" strokeLinecap="round" /></g>),
  scale: (<g><Cut d="M -80 -50 L 80 -50 L 90 60 L -90 60 Z" fill="url(#paperW)" /><path d="M -40 -10 A 40 40 0 0 1 40 -10" stroke={INK} strokeWidth={6} fill="none" /><path d="M 0 -10 L 22 -34" stroke="#D8392F" strokeWidth={7} strokeLinecap="round" /></g>),
  moon: (<g><Cut d="M 30 -70 A 72 72 0 1 0 60 50 A 56 56 0 1 1 30 -70 Z" fill="url(#yellow)" /></g>),
  dumbbell: (<g transform="rotate(-18)"><Cut d="M -90 -34 L -60 -34 L -60 34 L -90 34 Z" fill={INK} edge={6} /><Cut d="M 60 -34 L 90 -34 L 90 34 L 60 34 Z" fill={INK} edge={6} /><Cut d="M -60 -9 L 60 -9 L 60 9 L -60 9 Z" fill="url(#grey)" edge={6} /></g>),
  heart: (<g><Cut d="M 0 60 L -64 -4 Q -90 -40 -56 -64 Q -24 -80 0 -44 Q 24 -80 56 -64 Q 90 -40 64 -4 Z" fill="url(#red)" /></g>),
  plate: (<g><ellipse cx={0} cy={0} rx={92} ry={44} fill="#fff" stroke={CREAM} strokeWidth={9} /><ellipse cx={-22} cy={-6} rx={26} ry={14} fill="url(#mint)" /><ellipse cx={26} cy={2} rx={22} ry={12} fill="url(#yellow)" /></g>),
  book: (<g transform="rotate(-8)"><Cut d="M -70 -90 L 70 -90 L 70 90 L -70 90 Z" fill="url(#blue)" /><path d="M -46 -50 L 46 -50 M -46 -26 L 30 -26" stroke="#fff" strokeWidth={8} strokeLinecap="round" /></g>),
  bolt: (<g><Cut d="M 10 -80 L -46 10 L -4 10 L -20 80 L 46 -14 L 4 -14 Z" fill="url(#yellow)" /></g>),
  check: (<g><circle r={64} fill="url(#mint)" stroke={CREAM} strokeWidth={9} /><path d="M -28 0 L -6 24 L 32 -22" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>),
};

const VoiceBubble: React.FC<{ c: VoiceCfg }> = ({ c }) => {
  const f = useCurrentFrame(); const t = f / FPS;
  const k = drop(f, 2) ?? 1;
  const prog = Math.min(1, Math.max(0, (t - T0) / c.dur));
  const bars = 34;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 400, transform: `translateY(${-120 * (k ?? 0)}px) rotate(-1deg)`,
      background: "#fff", borderRadius: 34, padding: "26px 30px", boxShadow: "0 22px 50px rgba(20,21,28,.14)", display: "flex", gap: 24, alignItems: "center" }}>
      <div style={{ width: 96, height: 96, flex: "none", borderRadius: "50%", background: BLUE, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center",
        fontFamily: "Unbounded", fontWeight: 800, fontSize: 34 }}>{c.initials}</div>
      <div style={{ flex: 1, minWidth: 0 }}>
        <div style={{ fontFamily: "Golos", fontWeight: 800, fontSize: 34, color: INK }}>{c.who} 🎤</div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 12 }}>
          <div style={{ width: 54, height: 54, borderRadius: "50%", background: BLUE, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}>
            <svg width="22" height="24" viewBox="0 0 22 24">{prog < 1 && t > T0 ? <><rect x="2" y="2" width="6" height="20" rx="2" fill="#fff" /><rect x="14" y="2" width="6" height="20" rx="2" fill="#fff" /></> : <path d="M 3 2 L 21 12 L 3 22 Z" fill="#fff" />}</svg>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 5, height: 60, flex: 1 }}>
            {Array.from({ length: bars }, (_, i) => {
              const on = i / bars < prog;
              const base = 14 + 40 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.6));
              const live = on && Math.abs(i / bars - prog) < 0.06 ? 1 + 0.35 * Math.sin(f * 0.9 + i) : 1;
              return <div key={i} style={{ width: 8, height: base * live, borderRadius: 4, background: on ? BLUE : "#C9D2EE" }} />;
            })}
          </div>
          <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 26, color: "#7A7C8C", flex: "none" }}>
            0:{String(Math.max(0, Math.round(c.dur - prog * c.dur))).padStart(2, "0")}
          </div>
        </div>
        <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 24, color: "#7A7C8C", marginTop: 8 }}>from “{c.book}”</div>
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
    <div style={{ position: "absolute", left: 70, right: 70, top: 640, display: "flex", justifyContent: "center" }}>
      <div style={{ background: LIME, color: INK, fontFamily: "Golos", fontWeight: 800, fontSize: 64, lineHeight: 1.15, textAlign: "center", padding: "18px 32px", borderRadius: 22,
        transform: `rotate(${wob(cur[2], s, 0.6)}deg) scale(${a})`, boxShadow: "0 12px 30px rgba(20,21,28,.12)" }}>{cur[2]}</div>
    </div>
  );
};

export const VoiceReel: React.FC<{ cfg: VoiceCfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame(); const step = useStep(); const t = step / FPS - T0;
  const endF = Math.round((T0 + c.dur) * FPS);
  let cue: Cue = { t: -1, mood: "smile", pose: "hold" };
  for (const q of c.cues) if (t >= q.t) cue = q;
  const ended = f >= endF;
  const pose: Pose = ended ? POSE.raise : POSE[cue.pose ?? "hold"];
  const mood: Mood = ended ? "happy" : cue.mood;
  const showProp = !ended && cue.prop && PROPS[cue.prop];
  const propAt = Math.round((T0 + cue.t) * FPS);
  const kp = drop(f, propAt) ?? 0;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)" }}>
      <Sequence from={Math.round(T0 * FPS)}><Audio src={staticFile(c.audio)} /></Sequence>
      <div style={{ position: "absolute", left: 70, right: 70, top: 120, display: "flex", justifyContent: "space-between", fontFamily: "Golos", fontWeight: 800, fontSize: 26, letterSpacing: ".16em", color: BLUE }}>
        <span>VOICE NOTES FROM DOCTORS</span><span>#{c.num}</span>
      </div>
      <div style={{ position: "absolute", left: 70, right: 70, top: 172, fontFamily: "Unbounded", fontWeight: 800, fontSize: 66, lineHeight: 1.08, color: INK }}>
        {c.hook.map((l, i) => <div key={i} style={{ color: i === c.hook.length - 1 ? BLUE : INK }}>{l}</div>)}
      </div>
      {!ended && <VoiceBubble c={c} />}
      {!ended && <Captions c={c} />}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <path d="M 40 1832 L 1040 1832" stroke="rgba(20,21,28,.12)" strokeWidth={6} strokeLinecap="round" />
        {showProp && (
          <g transform={`translate(${230 + wob("px", step, 1.2)} ${1330 - 220 * kp}) scale(1.4) rotate(${-12 * kp + wob("pr", step, 0.5)})`}>{PROPS[cue.prop!]}</g>
        )}
        <Girl x={700} foot={1830} scale={1.08} pose={pose} outfit={OUTFIT} mood={mood} look={cue.look ?? -6} handR={ended ? undefined : <Phone />} />
      </svg>
      {/* ending: her reply + the summary card */}
      {ended && (
        <>
          <div style={{ position: "absolute", left: 70, right: 260, top: 380, background: BLUE, color: "#fff", fontFamily: "Golos", fontWeight: 800, fontSize: 48, lineHeight: 1.2,
            padding: "26px 32px", borderRadius: "34px 34px 34px 8px", transform: `translateY(${-120 * (drop(f, endF + 2) ?? 0)}px) rotate(-1.5deg)` }}>{c.reply}</div>
          <div style={{ position: "absolute", left: 70, right: 70, top: 600, background: INK, color: "#fff", borderRadius: 34, padding: "30px 36px",
            transform: `translateY(${-160 * (drop(f, endF + 14) ?? 1)}px)` , opacity: f >= endF + 14 ? 1 : 0 }}>
            <div style={{ fontFamily: "Golos", fontWeight: 500, fontSize: 28, color: LIME }}>Full summary · {c.full}</div>
            <div style={{ fontFamily: "Unbounded", fontWeight: 800, fontSize: 40, marginTop: 10 }}>{c.book}</div>
            <div style={{ fontFamily: "Golos", fontWeight: 800, fontSize: 32, marginTop: 14 }}>▶ Listen in Miranna · link in bio</div>
          </div>
        </>
      )}
    </AbsoluteFill>
  );
};
