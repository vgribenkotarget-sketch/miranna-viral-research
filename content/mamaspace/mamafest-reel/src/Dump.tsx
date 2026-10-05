import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, interpolate, Easing, useCurrentFrame } from "remotion";
import { Brand, C, Outro } from "./Reel";

// Cut to "Upside Down" (~106.9 BPM): one beat ≈ 16.84 frames at 30 fps.
const B = (30 * 60) / 106.9;
const BAR = 4 * B;
const AUDIO_OFFSET = 7; // first downbeat sits 0.23 s into the track
export const DUMP_TOTAL = Math.round(8 * BAR);

type Src = { v?: string; from?: number; p?: string };
const pool: Record<string, Src> = {
  wall: { v: "IMG_8384", from: 0.2 }, backdrop: { v: "IMG_8379", from: 0.5 }, photozone: { v: "IMG_8383", from: 0.4 },
  fair: { v: "IMG_8382", from: 2.4 }, fairWide: { v: "IMG_8382", from: 0.2 }, easel: { v: "IMG_8381", from: 0.2 },
  screenBaby: { v: "IMG_8386", from: 0.1 }, screenHall: { v: "IMG_8385", from: 3.0 },
  q1: { v: "IMG_8391", from: 1.0 }, nazaClose: { v: "IMG_8392", from: 5.0 }, nazaWide: { v: "IMG_8392", from: 0.3 },
  q2Stand: { v: "IMG_8393", from: 3.8 }, q2: { v: "IMG_8393", from: 0.4 }, slide: { v: "IMG_8396", from: 1.0 },
  cartoon: { v: "IMG_8397", from: 2.0 }, cartoonEnd: { v: "IMG_8397", from: 4.6 }, quoteV: { v: "IMG_8401", from: 0.2 },
  certStart: { v: "IMG_8408", from: 0.2 }, momBaby: { v: "IMG_8405", from: 9.4 }, momWalk: { v: "IMG_8405", from: 16.4 },
  certCrowd: { v: "IMG_8405", from: 26.0 }, certEnd: { v: "IMG_8405", from: 35.5 }, certWide: { v: "IMG_8405", from: 1.5 }, nazaMid: { v: "IMG_8392", from: 2.6 }, wallZoom: { v: "IMG_8384", from: 1.6 }, fairMid: { v: "IMG_8382", from: 1.0 },
  certPhoto: { p: "IMG_8406" }, certPhoto2: { p: "IMG_8407" }, quote: { p: "IMG_8398" }, festScreen: { p: "IMG_8388" },
};

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const pop = (f: number) => interpolate(f, [0, 6], [0.82, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.bezier(0.34, 1.56, 0.64, 1) });

// Media that fills its box; videos are muted and drift slightly.
const Media: React.FC<{ k: string; origin?: string }> = ({ k, origin = "50% 50%" }) => {
  const f = useCurrentFrame();
  const s = pool[k];
  const z = interpolate(f, [0, 60], [1.08, 1.0], { extrapolateRight: "clamp" });
  const st: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover", transform: `scale(${z})`, transformOrigin: origin };
  return s.v
    ? <OffthreadVideo src={staticFile(`clips/${s.v}.mp4`)} muted trimBefore={Math.round((s.from ?? 0) * 30)} style={st} />
    : <Img src={staticFile(`photos/${s.p}.jpg`)} style={st} />;
};

// A box whose content swaps on a list of frames (each item shown from its frame).
const Swap: React.FC<{ items: [number, string, string?][]; style: React.CSSProperties; radius?: number }> = ({ items, style, radius = 28 }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", overflow: "hidden", borderRadius: radius, background: "#111", ...style }}>
      {items.map(([at, k, o], i) => {
        const end = items[i + 1]?.[0] ?? 10000;
        if (f < at - 10 || f >= end) return null;
        return (
          <Sequence key={i} from={Math.round(at)} layout="none">
            <div style={{ position: "absolute", inset: 0, transform: `scale(${pop(f - at)})` }}><Media k={k} origin={o} /></div>
          </Sequence>
        );
      })}
    </div>
  );
};

// Polaroid that drops in with a spin.
const Polaroid: React.FC<{ k: string; at: number; x: number; y: number; w: number; rot: number; origin?: string }> = ({ k, at, x, y, w, rot, origin }) => {
  const f = useCurrentFrame() - at;
  if (f < 0) return null;
  const t = interpolate(f, [0, 10], [0, 1], { extrapolateRight: "clamp", easing: ease });
  const h = w * 1.18;
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, background: "#fff", padding: 16, paddingBottom: 56, borderRadius: 10,
      boxShadow: "0 24px 60px rgba(0,0,0,.28)", transform: `translateY(${(1 - t) * -260}px) rotate(${rot * t + (1 - t) * (rot - 18)}deg) scale(${0.9 + 0.1 * t})`, opacity: t }}>
      <div style={{ width: w - 32, height: h - 72, overflow: "hidden", borderRadius: 4, position: "relative" }}><Media k={k} origin={origin} /></div>
    </div>
  );
};

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#fff", opacity: interpolate(f, [0, 2, 6], [0, 0.7, 0], { extrapolateRight: "clamp" }) }} />;
};

