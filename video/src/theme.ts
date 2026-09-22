// Palette and timing shared across the Reel.
// Warm off-white "browser page" base, rose accents, one hard red reserved for the error beat.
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
  popFirst: 76,
  popEvery: 20,
  clickFirst: 205,
  clickEvery: 35,
  // a click resolves as: cursor travel -> press -> flight into the cart
  cursorTravel: 14,
  pressAt: 14,
  flightStart: 18,
  flightDur: 17,
  fullBeat: 418,
  errorStart: 452,
  payoffStart: 542,
  total: 700,
} as const;

export const SEARCH_QUERY = "how to lose weight fast";
