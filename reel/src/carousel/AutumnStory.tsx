import React from "react";
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from "remotion";
import {
  ACCENT,
  B,
  DOODLE,
  HAND,
  LOOP_FROM,
  P,
  PhotoLeaf,
  RoughDefs,
  Star,
  WALK_FRAMES,
  WALK_H,
  WALK_SPEED,
  WALK_W,
  nb,
} from "./Autumn";

/*
 * Stories for «Осенняя прогулка по маминым фразам» in the carousel's style:
 * two "where did mum get this" slides (sourced facts only) and a slide left
 * open for Instagram's question sticker. 1080×1920; text stays inside the
 * story safe zone (250 px top, ~320 px bottom).
 */

export const STORY_W = 1080;
export const STORY_H = 1920;
export const STORY_FRAMES = 240;
const FLOOR = 1600;
const SIDE = 84;

/** The carousel walker at another height, with speed and outline scaled to match. */
const Walker: React.FC<{ h: number; delay: number }> = ({ h, delay }) => {
  const frame = useCurrentFrame() - delay;
  if (frame < 0) return null;
  const k = h / WALK_H;
  const w = WALK_W * k;
  const x = -w / 2 + frame * WALK_SPEED * k;
  const n = (frame < WALK_FRAMES ? frame : LOOP_FROM + ((frame - WALK_FRAMES) % (WALK_FRAMES - LOOP_FROM))) + 1;
  const pad = (70 * h) / 839;
  const id = String(n).padStart(4, "0");
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: x - 110 * k,
          top: FLOOR - 8,
          width: 220 * k,
          height: 26,
          borderRadius: "50%",
          background: "radial-gradient(closest-side, rgba(40,24,10,0.35), rgba(40,24,10,0))",
        }}
      />
      <Img
        src={staticFile(`autumn/outline/${id}.png`)}
        style={{ position: "absolute", height: (h * (839 + 140)) / 839, left: x - w / 2 - pad, top: FLOOR + 10 - h - pad }}
      />
      <Img src={staticFile(`autumn/walk/${id}.png`)} style={{ position: "absolute", height: h, left: x - w / 2, top: FLOOR + 10 - h }} />
    </>
  );
};

const Prop: React.FC<{ src: string; x: number; w?: number; h?: number; sink?: number }> = ({ src, x, w, h, sink = 10 }) => (
  <>
    <div
      style={{
        position: "absolute",
        left: x - (w ?? h ?? 300) * 0.35,
        top: FLOOR + sink - 16,
        width: (w ?? h ?? 300) * 0.7,
        height: 30,
        borderRadius: "50%",
        background: "radial-gradient(closest-side, rgba(40,24,10,0.38), rgba(40,24,10,0))",
      }}
    />
    <Img src={src} style={{ position: "absolute", left: x, top: FLOOR + sink, width: w, height: h, transform: "translate(-50%, -100%)" }} />
  </>
);

/** Cream ground, leaf-litter floor, falling photo leaves, the Miranna tag. */
const Scene: React.FC<{ children: React.ReactNode; seed: string }> = ({ children, seed }) => {
  const f = useCurrentFrame();
  const air = Array.from({ length: 9 }, (_, i) => ({
    x: random(`${seed}x${i}`) * STORY_W,
    y: 900 + random(`${seed}y${i}`) * 520,
    r: random(`${seed}r${i}`) * 360,
    size: 56 + random(`${seed}s${i}`) * 40,
    ph: random(`${seed}p${i}`) * 6,
  }));
  const ground = Array.from({ length: 16 }, (_, i) => ({
    x: random(`${seed}gx${i}`) * STORY_W,
    y: FLOOR + 2 + random(`${seed}gy${i}`) * 24,
    r: random(`${seed}gr${i}`) * 360,
    size: 46 + random(`${seed}gs${i}`) * 30,
  }));
  return (
    <AbsoluteFill style={{ background: B.cream, overflow: "hidden" }}>
      <RoughDefs />
      <Img src={P("ground_story")} style={{ position: "absolute", left: 0, top: FLOOR - 40, width: STORY_W }} />
      {ground.map((l, i) => (
        <PhotoLeaf key={i} k={i} {...l} />
      ))}
      {children}
      {air.map((l, i) => (
        <PhotoLeaf
          key={i}
          k={i + 1}
          size={l.size}
          x={l.x + Math.sin((f + i * 11) / 16) * 18}
          y={l.y + f * (1 + (i % 3) * 0.35)}
          r={l.r + f * (i % 2 ? 1.4 : -1.4)}
          turn={l.ph + f / (11 + (i % 4) * 3)}
        />
      ))}
      <div
        style={{
          position: "absolute",
          right: SIDE,
          top: 1628,
          width: 170,
          height: 54,
          background: B.cream,
          borderRadius: 6,
          transform: "rotate(-3deg)",
          boxShadow: "0 3px 8px rgba(40,24,10,0.35)",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: HAND,
          fontSize: 34,
          color: B.blue,
          filter: "url(#marker)",
        }}
      >
        Miranna
      </div>
    </AbsoluteFill>
  );
};

