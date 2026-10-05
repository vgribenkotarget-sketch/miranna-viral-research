import React from "react";
import {
  AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile,
  interpolate, Easing, useCurrentFrame,
} from "remotion";
import { loadFont } from "@remotion/fonts";

const C = { ink: "#14151C", blue: "#3D6AE8", lime: "#D4FF3A", pink: "#FDB8F6", paper: "#F7F6F3", pale: "#D6E2FC" };
const F = "Golos";
const U = "Unbounded";
for (const w of [500, 600, 700, 800]) {
  for (const s of ["cyrillic", "latin"]) loadFont({ family: F, url: staticFile(`fonts/GolosText-${w}-${s}.woff2`), weight: String(w) });
}
for (const s of ["cyrillic", "latin"]) loadFont({ family: U, url: staticFile(`fonts/Unbounded-800-${s}.woff2`), weight: "800" });

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const io = (f: number, a: number[], b: number[]) =>
  interpolate(f, a, b, { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });

/* ---------- building blocks ---------- */

// A video shot: trimmed source, punch-in at the start and a slow drift, muted.
const Shot: React.FC<{ src: string; from: number; dur: number; zoom?: [number, number]; origin?: string }> = ({ src, from, dur, zoom = [1.12, 1.0], origin = "50% 50%" }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <OffthreadVideo
        src={staticFile(`clips/${src}.mp4`)} muted trimBefore={Math.round(from * 30)}
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${s})`, transformOrigin: origin }}
      />
    </AbsoluteFill>
  );
};

// A still photo with Ken Burns.
const Still: React.FC<{ src: string; dur: number; zoom: [number, number]; origin: string }> = ({ src, dur, zoom, origin }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], zoom, { extrapolateRight: "clamp", easing: Easing.bezier(0.45, 0, 0.55, 1) });
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <Img src={staticFile(`photos/${src}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${s})`, transformOrigin: origin }} />
    </AbsoluteFill>
  );
};

const Shade: React.FC<{ top?: boolean; bottom?: boolean }> = ({ top, bottom = true }) => (
  <AbsoluteFill style={{
    background: [
      bottom ? "linear-gradient(0deg, rgba(10,10,20,.78) 0%, rgba(10,10,20,0) 42%)" : "",
      top ? "linear-gradient(180deg, rgba(10,10,20,.7) 0%, rgba(10,10,20,0) 30%)" : "",
    ].filter(Boolean).join(","),
  }} />
);

// Kicker pill + big caption, rises in.
const Caption: React.FC<{ kicker?: string; text: string; accent?: string; y?: number; delay?: number }> = ({ kicker, text, accent, y = 250, delay = 4 }) => {
  const f = useCurrentFrame() - delay;
  const o = io(f, [0, 10], [0, 1]);
  const ty = io(f, [0, 14], [40, 0]);
  return (
    <div style={{ position: "absolute", left: 80, right: 80, bottom: y, opacity: o, transform: `translateY(${ty}px)` }}>
      {kicker && (
        <div style={{ display: "inline-block", fontFamily: F, fontWeight: 700, fontSize: 34, color: C.ink, background: C.lime, padding: "10px 24px", borderRadius: 999, marginBottom: 22 }}>{kicker}</div>
      )}
      <div style={{ fontFamily: F, fontWeight: 800, fontSize: 84, lineHeight: 1.02, letterSpacing: "-0.03em", color: "#fff", textShadow: "0 4px 30px rgba(0,0,0,.35)" }}>
        {text}{accent && <><br /><span style={{ color: C.lime }}>{accent}</span></>}
      </div>
    </div>
  );
};

const Brand: React.FC<{ dark?: boolean }> = ({ dark }) => (
  <div style={{ position: "absolute", top: 100, left: 80, display: "flex", alignItems: "center", gap: 18 }}>
    <Img src={staticFile("logo.png")} style={{ width: 64, height: 64, borderRadius: 16 }} />
    <span style={{ fontFamily: F, fontWeight: 700, fontSize: 32, letterSpacing: "0.18em", color: dark ? C.ink : "#fff" }}>MIRANNA × MAMA FEST</span>
  </div>
);

// White flash used on section changes.
const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#fff", opacity: interpolate(f, [0, 2, 7], [0, 0.85, 0], { extrapolateRight: "clamp" }) }} />;
};

/* ---------- scenes ---------- */

const Opening: React.FC = () => {
  const f = useCurrentFrame();
  const w1 = io(f, [6, 22], [0, 1]);
  const w2 = io(f, [14, 30], [0, 1]);
  return (
    <AbsoluteFill>
      <Shot src="IMG_8379" from={0} dur={80} zoom={[1.18, 1.04]} />
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(20,10,30,.75) 0%, rgba(20,10,30,0) 55%)" }} />
      <Brand />
      <div style={{ position: "absolute", left: 80, right: 80, bottom: 260 }}>
        <div style={{ opacity: w1, transform: `translateY(${(1 - w1) * 40}px)`, fontFamily: F, fontWeight: 700, fontSize: 38, color: C.lime, marginBottom: 18 }}>4 октября · Бишкек</div>
        <div style={{ opacity: w2, transform: `translateY(${(1 - w2) * 50}px)`, fontFamily: U, fontWeight: 800, fontSize: 112, lineHeight: 0.98, letterSpacing: "-0.03em", color: "#fff" }}>
          Mama Fest<br /><span style={{ color: C.pink }}>Осень 2026</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Fast montage of short shots with one caption over all of them.
const Montage: React.FC<{ shots: { src: string; from: number; dur: number; origin?: string }[]; kicker: string; text: string; accent?: string }> = ({ shots, kicker, text, accent }) => {
  let at = 0;
  return (
    <AbsoluteFill>
      {shots.map((s, i) => {
        const el = (
          <Sequence key={i} from={at} durationInFrames={s.dur} premountFor={15}>
            <Shot src={s.src} from={s.from} dur={s.dur} origin={s.origin} />
          </Sequence>
        );
        at += s.dur;
        return el;
      })}
      <Shade top />
      <Brand />
      <Caption kicker={kicker} text={text} accent={accent} />
    </AbsoluteFill>
  );
};

const Partner: React.FC = () => {
  const f = useCurrentFrame();
  const sc = io(f, [0, 16], [0.6, 1]);
  const o = io(f, [0, 10], [0, 1]);
  const t = io(f, [10, 26], [0, 1]);
  const bar = io(f, [18, 40], [0, 1]);
  return (
    <AbsoluteFill style={{ background: C.blue, alignItems: "center", justifyContent: "center" }}>
      <div style={{ position: "absolute", width: 900, height: 900, borderRadius: 300, background: "rgba(255,255,255,.07)", transform: `rotate(${12 + f * 0.3}deg)` }} />
      <div style={{ textAlign: "center", opacity: o }}>
        <Img src={staticFile("logo.png")} style={{ width: 220, height: 220, borderRadius: 54, transform: `scale(${sc})` }} />
        <div style={{ opacity: t, transform: `translateY(${(1 - t) * 30}px)`, marginTop: 56, fontFamily: U, fontWeight: 800, fontSize: 104, color: "#fff", letterSpacing: "-0.03em" }}>Miranna</div>
        <div style={{ opacity: t, marginTop: 18, fontFamily: F, fontWeight: 700, fontSize: 52, color: C.lime }}>партнёр Mama Fest</div>
        <div style={{ margin: "40px auto 0", height: 8, width: 360 * bar, background: C.lime, borderRadius: 8 }} />
      </div>
    </AbsoluteFill>
  );
};

const StillScene: React.FC<{ src: string; dur: number; zoom: [number, number]; origin: string; kicker: string; text: string; accent?: string }> = (p) => (
  <AbsoluteFill>
    <Still src={p.src} dur={p.dur} zoom={p.zoom} origin={p.origin} />
    <Shade top />
    <Brand />
    <Caption kicker={p.kicker} text={p.text} accent={p.accent} />
  </AbsoluteFill>
);

const ShotScene: React.FC<{ src: string; from: number; dur: number; origin?: string; zoom?: [number, number]; kicker: string; text: string; accent?: string }> = (p) => (
  <AbsoluteFill>
    <Shot src={p.src} from={p.from} dur={p.dur} origin={p.origin} zoom={p.zoom} />
    <Shade top />
    <Brand />
    <Caption kicker={p.kicker} text={p.text} accent={p.accent} />
  </AbsoluteFill>
);

const Outro: React.FC = () => {
  const f = useCurrentFrame();
  const a = io(f, [0, 16], [0, 1]);
  const b = io(f, [12, 30], [0, 1]);
  const c = io(f, [26, 44], [0, 1]);
  return (
    <AbsoluteFill style={{ background: C.paper }}>
      <div style={{ position: "absolute", right: -120, top: 220, width: 520, height: 520, borderRadius: 140, background: C.blue, transform: `rotate(${14 - f * 0.15}deg)` }} />
      <div style={{ position: "absolute", right: 300, top: 640, width: 150, height: 150, borderRadius: 40, background: C.lime, transform: `rotate(${-10 + f * 0.2}deg)` }} />
      <div style={{ position: "absolute", right: 120, top: 150, width: 110, height: 110, borderRadius: 30, background: C.pink }} />
      <Brand dark />
      <div style={{ position: "absolute", left: 80, right: 80, bottom: 300 }}>
        <div style={{ opacity: a, transform: `translateY(${(1 - a) * 40}px)`, fontFamily: U, fontWeight: 800, fontSize: 96, lineHeight: 1, letterSpacing: "-0.03em", color: C.ink }}>
          Спасибо,<br /><span style={{ color: C.blue }}>Mama Space!</span>
        </div>
        <div style={{ opacity: b, transform: `translateY(${(1 - b) * 30}px)`, marginTop: 40, fontFamily: F, fontWeight: 600, fontSize: 46, lineHeight: 1.3, color: "#2A2C38" }}>
          Miranna — приложение о женском здоровье: саммари книг и сертифицированные коучи
        </div>
        <div style={{ opacity: c, marginTop: 44, display: "inline-block", fontFamily: F, fontWeight: 700, fontSize: 36, color: "#fff", background: C.blue, padding: "18px 34px", borderRadius: 999 }}>
          До встречи на следующем Mama Fest
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- timeline (30 fps) ---------- */

const T: [number, React.ReactNode, boolean?][] = [
  [80, <Opening />],
  [75, <ShotScene src="IMG_8386" from={0} dur={75} zoom={[1.15, 1.02]} kicker="Технопарк" text="Полный зал." accent="Все билеты проданы" />, true],
  [120, <Montage kicker="Атмосфера" text="Мамы, малыши" accent="и партнёры" shots={[
    { src: "IMG_8382", from: 2.0, dur: 34 },
    { src: "IMG_8383", from: 0.4, dur: 30 },
    { src: "IMG_8384", from: 0.2, dur: 26 },
    { src: "IMG_8381", from: 0.0, dur: 30 },
  ]} />, true],
  [114, <Montage kicker="На сцене" text="Эксперты" accent="о материнстве" shots={[
    { src: "IMG_8392", from: 4.6, dur: 40 },
    { src: "IMG_8391", from: 1.0, dur: 36 },
    { src: "IMG_8397", from: 2.0, dur: 38 },
  ]} />, true],
  [66, <Partner />, true],
  [120, <StillScene src="IMG_8406" dur={120} zoom={[1.0, 1.45]} origin="62% 36%" kicker="Подарок от Miranna" text="3 бесплатные сессии" accent="с коучем" />, true],
  [90, <ShotScene src="IMG_8405" from={16.4} dur={90} zoom={[1.1, 1.22]} origin="50% 60%" kicker="Розыгрыш" text="Разыгрываем сертификаты" accent="среди мам" />],
  [90, <ShotScene src="IMG_8405" from={5.4} dur={90} zoom={[1.08, 1.2]} origin="62% 75%" kicker="Для всех участниц" text="−40% на сессию" accent="с любым коучем" />],
  [90, <AbsoluteFill><Still src="IMG_8398" dur={90} zoom={[1.0, 1.2]} origin="45% 40%" /><Shade top bottom={false} /><Brand /></AbsoluteFill>, true],
  [120, <Outro />, true],
];

export const TOTAL = T.reduce((s, [d]) => s + d, 0);

export const Reel: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {T.map(([d, node, flash], i) => {
        const el = (
          <React.Fragment key={i}>
            <Sequence from={at} durationInFrames={d} premountFor={20}>{node}</Sequence>
            {flash && <Sequence from={at} durationInFrames={8}><Flash /></Sequence>}
          </React.Fragment>
        );
        at += d;
        return el;
      })}
    </AbsoluteFill>
  );
};
