import React, { createContext, useContext } from "react";
import { loadFont } from "@remotion/fonts";
import { Img, random, staticFile, useCurrentFrame } from "remotion";

/* Ransom-note faces. Each file set is split per script by Google Fonts, so
 * every family is registered twice with the matching unicode-range. */
const CYR = "U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116";
const LAT =
  "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD";

const face = (family: string, file: string, weight: string) => {
  loadFont({ family, url: staticFile(`fonts/${file}-cyrillic.woff2`), weight, unicodeRange: CYR });
  loadFont({ family, url: staticFile(`fonts/${file}-latin.woff2`), weight, unicodeRange: LAT });
};
face("OldStd", "oldstandardtt", "700");
face("Oswald", "oswald", "700");
face("PTSerif", "ptserif", "700");
face("RubikMono", "rubikmonoone", "400");
loadFont({ family: "Golos", url: staticFile("fonts/golos.woff2"), weight: "100 900" });

export const PAPER = "#DCD2BC";

/*
 * Instagram Reels safe zone on 1080x1920: keep ~250 px clear at the top
 * (Reels label, camera), ~450 px at the bottom (handle, caption, audio),
 * 65-70 px at the sides, and the right-hand like/comment/share rail from
 * mid-screen down. Scenes were drawn full-bleed; ArtBox shrinks the drawn
 * area (y 600-1510) into y 790-1470, x 180-915, and captions sit above it.
 */
export const SAFE = { yearTop: 290, yearSize: 150, capTop: 490, capWidth: 860, capMax: 76 };
const ART_K = 0.75;
export const ArtBox: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div style={{ position: "absolute", inset: 0, transformOrigin: "0 0", transform: `translate(${540 - 540 * ART_K}px, ${790 - 600 * ART_K}px) scale(${ART_K})` }}>
    {children}
  </div>
);
export const INK = "#2B251D";
export const CREAM = "#F4EFE4";

/* ---------------------------------------------------------------- motion */

/** Frame held on twos: the whole piece moves at 15 fps like stop-motion. */
export const useStep = (n = 2) => {
  const f = useCurrentFrame();
  return Math.floor(f / n) * n;
};

/** Hand-placement wobble: a fresh small offset on every held step. */
export const wob = (seed: string, step: number, amp: number) =>
  (random(`${seed}-${step}`) * 2 - 1) * amp;

/**
 * A cut-out dropped onto the page: it lands in three held positions rather
 * than easing, so it reads as moved by hand between exposures.
 * Returns a 0..1 multiplier for the offset still to travel.
 */
export const drop = (frame: number, at: number, hold = 2) => {
  if (frame < at) return null;
  const k = Math.floor((frame - at) / hold);
  return [1, 0.4, -0.07, 0][Math.min(k, 3)];
};

/* ------------------------------------------------------------ svg paper */

/** Shared SVG defs: halftone fills, newsprint fill and the paper shadow. */
export const Defs: React.FC = () => (
  <defs>
    <filter id="lift" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="5" dy="8" stdDeviation="5" floodColor="#1d160c" floodOpacity="0.38" />
    </filter>
    {Object.entries(HALFTONE).map(([id, [base, dot, r]]) => (
      <pattern
        key={id}
        id={id}
        width="9"
        height="9"
        patternUnits="userSpaceOnUse"
        patternTransform="rotate(45)"
      >
        <rect width="9" height="9" fill={base} />
        <circle cx="4.5" cy="4.5" r={r} fill={dot} />
      </pattern>
    ))}
    <pattern id="news" width="330" height="236" patternUnits="userSpaceOnUse">
      <rect width="330" height="236" fill="#EDE6D6" />
      {NEWS_LINES.map((line, i) => (
        <text
          key={i}
          x="4"
          y={14 + i * 14.5}
          fontFamily="PTSerif"
          fontWeight={700}
          fontSize="11.5"
          fill="#4a4236"
          textLength="322"
          lengthAdjust="spacingAndGlyphs"
        >
          {line}
        </text>
      ))}
    </pattern>
  </defs>
);

