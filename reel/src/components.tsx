import React from "react";
import {
  AbsoluteFill,
  Img,
  Sequence,
  interpolate,
  random,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  Easing,
} from "remotion";
import { Video } from "@remotion/media";
import { C, anton, mont } from "./theme";

/* ------------------------------------------------------------------ *
 * Backgrounds
 * ------------------------------------------------------------------ */

export const Rays: React.FC<{
  color?: string;
  count?: number;
  speed?: number;
  opacity?: number;
}> = ({ color = C.lime, count = 24, speed = 0.35, opacity = 0.85 }) => {
  const frame = useCurrentFrame();
  const step = 360 / count;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity }}>
      <div
        style={{
          width: 3000,
          height: 3000,
          transform: `rotate(${frame * speed}deg)`,
          position: "relative",
        }}
      >
        {new Array(count).fill(0).map((_, i) =>
          i % 2 === 0 ? (
            <div
              key={i}
              style={{
                position: "absolute",
                inset: 0,
                background: `conic-gradient(from ${i * step}deg, ${color} 0deg, ${color} ${step * 0.55}deg, transparent ${step * 0.55}deg, transparent 360deg)`,
                maskImage: "radial-gradient(circle, transparent 6%, black 30%)",
                WebkitMaskImage: "radial-gradient(circle, transparent 6%, black 30%)",
              }}
            />
          ) : null,
        )}
      </div>
    </AbsoluteFill>
  );
};