/** Kicker line with a blue wavy underline revealed left to right in the first half-second. */
const Kicker: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const draw = Math.min(1, Math.max(0, (frame - 6) / 12));
  const wave = "M 0 8 " + Array.from({ length: 13 }, (_, i) => `Q ${i * 80 + 40} ${i % 2 ? 15 : 1} ${(i + 1) * 80} 8`).join(" ");
  return (
    <div style={{ position: "relative", alignSelf: "flex-start", fontFamily: HAND, fontSize: 50, color: B.ink, filter: "url(#marker)" }}>
      {text}
      <div style={{ position: "absolute", left: -4, top: "96%", width: `calc(${draw * 100}% + 8px)`, height: 22, overflow: "hidden" }}>
        <svg width={1000} height={22}>
          <path d={wave} fill="none" stroke={DOODLE} strokeWidth={7} strokeLinecap="round" />
        </svg>
      </div>
    </div>
  );
};

const Column: React.FC<{ children: React.ReactNode; top?: number }> = ({ children, top = 250 }) => (
  <div style={{ position: "absolute", left: SIDE, top, width: STORY_W - SIDE * 2, display: "flex", flexDirection: "column" }}>{children}</div>
);

const Quote: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ marginTop: 56, fontFamily: HAND, fontSize: 74, lineHeight: 1.05, color: B.ink, filter: "url(#marker)" }}>{nb(text)}</div>
);

const Body: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ marginTop: 36, fontFamily: HAND, fontSize: 42, lineHeight: 1.26, color: "rgba(14,20,48,0.86)", filter: "url(#marker)" }}>
    {nb(text)}
  </div>
);

const Punch: React.FC<{ text: string }> = ({ text }) => (
  <div
    style={{
      marginTop: 34,
      fontFamily: HAND,
      fontSize: 52,
      lineHeight: 1.12,
      color: ACCENT,
      transform: "rotate(-1.5deg)",
      transformOrigin: "left center",
      filter: "url(#marker)",
    }}
  >
    {nb(text)}
  </div>
);

const Source: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ marginTop: 30, fontFamily: HAND, fontSize: 28, color: "rgba(14,20,48,0.5)" }}>{text}</div>
);

const Stars: React.FC<{ at: [number, number, number][] }> = ({ at }) => (
  <svg width={STORY_W} height={STORY_H} style={{ position: "absolute", inset: 0 }}>
    {at.map(([x, y, r], i) => (
      <Star key={i} x={x} y={y} r={r} rot={i * 17} seed={`ss${x}${y}`} />
    ))}
  </svg>
);

const StoryTv: React.FC = () => (
  <Scene seed="tv">
    <Prop src={P("tv")} x={820} h={380} />
    <Walker h={560} delay={10} />
    <Column>
      <Kicker text="откуда мамы это взяли?" />
      <Quote text="не сиди близко к телевизору!" />
      <Body text="в 1967 году General Electric признала: часть её цветных телевизоров давала лишнее рентгеновское излучение. в США тогда советовали садиться не ближе 1,8 метра от экрана." />
      <Punch text="телевизоры давно другие, а фраза осталась с нами" />
      <Source text="источник: журнал TIME" />
    </Column>
    <Stars at={[[960, 262, 28], [1000, 340, 17]]} />
  </Scene>
);

const StoryLamp: React.FC = () => (
  <Scene seed="lamp">
    <Prop src={P("lamp")} x={800} h={400} />
    <Walker h={560} delay={10} />
    <Column>
      <Kicker text="откуда мамы это взяли?" />
      <Quote text="не читай в темноте — зрение посадишь!" />
      <Body text="при тусклом свете глаза быстрее устают, поэтому читать неудобно. но зрение от этого не портится — так пишет Американская академия офтальмологии." />
      <Punch text="так что лампу включать стоит — просто чтобы глаза меньше уставали" />
      <Source text="источник: American Academy of Ophthalmology" />
    </Column>
    <Stars at={[[960, 262, 28], [1000, 340, 17]]} />
  </Scene>
);

/** Top block of text, then an empty band for the question sticker, the walk below it. */
export const STICKER_TOP = 800;
export const STICKER_BOTTOM = 1110;

const StoryAsk: React.FC = () => (
  <Scene seed="ask">
    <Prop src={P("bench")} x={800} w={400} />
    <Walker h={420} delay={10} />
    <Column>
      <Kicker text="твоя очередь" />
      <div style={{ marginTop: 56, fontFamily: HAND, fontSize: 88, lineHeight: 1.05, color: B.ink, filter: "url(#marker)" }}>
        какую фразу говорила
      </div>
      <div
        style={{
          marginTop: 10,
          fontFamily: HAND,
          fontSize: 100,
          lineHeight: 1.05,
          color: ACCENT,
          transform: "rotate(-2deg)",
          transformOrigin: "left center",
          filter: "url(#marker)",
        }}
      >
        твоя мама?
      </div>
      <Body text="пиши в форму ниже — лучшие фразы опубликуем" />
    </Column>
    <Stars at={[[150, STICKER_TOP + 40, 26], [940, STICKER_BOTTOM - 30, 30], [990, STICKER_BOTTOM + 40, 17]]} />
  </Scene>
);

const STORIES = [StoryTv, StoryLamp, StoryAsk];

export const AutumnStory: React.FC<{ story: number }> = ({ story }) => {
  const S = STORIES[story];
  return <S />;
};
