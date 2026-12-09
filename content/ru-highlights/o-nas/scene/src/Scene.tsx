import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { BLUE, CREAM, Cut, Defs, drop, INK, useStep, wob } from "./kit";
import { Girl, POSE, type Mood, type Pose } from "./girl";

/*
 * Закреп «О нас», сторис 6 «Как обычно бывает» — анимированная сценка с героиней
 * из рилса «как худели миллениалы» (бумажная кукла, стоп-моушн на двойках).
 * 5 битов: болит и терпим → ищем врача → едем в другой город → на приёме решаем
 * то, что болит сейчас → «а как сделать, чтобы так не было?» уже некогда.
 * Безопасная зона сторис: текст между y 250 и y 1600.
 */

const BEAT = 84;
const BEATS = [
  "Что-то болит — терпим до последнего",
  "Ищем хорошего врача: отзывы, чаты, «посоветуйте кого-нибудь»",
  "Едем к нему — иногда в другой город",
  "На приёме срочно решаем то, что болит прямо сейчас",
  "А спросить, как сделать, чтобы так больше не было, — уже некогда",
];
export const SCENE_FRAMES = BEAT * 5 + 60;

const GX = 640;
const FOOT = 1640;
const SCALE = 0.76;
const OUTFIT = { top: "url(#lilac)", bottom: "url(#jeans)", shoe: "url(#slipper)" };

