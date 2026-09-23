import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { C, F } from "../promo/theme";
import { DURATION } from "./timeline";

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
        paddingTop: 380,
        paddingBottom: 560,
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
