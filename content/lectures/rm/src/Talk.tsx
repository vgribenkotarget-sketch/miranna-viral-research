// Стиль 2 «Спикер крупно» (20.11.2026): спикер во весь экран 9:16, хук сверху, субтитры по словам с подсветкой,
// карточка с вопросом участницы в начале, на стыках склеек — смена крупности (маскирует jump cut), финальная плашка как в стиле 1.
// Источник — Zoom 1760x900 в режиме «спикер на весь экран» (без демонстрации слайдов): картинка x 80..1680.
import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, spring, Img } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });
const INK = "#14151C", BLUE = "#3D6AE8", LIME = "#D4FF3A";
const FPS = 30, END = 3.2;

export type Word = [number, string]; // [секунда в исходнике, слово]; «*» в начале — подсветка
export type TalkCfg = {
  src: string; srcFrom: number; srcW: number; srcH: number; cx: number; // cx — центр лица по x в исходнике
  hook: string[]; who: string; role: string; question?: { label: string; text: string; until: number };
  segs: [number, number][]; zoom: number[]; chunks: Word[][]; endLines: string[];
};
export const talkFrames = (c: TalkCfg) => Math.round((c.segs.reduce((a, [s, e]) => a + e - s, 0) + END) * FPS);
const mapT = (c: TalkCfg, t: number) => {
  let acc = 0;
  for (const [s, e] of c.segs) { if (t >= s - 0.05 && t <= e) return acc + Math.max(0, t - s); acc += e - s; }
  return -1;
};

const Speaker: React.FC<{ c: TalkCfg; s: number; z: number; dur: number }> = ({ c, s, z, dur }) => {
  const f = useCurrentFrame();
  const k = (1920 / c.srcH) * z * (1 + 0.03 * f / dur); // лёгкий наезд внутри куска
  const w = c.srcW * k, h = c.srcH * k;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(c.src)} startFrom={Math.round((s - c.srcFrom) * FPS)}
        style={{ position: "absolute", width: w, height: h, maxWidth: "none", left: 540 - c.cx * k, top: Math.min(0, Math.max(1920 - h, 900 - 420 * k)) }} />
    </AbsoluteFill>
  );
};

const Captions: React.FC<{ c: TalkCfg }> = ({ c }) => {
  const t = useCurrentFrame() / FPS;
  const ch = c.chunks.map((ws) => ws.map(([s, w]) => ({ t: mapT(c, s), w }))).filter((ws) => ws[0].t >= 0);
  let cur = -1; ch.forEach((ws, i) => { if (ws[0].t <= t + 0.03) cur = i; });
  if (cur < 0) return null;
  const ws = ch[cur]; const pop = spring({ frame: (t - ws[0].t) * FPS, fps: FPS, config: { damping: 14, stiffness: 240 } });
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 1300, textAlign: "center", fontFamily: "Man", fontSize: 76, lineHeight: 1.15,
      color: "#fff", textShadow: "0 4px 18px rgba(0,0,0,.55), 0 2px 4px rgba(0,0,0,.6)", transform: `scale(${0.9 + 0.1 * pop})` }}>
      {ws.map(({ t: wt, w }, i) => {
        const hi = w.startsWith("*"); const said = wt <= t + 0.03;
        return <span key={i} style={{ color: hi && said ? LIME : "#fff", opacity: said ? 1 : 0.55 }}>{hi ? w.slice(1) : w}{i < ws.length - 1 ? " " : ""}</span>;
      })}
    </div>
  );
};

export const TalkClip: React.FC<{ cfg: TalkCfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame();
  const body = c.segs.reduce((a, [s, e]) => a + e - s, 0); const endF = Math.round(body * FPS);
  let at = 0;
  const q = c.question; const qOut = q ? Math.round(q.until * FPS) : 0;
  const qIn = spring({ frame: f - 4, fps: FPS, config: { damping: 15 } });
  const qGone = q ? interpolate(f, [qOut, qOut + 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  const nameIn = spring({ frame: f - qOut - 6, fps: FPS, config: { damping: 15 } });
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      {c.segs.map(([s, e], i) => {
        const from = Math.round(at * FPS); const dur = Math.round((e - s) * FPS); at += e - s;
        return <Sequence key={i} from={from} durationInFrames={dur} premountFor={30}><Speaker c={c} s={s} z={c.zoom[i] ?? 1} dur={dur} /></Sequence>;
      })}
      {/* затемнение сверху и снизу под текст */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(10,10,20,.72) 0%,rgba(10,10,20,0) 30%,rgba(10,10,20,0) 55%,rgba(10,10,20,.7) 100%)" }} />
      {/* хук */}
      <div style={{ position: "absolute", left: 64, right: 64, top: 150, fontFamily: "Unb", fontSize: 76, lineHeight: 1.08, color: "#fff", letterSpacing: "-0.02em" }}>
        {c.hook.map((l, i) => (
          <div key={i}><span style={i === c.hook.length - 1 ? { background: LIME, color: INK, padding: "0 14px", borderRadius: 12, boxDecorationBreak: "clone" } : {}}>{l}</span></div>
        ))}
      </div>
      {/* вопрос участницы */}
      {q && qGone < 1 && (
        <div style={{ position: "absolute", left: 64, right: 64, top: 420, background: "#fff", borderRadius: 30, padding: "28px 34px",
          boxShadow: "0 24px 60px rgba(0,0,0,.35)", opacity: Math.min(qIn, 1 - qGone), transform: `translateY(${(1 - qIn) * 40 - qGone * 30}px)` }}>
          <div style={{ fontFamily: "Man", fontSize: 30, color: BLUE, letterSpacing: ".02em" }}>{q.label}</div>
          <div style={{ fontFamily: "Man", fontSize: 44, lineHeight: 1.25, color: INK, marginTop: 10 }}>{q.text}</div>
        </div>
      )}
      {/* имя */}
      <div style={{ position: "absolute", left: 64, top: 1180, display: "flex", alignItems: "center", gap: 14, opacity: nameIn, transform: `translateX(${(1 - nameIn) * -30}px)` }}>
        <div style={{ background: "#fff", borderRadius: 999, padding: "12px 26px", fontFamily: "Man", fontSize: 36, color: INK }}>{c.who}</div>
        <div style={{ background: BLUE, borderRadius: 999, padding: "12px 24px", fontFamily: "Man", fontSize: 32, color: "#fff" }}>{c.role}</div>
      </div>
      <Sequence durationInFrames={endF}><Captions c={c} /></Sequence>
      <Img src={staticFile("logo.png")} style={{ position: "absolute", right: 64, top: 64, width: 56, borderRadius: 14 }} />
      <Sequence from={endF}>
        <AbsoluteFill style={{ background: "linear-gradient(170deg,#F7F3EE 0%,#F1E8F6 55%,#E6ECFB 100%)", alignItems: "center", justifyContent: "center",
          opacity: interpolate(f - endF, [0, 8], [0, 1], { extrapolateRight: "clamp" }) }}>
          <div style={{ textAlign: "center", padding: "0 80px" }}>
            {c.endLines.map((l, i) => (
              <div key={i} style={{ fontFamily: i === 0 ? "Unb" : "Man", fontSize: i === 0 ? 72 : 50, lineHeight: 1.2, color: i === 1 ? BLUE : INK, marginTop: i ? 26 : 0 }}>{l}</div>
            ))}
            <div style={{ display: "inline-block", marginTop: 50, background: LIME, borderRadius: 999, padding: "22px 44px", fontFamily: "Man", fontSize: 46, color: INK }}>Ссылка в шапке профиля</div>
          </div>
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
};