const Caption: React.FC<{ i: number; at: number }> = ({ i, at }) => {
  const frame = useCurrentFrame();
  const k = drop(frame, at);
  if (k === null) return null;
  const s = Math.floor(frame / 2) * 2;
  const rot = (i % 2 ? 1.2 : -1.2) + wob(`cap${i}`, s, 0.25);
  return (
    <div
      style={{
        position: "absolute",
        left: 70,
        right: 70,
        top: 452,
        transform: `translate(${wob(`cx${i}`, s, 1.5)}px, ${-200 * k}px) rotate(${rot}deg)`,
        background: "#fff",
        borderRadius: 30,
        padding: "34px 40px",
        boxShadow: "0 18px 40px rgba(20,21,28,.12)",
        display: "flex",
        gap: 28,
        alignItems: "flex-start",
      }}
    >
      <div
        style={{
          flex: "none",
          width: 70,
          height: 70,
          borderRadius: 22,
          background: i === 4 ? BLUE : "#D4FF3A",
          color: i === 4 ? "#fff" : INK,
          fontFamily: "Unbounded",
          fontWeight: 800,
          fontSize: 34,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {i + 1}
      </div>
      <div style={{ fontFamily: "Golos", fontWeight: 800, fontSize: 52, lineHeight: 1.22, color: INK }}>{BEATS[i]}</div>
    </div>
  );
};

/** A cut-out that lands by hand at frame `at` (and leaves at `until`). */
const Land: React.FC<{ at: number; until?: number; seed: string; dy?: number; dr?: number; children: React.ReactNode }> = ({
  at, until, seed, dy = -240, dr = -12, children,
}) => {
  const frame = useCurrentFrame();
  if (until !== undefined && frame >= until) return null;
  const k = drop(frame, at);
  if (k === null) return null;
  const s = Math.floor(frame / 2) * 2;
  return (
    <g transform={`translate(${wob(`${seed}x`, s, 1.4)} ${dy * k + wob(`${seed}y`, s, 1.4)}) rotate(${dr * k + wob(`${seed}r`, s, 0.5)} 540 1200)`}>
      {children}
    </g>
  );
};

const Bubble: React.FC<{ x: number; y: number; w: number; text: string; tail?: "l" | "r" }> = ({ x, y, w, text, tail = "r" }) => {
  const h = 92;
  const tx = tail === "r" ? x + w - 40 : x + 40;
  const d = `M ${x + 24} ${y} L ${x + w - 24} ${y} Q ${x + w} ${y} ${x + w} ${y + 24} L ${x + w} ${y + h - 24} Q ${x + w} ${y + h} ${x + w - 24} ${y + h} L ${tx + 14} ${y + h} L ${tx + (tail === "r" ? 20 : -20)} ${y + h + 26} L ${tx - 14} ${y + h} L ${x + 24} ${y + h} Q ${x} ${y + h} ${x} ${y + h - 24} L ${x} ${y + 24} Q ${x} ${y} ${x + 24} ${y} Z`;
  return (
    <>
      <Cut d={d} fill="#FFFFFF" edge={7} />
      <text x={x + w / 2} y={y + 58} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={32} fill={INK}>
        {text}
      </text>
    </>
  );
};

const Pain: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Cut d="M 0 -60 L 22 -14 L 62 -22 L 30 12 L 52 56 L 6 30 L -30 62 L -20 16 L -64 0 L -18 -16 Z" fill="url(#red)" edge={7} />
  </g>
);

const Phone: React.FC = () => (
  <g transform="translate(-34 -112)">
    <Cut d="M 8 0 L 60 0 Q 68 0 68 8 L 68 112 Q 68 120 60 120 L 8 120 Q 0 120 0 112 L 0 8 Q 0 0 8 0 Z" fill={INK} edge={7} />
    <path d="M 7 12 L 61 12 L 61 104 L 7 104 Z" fill="#9CC0F5" />
    <path d="M 14 26 L 54 26 M 14 40 L 46 40 M 14 54 L 52 54" stroke="#3D6AE8" strokeWidth={5} strokeLinecap="round" />
  </g>
);

const Train: React.FC<{ x: number }> = ({ x }) => (
  <g transform={`translate(${x} 1200)`}>
    <Cut d="M 0 40 Q 0 0 60 0 L 560 0 Q 600 0 600 40 L 600 210 L 0 210 Z" fill="url(#blue)" />
    {[60, 190, 320, 450].map((wx) => (
      <Cut key={wx} d={`M ${wx} 40 L ${wx + 100} 40 L ${wx + 100} 110 L ${wx} 110 Z`} fill="url(#paperW)" edge={5} flat />
    ))}
    <path d="M 0 160 L 600 160" stroke="#F4D35E" strokeWidth={12} />
    {[90, 250, 410, 540].map((cx) => (
      <circle key={cx} cx={cx} cy={220} r={26} fill={INK} stroke={CREAM} strokeWidth={6} />
    ))}
  </g>
);

const Clock: React.FC<{ frame: number }> = ({ frame }) => {
  const a = frame * 14;
  const b = frame * 1.4;
  return (
    <g transform="translate(250 1050)">
      <circle r={96} fill="#fff" stroke={CREAM} strokeWidth={12} />
      <circle r={96} fill="none" stroke={INK} strokeWidth={6} />
      {Array.from({ length: 12 }, (_, i) => (
        <path key={i} d="M 0 -80 L 0 -66" stroke={INK} strokeWidth={6} strokeLinecap="round" transform={`rotate(${i * 30})`} />
      ))}
      <path d="M 0 0 L 0 -70" stroke="#D8392F" strokeWidth={7} strokeLinecap="round" transform={`rotate(${a})`} />
      <path d="M 0 0 L 0 -46" stroke={INK} strokeWidth={10} strokeLinecap="round" transform={`rotate(${b})`} />
      <circle r={10} fill={INK} />
    </g>
  );
};

const Door: React.FC = () => (
  <g>
    <Cut d="M 110 1180 L 380 1180 L 380 1650 L 110 1650 Z" fill="url(#wood)" />
    <Cut d="M 150 1230 L 340 1230 L 340 1300 L 150 1300 Z" fill="#fff" edge={6} />
    <text x={245} y={1278} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={36} fill={INK}>
      Врач
    </text>
    <circle cx={345} cy={1440} r={14} fill="url(#yellow)" stroke={CREAM} strokeWidth={5} />
  </g>
);

const Thought: React.FC = () => (
  <g>
    <circle cx={585} cy={955} r={14} fill="#fff" stroke={CREAM} strokeWidth={6} />
    <circle cx={548} cy={925} r={20} fill="#fff" stroke={CREAM} strokeWidth={6} />
    <Cut d="M 60 820 Q 60 750 150 750 L 470 750 Q 560 750 560 820 L 560 880 Q 560 930 470 930 L 150 930 Q 60 930 60 880 Z" fill="#fff" />
    <text x={310} y={830} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={34} fill={INK}>
      А как сделать,
    </text>
    <text x={310} y={880} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={34} fill={INK}>
      чтобы так не было?
    </text>
  </g>
);

const girlState = (frame: number): { pose: Pose; mood: Mood; look: number; handR?: React.ReactNode } => {
  const beat = Math.min(4, Math.floor(frame / BEAT));
  if (beat === 0) return { pose: frame % 12 < 6 ? POSE.shake1 : POSE.shake2, mood: "tired", look: 0 };
  if (beat === 1) return { pose: POSE.hold, mood: "skeptic", look: 6, handR: <Phone /> };
  if (beat === 2) return { pose: frame % 12 < 6 ? POSE.run1 : POSE.run2, mood: "smile", look: -8 };
  if (beat === 3) return { pose: POSE.stand, mood: "wide", look: -8 };
  return { pose: POSE.shrug, mood: "sad", look: 0 };
};

export const Scene: React.FC = () => {
  const frame = useCurrentFrame();
  const step = useStep();
  const g = girlState(step);
  const beat = Math.min(4, Math.floor(frame / BEAT));
  const at = (i: number) => i * BEAT;
  const trainX = 1100 - ((step - at(2)) / BEAT) * 1500;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)" }}>
      <div style={{ position: "absolute", left: 80, top: 150, fontFamily: "Golos", fontWeight: 800, fontSize: 26, letterSpacing: ".2em", color: BLUE }}>
        О НАС · БИОХАКИНГ-КЛУБ
      </div>
      <div style={{ position: "absolute", left: 80, right: 80, top: 230, fontFamily: "Unbounded", fontWeight: 800, fontSize: 84, lineHeight: 1.05, color: INK }}>
        Как обычно <span style={{ color: BLUE }}>бывает</span>
      </div>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        {/* ground */}
        <path d="M 40 1662 L 1040 1662" stroke="rgba(20,21,28,.12)" strokeWidth={6} strokeLinecap="round" />
        {beat === 2 && <Train x={trainX} />}
        <Land at={at(2) + 6} until={at(3)} seed="ticket" dr={10}>
          <g transform="translate(120 990) rotate(-8)">
            <Cut d="M 0 0 L 300 0 L 300 50 Q 280 70 300 90 L 300 140 L 0 140 L 0 90 Q 20 70 0 50 Z" fill="url(#yellow)" />
            <text x={150} y={62} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={30} fill={INK}>БИЛЕТ</text>
            <text x={150} y={104} textAnchor="middle" fontFamily="Golos" fontWeight={500} fontSize={26} fill={INK}>в другой город</text>
          </g>
        </Land>
        {beat === 3 && <Door />}
        {beat === 3 && <Clock frame={step - at(3)} />}
        <Girl x={GX} foot={FOOT} scale={SCALE} pose={g.pose} outfit={OUTFIT} mood={g.mood} look={g.look} handR={g.handR} />
        {beat === 0 && step % 8 < 6 && <Pain x={GX + 120} y={1000} s={0.9} />}
        {beat === 0 && step % 8 >= 2 && <Pain x={GX - 150} y={1180} s={0.6} />}
        <Land at={at(1) + 4} until={at(2)} seed="b1"><Bubble x={70} y={900} w={400} text="Посоветуйте врача?" /></Land>
        <Land at={at(1) + 14} until={at(2)} seed="b2" dr={12}><Bubble x={90} y={1060} w={300} text="★★★★☆" /></Land>
        <Land at={at(1) + 24} until={at(2)} seed="b3"><Bubble x={60} y={1220} w={380} text="А он точно хороший?" /></Land>
        <Land at={at(4) + 8} seed="th" dr={6}><Thought /></Land>
      </svg>
      {BEATS.map((_, i) => (frame >= at(i) && (i === 4 || frame < at(i + 1)) ? <Caption key={i} i={i} at={at(i)} /> : null))}
    </AbsoluteFill>
  );
};
