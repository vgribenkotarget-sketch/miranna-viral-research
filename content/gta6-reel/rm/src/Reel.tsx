// Рилс «Эволюция героинь GTA» (20.11.2026). 1080x1920, 30 к/с. Все анимации — от useCurrentFrame().
// Источники в public/ (не в git): трейлеры, обложки, кадры героев, видео Веры (Higgsfield Kling 3.0, job fa374de7).
import React from "react";
import { AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, spring, Easing } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });

const PINK = "#FF4FA3", ORANGE = "#FF9A3C", CYAN = "#3EE0FF", INK = "#120A1E";
const YEARS = ["1997", "2000", "2001", "2013", "2026"];

// ---------- общие элементы ----------
const Bg: React.FC = () => {
  const f = useCurrentFrame();
  const sun = 980 + Math.sin(f / 40) * 20;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${INK} 0%, #2B0F45 55%, #4A1550 100%)` }}>
      <div style={{ position: "absolute", left: 540 - 520, top: sun, width: 1040, height: 1040, borderRadius: "50%",
        background: `radial-gradient(circle, ${ORANGE}55 0%, ${PINK}33 40%, transparent 70%)` }} />
      {Array.from({ length: 14 }).map((_, i) => {
        const y = 1500 + ((i * 34 + f * 2) % 476);
        return <div key={i} style={{ position: "absolute", left: 0, right: 0, top: y, height: 2, background: `${PINK}${y > 1700 ? "55" : "30"}` }} />;
      })}
    </AbsoluteFill>
  );
};

const pop = (f: number, fps: number, delay = 0) => spring({ frame: f - delay, fps, config: { damping: 14, stiffness: 160 } });

const Timeline: React.FC<{ active: number; prev: number }> = ({ active, prev }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, 18], [prev, active], { extrapolateRight: "clamp", easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const x0 = 120, x1 = 960, step = (x1 - x0) / (YEARS.length - 1);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 130, height: 120 }}>
      <div style={{ position: "absolute", left: x0, width: x1 - x0, top: 28, height: 6, borderRadius: 3, background: "#ffffff30" }} />
      <div style={{ position: "absolute", left: x0, width: p * step, top: 28, height: 6, borderRadius: 3, background: `linear-gradient(90deg, ${CYAN}, ${PINK})` }} />
      {YEARS.map((y, i) => {
        const on = i <= p + 0.01, cur = i === active;
        const s = cur ? 1 + 0.25 * pop(f, 30, 8) : 1;
        return (
          <div key={y} style={{ position: "absolute", left: x0 + i * step - 60, width: 120, top: 0, textAlign: "center" }}>
            <div style={{ margin: "0 auto", width: 34, height: 34, borderRadius: 17, transform: `scale(${s})`, marginTop: 14,
              background: on ? (cur ? PINK : "#fff") : "#ffffff40", boxShadow: cur ? `0 0 24px ${PINK}` : "none" }} />
            <div style={{ fontFamily: "Man", fontSize: 30, color: cur ? "#fff" : "#ffffff80", marginTop: 12 }}>{y}</div>
          </div>
        );
      })}
    </div>
  );
};

const Stars: React.FC<{ n: number }> = ({ n }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", right: 70, top: 290, display: "flex", gap: 8 }}>
      {Array.from({ length: 5 }).map((_, i) => (
        <Img key={i} src={staticFile("star_3d.png")} style={{ width: 52, opacity: i < n ? 1 : 0.18,
          transform: `scale(${i === n - 1 ? 0.6 + 0.4 * pop(f, 30, 10) : 1})` }} />
      ))}
    </div>
  );
};

const Year: React.FC<{ from: number; to: number | string }> = ({ from, to }) => {
  const f = useCurrentFrame();
  const label = typeof to === "string" ? to : String(Math.round(interpolate(f, [0, 20], [from, to], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) })));
  return (
    <div style={{ position: "absolute", left: 80, top: 270, fontFamily: "Unb", fontSize: label.length > 4 ? 120 : 170, lineHeight: 1,
      color: "#fff", textShadow: `0 0 40px ${PINK}aa, 6px 6px 0 ${PINK}` }}>{label}</div>
  );
};

const Card: React.FC<{ children: React.ReactNode; top: number; w: number; h: number; rot?: number; delay?: number }> = ({ children, top, w, h, rot = -2, delay = 0 }) => {
  const f = useCurrentFrame(); const s = pop(f, 30, delay);
  return (
    <div style={{ position: "absolute", left: (1080 - w) / 2, top, width: w, height: h, borderRadius: 34, overflow: "hidden",
      border: "6px solid #fff", boxShadow: `0 30px 80px #0009, 0 0 60px ${PINK}55`,
      transform: `rotate(${rot}deg) scale(${0.85 + 0.15 * s})`, opacity: Math.min(1, s * 1.5) }}>{children}</div>
  );
};