const G = 24;   // gutter
const W = 1080, H = 1920;

const bars: React.ReactNode[] = [
  // 0 — hook: one framed shot, punch on every other beat
  <AbsoluteFill style={{ background: C.paper }}>
    <Swap style={{ left: G, top: 190, width: W - 2 * G, height: H - 190 - 120 }} items={[[0, "wall", "45% 40%"], [B * 2, "backdrop"], [B * 3, "photozone"]]} />
  </AbsoluteFill>,
  // 1 — two stacked
  <AbsoluteFill style={{ background: C.blue }}>
    <Swap style={{ left: G, top: 190, width: W - 2 * G, height: 800 }} items={[[0, "fair"], [B * 2, "screenBaby"]]} />
    <Swap style={{ left: G, top: 190 + 800 + G, width: W - 2 * G, height: 800 }} items={[[0, "easel"], [B * 2, "festScreen", "50% 40%"]]} />
  </AbsoluteFill>,
  // 2 — 2x2 grid, one tile per beat
  <AbsoluteFill style={{ background: C.paper }}>
    {(["q1", "nazaClose", "cartoon", "slide"] as const).map((k, i) => (
      <Sequence key={k} from={Math.round(i * B)} layout="none">
        <Swap style={{ left: G + (i % 2) * ((W - 3 * G) / 2 + G), top: 190 + Math.floor(i / 2) * (790 + G), width: (W - 3 * G) / 2, height: 790 }} items={[[0, k, "75% 40%"]]} />
      </Sequence>
    ))}
  </AbsoluteFill>,
  // 3 — polaroids drop onto blue
  <AbsoluteFill style={{ background: C.blue }}>
    <Polaroid k="certPhoto2" at={0} x={70} y={260} w={560} rot={-7} origin="60% 40%" />
    <Polaroid k="q2Stand" at={B} x={470} y={420} w={520} rot={6} origin="60% 60%" />
    <Polaroid k="quote" at={B * 2} x={110} y={860} w={560} rot={4} origin="30% 45%" />
    <Polaroid k="momBaby" at={B * 3} x={450} y={1040} w={540} rot={-5} origin="75% 80%" />
  </AbsoluteFill>,
  // 4 — full bleed, cut every half beat
  <AbsoluteFill style={{ background: "#000" }}>
    <Swap radius={0} style={{ inset: 0 }} items={([["fairMid"], ["nazaWide"], ["q2", "95% 45%"], ["certCrowd"], ["quoteV", "35% 45%"], ["fairWide"], ["cartoonEnd"], ["certStart"]] as [string, string?][]).map(([k, o], n) => [n * B / 2, k, o] as [number, string, string?])} />
  </AbsoluteFill>,
  // 5 — triptych
  <AbsoluteFill style={{ background: C.paper }}>
    {[0, 1, 2].map((i) => (
      <Swap key={i} style={{ left: G + i * ((W - 4 * G) / 3 + G), top: 190, width: (W - 4 * G) / 3, height: H - 190 - 120 }}
        items={[[0, ["wallZoom", "momWalk", "nazaMid"][i], ["85% 20%", "60% 65%", "60% 45%"][i]]]} />
    ))}
  </AbsoluteFill>,
  // 6 — the certificate moment, full frame
  <AbsoluteFill style={{ background: C.blue }}>
    <Swap style={{ left: G, top: 190, width: W - 2 * G, height: H - 190 - 120 }} items={[[0, "certPhoto", "62% 40%"]]} />
  </AbsoluteFill>,
  // 7 — thank-you card
  <Outro />,
];

export const Dump: React.FC = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Audio src={staticFile("upside.wav")} trimBefore={AUDIO_OFFSET}
      volume={(f) => interpolate(f, [0, 4, DUMP_TOTAL - 24, DUMP_TOTAL], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
    {bars.map((node, i) => (
      <React.Fragment key={i}>
        <Sequence from={Math.round(i * BAR)} durationInFrames={Math.round((i + 1) * BAR) - Math.round(i * BAR)} premountFor={20}>
          <AbsoluteFill>{node}{i < 7 && <Brand dark={[0, 2, 5].includes(i)} />}</AbsoluteFill>
        </Sequence>
        {i > 0 && <Sequence from={Math.round(i * BAR)} durationInFrames={6}><Flash /></Sequence>}
      </React.Fragment>
    ))}
  </AbsoluteFill>
);
