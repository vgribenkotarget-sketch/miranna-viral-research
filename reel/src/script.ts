/**
 * Voiceover script → per-word caption timings and per-sentence frame ranges.
 *
 * Sentence boundaries in `alignment.json` are MEASURED from the voiceover in
 * public/avatar (silence detection, then anchored to the script; see
 * ../align.py). Words are distributed inside each measured sentence by
 * syllable count, so drift is bounded by the sentence rather than
 * accumulating across the whole minute.
 *
 * Scene cuts are derived from SENTENCES, so picture and words turn over
 * together. Re-running align.py after a new voiceover re-times everything.
 */

import ALIGNMENT from "./alignment.json";

export const BLOCKS = [
  "Jennifer Lopez is 56 — and she still flies across the stage. Two things explain it.",
  "First: she trains for power, not to get smaller. Reportedly four to five times a week, " +
    "strength and cardio built to make her stronger — not lighter.",
  "Second: discipline over motivation. Her schedule is so packed that her Kirsch circuits — " +
    "sumo walks, single-leg deadlifts, boxing, Pilates — often land late at night. " +
    "Exhausted, she does them anyway. Late still counts. Skipped doesn't.",
  "Everything else exists to protect those two. Whole foods and lean protein — salmon, turkey, chicken. " +
    "No alcohol, no coffee, ever — water instead. Eight to nine hours of sleep, guarded like a rehearsal. " +
    "And every session opens with breathing and gratitude, because the head goes first and the body follows.",
] as const;

/** Words that carry the point — rendered in the accent colour. */
const ACCENT = new Set([
  "56",
  "first",
  "power",
  "smaller",
  "stronger",
  "lighter",
  "second",
  "discipline",
  "motivation",
  "boxing",
  "pilates",
  "night",
  "anyway",
  "counts",
  "skipped",
  "salmon",
  "turkey",
  "chicken",
  "no",
  "water",
  "sleep",
  "breathing",
  "gratitude",
]);

export type Word = { text: string; start: number; duration: number; accent: boolean };
export type Sentence = { start: number; end: number };

const norm = (w: string) => w.replace(/[^A-Za-z0-9']/g, "").toLowerCase();

/** Rough syllable count — enough to share a sentence out between its words. */
function syllables(word: string): number {
  const w = norm(word).replace(/[^a-z]/g, "");
  if (!w) return 1;
  let groups = 0;
  let prevVowel = false;
  for (const c of w) {
    const vowel = "aeiouy".includes(c);
    if (vowel && !prevVowel) groups++;
    prevVowel = vowel;
  }
  if (w.endsWith("e") && groups > 1) groups--;
  return Math.max(1, groups);
}

function build() {
  const words: Word[] = [];
  const sentences: Sentence[] = ALIGNMENT.map((s) => ({ start: s.start, end: s.end }));

  const flat = BLOCKS.flatMap((b) => b.split(/(?<=[.!?])\s+/).filter(Boolean));
  if (flat.length !== sentences.length) {
    throw new Error(`script has ${flat.length} sentences but alignment has ${sentences.length}`);
  }

  flat.forEach((sentence, si) => {
    const { start, end } = sentences[si];
    const raw = sentence.split(/\s+/).filter((w) => w !== "—");

    // Trailing punctuation buys a beat, so a comma or dash holds its word longer.
    const weights = raw.map(
      (w) => syllables(w) + (/[.!?]$/.test(w) ? 0.9 : /[,;:—]$/.test(w) ? 0.6 : 0),
    );
    const total = weights.reduce((a, b) => a + b, 0);

    let cursor = start;
    raw.forEach((w, i) => {
      const isLast = i === raw.length - 1;
      const duration = isLast
        ? end - cursor
        : Math.max(6, Math.round(((end - start) * weights[i]) / total));
      words.push({
        text: w.replace(/[—:,.]+$/, "").toUpperCase(),
        start: cursor,
        duration,
        accent: ACCENT.has(norm(w)),
      });
      cursor += duration;
    });
  });

  return { words, sentences };
}

export const { words: TRACK, sentences: SENTENCES } = build();

/** Frame range covering sentences [from..to] inclusive, as [start, length]. */
export const span = (from: number, to = from): [number, number] => {
  const start = SENTENCES[from].start;
  return [start, SENTENCES[to].end - start];
};

/** Split one sentence into `parts` consecutive [start, length] ranges. */
export const splitSentence = (index: number, parts: number): [number, number][] => {
  const { start, end } = SENTENCES[index];
  const step = Math.floor((end - start) / parts);
  return Array.from({ length: parts }, (_, i) => [
    start + i * step,
    i === parts - 1 ? end - (start + i * step) : step,
  ]);
};

/**
 * Frame where the presenter enters. The second voiceover was exported straight
 * from the generator, so it is clean from the first frame and this is 0; the
 * first take was a phone screen recording whose player UI sat over her until
 * 4.6s, which forced a matching trim on both video and clock.
 */
export const AVATAR_IN = 0;

export const CAPTION_END = SENTENCES[SENTENCES.length - 1].end;
export const OUTRO_LENGTH = 100;
export const TOTAL = CAPTION_END + OUTRO_LENGTH;
