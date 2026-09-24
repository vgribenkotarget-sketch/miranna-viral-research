import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

/* Fonts are bundled in public/ so rendering never depends on the network. */
export const anton = "Anton";
export const mont = "Montserrat";

loadFont({ family: anton, url: staticFile("fonts/anton-latin.woff2"), weight: "400" });
loadFont({ family: mont, url: staticFile("fonts/montserrat-latin.woff2"), weight: "100 900" });

export const C = {
  ink: "#0A0118",
  magenta: "#FF1E8E",
  lime: "#D6FF2E",
  cyan: "#00E5FF",
  violet: "#6B2BFF",
  white: "#FFFFFF",
} as const;

/** 1080x1920 safe area, per the vertical-video layout rules. */
export const SAFE = { x: 80, y: 100 } as const;

export const FPS = 30;
export const W = 1080;
export const H = 1920;