/** Animated film grain — an SVG turbulence whose seed advances per frame. */
export const Grain: React.FC<{ opacity?: number }> = ({ opacity = 0.16 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ opacity, mixBlendMode: "overlay", pointerEvents: "none" }}>
      <svg width="100%" height="100%">
        <filter id={`grain-${frame % 6}`}>
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.85"
            numOctaves={2}
            seed={frame % 6}
            stitchTiles="stitch"
          />
        </filter>
        <rect width="100%" height="100%" filter={`url(#grain-${frame % 6})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** Halftone dot field — reads as print texture behind the cutouts. */
export const Dots: React.FC<{ color?: string; size?: number; opacity?: number }> = ({
  color = "rgba(255,255,255,0.35)",
  size = 26,
  opacity = 1,
}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        opacity,
        backgroundImage: `radial-gradient(${color} 3px, transparent 3.5px)`,
        backgroundSize: `${size}px ${size}px`,
        backgroundPosition: `${(frame * 0.6) % size}px ${(frame * 0.4) % size}px`,
      }}
    />
  );
};

/* ------------------------------------------------------------------ *
 * Motion helpers
 * ------------------------------------------------------------------ */

/** Camera shake driven by deterministic per-frame randomness. */
export const Shake: React.FC<{
  amount?: number;
  seed?: string;
  children: React.ReactNode;
}> = ({ amount = 8, seed = "s", children }) => {
  const frame = useCurrentFrame();
  const x = (random(`${seed}x${Math.floor(frame / 2)}`) - 0.5) * amount;
  const y = (random(`${seed}y${Math.floor(frame / 2)}`) - 0.5) * amount;
  const r = (random(`${seed}r${Math.floor(frame / 3)}`) - 0.5) * (amount * 0.08);
  return (
    <AbsoluteFill style={{ transform: `translate(${x}px, ${y}px) rotate(${r}deg)` }}>
      {children}
    </AbsoluteFill>
  );
};

/** 2-frame colour flash — the cut punctuation used between scenes. */
export const Flash: React.FC<{ at: number; color?: string; len?: number }> = ({
  at,
  color = C.white,
  len = 3,
}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [at, at + 1, at + len], [0, 0.9, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  if (o <= 0) return null;
  return <AbsoluteFill style={{ background: color, opacity: o, mixBlendMode: "screen" }} />;
};

/* ------------------------------------------------------------------ *
 * Footage
 * ------------------------------------------------------------------ */

/** Full-bleed clip with a slow punch-in and an optional colour wash. */
export const FilmClip: React.FC<{
  src: string;
  trimBefore?: number;
  from?: number;
  to?: number;
  duration: number;
  wash?: string;
  washOpacity?: number;
  saturate?: number;
  contrast?: number;
  blur?: number;
  objectPosition?: string;
}> = ({
  src,
  trimBefore = 0,
  from = 1.0,
  to = 1.14,
  duration,
  wash,
  washOpacity = 0.3,
  saturate = 1.25,
  contrast = 1.08,
  blur = 0,
  objectPosition = "center center",
}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, duration], [from, to], {
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.25, 0.1, 0.25, 1),
  });
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${scale})` }}>
        <Video
          src={staticFile(src)}
          trimBefore={trimBefore}
          muted
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            objectPosition,
            filter: `saturate(${saturate}) contrast(${contrast})${blur ? ` blur(${blur}px)` : ""}`,
          }}
        />
      </AbsoluteFill>
      {wash ? (
        <AbsoluteFill
          style={{ background: wash, opacity: washOpacity, mixBlendMode: "color" }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ *
 * Sticker cutouts — the bold-outline treatment from the reference
 * ------------------------------------------------------------------ */

export const Sticker: React.FC<{
  src: string;
  height: number;
  x?: number;
  y?: number;
  rotate?: number;
  delay?: number;
  damping?: number;
  drift?: number;
  glow?: string;
  flip?: boolean;
  instant?: boolean;
}> = ({
  src,
  height,
  x = 0,
  y = 0,
  rotate = 0,
  delay = 0,
  damping = 13,
  drift = 0,
  glow,
  flip = false,
  instant = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Shots only a few frames long have no room for a spring — snap in instead.
  const pop = instant
    ? interpolate(frame - delay, [0, 3], [0.55, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : spring({ frame: frame - delay, fps, config: { damping, mass: 0.7 } });
  const scale = instant
    ? interpolate(pop, [0.55, 1], [0.9, 1])
    : interpolate(pop, [0, 1], [0.62, 1]);
  const rot = interpolate(pop, [0, 1], [rotate - 9, rotate]);
  const float = drift ? Math.sin((frame - delay) / 14) * drift : 0;

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <Img
        src={staticFile(src)}
        style={{
          height,
          transform: `translate(${x}px, ${y + float}px) scale(${scale}) rotate(${rot}deg) scaleX(${flip ? -1 : 1})`,
          opacity: instant || pop > 0.02 ? 1 : 0,
          filter: glow
            ? `drop-shadow(0 0 34px ${glow}) drop-shadow(0 24px 46px rgba(0,0,0,0.55))`
            : "drop-shadow(0 24px 46px rgba(0,0,0,0.55))",
        }}
      />
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ *
 * Type
 * ------------------------------------------------------------------ */

/** Heavy display line that punches in, with a thick contour stroke. */
export const PunchLine: React.FC<{
  text: string;
  size: number;
  color?: string;
  stroke?: string;
  strokeWidth?: number;
  delay?: number;
  rotate?: number;
  shadow?: string;
}> = ({
  text,
  size,
  color = C.lime,
  stroke,
  strokeWidth = 0,
  delay = 0,
  rotate = 0,
  shadow,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 11, mass: 0.6 } });
  const scale = interpolate(s, [0, 1], [1.55, 1]);
  const opacity = interpolate(s, [0, 0.22], [0, 1], { extrapolateRight: "clamp" });

  return (
    <div
      style={{
        fontFamily: anton,
        fontSize: size,
        lineHeight: 0.88,
        letterSpacing: "-0.015em",
        color,
        textTransform: "uppercase",
        transform: `scale(${scale}) rotate(${rotate}deg)`,
        opacity,
        WebkitTextStroke: strokeWidth ? `${strokeWidth}px ${stroke}` : undefined,
        paintOrder: "stroke fill",
        textShadow: shadow ?? "0 10px 30px rgba(0,0,0,0.45)",
        whiteSpace: "pre-line",
        textAlign: "center",
      }}
    >
      {text}
    </div>
  );
};

/** One word at a time, karaoke-style, near the lower third. */
export const WordBurst: React.FC<{
  words: string[];
  perWord: number;
  startAt?: number;
  bottom?: number;
  size?: number;
  color?: string;
  accent?: string;
}> = ({
  words,
  perWord,
  startAt = 0,
  bottom = 300,
  size = 118,
  color = C.white,
  accent = C.magenta,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const idx = Math.floor((frame - startAt) / perWord);
  if (idx < 0 || idx >= words.length) return null;

  const local = frame - startAt - idx * perWord;
  const s = spring({ frame: local, fps, config: { damping: 10, mass: 0.5 } });
  const scale = interpolate(s, [0, 1], [1.45, 1]);
  const word = words[idx];
  const isAccent = word.startsWith("*");
  const label = isAccent ? word.slice(1) : word;

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: bottom }}>
      <div
        style={{
          fontFamily: anton,
          fontSize: size,
          lineHeight: 1,
          letterSpacing: "0.005em",
          color: isAccent ? accent : color,
          textTransform: "uppercase",
          WebkitTextStroke: `9px ${C.ink}`,
          paintOrder: "stroke fill",
          transform: `scale(${scale})`,
          textShadow: `0 0 42px ${isAccent ? accent : "rgba(0,229,255,0.85)"}`,
          textAlign: "center",
          padding: "0 80px",
        }}
      >
        {label}
      </div>
    </AbsoluteFill>
  );
};

/** Scrolling marquee strip. */
export const Ticker: React.FC<{
  text: string;
  y: number;
  bg?: string;
  color?: string;
  rotate?: number;
  speed?: number;
  size?: number;
}> = ({ text, y, bg = C.lime, color = C.ink, rotate = -3, speed = 6, size = 56 }) => {
  const frame = useCurrentFrame();
  const unit = `${text}   ★   `;
  const shift = (frame * speed) % 900;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start" }}>
      <div
        style={{
          position: "absolute",
          top: y,
          left: -140,
          width: 1360,
          background: bg,
          transform: `rotate(${rotate}deg)`,
          overflow: "hidden",
          borderTop: `6px solid ${C.ink}`,
          borderBottom: `6px solid ${C.ink}`,
          padding: "14px 0",
        }}
      >
        <div
          style={{
            whiteSpace: "nowrap",
            transform: `translateX(${-shift}px)`,
            fontFamily: mont,
            fontWeight: 900,
            fontSize: size,
            letterSpacing: "0.06em",
            color,
          }}
        >
          {unit.repeat(10)}
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** Small stroked label chip. */
export const Chip: React.FC<{
  text: string;
  color?: string;
  bg?: string;
  delay?: number;
  rotate?: number;
  style?: React.CSSProperties;
}> = ({ text, color = C.ink, bg = C.cyan, delay = 0, rotate = 0, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 12, mass: 0.5 } });
  return (
    <div
      style={{
        position: "absolute",
        fontFamily: mont,
        fontWeight: 900,
        fontSize: 40,
        letterSpacing: "0.1em",
        color,
        background: bg,
        padding: "14px 28px",
        border: `6px solid ${C.ink}`,
        transform: `rotate(${rotate}deg) scale(${interpolate(s, [0, 1], [0.4, 1])})`,
        opacity: s > 0.03 ? 1 : 0,
        ...style,
      }}
    >
      {text}
    </div>
  );
};

/** Row of chevrons sliding across — the "keep moving" graphic beat. */
export const Chevrons: React.FC<{
  y: number;
  color?: string;
  speed?: number;
  count?: number;
}> = ({ y, color = C.cyan, speed = 9, count = 9 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      {new Array(count).fill(0).map((_, i) => {
        const x = ((i * 150 + frame * speed) % (1080 + 300)) - 150;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: 62,
              height: 110,
              borderRight: `20px solid ${color}`,
              borderTop: `20px solid ${color}`,
              transform: "rotate(45deg)",
              opacity: 0.9,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

/** Thick outlined frame used around split panels. */
export const Panel: React.FC<{
  top: number;
  height: number;
  delay?: number;
  children: React.ReactNode;
}> = ({ top, height, delay = 0, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 14, mass: 0.6 } });
  const x = interpolate(s, [0, 1], [1200, 0]);
  return (
    <div
      style={{
        position: "absolute",
        top,
        left: 0,
        width: 1080,
        height,
        overflow: "hidden",
        transform: `translateX(${delay % 2 === 0 ? x : -x}px)`,
        border: `10px solid ${C.white}`,
        boxSizing: "border-box",
      }}
    >
      {children}
    </div>
  );
};

export const Scene: React.FC<{
  from: number;
  durationInFrames: number;
  children: React.ReactNode;
}> = ({ from, durationInFrames, children }) => (
  <Sequence from={from} durationInFrames={durationInFrames} premountFor={30}>
    {children}
  </Sequence>
);
