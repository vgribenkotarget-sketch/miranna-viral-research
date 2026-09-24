import React from "react";
import {
  AbsoluteFill,
  interpolate,
  Loop,
  OffthreadVideo,
  random,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { C, F } from "../promo/theme";
import { CAPTIONS } from "./captions";
import { AVATAR, AVATAR_RATE, DURATION } from "./timeline";

export const INK = "#080A10";

/** Slow-drifting dot grid — keeps dark frames alive without a bright background. */
export const Grid: React.FC<{ color?: string; opacity?: number }> = ({
  color = "#ffffff",
  opacity = 0.07,
}) => {
  const frame = useCurrentFrame();
  const shift = (frame * 0.35) % 90;
  return (
    <AbsoluteFill
      style={{
        opacity,
        backgroundImage: `radial-gradient(${color} 2px, transparent 2px)`,
        backgroundSize: "90px 90px",
        backgroundPosition: `${shift}px ${shift * 0.6}px`,
      }}
    />
  );
};

export const Vignette: React.FC<{ strength?: number }> = ({ strength = 0.55 }) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 40%, rgba(0,0,0,${strength}) 100%)`,
    }}
  />
);

/** Per-frame film grain. Cheap, and it removes the "flat slide" feel. */
export const Grain: React.FC<{ opacity?: number }> = ({ opacity = 0.16 }) => {
  const frame = useCurrentFrame();
  const seed = Math.floor(random(`grain-${frame}`) * 1000);
  return (
    <AbsoluteFill style={{ opacity, mixBlendMode: "overlay", pointerEvents: "none" }}>
      <svg width="100%" height="100%">
        <filter id={`n${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} />
        </filter>
        <rect width="100%" height="100%" filter={`url(#n${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};

export const Progress: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start" }}>
      <div style={{ height: 8, backgroundColor: "rgba(255,255,255,0.14)" }}>
        <div
          style={{
            height: "100%",
            width: `${Math.min(1, frame / DURATION) * 100}%`,
            backgroundColor: C.mint,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

/** Brand strip lives bottom-LEFT: the avatar takes the bottom-right corner. */
export const Brand: React.FC<{ dark?: boolean }> = ({ dark = true }) => (
  <div
    style={{
      position: "absolute",
      left: 84,
      bottom: 96,
      display: "flex",
      alignItems: "center",
      gap: 16,
      fontFamily: F.sans,
      fontSize: 26,
      fontWeight: 700,
      letterSpacing: 2.2,
      textTransform: "uppercase",
      color: dark ? "rgba(255,255,255,0.55)" : "rgba(13,16,23,0.45)",
    }}
  >
    <span
      style={{
        width: 12,
        height: 12,
        borderRadius: 6,
        backgroundColor: C.mint,
        display: "inline-block",
      }}
    />
    Miranna · биохакинг-клуб
  </div>
);

/** Fade a scene in and out so cuts read as edits, not slides. */
export const useSceneFade = (frame: number, duration: number, len = 7) =>
  interpolate(frame, [0, len, duration - len, duration], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/**
 * Stock footage layer: covers the frame, graded towards the brand palette and
 * darkened so white type stays readable on top.
 */
export const Clip: React.FC<{
  src: string;
  startFrom?: number;
  darken?: number;
  position?: string;
  opacity?: number;
  zoom?: number;
  loopFrames?: number;
}> = ({
  src,
  startFrom = 0,
  darken = 0.62,
  position = "center",
  opacity = 1,
  zoom = 0.05,
  loopFrames,
}) => {
  const frame = useCurrentFrame();
  const scale = 1 + zoom - (frame / 900) * zoom;
  const video = (
    <OffthreadVideo
      src={staticFile(src)}
      startFrom={startFrom}
      muted
      style={{
        width: "100%",
        height: "100%",
        objectFit: "cover",
        objectPosition: position,
        filter: "saturate(0.82) contrast(1.06)",
      }}
    />
  );
  return (
    <AbsoluteFill style={{ opacity, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${scale})` }}>
        {loopFrames ? <Loop durationInFrames={loopFrames}>{video}</Loop> : video}
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: `linear-gradient(180deg, rgba(8,10,16,${darken + 0.1}) 0%, rgba(8,10,16,${darken}) 45%, rgba(8,10,16,${darken + 0.18}) 100%)`,
        }}
      />
      {/* Horizontal scrim: type sits on the left, so the right side of the shot stays bright. */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(100deg, rgba(8,10,16,0.72) 0%, rgba(8,10,16,0.45) 48%, rgba(8,10,16,0.05) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};

/** A word slapped onto the footage, like a supermarket sticker. */
export const Sticker: React.FC<{
  children: React.ReactNode;
  color?: string;
  rotate?: number;
  size?: number;
  scale?: number;
}> = ({ children, color = C.coral, rotate = -5, size = 96, scale = 1 }) => (
  <div
    style={{
      display: "inline-block",
      backgroundColor: color,
      color: "#fff",
      padding: "22px 44px",
      borderRadius: 18,
      fontSize: size,
      fontWeight: 900,
      letterSpacing: 2,
      textTransform: "uppercase",
      transform: `rotate(${rotate}deg) scale(${scale})`,
      boxShadow: "0 24px 60px rgba(0,0,0,0.45)",
    }}
  >
    {children}
  </div>
);

export const Stage: React.FC<{
  bg?: string;
  children: React.ReactNode;
  dark?: boolean;
  grid?: boolean;
}> = ({ bg = INK, children, dark = true, grid = true }) => (
  <AbsoluteFill style={{ backgroundColor: bg, fontFamily: F.sans }}>
    {grid ? <Grid color={dark ? "#ffffff" : "#0D1017"} opacity={dark ? 0.07 : 0.05} /> : null}
    <AbsoluteFill
      style={{
        paddingLeft: 84,
        paddingRight: 84,
        paddingTop: 300,
        paddingBottom: 700,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
      }}
    >
      {children}
    </AbsoluteFill>
    {dark ? <Vignette /> : null}
    <Brand dark={dark} />
  </AbsoluteFill>
);

/** Soft glow behind a hero number so it lifts off the dark background. */
export const Glow: React.FC<{ color: string; x?: number; y?: number; size?: number }> = ({
  color,
  x = 420,
  y = 780,
  size = 900,
}) => (
  <div
    style={{
      position: "absolute",
      left: x - size / 2,
      top: y - size / 2,
      width: size,
      height: size,
      borderRadius: size,
      background: `radial-gradient(circle, ${color} 0%, rgba(0,0,0,0) 65%)`,
      pointerEvents: "none",
    }}
  />
);

/** Hand-drawn annotation: a stroke that draws itself on a beat. */
export const Annotate: React.FC<{
  kind: "circle" | "underline" | "arrow" | "box";
  at: number;
  duration?: number;
  color?: string;
  width?: number;
  height?: number;
  stroke?: number;
  style?: React.CSSProperties;
}> = ({
  kind,
  at,
  duration = 14,
  color = C.mint,
  width = 520,
  height = 160,
  stroke = 9,
  style,
}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [at, at + duration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const d =
    kind === "circle"
      ? `M ${width * 0.06} ${height * 0.52} C ${width * 0.04} ${height * 0.1}, ${width * 0.42} ${height * 0.02}, ${width * 0.72} ${height * 0.1} C ${width * 0.99} ${height * 0.2}, ${width * 1.0} ${height * 0.86}, ${width * 0.6} ${height * 0.94} C ${width * 0.24} ${height * 1.0}, ${width * 0.02} ${height * 0.84}, ${width * 0.08} ${height * 0.4}`
      : kind === "underline"
        ? `M ${width * 0.02} ${height * 0.7} C ${width * 0.3} ${height * 0.42}, ${width * 0.66} ${height * 0.95}, ${width * 0.98} ${height * 0.58}`
        : kind === "arrow"
          ? `M ${width * 0.05} ${height * 0.15} C ${width * 0.4} ${height * 0.05}, ${width * 0.75} ${height * 0.35}, ${width * 0.86} ${height * 0.78} M ${width * 0.86} ${height * 0.78} L ${width * 0.66} ${height * 0.62} M ${width * 0.86} ${height * 0.78} L ${width * 0.9} ${height * 0.5}`
          : `M ${width * 0.03} ${height * 0.1} L ${width * 0.97} ${height * 0.06} L ${width * 0.96} ${height * 0.93} L ${width * 0.04} ${height * 0.96} Z`;

  return (
    <svg
      width={width}
      height={height}
      viewBox={`0 0 ${width} ${height}`}
      style={{ position: "absolute", pointerEvents: "none", overflow: "visible", ...style }}
    >
      <path
        d={d}
        fill="none"
        stroke={color}
        strokeWidth={stroke}
        strokeLinecap="round"
        strokeLinejoin="round"
        pathLength={1}
        strokeDasharray={1}
        strokeDashoffset={1 - p}
        style={{ filter: "drop-shadow(0 6px 18px rgba(0,0,0,0.35))" }}
      />
    </svg>
  );
};

/** Marker highlight that swipes in behind a word. */
export const Mark: React.FC<{
  children: React.ReactNode;
  at: number;
  color?: string;
  textColor?: string;
  duration?: number;
}> = ({ children, at, color = C.mint, textColor = "#0D1017", duration = 12 }) => {
  const frame = useCurrentFrame();
  const w = interpolate(frame, [at, at + duration], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const on = frame > at + duration * 0.45;
  return (
    <span style={{ position: "relative", display: "inline-block", padding: "0 10px" }}>
      <span
        style={{
          position: "absolute",
          left: 0,
          top: "6%",
          bottom: "6%",
          width: `${w}%`,
          backgroundColor: color,
          borderRadius: 10,
        }}
      />
      <span style={{ position: "relative", color: on ? textColor : "inherit" }}>{children}</span>
    </span>
  );
};

/** Short flash on a beat — the cut lands harder. */
export const Flash: React.FC<{ at: number; color?: string; len?: number }> = ({
  at,
  color = "#ffffff",
  len = 4,
}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [at, at + 1, at + len], [0, 0.5, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return o <= 0 ? null : <AbsoluteFill style={{ backgroundColor: color, opacity: o }} />;
};

/** Scale punch on a beat, applied to whatever it wraps. */
export const Punch: React.FC<{ at: number; amount?: number; children: React.ReactNode }> = ({
  at,
  amount = 0.05,
  children,
}) => {
  const frame = useCurrentFrame();
  const s = 1 + Math.max(0, 1 - Math.abs(frame - at) / 8) * amount;
  return <AbsoluteFill style={{ transform: `scale(${s})` }}>{children}</AbsoluteFill>;
};

/** Presenter bubble: the avatar clip, circle-masked into the bottom-right corner. */
export const Avatar: React.FC = () => {
  // The face sits in the upper third of the source frame, so the crop is taken
  // from a 900x900 square around it and scaled into the bubble.
  const CROP = 900;
  const OFFSET_X = 90;
  const OFFSET_Y = 250;
  const k = AVATAR.size / CROP;
  return (
    <div
      style={{
        position: "absolute",
        right: AVATAR.right,
        bottom: AVATAR.bottom,
        width: AVATAR.size,
        height: AVATAR.size,
        borderRadius: AVATAR.size,
        overflow: "hidden",
        border: "6px solid rgba(255,255,255,0.9)",
        boxShadow: "0 30px 80px rgba(0,0,0,0.55)",
      }}
    >
      <OffthreadVideo
        src={staticFile("avatar-cut.mp4")}
        playbackRate={AVATAR_RATE}
        muted
        style={{
          position: "absolute",
          width: 1080 * k,
          height: 1920 * k,
          left: -OFFSET_X * k,
          top: -OFFSET_Y * k,
          maxWidth: "none",
        }}
      />
    </div>
  );
};

/** Burned-in captions: one chunk at a time, popping in on its own beat. */
export const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const cue = CAPTIONS.find((c) => frame >= c.from && frame < c.to);
  if (!cue) return null;
  const local = frame - cue.from;
  const p = interpolate(local, [0, 5], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <div
      style={{
        position: "absolute",
        left: 70,
        width: 560,
        bottom: 330,
        display: "flex",
      }}
    >
      <div
        style={{
          backgroundColor: "rgba(8,10,16,0.82)",
          borderLeft: `8px solid ${C.mint}`,
          borderRadius: 18,
          padding: "20px 28px",
          fontFamily: F.sans,
          fontSize: 46,
          lineHeight: 1.12,
          fontWeight: 800,
          letterSpacing: -1,
          color: "#fff",
          boxShadow: "0 18px 50px rgba(0,0,0,0.45)",
          opacity: p,
          transform: `translateY(${(1 - p) * 16}px) scale(${0.97 + p * 0.03})`,
          textWrap: "balance",
        }}
      >
        {cue.text}
      </div>
    </div>
  );
};

/** Animated motifs that belong to the topic, drawn over the footage. */
export const Motif: React.FC<{
  kind: "capsules" | "rings" | "ticker";
  color?: string;
  words?: string[];
  opacity?: number;
}> = ({ kind, color = C.mint, words = [], opacity = 1 }) => {
  const frame = useCurrentFrame();

  if (kind === "capsules") {
    return (
      <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
        {new Array(14).fill(0).map((_, i) => {
          const seed = random(`caps-${i}`);
          const x = 60 + seed * 960;
          const speed = 0.7 + random(`sp-${i}`) * 1.1;
          const y = 1950 - ((frame * speed + seed * 1900) % 2100);
          const rot = (frame * (0.6 + seed)) % 360;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: x,
                top: y,
                width: 56,
                height: 26,
                borderRadius: 13,
                border: `3px solid ${color}`,
                opacity: 0.35,
                transform: `rotate(${rot}deg)`,
              }}
            />
          );
        })}
      </AbsoluteFill>
    );
  }

  if (kind === "rings") {
    return (
      <AbsoluteFill style={{ opacity, pointerEvents: "none" }}>
        {[0, 1, 2].map((i) => {
          const t = ((frame + i * 24) % 72) / 72;
          const size = 320 + t * 780;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: 540 - size / 2,
                top: 760 - size / 2,
                width: size,
                height: size,
                borderRadius: size,
                border: `4px solid ${color}`,
                opacity: (1 - t) * 0.5,
              }}
            />
          );
        })}
      </AbsoluteFill>
    );
  }

  const strip = [...words, ...words, ...words];
  const shift = (frame * 3.4) % 1600;
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        top: 250,
        overflow: "hidden",
        opacity,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          display: "flex",
          gap: 40,
          transform: `translateX(${-shift}px)`,
          whiteSpace: "nowrap",
          fontFamily: F.sans,
          fontSize: 44,
          fontWeight: 900,
          letterSpacing: 2,
          textTransform: "uppercase",
          color,
          opacity: 0.55,
        }}
      >
        {strip.map((w, i) => (
          <span key={i}>{w} ·</span>
        ))}
      </div>
    </div>
  );
};

