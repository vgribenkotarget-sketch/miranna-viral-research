// Palette and timing shared across the Reel.
// Warm off-white "browser page" base, rose accents, one hard red reserved for
// the error beat.
export const COLORS = {
  page: "#FBF8F5",
  pageEdge: "#F1EBE5",
  ink: "#1C1917",
  inkSoft: "#6B625C",
  hairline: "#E2D9D2",
  rose: "#D2818C",
  roseDeep: "#B25F6C",
  roseWash: "#F7E9EA",
  error: "#D92D20",
  errorDeep: "#7A1710",
  white: "#FFFFFF",
} as const;

export const FPS = 30;

// Global beat map (frames). Every scene reads from here so retiming is one edit.
export const T = {
  typeStart: 8,
  typeCharEvery: 2.6,
  popFirst: 66,
  popEvery: 16,
  // the add-to-cart run is deliberately fast: click, snatch, next
  clickFirst: 176,
  clickEvery: 22,
  cursorTravel: 9,
  pressAt: 9,
  flightStart: 11,
  flightDur: 12,
  fullBeat: 312,
  errorStart: 336,
  payoffStart: 426,
  // second payoff card (the webinar), as an offset inside the payoff scene
  payoffSecond: 78,
  total: 640,
} as const;

export const SEARCH_QUERY = "как быстро похудеть";

// The webinar the Reel sells at the end. Taken verbatim from the landing page —
// the clinical framing belongs to the speaker, not to Miranna's own voice.
export const WEBINAR = {
  url: "club.miranna.io",
  headline: ["Почему вес встал", "после 30"],
  when: "8 октября · 18:00 МСК",
  format: "онлайн · 30 мин + Q&A",
  speaker: "Евгения Соколова",
  speakerRole: [
    "врач-эндокринолог, главный врач",
    "«Клиники Фомина» в Санкт-Петербурге",
  ],
} as const;
