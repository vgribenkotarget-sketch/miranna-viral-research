export const FPS = 30;
export const DURATION = 2300; // 76.7 s — the Sydney block cut out, everything at 1.5x

export type SceneId =
  | "market"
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
  { id: "market", from: 0, to: 233 },
  { id: "terms", from: 233, to: 428 },
  { id: "doctor", from: 428, to: 578 },
  { id: "event", from: 578, to: 770 },
  { id: "speaker", from: 770, to: 1285 },
  { id: "agenda", from: 1285, to: 1684 },
  { id: "takeaways", from: 1684, to: 2034 },
  { id: "nodiscipline", from: 2034, to: 2118 },
  { id: "question", from: 2118, to: 2178 },
  { id: "final", from: 2178, to: DURATION },
];

/** Presenter bubble bottom-right; captions live in the bottom-left quadrant. */
export const AVATAR = { size: 400, right: 44, bottom: 300 };
export const AVATAR_RATE = 1.5;

export const CUTAWAYS: { src: string; from: number; to: number; label?: string; position?: string }[] = [
  { src: "clips/pills-bowl.mp4", from: 0, to: 20, position: "center 45%" },
  { src: "clips/handful.mp4", from: 200, to: 233, position: "center 35%" },
  { src: "clips/tape.mp4", from: 1650, to: 1684, position: "center 35%" },
];
