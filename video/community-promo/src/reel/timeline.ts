export const FPS = 30;
export const DURATION = 3850; // 128.3 s — both voiceover parts, joined

export type SceneId =
  | "market"
  | "trials"
  | "terms"
  | "doctor"
  | "event"
  | "speaker"
  | "agenda"
  | "takeaways"
  | "nodiscipline"
  | "question"
  | "final";

/**
 * Boundaries come from aligning every sentence of the script to the joined
 * voiceover: ffmpeg silence detection gives the real pauses, the sentences are
 * fitted between them by length. Each scene starts on the sentence it shows.
 */
export const SCENES: { id: SceneId; from: number; to: number }[] = [
  { id: "market", from: 0, to: 309 },
  { id: "trials", from: 309, to: 620 },
  { id: "terms", from: 620, to: 963 },
  { id: "doctor", from: 963, to: 1241 },
  { id: "event", from: 1241, to: 1492 },
  { id: "speaker", from: 1492, to: 2316 },
  { id: "agenda", from: 2316, to: 2974 },
  { id: "takeaways", from: 2974, to: 3475 },
  { id: "nodiscipline", from: 3475, to: 3570 },
  { id: "question", from: 3570, to: 3708 },
  { id: "final", from: 3708, to: DURATION },
];

// Bottom-right block stays empty: the avatar is composited there later.
export const AVATAR_ZONE = { width: 520, height: 560 };