/** id → [paper colour, dot colour, dot radius]. */
const HALFTONE: Record<string, [string, string, number]> = {
  skin: ["#E9B48E", "#C9855F", 1.9],
  cheek: ["#EE8C8C", "#D2555E", 2.4],
  hair: ["#4A2A1C", "#2A160E", 2.6],
  pink: ["#F1A3C0", "#D66D98", 2.2],
  pinkDeep: ["#E27FA7", "#B8487A", 2.4],
  blue: ["#3F63C4", "#223D8C", 2.4],
  tv: ["#6E4A32", "#4B2F1F", 2.6],
  screen: ["#2E7BD6", "#1B4F9E", 2.2],
  photo: ["#B8AE99", "#6B6252", 3.2],
  gold: ["#F2C230", "#D29A12", 2.3],
  grey: ["#A7A39B", "#77736C", 2.2],
  sofa: ["#3F8A87", "#2A5F5D", 2.6],
  sofaDark: ["#326F6C", "#1F4846", 2.6],
  jeans: ["#5A79B8", "#3C5A96", 2.4],
  tee: ["#9CCBEA", "#74AAD2", 2.2],
  mint: ["#9ED9C2", "#6FB89C", 2.3],
  coral: ["#F08A6C", "#C9634A", 2.3],
  black: ["#34343A", "#1A1A1E", 2.3],
  lilac: ["#BBA7D9", "#9580BD", 2.3],
  greyTop: ["#BDB9B2", "#94908A", 2.3],
  yellow: ["#F4D35E", "#D8B23A", 2.3],
  beige: ["#DCC6A2", "#BBA27B", 2.3],
  green: ["#7DB443", "#5A8C2A", 2.4],
  amber: ["#D0842A", "#A45F14", 2.4],
  paperW: ["#F7F4EC", "#E2DCCD", 1.6],
  red: ["#D8392F", "#A82219", 2.4],
  orange: ["#E98A3B", "#C2651F", 2.4],
  rust: ["#B8452B", "#8E2E1B", 2.4],
  mustard: ["#E2B33C", "#BE8F1F", 2.3],
  bark: ["#7A5238", "#583824", 2.6],
  stone: ["#B9B2A6", "#968E82", 2.2],
  wood: ["#A9764A", "#855630", 2.4],
  puddle: ["#8FA8B8", "#6F8A9C", 2.2],
  wall: ["#D9C2A2", "#BCA27F", 2.2],
  glow: ["#FBD77A", "#F0B94A", 2.0],
  trench: ["#C9A77C", "#A88659", 2.3],
  pigeon: ["#9A98A2", "#75737E", 2.2],
  slipper: ["#F4EFE4", "#CFC6B4", 2.2],
};

const WORDS =
  "программа передач первый канал россия нтв стс тнт понедельник вторник среда сериал новости погода фильм шоу телемагазин звоните сейчас доставка лето купальник фигура пресс диета рецепт гороскоп кроссворд звёзды премьера неделя выпуск вечер утро".split(
    " ",
  );

const line = (seed: number) =>
  Array.from({ length: 9 }, (_, i) => WORDS[Math.floor(random(`w${seed}-${i}`) * WORDS.length)]).join(" ");

const NEWS_LINES = Array.from({ length: 16 }, (_, i) => line(i));

/** A piece of paper: white cut margin under the fill, lifted off the page. */
export const Cut: React.FC<
  React.SVGProps<SVGPathElement> & { d: string; fill: string; edge?: number; flat?: boolean }
