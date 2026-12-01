import React from "react";
import { loadFont } from "@remotion/fonts";
import { random, staticFile, useCurrentFrame } from "remotion";

/* Slim copy of the paper-collage kit from the «как худели миллениалы» reel
 * (branch claude/jolly-hopper-xxyjhy, reel/src/collage/kit.tsx): cut-out
 * pieces with a cream margin, halftone fills and stop-motion on twos. */

const CYR = "U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116";
const LAT = "U+0000-00FF, U+2000-206F, U+2190-2193, U+2212";
const face = (family: string, file: string, weight: string) => {
  loadFont({ family, url: staticFile(`fonts/${file}-cyrillic.woff2`), weight, unicodeRange: CYR });
  loadFont({ family, url: staticFile(`fonts/${file}-latin.woff2`), weight, unicodeRange: LAT });
};
face("Golos", "GolosText-500", "500");
face("Golos", "GolosText-800", "800");
face("Unbounded", "Unbounded-800", "800");
face("Caveat", "Caveat-600n", "600");

export const INK = "#14151C";
export const BLUE = "#3D6AE8";
export const LIME = "#D4FF3A";
export const CREAM = "#F4EFE4";
const SHADOW = "rgba(29,22,12,0.26)";

export const useStep = (n = 2) => Math.floor(useCurrentFrame() / n) * n;
export const wob = (seed: string, step: number, amp: number) => (random(`${seed}-${step}`) * 2 - 1) * amp;
export const drop = (frame: number, at: number, hold = 2) => {
  if (frame < at) return null;
  const k = Math.floor((frame - at) / hold);
  return [1, 0.4, -0.07, 0][Math.min(k, 3)];
};

const HALFTONE: Record<string, [string, string, number]> = {
  skin: ["#E9B48E", "#C9855F", 1.9],
  cheek: ["#EE8C8C", "#D2555E", 2.4],
  hair: ["#4A2A1C", "#2A160E", 2.6],
  lilac: ["#BBA7D9", "#9580BD", 2.3],
  jeans: ["#5A79B8", "#3C5A96", 2.4],
  slipper: ["#F4EFE4", "#CFC6B4", 2.2],
  red: ["#D8392F", "#A82219", 2.4],
  blue: ["#3F63C4", "#223D8C", 2.4],
  paperW: ["#F7F4EC", "#E2DCCD", 1.6],
  mint: ["#9ED9C2", "#6FB89C", 2.3],
  yellow: ["#F4D35E", "#D8B23A", 2.3],
  grey: ["#A7A39B", "#77736C", 2.2],
  wood: ["#A9764A", "#855630", 2.4],
  pink: ["#F1A3C0", "#D66D98", 2.2],
};

export const Defs: React.FC = () => (
  <defs>
    {Object.entries(HALFTONE).map(([id, [base, dot, r]]) => (
      <pattern key={id} id={id} width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <rect width="9" height="9" fill={base} />
        <circle cx="4.5" cy="4.5" r={r} fill={dot} />
      </pattern>
    ))}
  </defs>
);

export const Cut: React.FC<React.SVGProps<SVGPathElement> & { d: string; fill: string; edge?: number; flat?: boolean }> = ({
  d, fill, edge = 9, flat, ...rest
}) => (
  <>
    {!flat && fill !== "none" && (
      <path d={d} fill={SHADOW} stroke={SHADOW} strokeWidth={edge} strokeLinejoin="round" transform="translate(5 7)" />
    )}
    <path d={d} fill={fill} stroke={CREAM} strokeWidth={edge} strokeLinejoin="round" paintOrder="stroke" {...rest} />
  </>
);
