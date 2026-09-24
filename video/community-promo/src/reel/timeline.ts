export const FPS = 30;
export const DURATION = 3390; // 113 s — normal speed, the Sydney block cut out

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
  { id: "market", from: 0, to: 336 },
  { id: "terms", from: 336, to: 649 },
  { id: "doctor", from: 649, to: 864 },
  { id: "event", from: 864, to: 1170 },
  { id: "speaker", from: 1170, to: 1918 },
  { id: "agenda", from: 1918, to: 2506 },
  { id: "takeaways", from: 2506, to: 3002 },
  { id: "nodiscipline", from: 3002, to: 3133 },
  { id: "question", from: 3133, to: 3225 },
  { id: "final", from: 3225, to: DURATION },
];

/** Presenter bubble bottom-right; captions live in the bottom-left quadrant. */
export const AVATAR = { size: 400, right: 44, bottom: 300 };

export const CUTAWAYS: { src: string; from: number; to: number; label?: string; position?: string }[] = [
  { src: "clips/pills-bowl.mp4", from: 0, to: 29, position: "center 45%" },
  { src: "clips/handful.mp4", from: 296, to: 336, position: "center 35%" },
  { src: "clips/tape.mp4", from: 2466, to: 2506, position: "center 35%" },
];
