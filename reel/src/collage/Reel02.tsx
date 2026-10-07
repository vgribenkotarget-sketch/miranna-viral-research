import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { CREAM, Cut, INK, Newsprint, PAPER, Ransom } from "./kit";
import { BOARD, BoardBox, boardPt, Cam, camAt, FULL, Hook, Key, makeBoard, STOP_R } from "./Map";
import { Final02, R2008, R2010, R2016, R2017, R2018, R2019, R2020, R2022, R2024, R2026 } from "./eras02";

/*
 * Reel 02 — "how millennials looked for their «ресурс»", 2008 → 2026.
 * Same machine as reel 01: hook over the board game, the token hops from
 * year to year, the camera irises into each year's newspaper page.
 * Silent cut: scene lengths come from the voice script (reels/r2-voice.txt)
 * at 3.9 syllables/s plus sentence pauses, so the voice can be recorded
 * to picture afterwards.
 */

const YEARS = [2008, 2010, 2016, 2017, 2018, 2019, 2020, 2022, 2024, 2026];

const icon = (year: number): React.ReactNode => {
  switch (year) {
    case 2008: // wish map on the fridge
      return (
        <>
          <Cut d="M -34 -46 L 34 -46 L 34 46 L -34 46 Z" fill="url(#paperW)" edge={5} />
          <rect x={-24} y={-36} width={22} height={18} fill="#D8392F" />
          <rect x={4} y={-30} width={22} height={18} fill="#F4D35E" />
          <rect x={-22} y={-6} width={22} height={18} fill="#7DB443" />
          <rect x={6} y={2} width={20} height={16} fill="#E27FA7" />
        </>
      );
    case 2010: // palm
      return (
        <>
          <path d="M -4 44 Q 0 0 10 -20" stroke="#855630" strokeWidth={12} fill="none" />
          <path d="M 10 -20 Q -24 -40 -42 -20 M 10 -20 Q 40 -44 46 -18 M 10 -20 Q 6 -50 -14 -48" stroke="#5A8C2A" strokeWidth={12} fill="none" strokeLinecap="round" />
        </>
      );
    case 2016: // candle
      return (
        <>
          <Cut d="M -18 44 L 18 44 L 18 -10 L -18 -10 Z" fill="url(#paperW)" edge={5} />
          <Cut d="M 0 -46 Q 14 -26 0 -14 Q -14 -26 0 -46 Z" fill="url(#glow)" edge={4} />
        </>
      );
    case 2017: // orange book
      return (
        <>
          <Cut d="M -32 -44 L 32 -44 L 32 44 L -32 44 Z" fill="url(#orange)" edge={5} />
          <rect x={-22} y={-14} width={46} height={8} fill={INK} />
          <rect x={-22} y={2} width={36} height={8} fill={INK} />
        </>
      );
    case 2018: // jade egg
      return <Cut d="M 0 -42 Q 32 -40 32 4 Q 30 40 0 40 Q -30 40 -32 4 Q -32 -40 0 -42 Z" fill="#7FBF9A" edge={5} />;
    case 2019: // phone, banned
      return (
        <>
          <rect x={-20} y={-36} width={40} height={72} rx={8} fill="#1A1A1A" />
          <circle r={44} fill="none" stroke="#C8322B" strokeWidth={8} />
          <path d="M -30 -30 L 30 30" stroke="#C8322B" strokeWidth={8} />
        </>
      );
    case 2020: // bread
      return <Cut d="M -44 26 Q -46 -30 0 -32 Q 46 -30 44 26 Z" fill="url(#amber)" edge={5} />;
    case 2022: // empty battery
      return (
        <>
          <Cut d="M -26 -40 L 26 -40 L 26 44 L -26 44 Z" fill="url(#paperW)" edge={5} />
          <rect x={-10} y={-50} width={20} height={10} fill="#A7A39B" />
          <rect x={-18} y={24} width={36} height={12} fill="#C8322B" />
        </>
      );
    case 2024: // hum waves
      return (
        <path d="M -44 0 q 11 -24 22 0 t 22 0 t 22 0 t 22 0" stroke="#2B4C9B" strokeWidth={10} fill="none" strokeLinecap="round" />
      );
    default:
      return (
        <text x={0} y={30} textAnchor="middle" fontFamily="RubikMono" fontSize={84} fill="#C8322B" stroke={CREAM} strokeWidth={6} paintOrder="stroke">
          ?
        </text>
      );
  }
};

const B = makeBoard(YEARS, icon);

const Z = 3.5;
const HOOK = 176;
const ZOOM = 18;
const GAP = 16;
/** Frames per year, from the syllable count of its voice line. */
const LENS = [234, 275, 188, 234, 359, 311, 223, 223, 190, 288];
const ERAS: React.FC<{ len: number }>[] = [R2008, R2010, R2016, R2017, R2018, R2019, R2020, R2022, R2024, R2026];

const START: number[] = [];
LENS.forEach((len, i) => START.push(i === 0 ? HOOK + ZOOM : START[i - 1] + LENS[i - 1] + GAP));
const OUT = START[9] + LENS[9];
const OUTRO = 174;
const FINAL = OUT + OUTRO;
const FINAL_LEN = 380;
export const REEL02 = FINAL + FINAL_LEN;

