export const C = {
  blue: "#2B45F0",
  blueDeep: "#1B2FBE",
  mint: "#3DE5A8",
  coral: "#F4674B",
  ink: "#0D1017",
  inkSoft: "#5A6275",
  paper: "#FFFFFF",
  soft: "#EDF1FD",
  line: "#DCE3F7",
};

export const F = {
  sans: "Inter, system-ui, sans-serif",
  serif: "'Instrument Serif', Georgia, serif",
};

export const SAFE = { side: 90, top: 120, bottom: 130 };

export const SCENES = [
  { id: "noise", duration: 135 },
  { id: "gap", duration: 105 },
  { id: "reveal", duration: 115 },
  { id: "research", duration: 145 },
  { id: "gadgets", duration: 170 },
  { id: "guides", duration: 170 },
  { id: "voices", duration: 255 },
  { id: "cta", duration: 145 },
] as const;

export const TRANSITION = 12;

export const TOTAL =
  SCENES.reduce((acc, s) => acc + s.duration, 0) -
  (SCENES.length - 1) * TRANSITION;