/**
 * Draws a hand-made ellipse around whatever it wraps, so the mark always lands
 * on the element instead of a guessed coordinate.
 */
export const Circled: React.FC<{
  at: number;
  children: React.ReactNode;
  color?: string;
  duration?: number;
  stroke?: number;
  padX?: number;
  padY?: number;
}> = ({ at, children, color = C.mint, duration = 14, stroke = 10, padX = 40, padY = 26 }) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [at, at + duration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <span style={{ position: "relative", display: "inline-block" }}>
      {children}
      <svg
        viewBox="0 0 100 100"
        preserveAspectRatio="none"
        style={{
          position: "absolute",
          left: -padX,
          top: -padY,
          width: `calc(100% + ${padX * 2}px)`,
          height: `calc(100% + ${padY * 2}px)`,
          overflow: "visible",
          pointerEvents: "none",
        }}
      >
        <path
          d="M 4 52 C 2 14, 40 2, 70 8 C 98 16, 100 84, 62 94 C 24 100, 2 84, 6 42"
          fill="none"
          stroke={color}
          strokeWidth={stroke}
          strokeLinecap="round"
          vectorEffect="non-scaling-stroke"
          pathLength={1}
          strokeDasharray={1}
          strokeDashoffset={1 - p}
          style={{ filter: "drop-shadow(0 6px 16px rgba(0,0,0,0.4))" }}
        />
      </svg>
    </span>
  );
};

/** Strike-through that draws itself across whatever it wraps. */
export const Struck: React.FC<{
  at: number;
  children: React.ReactNode;
  color?: string;
  duration?: number;
}> = ({ at, children, color = C.coral, duration = 12 }) => {
  const frame = useCurrentFrame();
  const w = interpolate(frame, [at, at + duration], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <span style={{ position: "relative", display: "inline-block" }}>
      {children}
      <span
        style={{
          position: "absolute",
          left: -6,
          top: "52%",
          height: 8,
          width: `${w}%`,
          backgroundColor: color,
          borderRadius: 4,
        }}
      />
    </span>
  );
};
