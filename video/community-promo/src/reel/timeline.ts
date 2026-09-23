export const FPS = 30;
export const DURATION = 2400; // 80 s, matches the voiceover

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

export const SCENES: { id: SceneId; from: number; to: number }[] = [
  { id: "market", from: 0, to: 205 },
  { id: "trials", from: 205, to: 383 },
  { id: "terms", from: 383, to: 577 },
  { id: "doctor", from: 577, to: 730 },
  { id: "event", from: 730, to: 901 },
  { id: "speaker", from: 901, to: 1408 },
  { id: "agenda", from: 1408, to: 1830 },
  { id: "takeaways", from: 1830, to: 2167 },
  { id: "nodiscipline", from: 2167, to: 2228 },
  { id: "question", from: 2228, to: 2321 },
  { id: "final", from: 2321, to: DURATION },
];

// Bottom-right block stays empty: the avatar is composited there later.
export const AVATAR_ZONE = { width: 520, height: 560 };
