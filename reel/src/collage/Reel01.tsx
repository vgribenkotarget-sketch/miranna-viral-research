import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { Era2007 } from "./Era2007";
import { E2005, E2010, E2012, E2013, E2014, E2015, E2018, E2023, E2026, Final } from "./eras";
import { PAPER, Newsprint, Ransom } from "./kit";
import { Board, BOARD, BoardBox, boardPt, Cam, camAt, FULL, hop, Hook, Key, STOP_R, STOP_S, STOPS, YearLabels } from "./Map";

/*
 * Reel 01 — "how millennials lost weight", 2005 → 2026.
 * No voice yet: the voice is recorded to this cut afterwards, so every
 * scene is sized to how long its line takes to say (syllables at the
 * measured 3.9/s plus sentence pauses) and the captions carry the words.
 */

const Z = 3.5;
const HOOK = 176;
const ZOOM = 18;
const GAP = 16;
/** Frames per era, from the syllable count of its voice line. */
const LENS = [226, 217, 160, 154, 178, 217, 259, 184, 256, 298];
const ERAS: React.FC<{ len: number }>[] = [
  E2005,
  () => <Era2007 next={false} />,
  E2010,
  E2012,
  E2013,
  E2014,
  E2015,
  E2018,
  E2023,
  E2026,
];

const START: number[] = [];
LENS.forEach((len, i) => START.push(i === 0 ? HOOK + ZOOM : START[i - 1] + LENS[i - 1] + GAP));
const OUT = START[9] + LENS[9];
const OUTRO = 156;
const FINAL = OUT + OUTRO;
const FINAL_LEN = 400;
export const REEL01 = FINAL + FINAL_LEN;

/** Camera parked on stop i, kept inside the page. */
const on = (i: number): Cam => {
  const hw = 540 / Z;
  const hh = 960 / Z;
  const p = boardPt(STOPS[i]);
  return {
    x: Math.max(hw, Math.min(1080 - hw, p.x)),
    y: Math.max(hh, Math.min(1920 - hh, p.y)),
    z: Z,
  };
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

export const Reel01: React.FC = () => {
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

  // Token: parked, or hopping during the gap after an era.
  let token: { s: number; lift: number } | null = frame < 20 ? null : { s: STOP_S[0], lift: 0 };
  for (let i = 0; i < 9; i++) {
    const t = START[i] + LENS[i];
    if (frame >= t) token = frame < START[i + 1] ? hop(frame, t, i, 3, 5) : { s: STOP_S[i + 1], lift: 0 };
  }

  const showMap = !irisFull && frame < FINAL + 12;
  const stop = era >= 0 ? boardPt(STOPS[era]) : null;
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
          <AbsoluteFill
            style={{
              transformOrigin: "0 0",
              transform: `translate(540px, 960px) scale(${cam.z}) translate(${-cam.x}px, ${-cam.y}px)`,
            }}
          >
            <Newsprint seed="map" />
            <BoardBox>
              <Board from={-12} token={token} />
              <YearLabels from={-12} />
            </BoardBox>
          </AbsoluteFill>
          {frame < HOOK && <Hook out={150} t={{ kak: 34, mil: 66, mark: 92, stamp: 126 }} />}
          {frame >= OUT && (
            <>
              <Ransom lines={["20 ЛЕТ —"]} at={OUT + 16} rate={1.5} size={110} seed="o1" style={{ top: 268, left: 0, right: 0 }} />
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
        <AbsoluteFill
          style={{
            transform: `translateY(${finalY}px)`,
            clipPath: finalY > 0 ? `polygon(${edge}, 100% 100%, 0% 100%)` : undefined,
          }}
        >
          <Sequence from={FINAL} layout="none">
            <Final len={FINAL_LEN} />
          </Sequence>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

/** Frame where each scene starts, for recording the voice to picture. */
export const CUE_SHEET = [
  { what: "hook", at: 0 },
  ...LENS.map((_, i) => ({ what: `era ${i}`, at: START[i] })),
  { what: "outro", at: OUT },
  { what: "final", at: FINAL },
];