> = ({ d, fill, edge = 9, flat, ...rest }) => (
  <>
    {/* Hard offset shadow drawn as a copy: an SVG blur filter per piece is
     * what made the software rasteriser crawl. */}
    {!flat && fill !== "none" && (
      <path d={d} fill={SHADOW} stroke={SHADOW} strokeWidth={edge} strokeLinejoin="round" transform="translate(5 7)" />
    )}
    <path
      d={d}
      fill={fill}
      stroke={CREAM}
      strokeWidth={edge}
      strokeLinejoin="round"
      paintOrder="stroke"
      {...rest}
    />
  </>
);

const SHADOW = "rgba(29,22,12,0.26)";

/* ----------------------------------------------------------- newsprint */

const para = (seed: string, n: number) =>
  Array.from({ length: n }, (_, i) => WORDS[Math.floor(random(`${seed}-${i}`) * WORDS.length)]).join(" ");

/** Page of a 2000s TV weekly: masthead, dense columns, halftone photo slots. */
export const Newsprint: React.FC<{ title?: string; issue?: string; headline?: string; seed: string }> = ({
  title,
  issue = "",
  headline,
  seed,
}) => (
  <div style={{ position: "absolute", inset: 0, background: PAPER, overflow: "hidden" }}>
    {title !== undefined && (
    <>
    <div
      style={{
        position: "absolute",
        top: 36,
        left: 40,
        right: 40,
        textAlign: "center",
        fontFamily: "OldStd",
        fontWeight: 700,
        fontSize: 128,
        lineHeight: 1,
        color: "#5a4f40",
        letterSpacing: 2,
      }}
    >
      {title}
    </div>
    <div style={{ position: "absolute", top: 196, left: 40, right: 40, borderTop: `4px solid #6a5f4e`, borderBottom: `1.5px solid #6a5f4e`, height: 8 }} />
    <div
      style={{
        position: "absolute",
        top: 214,
        left: 40,
        right: 40,
        display: "flex",
        justifyContent: "space-between",
        fontFamily: "PTSerif",
        fontWeight: 700,
        fontSize: 22,
        color: "#6a5f4e",
      }}
    >
      {issue.split("·").map((s) => (
        <span key={s}>{s.trim()}</span>
      ))}
    </div>
    <div style={{ position: "absolute", top: 244, left: 40, right: 40, borderTop: `1.5px solid #6a5f4e` }} />
    <div
      style={{
        position: "absolute",
        top: 258,
        left: 40,
        right: 40,
        fontFamily: "PTSerif",
        fontWeight: 700,
        fontSize: 44,
        color: "#5a4f40",
        textAlign: "center",
        whiteSpace: "nowrap",
      }}
    >
      {headline}
    </div>
    </>
    )}
    <div
      style={{
        position: "absolute",
        top: title === undefined ? 24 : 340,
        left: 40,
        right: 40,
        bottom: 0,
        columnCount: 4,
        columnGap: 22,
        columnRule: "1px solid #9a8f7a",
        fontFamily: "PTSerif",
        fontWeight: 700,
        fontSize: 17,
        lineHeight: 1.3,
        color: "#5b5243",
        textAlign: "justify",
        hyphens: "auto",
      }}
    >
      {Array.from({ length: 30 }, (_, i) => (
        <div key={i} style={{ breakInside: "avoid", marginBottom: 12 }}>
          {i % 5 === 2 ? (
            <div
              style={{
                height: 150 + random(`${seed}-h${i}`) * 110,
                marginBottom: 8,
                backgroundColor: "#bdb29c",
                backgroundImage: "radial-gradient(#6b6252 38%, transparent 42%)",
                backgroundSize: "9px 9px",
                opacity: 0.55,
              }}
            />
          ) : null}
          <div style={{ fontSize: 26, lineHeight: 1.1, marginBottom: 4, textTransform: "uppercase", color: "#4a4236" }}>
            {para(`${seed}-t${i}`, 2)}
          </div>
          {para(`${seed}-p${i}`, 40 + Math.floor(random(`${seed}-n${i}`) * 30))}
        </div>
      ))}
    </div>
    {/* Paper grain, re-seeded every other frame so the page "boils" like film. */}
    <Grain />
  </div>
);

