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
  navy: "#12206A",
  blue: "#2450E0",
  blueLight: "#86A8FF",
  ice: "#EAF0FF",
  sky: "#D6E3FF",
  snow: "#F5F8FF",
  pink: "#E8336F",
  pinkLight: "#FF86AE",
  ink: "#0E1433",
  white: "#FFFFFF",
  tape: "#F4D22A",
};

export type ThemeName = "navy" | "ice" | "sky" | "white";

export type Theme = {
  bg: string;
  text: string;
  number: string;
  muted: string;
  accent: string;
  dots: string;
};

export const THEMES: Record<ThemeName, Theme> = {
  navy: {
    bg: C.navy,
    text: C.snow,
    number: C.blueLight,
    muted: "rgba(245,248,255,0.62)",
    accent: C.pinkLight,
    dots: "rgba(134,168,255,0.45)",
  },
  ice: {
    bg: C.ice,
    text: C.navy,
    number: C.blue,
    muted: "rgba(18,32,106,0.6)",
    accent: C.pink,
    dots: "rgba(36,80,224,0.28)",
  },
  sky: {
    bg: C.sky,
    text: C.navy,
    number: C.blue,
    muted: "rgba(18,32,106,0.62)",
    accent: C.pink,
    dots: "rgba(18,32,106,0.22)",
  },
  white: {
    bg: C.white,
    text: C.navy,
    number: C.blue,
    muted: "rgba(18,32,106,0.58)",
    accent: C.pink,
    dots: "rgba(36,80,224,0.22)",
  },
};
