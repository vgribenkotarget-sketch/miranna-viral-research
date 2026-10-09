import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { Captions, CREAM, Cut, LetterPalette } from "./kit";
import { BOARD, BoardBox, boardPt, Cam, camAt, FULL, Hook, Key, makeBoard, STOP_R } from "./Map";
import { Final02, PALETTE_02, Planner, R2008, R2010, R2016, R2017, R2018, R2019, R2020, R2021, R2022, R2024 } from "./eras02";

/*
 * Reel 02 — "how millennials looked for their «ресурс»", 2008 → 2024.
 * Same machine as reel 01 (hook over the board game, token hops, iris into
 * each year), with its own look: lilac board, planner pages, own letter
 * colours. Ends without a verdict: we tried all of it too and don't know
 * what worked — tell us in the comments — and a quiet invitation to
 * «Холодный душ». Scene lengths from reels/r2v2-voice.txt at 3.9 syll/s.
 */

const YEARS = [2008, 2010, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2024];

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
    case 2017: // marathon notebook with a star
      return (
        <>
          <Cut d="M -34 -44 L 34 -44 L 34 44 L -34 44 Z" fill="url(#paperW)" edge={5} />
          <rect x={-34} y={-44} width={68} height={18} fill="#6E4FA6" />
          <path d="M 0 -14 L 7 2 L 24 2 L 10 12 L 15 30 L 0 20 L -15 30 L -10 12 L -24 2 L -7 2 Z" fill="#E7C65A" stroke="#2B251D" strokeWidth={3} />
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
    case 2021: // bodygraph
      return (
        <>
          <path d="M 0 -48 L 20 -22 L -20 -22 Z" fill="#E7C65A" stroke="#2B251D" strokeWidth={3} />
          <path d="M 0 -12 L 20 8 L 0 28 L -20 8 Z" fill="#F4B69C" stroke="#2B251D" strokeWidth={3} />
          <rect x={-14} y={32} width={28} height={18} fill="#C8322B" stroke="#2B251D" strokeWidth={3} />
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

const B = makeBoard(YEARS, icon, {
  sheet: ["#CDBEE8", "#B8A5DD"],
  route: "#5A3D8F",
  cells: ["#FBF7EE", "#E7C65A", "#9ED9C2", "#FBF7EE", "#F4B69C", "#B9A6DD", "#2E6F6A"],
});

const Z = 3.5;
const HOOK = 176;
const ZOOM = 18;
const GAP = 16;
/** Frames per year, from the syllable count of its voice line. */
const LENS = [352, 244, 188, 303, 359, 311, 223, 218, 223, 190];
const ERAS: React.FC<{ len: number }>[] = [R2008, R2010, R2016, R2017, R2018, R2019, R2020, R2021, R2022, R2024];

const START: number[] = [];
LENS.forEach((len, i) => START.push(i === 0 ? HOOK + ZOOM : START[i - 1] + LENS[i - 1] + GAP));
const OUT = START[9] + LENS[9];
const OUTRO = 465;
const FINAL = OUT + OUTRO;
const FINAL_LEN = 395;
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
    <LetterPalette.Provider value={PALETTE_02}>
    <AbsoluteFill style={{ background: "#F1EADD", overflow: "hidden" }}>
      {showMap && (
        <>
          <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(540px, 960px) scale(${cam.z}) translate(${-cam.x}px, ${-cam.y}px)` }}>
            <Planner tint="#F1EADD" seed="map02" />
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
              <Captions
                seed="out02"
                top={250}
                max={84}
                phrases={[
                  { at: OUT + 16, lines: ["ПРОШЛО 18 ЛЕТ"] },
                  { at: OUT + 80, lines: ["ЧЕСТНО? МЫ НЕ ЗНАЕМ,", "ЧТО ИЗ ЭТОГО СРАБОТАЛО"] },
                  { at: OUT + 220, lines: ["МЫ САМИ ВСЁ ЭТО", "ПРОБОВАЛИ"] },
                  { at: OUT + 310, lines: ["А ЧТО СРАБОТАЛО", "У ВАС?"] },
                  { at: OUT + 380, lines: ["НАПИШИТЕ", "В КОММЕНТАРИЯХ"] },
                ]}
              />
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
    </LetterPalette.Provider>
  );
};

/** Frame where each scene starts, for recording the voice to picture. */
export const CUE_SHEET_02 = [
  { what: "hook", at: 0 },
  ...LENS.map((_, i) => ({ what: String(YEARS[i]), at: START[i] })),
  { what: "outro", at: OUT },
  { what: "final", at: FINAL },
];