const Grain: React.FC = () => {
  return (
    <Img
      src={staticFile(`grainA0.png`)}
      style={{ position: "absolute", inset: 0, width: "100%", height: "100%", }}
    />
  );
};

/* ---------------------------------------------------------- ransom note */

export type LetterStyle = { bg: string; fg: string };
/** Reels can swap the cut-letter colours to set themselves apart within the series. */
export const LetterPalette = createContext<LetterStyle[] | null>(null);

const LETTER_STYLES: LetterStyle[] = [
  { bg: "#F2C230", fg: "#1A1A1A" },
  { bg: "#C8322B", fg: "#F4EFE4" },
  { bg: "#2B4C9B", fg: "#F4EFE4" },
  { bg: "#1A1A1A", fg: "#F4EFE4" },
  { bg: "#F4EFE4", fg: "#1A1A1A" },
  { bg: "#E8B4B8", fg: "#1A1A1A" },
  { bg: "#F4EFE4", fg: "#C8322B" },
];
const LETTER_FONTS = [
  { family: "OldStd", weight: 700, scale: 1 },
  { family: "Oswald", weight: 700, scale: 1.05 },
  { family: "PTSerif", weight: 700, scale: 1 },
  { family: "RubikMono", weight: 400, scale: 0.8 },
  { family: "Golos", weight: 900, scale: 0.95 },
];

/** Jagged scissor cut: a quad with a few nicks along each side. */
const scissor = (seed: string) => {
  const r = (k: string, a: number) => (random(`${seed}-${k}`) * a).toFixed(1);
  return `polygon(${r("a", 7)}% ${r("b", 8)}%, 48% ${r("c", 5)}%, ${100 - +r("d", 7)}% ${r("e", 9)}%, ${
    100 - +r("f", 5)
  }% 52%, ${100 - +r("g", 8)}% ${100 - +r("h", 7)}%, 50% ${100 - +r("i", 5)}%, ${r("j", 8)}% ${
    100 - +r("k", 9)
  }%, ${r("l", 5)}% 49%)`;
};

/**
 * Letters cut from different magazines and pasted one at a time.
 * `at` is the frame the first letter lands, `rate` frames per letter.
 */
export const Ransom: React.FC<{
  lines: string[];
  at: number;
  rate?: number;
  size: number;
  seed: string;
  style?: React.CSSProperties;
}> = ({ lines, at, rate = 2, size, seed, style }) => {
  const frame = useCurrentFrame();
  const palette = useContext(LetterPalette) ?? LETTER_STYLES;
  let n = 0;
  return (
    <div style={{ position: "absolute", display: "flex", flexDirection: "column", alignItems: "center", gap: size * 0.12, ...style }}>
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", alignItems: "center", gap: size * 0.04 }}>
          {[...ln].map((ch, ci) => {
            const i = n++;
            if (ch === " ") return <div key={ci} style={{ width: size * 0.32 }} />;
            const landed = at + i * rate;
            if (frame < landed) return <div key={ci} style={{ visibility: "hidden", width: size * 0.7 }} />;
            const k = `${seed}-${i}`;
            const st = palette[Math.floor(random(`${k}c`) * palette.length)];
            const ft = LETTER_FONTS[Math.floor(random(`${k}f`) * LETTER_FONTS.length)];
            const sz = size * ft.scale * (0.86 + random(`${k}s`) * 0.24);
            const rot = (random(`${k}r`) * 2 - 1) * 7;
            const dy = (random(`${k}y`) * 2 - 1) * size * 0.06;
            // Slapped down: one exposure oversized, then flat on the page.
            const pop = frame - landed < 2 ? 1.22 : 1;
            const box: React.CSSProperties = {
              fontFamily: ft.family,
              fontWeight: ft.weight,
              fontSize: sz,
              lineHeight: 1,
              padding: `${sz * 0.1}px ${sz * 0.12}px ${sz * 0.06}px`,
              clipPath: scissor(k),
              textTransform: "uppercase",
            };
            return (
              <div
                key={ci}
                style={{
                  position: "relative",
                  transform: `translateY(${dy}px) rotate(${rot}deg) scale(${pop})`,
                }}
              >
                {/* Shadow as a second cut of the same shape: cheaper than a CSS filter. */}
                <div style={{ ...box, position: "absolute", left: 3, top: 5, background: "rgba(29,22,12,0.3)", color: "transparent" }}>
                  {ch}
                </div>
                <div style={{ ...box, position: "relative", background: st.bg, color: st.fg }}>{ch}</div>
              </div>
            );
          })}
        </div>
      ))}
    </div>
  );
};

