import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { CREAM, Cut, Newsprint, PAPER, Ransom } from "./kit";
import { BOARD, BoardBox, boardPt, Cam, camAt, FULL, Hook, Key, makeBoard, STOP_R } from "./Map";
import { Final03, S2008, S2009, S2013, S2014, S2016, S2020, S2021, S2023, S2025, S2026 } from "./eras03";

/*
 * Reel 03 — "how millennials worked out", 2008 → 2026. Same machine as
 * reels 01–02 (see Reel02.tsx); scene lengths from reels/r3-voice.txt.
 */

const YEARS = [2008, 2009, 2013, 2014, 2016, 2020, 2021, 2023, 2025, 2026];

const icon = (year: number): React.ReactNode => {
  switch (year) {
    case 2008: // TV
      return (
        <>
          <Cut d="M -44 -34 L 44 -34 L 44 30 L -44 30 Z" fill="url(#tv)" edge={5} />
          <rect x={-34} y={-26} width={52} height={48} rx={8} fill="url(#screen)" />
        </>
      );
    case 2009: // DVD
      return (
        <>
          <circle r={40} fill="url(#greyTop)" stroke={CREAM} strokeWidth={5} />
          <circle r={11} fill={CREAM} />
        </>
      );
    case 2013: // 30 days
      return (
        <text x={0} y={22} textAnchor="middle" fontFamily="RubikMono" fontSize={56} fill="#C8322B" stroke={CREAM} strokeWidth={5} paintOrder="stroke">
          30
        </text>
      );
    case 2014: // tracker band
      return (
        <>
          <Cut d="M -14 -46 L 14 -46 L 14 46 L -14 46 Z" fill="#1A1A1A" edge={4} />
          <rect x={-10} y={-20} width={20} height={40} rx={6} fill="#9FE2FF" />
        </>
      );
    case 2016: // red-and-white ball
      return (
        <>
          <circle r={36} fill="#FFFFFF" stroke="#1A1A1A" strokeWidth={6} />
          <path d="M -36 0 A 36 36 0 0 1 36 0 Z" fill="#C8322B" />
          <line x1={-36} x2={36} y1={0} y2={0} stroke="#1A1A1A" strokeWidth={6} />
          <circle r={9} fill="#FFFFFF" stroke="#1A1A1A" strokeWidth={5} />
        </>
      );
    case 2020: // sofa
      return (
        <>
          <Cut d="M -46 0 L 46 0 L 46 30 L -46 30 Z" fill="url(#sofa)" edge={4} />
          <Cut d="M -40 -26 L 40 -26 L 40 4 L -40 4 Z" fill="url(#sofaDark)" edge={4} />
        </>
      );
    case 2021: // treadmill uphill
      return (
        <>
          <path d="M -46 30 L 40 6" stroke="#1A1A1A" strokeWidth={12} strokeLinecap="round" />
          <path d="M 36 8 L 40 -40" stroke="#5a5a62" strokeWidth={8} strokeLinecap="round" />
        </>
      );
    case 2023: // pink mat
      return <Cut d="M -46 -14 L 46 -14 L 46 14 L -46 14 Z" fill="url(#pink)" edge={5} />;
    case 2025: // weighted vest
      return (
        <>
          <Cut d="M -34 -36 L -10 -36 L -4 40 L -38 40 Z" fill="url(#black)" edge={4} />
          <Cut d="M 10 -36 L 34 -36 L 38 40 L 4 40 Z" fill="url(#black)" edge={4} />
        </>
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
const LENS = [221, 241, 218, 182, 223, 252, 252, 200, 249, 272];
const ERAS: React.FC<{ len: number }>[] = [S2008, S2009, S2013, S2014, S2016, S2020, S2021, S2023, S2025, S2026];

const START: number[] = [];
LENS.forEach((len, i) => START.push(i === 0 ? HOOK + ZOOM : START[i - 1] + LENS[i - 1] + GAP));
const OUT = START[9] + LENS[9];
const OUTRO = 275;
const FINAL = OUT + OUTRO;
const FINAL_LEN = 380;
export const REEL03 = FINAL + FINAL_LEN;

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

export const Reel03: React.FC = () => {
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
            <Newsprint seed="map03" />
            <BoardBox>
              <B.Board from={-12} token={token} />
              <B.YearLabels from={-12} />
            </BoardBox>
          </AbsoluteFill>
          {frame < HOOK && (
            <Hook
              out={150}
              t={{ kak: 30, mil: 58, mark: 88, stamp: 124 }}
              text={{ strip: "КРАТКАЯ ИСТОРИЯ ТОГО,", l1: "КАК МИЛЛЕНИАЛЫ", s1: 80, l2: "ТРЕНИРОВАЛИСЬ", s2: 84, markRx: 480 }}
            />
          )}
          {frame >= OUT && (
            <>
              <Ransom lines={["18 ЛЕТ ИЩЕМ"]} at={OUT + 16} rate={1.2} size={80} seed="o1" style={{ top: 250, left: 0, right: 0 }} />
              <Ransom lines={["ИДЕАЛЬНУЮ ТРЕНИРОВКУ"]} at={OUT + 40} rate={1} size={50} seed="o2" style={{ top: 356, left: 0, right: 0 }} />
              <Ransom lines={["ЛУЧШАЯ — ТА,"]} at={OUT + 130} rate={1} size={54} seed="o3" style={{ top: 434, left: 0, right: 0 }} />
              <Ransom lines={["КОТОРУЮ ВЫ ДЕЛАЕТЕ"]} at={OUT + 160} rate={1} size={50} seed="o4" style={{ top: 512, left: 0, right: 0 }} />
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
            <Final03 len={FINAL_LEN} />
          </Sequence>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

/** Frame where each scene starts, for recording the voice to picture. */
export const CUE_SHEET_03 = [
  { what: "hook", at: 0 },
  ...LENS.map((_, i) => ({ what: String(YEARS[i]), at: START[i] })),
  { what: "outro", at: OUT },
  { what: "final", at: FINAL },
];
