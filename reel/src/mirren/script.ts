/**
 * Helen Mirren reel — captions and scene cuts from the avatar's voiceover.
 *
 * words.json is a word-level transcript of public/voice-mirren.m4a
 * (sherpa-onnx zipformer-en, token timestamps). Each caption word below
 * says how many transcript words it covers ("81" is heard as "eighty one",
 * "XBX" as "ex b x"), so a caption starts exactly when its word is spoken.
 */

import WORDS from "./words.json";

const FPS = 30;
const f = (s: number) => Math.round(s * FPS);

/** [caption text, transcript words it spans, accent] */
const SCRIPT: [string, number, boolean?][] = [
  ["HELEN", 1], ["MIRREN", 1], ["IS", 1], ["81", 2, true], ["AND", 1], ["SHE", 1], ["HAS", 1],
  ["NEVER", 1], ["NEEDED", 1], ["A", 1], ["GYM", 1, true],
  ["HER", 1], ["ENTIRE", 1], ["WORKOUT", 2], ["TAKES", 1], ["TWELVE", 1, true], ["MINUTES", 1, true],
  ["SAME", 1], ["PLAN", 1], ["SINCE", 1], ["THE", 1], ["1960S", 2, true],
  ["IT'S", 1], ["CALLED", 1], ["XBX", 3, true], ["TEN", 1, true], ["EXERCISES", 1],
  ["THE", 1], ["ROYAL", 1, true], ["CANADIAN", 1, true], ["AIR", 1, true], ["FORCE", 1, true],
  ["WROTE", 1], ["FOR", 1], ["ITS", 1], ["WOMEN", 1, true], ["BACK", 1], ["IN", 1], ["THE", 1],
  ["LATE", 1], ["FIFTIES", 1],
  ["NO", 1], ["EQUIPMENT", 1], ["JUST", 1], ["A", 1], ["FLOOR", 1, true],
  ["STRETCHES", 1, true], ["FIRST", 1], ["THEN", 1], ["SIT-UPS", 2, true], ["PUSH-UPS", 2, true],
  ["LEG", 1, true], ["RAISES", 1, true], ["THEN", 1], ["RUNNING", 1, true], ["IN", 1], ["PLACE", 1],
  ["HERE'S", 1], ["THE", 1], ["CLEVER", 1, true], ["PART", 1],
  ["IT", 1], ["NEVER", 1], ["GETS", 1], ["LONGER", 1, true], ["IT", 1], ["GETS", 1], ["HARDER", 1, true],
  ["48", 2, true], ["LEVELS", 1, true], ["AND", 1], ["YOU", 1], ["ONLY", 1], ["MOVE", 1], ["UP", 1],
  ["ONCE", 1], ["YOU", 1], ["FINISH", 1], ["ALL", 1], ["TEN", 1, true], ["INSIDE", 1],
  ["TWELVE", 1, true], ["MINUTES", 1, true],
  ["IN", 1], ["HER", 1], ["WORDS", 1], ["UNTIL", 1], ["YOU", 1], ["CAN", 1], ["YOU", 1],
  ["CAN'T", 1, true], ["MOVE", 1], ["UP", 1],
  ["NO", 1], ["HOUR-LONG", 2, true], ["SESSIONS", 1], ["NO", 1], ["NEW", 1], ["PROGRAM", 1],
  ["EVERY", 1], ["JANUARY", 1, true],
  ["ONE", 1], ["SMALL", 1, true], ["PLAN", 1], ["DONE", 1], ["FOR", 1], ["SIXTY", 1, true], ["YEARS", 1, true],
  ["TWELVE", 1, true], ["MINUTES", 1, true], ["YOU", 1], ["ACTUALLY", 1], ["DO", 1],
  ["BEATS", 1, true], ["AN", 1], ["HOUR", 1, true], ["YOU", 1], ["KEEP", 1], ["SKIPPING", 1, true],
];

type Heard = [number, string, number];
const HEARD = WORDS as Heard[];

export type Word = { text: string; start: number; duration: number; accent: boolean };

/** Voice ends here (last pause begins at 44.24 s). */
export const CAPTION_END = f(44.3);

function build(): Word[] {
  const total = SCRIPT.reduce((a, [, n]) => a + n, 0);
  if (total !== HEARD.length) {
    throw new Error(`script covers ${total} transcript words, transcript has ${HEARD.length}`);
  }
  const starts: number[] = [];
  let k = 0;
  for (const [, n] of SCRIPT) {
    starts.push(f(HEARD[k][0]));
    k += n;
  }
  return SCRIPT.map(([text, , accent], i) => {
    const next = i + 1 < starts.length ? starts[i + 1] : CAPTION_END;
    return { text, start: starts[i], duration: Math.max(3, next - starts[i]), accent: !!accent };
  });
}

export const TRACK = build();

/** Frame where caption word i is spoken. */
export const at = (i: number) => TRACK[i].start;

export const OUTRO = 100;
export const TOTAL = CAPTION_END + OUTRO;