/* ------------------------------------------------------------- captions */

export type Phrase = { at: number; lines: string[] };

/** Sequential ransom captions: each phrase replaces the previous one. */
export const Captions: React.FC<{ phrases: Phrase[]; top?: number; seed: string; max?: number }> = ({
  phrases,
  top = SAFE.capTop,
  seed,
  max = SAFE.capMax,
}) => {
  const frame = useCurrentFrame();
  const i = phrases.findIndex((p, k) => frame >= p.at && (k === phrases.length - 1 || frame < phrases[k + 1].at));
  if (i < 0 || phrases[i].lines.length === 0) return null;
  const p = phrases[i];
  const longest = Math.max(...p.lines.map((l) => l.length));
  const size = Math.min(max, SAFE.capWidth / (longest * 0.8));
  return <Ransom key={i} lines={p.lines} at={p.at} rate={1} size={size} seed={`${seed}-${i}`} style={{ top, left: 0, right: 0 }} />;
};

/** A line of body text cut out of a paper and pasted as one strip. */
export const Strip: React.FC<{
  text: string;
  at: number;
  top: number;
  rot?: number;
  size?: number;
  bg?: string;
  fg?: string;
}> = ({ text, at, top, rot = -1.5, size = 50, bg = CREAM, fg = INK }) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const pop = frame - at < 2 ? 1.12 : 1;
  const box: React.CSSProperties = {
    fontFamily: "PTSerif",
    fontWeight: 700,
    fontSize: size,
    padding: `${size * 0.2}px ${size * 0.5}px ${size * 0.16}px`,
    clipPath: "polygon(0 6%, 22% 0, 51% 5%, 78% 0, 100% 4%, 99% 96%, 70% 100%, 40% 95%, 12% 100%, 1% 94%)",
    letterSpacing: 1,
    whiteSpace: "nowrap",
  };
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, display: "flex", justifyContent: "center" }}>
      <div style={{ position: "relative", transform: `rotate(${rot}deg) scale(${pop})` }}>
        <div style={{ ...box, position: "absolute", left: 4, top: 6, background: "rgba(29,22,12,0.3)", color: "transparent" }}>{text}</div>
        <div style={{ ...box, position: "relative", background: bg, color: fg }}>{text}</div>
      </div>
    </div>
  );
};

/** Rubber stamp slammed onto the page. */
export const Stamp: React.FC<{ text: string; at: number; top: number; left?: number; right?: number; rot?: number; size?: number }> = ({
  text,
  at,
  top,
  left,
  right,
  rot = -8,
  size = 50,
}) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const k = frame - at;
  const scale = k < 2 ? 1.7 : k < 4 ? 0.94 : 1;
  return (
    <div style={{ position: "absolute", top, left, right, transform: `rotate(${rot}deg) scale(${scale})` }}>
      <div
        style={{
          border: `${size * 0.14}px solid #C8322B`,
          outline: `${size * 0.06}px solid #C8322B`,
          outlineOffset: size * 0.1,
          padding: `${size * 0.12}px ${size * 0.36}px ${size * 0.04}px`,
          fontFamily: "RubikMono",
          fontSize: size,
          color: "#C8322B",
          background: "rgba(244,239,228,0.78)",
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </div>
  );
};
