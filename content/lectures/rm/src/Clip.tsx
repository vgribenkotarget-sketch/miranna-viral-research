// Шаблон рилса-нарезки из записи лекции (20.11.2026). 1080x1920, 30 к/с.
// Сверху — хук, в центре — слайд из записи, кружок со спикером, ниже — субтитры по фразам, в конце — плашка про запись.
// Источник — запись Zoom 1760x900: слайд ~ (0,40)-(1440,850), плитка спикера ~ (1440,0)-(1760,180).
import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, spring, Img } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });
const INK = "#14151C", BLUE = "#3D6AE8", LIME = "#D4FF3A";
const FPS = 30;

export type Cap = [number, string]; // [секунда в исходнике, текст фразы]
export type ClipCfg = {
  src: string; srcFrom: number; hook: string[]; who: string; role: string;
  segs: [number, number][]; // куски исходника [начало, конец] в секундах
  caps: Cap[]; endLines: string[];
  slide?: [number, number, number, number]; tile?: [number, number, number, number]; srcW?: number; srcH?: number;
};
const END = 3.2;
export const clipFrames = (c: ClipCfg) => Math.round((c.segs.reduce((a, [s, e]) => a + e - s, 0) + END) * FPS);

// исходное время → время ролика
const mapT = (c: ClipCfg, t: number) => {
  let acc = 0;
  for (const [s, e] of c.segs) { if (t >= s && t <= e) return acc + (t - s); acc += e - s; }
  return -1;
};

// кадрирование области исходного видео в блок заданного размера
const Crop: React.FC<{ c: ClipCfg; box: [number, number, number, number]; w: number; h: number; from: number; muted: boolean }> = ({ c, box, w, h, from, muted }) => {
  const [x0, y0, x1, y1] = box; const sx = w / (x1 - x0), sy = h / (y1 - y0); const s = Math.max(sx, sy);
  return (
    <div style={{ width: w, height: h, overflow: "hidden", position: "relative" }}>
      <OffthreadVideo src={staticFile(c.src)} startFrom={Math.round((from - c.srcFrom) * FPS)} muted={muted}
        style={{ position: "absolute", left: -x0 * s, top: -y0 * s, width: (c.srcW ?? 1760) * s, height: (c.srcH ?? 900) * s, maxWidth: "none" }} />
    </div>
  );
};

const Captions: React.FC<{ c: ClipCfg }> = ({ c }) => {
  const f = useCurrentFrame(); const t = f / FPS;
  const items = c.caps.map(([s, txt]) => ({ t: mapT(c, s), txt })).filter((x) => x.t >= 0);
  let cur = -1; items.forEach((x, i) => { if (x.t <= t + 0.02) cur = i; });
  if (cur < 0) return null;
  const it = items[cur]; const local = (t - it.t) * FPS;
  const s = spring({ frame: local, fps: FPS, config: { damping: 16, stiffness: 220 } });
  return (
    <div style={{ position: "absolute", left: 70, right: 70, top: 1370, display: "flex", justifyContent: "center" }}>
      <div style={{ fontFamily: "Man", fontSize: 62, lineHeight: 1.2, color: INK, textAlign: "center", background: "#fff",
        padding: "18px 30px", borderRadius: 26, boxShadow: "0 16px 40px rgba(20,21,28,.12)", transform: `scale(${0.92 + 0.08 * s})`, opacity: Math.min(1, s * 2) }}>
        {it.txt}
      </div>
    </div>
  );
};

export const LectureClip: React.FC<{ cfg: ClipCfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame();
  const body = c.segs.reduce((a, [s, e]) => a + e - s, 0);
  let at = 0;
  const slide = c.slide ?? [0, 40, 1440, 850], tile = c.tile ?? [1450, 6, 1750, 176];
  const endF = Math.round(body * FPS);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(170deg,#F7F3EE 0%,#F1E8F6 55%,#E6ECFB 100%)" }}>
      {/* хук */}
      <div style={{ position: "absolute", left: 70, right: 70, top: 190, fontFamily: "Unb", fontSize: 72, lineHeight: 1.08, color: INK, letterSpacing: "-0.02em" }}>
        {c.hook.map((l, i) => <div key={i} style={{ color: i === c.hook.length - 1 ? BLUE : INK }}>{l}</div>)}
      </div>
      {/* слайд + спикер */}
      {c.segs.map(([s, e], i) => {
        const from = Math.round(at * FPS); const dur = Math.round((e - s) * FPS); at += e - s;
        return (
          <Sequence key={i} from={from} durationInFrames={dur} premountFor={30}>
            <div style={{ position: "absolute", left: 40, top: 540, borderRadius: 28, overflow: "hidden", border: "5px solid #fff", boxShadow: "0 24px 60px rgba(20,21,28,.18)" }}>
              <Crop c={c} box={slide} w={1000} h={562} from={s} muted />
            </div>
            <div style={{ position: "absolute", left: 60, top: 1000, width: 250, height: 250, borderRadius: "50%", overflow: "hidden", border: "7px solid #fff", boxShadow: "0 18px 40px rgba(20,21,28,.25)" }}>
              <div style={{ marginLeft: -97 }}><Crop c={c} box={tile} w={444} h={250} from={s} muted={false} /></div>
            </div>
          </Sequence>
        );
      })}
      <div style={{ position: "absolute", left: 330, top: 1130 }}>
        <div style={{ fontFamily: "Man", fontSize: 44, color: INK }}>{c.who}</div>
        <div style={{ fontFamily: "Man", fontSize: 34, color: BLUE, marginTop: 4 }}>{c.role}</div>
      </div>
      <Sequence durationInFrames={endF}><Captions c={c} /></Sequence>
      <Img src={staticFile("logo.png")} style={{ position: "absolute", right: 70, top: 70, width: 56, borderRadius: 14 }} />
      {/* финальная плашка */}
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
