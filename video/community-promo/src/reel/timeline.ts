export const FPS = 30;
export const DURATION = 3845; // 128.2 s — both avatar parts, lip-synced to the client's read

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

/** Scene cuts sit just before the first word of the block, from the word alignment. */
export const SCENES: { id: SceneId; from: number; to: number }[] = [
  { id: "market", from: 0, to: 340 },
  { id: "trials", from: 340, to: 645 },
  { id: "terms", from: 645, to: 960 },
  { id: "doctor", from: 960, to: 1172 },
  { id: "event", from: 1172, to: 1477 },
  { id: "speaker", from: 1477, to: 2225 },
  { id: "agenda", from: 2225, to: 2814 },
  { id: "takeaways", from: 2814, to: 3307 },
  { id: "nodiscipline", from: 3307, to: 3436 },
  { id: "question", from: 3436, to: 3532 },
  { id: "final", from: 3532, to: DURATION },
];

export const AVATAR = { size: 400, right: 44, bottom: 300 };

/** Footage alone, no layout — the cut breathes between text blocks. */
export const CUTAWAYS: { src: string; from: number; to: number; label?: string; position?: string }[] = [
  { src: "clips/pills-bowl.mp4", from: 0, to: 29, position: "center 45%" },
  { src: "clips/pour.mp4", from: 300, to: 340, position: "center 45%" },
  { src: "clips/handful.mp4", from: 496, to: 526, position: "center 35%" },
  { src: "clips/meal.mp4", from: 2195, to: 2235, position: "center 30%" },
  { src: "clips/tape.mp4", from: 2776, to: 2814, position: "center 35%" },
  { src: "clips/trx.mp4", from: 3270, to: 3307, position: "center 40%" },
];
