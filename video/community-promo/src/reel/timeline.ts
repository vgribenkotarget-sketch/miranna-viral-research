export const FPS = 30;
export const DURATION = 3845; // 128.2 s — both avatar parts joined, lip-synced to the client's own read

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

/** Scene boundaries follow the sentence alignment of the joined voice track. */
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

/** Presenter bubble, bottom-right. Type and captions keep clear of this block. */
export const AVATAR = { size: 420, right: 40, bottom: 250 };

/** Full-frame cutaways: footage alone, no layout, cut in on the beat. */
export const CUTAWAYS: { src: string; from: number; to: number; label?: string; position?: string }[] = [
  { src: "clips/pills-bowl.mp4", from: 0, to: 28, position: "center 45%" },
  { src: "clips/pour.mp4", from: 268, to: 309, label: "нам это продают", position: "center 45%" },
  { src: "clips/handful.mp4", from: 452, to: 479, position: "center 35%" },
  { src: "clips/tape.mp4", from: 2940, to: 2974, position: "center 35%" },
  { src: "clips/trx.mp4", from: 3440, to: 3475, position: "center 40%" },
];
