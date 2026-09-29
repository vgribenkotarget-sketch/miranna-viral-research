import { continueRender, delayRender, staticFile } from "remotion";

// Fonts are bundled locally (OFL, from github.com/google/fonts) so rendering works offline.
export const sans = "Montserrat";
export const serif = "Playfair Display";

const faces = [
  new FontFace(sans, `url(${staticFile("fonts/Montserrat.ttf")})`, { weight: "100 900" }),
  new FontFace(serif, `url(${staticFile("fonts/PlayfairDisplay-Italic.ttf")})`, { weight: "400 900", style: "italic" }),
];
const handle = delayRender("fonts");
Promise.all(faces.map((f) => f.load()))
  .then((loaded) => {
    loaded.forEach((f) => document.fonts.add(f));
    continueRender(handle);
  })
  .catch((err) => console.error(err));

export const C = {
  wine: "#5B0B34",
  wineDeep: "#3E0623",
  berry: "#E5145F",
  berryLight: "#FF3D7F",
  blush: "#FFDCCF",
  pink: "#F7C8DA",
  cream: "#F6EEE3",
  ink: "#24101A",
  white: "#FFFFFF",
  tape: "#F4D22A",
};

export type ThemeName = "wine" | "blush" | "pink" | "cream";

export type Theme = {
  bg: string;
  text: string;
  number: string;
  muted: string;
  accent: string;
  dots: string;
};

export const THEMES: Record<ThemeName, Theme> = {
  wine: {
    bg: C.wine,
    text: C.cream,
    number: C.berryLight,
    muted: "rgba(246,238,227,0.62)",
    accent: C.berryLight,
    dots: "rgba(255,61,127,0.55)",
  },
  blush: {
    bg: C.blush,
    text: C.wine,
    number: C.berry,
    muted: "rgba(91,11,52,0.6)",
    accent: C.berry,
    dots: "rgba(229,20,95,0.35)",
  },
  pink: {
    bg: C.pink,
    text: C.wine,
    number: C.wine,
    muted: "rgba(91,11,52,0.6)",
    accent: C.berry,
    dots: "rgba(91,11,52,0.28)",
  },
  cream: {
    bg: C.cream,
    text: C.wine,
    number: C.berry,
    muted: "rgba(91,11,52,0.58)",
    accent: C.berry,
    dots: "rgba(229,20,95,0.3)",
  },
};
