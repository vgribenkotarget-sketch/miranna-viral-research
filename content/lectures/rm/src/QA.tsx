// Карусель «Вопрос из чата — ответ врача» (23.11.2026). Видео-слайд 1080x1350, 30 к/с.
// Светлая мягкая версия: перламутровый фон, вопрос — сообщение в чате Zoom (имя участницы изменено),
// врач отвечает в кружке, тонкие субтитры, мигающая плашка «Включите звук».
import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, spring, interpolate } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "On", url: staticFile("Onest-500-cyr.woff2"), weight: "500" });
loadFont({ family: "On", url: staticFile("Onest-500-lat.woff2"), weight: "500" });
loadFont({ family: "On6", url: staticFile("Onest-600-cyr.woff2"), weight: "600" });
loadFont({ family: "On6", url: staticFile("Onest-600-lat.woff2"), weight: "600" });
const INK = "#17161E", BLUE = "#3B66E8", PINK = "#FF5CA8", LIME = "#C9F241", MUT = "#7A7990";
const FPS = 30;

export type QACfg = {
  n: number; total: number; src: string; srcFrom: number; srcW: number; srcH: number;
  face: [number, number, number]; // квадрат с лицом в исходнике: x, y, сторона
  who: string; role: string; lecture: string; asker: string; time: string; question: string;
  segs: [number, number][]; caps: [number, string][];
};
export const qaFrames = (c: QACfg) => Math.round(c.segs.reduce((a, [s, e]) => a + e - s, 0) * FPS) + 15;
const mapT = (c: QACfg, t: number) => {
  let acc = 0;
  for (const [s, e] of c.segs) { if (t >= s - 0.05 && t <= e) return acc + Math.max(0, t - s); acc += e - s; }
  return -1;
};

const Face: React.FC<{ c: QACfg; s: number; d: number }> = ({ c, s, d }) => {
  const [fx, fy, fs] = c.face; const k = d / fs;
  return (
    <OffthreadVideo src={staticFile(c.src)} startFrom={Math.round((s - c.srcFrom) * FPS)}
      style={{ position: "absolute", left: -fx * k, top: -fy * k, width: c.srcW * k, height: c.srcH * k, maxWidth: "none", filter: "contrast(1.04) saturate(1.05)" }} />
  );
};

// тонкие аккуратные субтитры: без плашки, мягкое появление
const Caption: React.FC<{ c: QACfg }> = ({ c }) => {
  const t = useCurrentFrame() / FPS;
  const items = c.caps.map(([s, txt]) => ({ t: mapT(c, s), txt })).filter((x) => x.t >= 0);
  let cur = -1; items.forEach((x, i) => { if (x.t <= t + 0.02) cur = i; });
  if (cur < 0) return null;
  const it = items[cur]; const a = interpolate((t - it.t) * FPS, [0, 6], [0, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 90, right: 90, top: 1105, textAlign: "center", fontFamily: "On", fontSize: 40, lineHeight: 1.3, color: INK,
      opacity: a, transform: `translateY(${(1 - a) * 8}px)` }}>{it.txt}</div>
  );
};

const Speaker: React.FC = () => (
  <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
    <path d="M11 5 6 9H3v6h3l5 4z" fill="#fff" /><path d="M15.5 8.5a5 5 0 0 1 0 7" /><path d="M18.5 5.5a9 9 0 0 1 0 13" />
  </svg>
);

