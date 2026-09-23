export const FPS = 30;
export const DURATION = 3700; // 123.3 s — the avatar's own track, trimmed after "Ждём вас"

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
 * Boundaries are aligned to the audio that comes with the avatar clip, so the
 * lip sync stays intact: ffmpeg silence detection finds the pauses, the script
 * sentences are fitted between them, and each scene starts on its sentence.
 */
export const SCENES: { id: SceneId; from: number; to: number }[] = [
  { id: "market", from: 0, to: 326 },
  { id: "trials", from: 326, to: 621 },
  { id: "terms", from: 621, to: 979 },
  { id: "doctor", from: 979, to: 1229 },
  { id: "event", from: 1229, to: 1535 },
  { id: "speaker", from: 1535, to: 2245 },
  { id: "agenda", from: 2245, to: 2873 },
  { id: "takeaways", from: 2873, to: 3282 },
  { id: "nodiscipline", from: 3282, to: 3345 },
  { id: "question", from: 3345, to: 3521 },
  { id: "final", from: 3521, to: DURATION },
];

/** The presenter bubble sits bottom-right; type keeps clear of this block. */
export const AVATAR = { size: 470, right: 40, bottom: 240 };