const on = (i: number): Cam => {
  const hw = 540 / Z;
  const hh = 960 / Z;
  const p = boardPt(B.stops[i]);
  return { x: Math.max(hw, Math.min(1080 - hw, p.x)), y: Math.max(hh, Math.min(1920 - hh, p.y)), z: Z };
};

const KEYS: Key[] = [
  { f: 0, cam: FULL },
  { f: HOOK, cam: FULL },
  ...LENS.flatMap((len, i) => [
    { f: START[i], cam: on(i) },
    { f: START[i] + len, cam: on(i) },
  ]),
  { f: OUT + 4, cam: on(9) },
  { f: OUT + 22, cam: FULL },
];

const IRIS = [STOP_R * BOARD.k * Z, 420, 820, 1300];

export const Reel02: React.FC = () => {
  const frame = useCurrentFrame();
  const cam = camAt(KEYS, frame);

  const era = LENS.findIndex((len, i) => frame >= START[i] && frame < START[i] + len);
  let r = 0;
  if (era >= 0) {
    const k = frame - START[era];
    const left = START[era] + LENS[era] - frame;
    r = k < 8 ? IRIS[Math.floor(k / 2)] : left <= 8 ? IRIS[Math.floor((left - 1) / 2)] : 99999;
  }
  const irisFull = r === 99999;

  let token: { s: number; lift: number } | null = frame < 20 ? null : { s: B.stopS[0], lift: 0 };
  for (let i = 0; i < 9; i++) {
    const t = START[i] + LENS[i];
    if (frame >= t) token = frame < START[i + 1] ? B.hop(frame, t, i, 3, 5) : { s: B.stopS[i + 1], lift: 0 };
  }

  const showMap = !irisFull && frame < FINAL + 12;
  const stop = era >= 0 ? boardPt(B.stops[era]) : null;
  const sx = stop ? 540 + (stop.x - cam.x) * cam.z : 540;
  const sy = stop ? 960 + (stop.y - cam.y) * cam.z : 960;

  const Era = era >= 0 ? ERAS[era] : null;
  const finalK = Math.floor((frame - FINAL) / 2);
  const finalY = frame < FINAL ? null : [1920, 1300, 620, 160, 0][Math.min(finalK, 4)];
  const edge = Array.from({ length: 28 }, (_, i) => `${(i / 27) * 100}% ${((i * 37) % 11) * 0.28 + (i % 2) * 0.6}%`).join(", ");

  return (
    <AbsoluteFill style={{ background: PAPER, overflow: "hidden" }}>
      {showMap && (
        <>
          <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(540px, 960px) scale(${cam.z}) translate(${-cam.x}px, ${-cam.y}px)` }}>
            <Newsprint seed="map02" />
            <BoardBox>
              <B.Board from={-12} token={token} />
              <B.YearLabels from={-12} />
            </BoardBox>
          </AbsoluteFill>
          {frame < HOOK && (
            <Hook
              out={150}
              t={{ kak: 30, mil: 58, mark: 88, stamp: 124 }}
              text={{ strip: "КРАТКАЯ ИСТОРИЯ ТОГО,", l1: "КАК МИЛЛЕНИАЛЫ", s1: 80, l2: "ИСКАЛИ РЕСУРС", s2: 84, markRx: 480 }}
            />
          )}
          {frame >= OUT && (
            <>
              <Ransom lines={["18 ЛЕТ —"]} at={OUT + 16} rate={1.5} size={110} seed="o1" style={{ top: 268, left: 0, right: 0 }} />
              <Ransom lines={["ТЕ ЖЕ ОБЕЩАНИЯ"]} at={OUT + 44} rate={1} size={70} seed="o2" style={{ top: 420, left: 0, right: 0 }} />
              <Ransom lines={["НОВЫМИ СЛОВАМИ"]} at={OUT + 84} rate={1} size={70} seed="o3" style={{ top: 548, left: 0, right: 0 }} />
            </>
          )}
        </>
      )}
      {Era && (
        <AbsoluteFill style={irisFull ? undefined : { clipPath: `circle(${r}px at ${sx}px ${sy}px)` }}>
          <Sequence from={START[era]} durationInFrames={LENS[era]} layout="none">
            <Era len={LENS[era]} />
          </Sequence>
        </AbsoluteFill>
      )}
      {finalY !== null && (
        <AbsoluteFill style={{ transform: `translateY(${finalY}px)`, clipPath: finalY > 0 ? `polygon(${edge}, 100% 100%, 0% 100%)` : undefined }}>
          <Sequence from={FINAL} layout="none">
            <Final02 len={FINAL_LEN} />
          </Sequence>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

/** Frame where each scene starts, for recording the voice to picture. */
export const CUE_SHEET_02 = [
  { what: "hook", at: 0 },
  ...LENS.map((_, i) => ({ what: String(YEARS[i]), at: START[i] })),
  { what: "outro", at: OUT },
  { what: "final", at: FINAL },
];
