// Карусель «Вопрос из чата — ответ врача» (23.11.2026). Видео-слайд 1080x1350, 30 к/с, стиль страницы Чёрной пятницы.
// Сверху — вопрос участницы, оформленный как сообщение в чате Zoom (имя участницы заменено), ниже — врач отвечает в кружке, субтитры по фразам.
import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, spring, interpolate } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });
const BG = "#09090B", LIME = "#C9F241", PINK = "#FF5CA8", MUT = "#A4A5B4", W = "#FBFAF8";
const FPS = 30;

export type QACfg = {
  n: number; total: number; src: string; srcFrom: number; srcW: number; srcH: number;
  face: [number, number, number]; // квадрат с лицом в исходнике: x, y, сторона
  who: string; role: string; asker: string; time: string; question: string;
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

const Caption: React.FC<{ c: QACfg }> = ({ c }) => {
  const t = useCurrentFrame() / FPS;
  const items = c.caps.map(([s, txt]) => ({ t: mapT(c, s), txt })).filter((x) => x.t >= 0);
  let cur = -1; items.forEach((x, i) => { if (x.t <= t + 0.02) cur = i; });
  if (cur < 0) return null;
  const it = items[cur]; const sp = spring({ frame: (t - it.t) * FPS, fps: FPS, config: { damping: 16, stiffness: 220 } });
  return (
    <div style={{ position: "absolute", left: 56, right: 56, top: 1090, display: "flex", justifyContent: "center" }}>
      <div style={{ fontFamily: "Man", fontSize: 50, lineHeight: 1.2, color: "#17210A", background: W, textAlign: "center", padding: "16px 28px",
        borderRadius: 22, transform: `scale(${0.93 + 0.07 * sp})`, opacity: Math.min(1, sp * 2) }}>{it.txt}</div>
    </div>
  );
};

export const QAClip: React.FC<{ cfg: QACfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame();
  const qIn = spring({ frame: f, fps: FPS, config: { damping: 15 } });
  const D = 440; let at = 0;
  return (
    <AbsoluteFill style={{ background: BG, color: W }}>
      {/* шапка */}
      <div style={{ position: "absolute", left: 56, right: 56, top: 52, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Man", fontSize: 30 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}><div style={{ width: 14, height: 14, borderRadius: 7, background: "#3B66E8" }} />Miranna · Биохакинг-клуб</div>
        <div style={{ background: PINK, color: "#2A0014", padding: "8px 18px", borderRadius: 10, fontFamily: "Unb", fontSize: 22, transform: "rotate(-3deg)" }}>ВОПРОС {c.n}/{c.total}</div>
      </div>
      {/* окно чата Zoom */}
      <div style={{ position: "absolute", left: 56, right: 56, top: 130, background: "#1F1F23", border: "2px solid #2E2E36", borderRadius: 26, overflow: "hidden",
        opacity: qIn, transform: `translateY(${(1 - qIn) * 30}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", padding: "18px 28px", borderBottom: "2px solid #2E2E36", fontFamily: "Man", fontSize: 26, color: MUT }}>
          <span style={{ color: W }}>Чат</span><span>Кому: Все</span>
        </div>
        <div style={{ display: "flex", gap: 20, padding: "26px 28px 30px" }}>
          <div style={{ width: 64, height: 64, flex: "none", borderRadius: 14, background: "#3B66E8", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "Man", fontSize: 32 }}>{c.asker[0]}</div>
          <div>
            <div style={{ fontFamily: "Man", fontSize: 26, color: MUT }}>От {c.asker} для всех · {c.time}</div>
            <div style={{ fontFamily: "Man", fontSize: 46, lineHeight: 1.25, marginTop: 10 }}>{c.question}</div>
          </div>
        </div>
      </div>
      {/* врач в кружке */}
      {c.segs.map(([s, e], i) => {
        const from = Math.round(at * FPS); const dur = Math.round((e - s) * FPS); at += e - s;
        return (
          <Sequence key={i} from={from} durationInFrames={i === c.segs.length - 1 ? dur + 15 : dur} premountFor={30}>
            <div style={{ position: "absolute", left: 56, top: 610, width: D, height: D, borderRadius: "50%", overflow: "hidden", border: `8px solid ${LIME}`, boxShadow: "0 20px 60px rgba(0,0,0,.5)" }}>
              <Face c={c} s={s} d={D - 16} />
            </div>
          </Sequence>
        );
      })}
      <div style={{ position: "absolute", left: 536, top: 700 }}>
        <div style={{ fontFamily: "Man", fontSize: 26, color: LIME, letterSpacing: ".14em" }}>ОТВЕЧАЕТ</div>
        <div style={{ fontFamily: "Man", fontSize: 44, lineHeight: 1.15, marginTop: 10 }}>{c.who}</div>
        <div style={{ display: "inline-block", marginTop: 16, background: LIME, color: "#17210A", padding: "10px 22px", borderRadius: 999, fontFamily: "Unb", fontSize: 24 }}>{c.role.toUpperCase()}</div>
        <div style={{ fontFamily: "Man", fontSize: 26, color: MUT, marginTop: 18, opacity: interpolate(f, [0, 20], [0, 1]) }}>Включите звук</div>
      </div>
      <Caption c={c} />
      <div style={{ position: "absolute", left: 56, right: 56, bottom: 48, display: "flex", justifyContent: "space-between", alignItems: "center", fontFamily: "Man", fontSize: 28, color: MUT }}>
        <span>Полные лекции — в записи</span><span style={{ color: LIME }}>3 лекции за 1000 ₽ до 30.11</span>
      </div>
    </AbsoluteFill>
  );
};