const Chip: React.FC<{ text: string; ok?: boolean | null; icon?: string; delay: number; x?: number; y: number; color?: string }> = ({ text, ok = null, icon, delay, x, y, color }) => {
  const f = useCurrentFrame(); const s = pop(f, 30, delay);
  const ic = icon ?? (ok === true ? "check_mark_button_3d.png" : ok === false ? "cross_mark_3d.png" : undefined);
  return (
    <div style={{ position: "absolute", left: x ?? 0, right: x === undefined ? 0 : undefined, top: y, display: "flex", justifyContent: "center", opacity: Math.min(1, s * 2) }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16, padding: "18px 30px", borderRadius: 999, background: color ?? "#fff",
        fontFamily: "Man", fontSize: 46, color: INK, transform: `translateY(${(1 - s) * 40}px)`, boxShadow: "0 12px 30px #0006" }}>
        {ic && <Img src={staticFile(ic)} style={{ width: 54 }} />}{text}
      </div>
    </div>
  );
};

const Clip: React.FC<{ src: string; at: number; pos?: string; zoom?: number }> = ({ src, at, pos = "50% 50%", zoom = 1.18 }) => {
  const f = useCurrentFrame();
  // трейлеры с кинорамкой — увеличиваем сильнее, чтобы убрать чёрные полосы
  const z = src.startsWith("gta6-") ? zoom * 1.2 : zoom;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(src)} startFrom={Math.round(at * 30)} muted
        style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, transform: `scale(${z + f * 0.002})` }} />
    </AbsoluteFill>
  );
};

// ---------- сцены ----------
const SVera: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <OffthreadVideo src={staticFile("vera.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      <Img src={staticFile("face_screaming_in_fear_3d.png")} style={{ position: "absolute", right: 70, top: 260, width: 170,
        transform: `rotate(${12 + Math.sin(f / 5) * 6}deg) scale(${pop(f, 30, 20)})` }} />
    </AbsoluteFill>
  );
};

const LUCIA: [string, number, string][] = [
  ["gta6-launch.mp4", 25.6, "28% 50%"], ["gta6-trailer2.mp4", 64.6, "40% 50%"], ["lucia-gym.mp4", 181, "55% 50%"],
  ["lucia-gym.mp4", 329.5, "22% 50%"], ["gta6-trailer2.mp4", 79.6, "30% 50%"], ["lucia-gym.mp4", 511.5, "36% 50%"],
];
const SLucia: React.FC = () => {
  const f = useCurrentFrame(); const per = 40;
  return (
    <AbsoluteFill>
      <Bg />
      <Chip text="GTA VI · Лусия" icon="video_game_3d.png" delay={0} y={150} color={PINK} />
      <Card top={300} w={900} h={1160} rot={-1.5}>
        {LUCIA.map(([s, at, pos], i) => (
          <Sequence key={i} from={i * per} durationInFrames={per} premountFor={30}>
            <Clip src={s} at={at} pos={pos} />
          </Sequence>
        ))}
      </Card>
      <Chip text="Тело меняется от тренировок и еды" icon="flexed_biceps_3d_default.png" delay={45} y={1540} />
      <Img src={staticFile("joystick_3d.png")} style={{ position: "absolute", left: 40, top: 1380, width: 170, transform: `rotate(${-14 + Math.sin(f / 9) * 5}deg)` }} />
    </AbsoluteFill>
  );
};

const Face: React.FC<{ src: string; size: number; delay: number; label?: string }> = ({ src, size, delay, label }) => {
  const f = useCurrentFrame(); const s = pop(f, 30, delay);
  return (
    <div style={{ textAlign: "center", transform: `scale(${s})` }}>
      <Img src={staticFile(src)} style={{ width: size, height: size, borderRadius: 24, objectFit: "cover", border: "5px solid #fff", boxShadow: "0 14px 34px #0008" }} />
      {label && <div style={{ fontFamily: "Man", fontSize: 32, color: "#fff", marginTop: 8 }}>{label}</div>}
    </div>
  );
};