export const QAClip: React.FC<{ cfg: QACfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame();
  const qIn = spring({ frame: f, fps: FPS, config: { damping: 15 } });
  const pulse = 0.5 + 0.5 * Math.sin((f / FPS) * Math.PI * 2 / 1.2); // мигание плашки, период 1,2 с
  const D = 440; let at = 0;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(60% 45% at 8% 0%,#E9E1FF 0%,rgba(233,225,255,0) 70%),radial-gradient(55% 40% at 100% 35%,#DDEFFF 0%,rgba(221,239,255,0) 70%),radial-gradient(70% 45% at 15% 100%,#FFE4EF 0%,rgba(255,228,239,0) 70%),#F7F4FB", color: INK }}>
      {/* шапка */}
      <div style={{ position: "absolute", left: 56, right: 56, top: 52, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "On6", fontSize: 30 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}><div style={{ width: 14, height: 14, borderRadius: 7, background: BLUE }} />Miranna · Биохакинг-клуб</div>
        <div style={{ background: PINK, color: "#fff", padding: "8px 18px", borderRadius: 10, fontFamily: "Unb", fontSize: 22, transform: "rotate(-3deg)" }}>ВОПРОС {c.n}/{c.total}</div>
      </div>
      {/* окно чата Zoom (светлая тема) */}
      <div style={{ position: "absolute", left: 56, right: 56, top: 130, background: "#fff", borderRadius: 26, overflow: "hidden",
        boxShadow: "0 18px 50px rgba(60,50,120,.12)", opacity: qIn, transform: `translateY(${(1 - qIn) * 30}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", padding: "18px 28px", borderBottom: "2px solid #EEEDF4", fontFamily: "On6", fontSize: 26, color: MUT }}>
          <span style={{ color: INK }}>Чат</span><span>Кому: Все</span>
        </div>
        <div style={{ display: "flex", gap: 20, padding: "26px 28px 30px" }}>
          <div style={{ width: 64, height: 64, flex: "none", borderRadius: 14, background: BLUE, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "On6", fontSize: 32 }}>{c.asker[0]}</div>
          <div>
            <div style={{ fontFamily: "On", fontSize: 26, color: MUT }}>От {c.asker} для всех · {c.time}</div>
            <div style={{ fontFamily: "On6", fontSize: 44, lineHeight: 1.25, marginTop: 10 }}>{c.question}</div>
          </div>
        </div>
      </div>
      {/* врач в кружке */}
      {c.segs.map(([s, e], i) => {
        const from = Math.round(at * FPS); const dur = Math.round((e - s) * FPS); at += e - s;
        return (
          <Sequence key={i} from={from} durationInFrames={i === c.segs.length - 1 ? dur + 15 : dur} premountFor={30}>
            <div style={{ position: "absolute", left: 56, top: 610, width: D, height: D, borderRadius: "50%", overflow: "hidden", border: "8px solid #fff",
              boxShadow: `0 0 0 6px ${PINK}, 0 24px 60px rgba(60,50,120,.22)` }}>
              <Face c={c} s={s} d={D - 16} />
            </div>
          </Sequence>
        );
      })}
      <div style={{ position: "absolute", left: 540, top: 690 }}>
        <div style={{ fontFamily: "On6", fontSize: 24, color: BLUE, letterSpacing: ".14em" }}>ОТВЕЧАЕТ</div>
        <div style={{ fontFamily: "On6", fontSize: 44, lineHeight: 1.15, marginTop: 10 }}>{c.who}</div>
        <div style={{ display: "inline-block", marginTop: 14, background: LIME, color: INK, padding: "10px 22px", borderRadius: 999, fontFamily: "Unb", fontSize: 22 }}>{c.role.toUpperCase()}</div>
        {/* мигающая плашка «Включите звук» */}
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 30, width: "fit-content", background: BLUE, color: "#fff", padding: "14px 24px", borderRadius: 999,
          fontFamily: "On6", fontSize: 28, opacity: 0.55 + 0.45 * pulse, transform: `scale(${0.97 + 0.03 * pulse})`, boxShadow: `0 0 0 ${8 * pulse}px rgba(59,102,232,.18)` }}>
          <Speaker />Включите звук
        </div>
      </div>
      <Caption c={c} />
      <div style={{ position: "absolute", left: 56, right: 56, bottom: 46, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "On", fontSize: 27, color: MUT }}>
        <span style={{ fontSize: 24 }}>Лекция: «{c.lecture}»</span><span style={{ color: PINK, fontFamily: "On6", fontSize: 24, flex: "none", marginLeft: 20 }}>−60% до 30 ноября</span>
      </div>
    </AbsoluteFill>
  );
};