const S1997: React.FC = () => (
  <AbsoluteFill>
    <Bg /><Timeline active={0} prev={0} /><Stars n={1} /><Year from={1997} to={1997} />
    <Card top={480} w={900} h={506}><Img src={staticFile("gta1-1997.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></Card>
    <Sequence from={45} layout="none">
      <div style={{ position: "absolute", left: 0, right: 0, top: 1050, display: "flex", justifyContent: "center", gap: 22 }}>
        {[["divine", "Divine"], ["katie", "Katie"], ["mikki", "Mikki"], ["ulrika", "Ulrika"]].map(([n, l], i) => (
          <div key={n} style={{ textAlign: "center" }}>
            <ImgCard src={`w1997-${n}.png`} delay={i * 6} />
          </div>
        ))}
      </div>
    </Sequence>
    <Chip text="Голос" ok={false} delay={110} x={110} y={1490} />
    <Chip text="История" ok={false} delay={122} x={560} y={1490} />
  </AbsoluteFill>
);
const ImgCard: React.FC<{ src: string; delay: number }> = ({ src, delay }) => {
  const f = useCurrentFrame(); const s = pop(f, 30, delay);
  return <Img src={staticFile(src)} style={{ width: 210, height: 354, objectFit: "cover", borderRadius: 18, border: "4px solid #fff",
    transform: `translateY(${(1 - s) * 80}px) rotate(${(delay % 12) - 3}deg)`, opacity: Math.min(1, s * 2), boxShadow: "0 14px 34px #0008" }} />;
};

const S2000: React.FC = () => (
  <AbsoluteFill>
    <Bg /><Timeline active={1} prev={0} /><Stars n={2} /><Year from={1997} to={2000} />
    <Card top={470} w={640} h={960} rot={2}><Img src={staticFile("gta2-1999.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></Card>
    <Chip text="Последние героини" icon="female_sign_3d.png" delay={20} y={1480} />
    <Chip text="Дальше — пауза 26 лет" icon="cross_mark_3d.png" delay={45} y={1600} color={ORANGE} />
  </AbsoluteFill>
);

const S3D: React.FC = () => (
  <AbsoluteFill>
    <Bg /><Timeline active={2} prev={1} /><Stars n={3} /><Year from={2000} to={"2001–2008"} />
    <Card top={460} w={760} h={760}><Img src={staticFile("gta3-2001.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></Card>
    <Sequence from={40} layout="none">
      <div style={{ position: "absolute", left: 0, right: 0, top: 1270, display: "flex", justifyContent: "center", gap: 18 }}>
        {["claude", "tommy", "cj", "niko"].map((n, i) => <Face key={n} src={`m-${n}.png`} size={200} delay={i * 6} />)}
      </div>
    </Sequence>
    <Chip text="Главная роль" ok={false} delay={100} y={1560} />
  </AbsoluteFill>
);

const S2013: React.FC = () => (
  <AbsoluteFill>
    <Bg /><Timeline active={3} prev={2} /><Stars n={4} /><Year from={2001} to={2013} />
    <Card top={470} w={940} h={529} rot={-2}><Img src={staticFile("gta5-2013.webp")} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></Card>
    <Sequence from={30} layout="none">
      <div style={{ position: "absolute", left: 0, right: 0, top: 1080, display: "flex", justifyContent: "center", gap: 24 }}>
        {[["franklin", "Франклин"], ["michael", "Майкл"], ["trevor", "Тревор"]].map(([n, l], i) => <Face key={n} src={`m-${n}.png`} size={250} delay={i * 6} label={l} />)}
      </div>
    </Sequence>
    <Chip text="Главных героев: 3 · девушек: 0" delay={80} y={1480} color={ORANGE} />
  </AbsoluteFill>
);

const S2026: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg /><Timeline active={4} prev={3} /><Stars n={5} /><Year from={2013} to={2026} />
      <Sequence durationInFrames={60} layout="none">
        <Card top={450} w={720} h={1080} rot={1.5}><Img src={staticFile("gta6-2026.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></Card>
      </Sequence>
      <Sequence from={60} layout="none">
        <Card top={450} w={820} h={1000} rot={-1.5}>
          <Sequence durationInFrames={45} premountFor={30}><Clip src="lucia-gym.mp4" at={182} pos="55% 50%" /></Sequence>
          <Sequence from={45} premountFor={30}><Clip src="lucia-gym.mp4" at={512} pos="36% 50%" /></Sequence>
        </Card>
      </Sequence>
      <Chip text="Главная роль" ok delay={70} x={90} y={1500} />
      <Chip text="Голос" ok delay={80} x={590} y={1500} />
      <Chip text="История" ok delay={90} x={90} y={1620} />
      <Chip text="Штанга" icon="woman_lifting_weights_3d_default.png" delay={100} x={560} y={1620} color={PINK} />
      <Img src={staticFile("flexed_biceps_3d_default.png")} style={{ position: "absolute", right: 30, top: 1320, width: 190,
        transform: `rotate(${10 + Math.sin(f / 7) * 8}deg) scale(${pop(f, 30, 110)})` }} />
    </AbsoluteFill>
  );
};

// ---------- склейка ----------
export const SCENES: [React.FC, number][] = [
  [SVera, 140], [SLucia, 240], [S1997, 165], [S2000, 105], [S3D, 150], [S2013, 135], [S2026, 220],
];
export const TOTAL = SCENES.reduce((a, [, d]) => a + d, 0);

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#fff", opacity: interpolate(f, [0, 6], [0.7, 0], { extrapolateRight: "clamp" }) }} />;
};

export const Reel: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ background: INK }}>
      {SCENES.map(([C, d], i) => {
        const from = at; at += d;
        return (
          <Sequence key={i} from={from} durationInFrames={d} premountFor={30}>
            <C />{i > 0 && <Flash />}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
