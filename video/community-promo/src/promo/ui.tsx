import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { C, F, SAFE } from "./theme";

export const Stage: React.FC<{
  background?: string;
  children: React.ReactNode;
  justify?: React.CSSProperties["justifyContent"];
  footer?: "dark" | "light" | "none";
  drift?: number;
}> = ({
  background = C.paper,
  children,
  justify = "center",
  footer = "dark",
  drift = -0.11,
}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: background, fontFamily: F.sans }}>
      <AbsoluteFill
        style={{
          display: "flex",
          flexDirection: "column",
          justifyContent: justify,
          alignItems: "flex-start",
          paddingLeft: SAFE.side,
          paddingRight: SAFE.side,
          paddingTop: SAFE.top,
          paddingBottom: SAFE.bottom + 40,
          transform: `translateY(${frame * drift}px)`,
        }}
      >
        {children}
      </AbsoluteFill>
      {footer === "none" ? null : <Footer variant={footer} />}
    </AbsoluteFill>
  );
};

const Footer: React.FC<{ variant: "dark" | "light" }> = ({ variant }) => {
  const color = variant === "light" ? "rgba(255,255,255,0.62)" : C.inkSoft;
  return (
    <div
      style={{
        position: "absolute",
        left: SAFE.side,
        right: SAFE.side,
        bottom: 68,
        display: "flex",
        alignItems: "center",
        gap: 18,
        opacity: 0.75,
      }}
    >
      <Logo
        size={44}
        color={variant === "light" ? "rgba(255,255,255,0.18)" : C.soft}
        mark={variant === "light" ? "#FFFFFF" : C.blue}
      />
      <div
        style={{
          fontSize: 28,
          fontWeight: 700,
          letterSpacing: 2,
          textTransform: "uppercase",
          color,
        }}
      >
        Miranna Community · free on Telegram
      </div>
    </div>
  );
};

export const Kicker: React.FC<{
  children: React.ReactNode;
  color?: string;
  dot?: string;
  style?: React.CSSProperties;
}> = ({ children, color = C.inkSoft, dot = C.blue, style }) => (
  <div
    style={{
      display: "flex",
      alignItems: "center",
      gap: 16,
      fontSize: 32,
      fontWeight: 700,
      letterSpacing: 2.5,
      textTransform: "uppercase",
      color,
      ...style,
    }}
  >
    <span
      style={{
        width: 18,
        height: 18,
        borderRadius: 9,
        backgroundColor: dot,
        display: "inline-block",
      }}
    />
    {children}
  </div>
);

export const Headline: React.FC<{
  children: React.ReactNode;
  color?: string;
  size?: number;
  style?: React.CSSProperties;
}> = ({ children, color = C.ink, size = 96, style }) => (
  <div
    style={{
      fontSize: size,
      lineHeight: 1.04,
      fontWeight: 800,
      letterSpacing: -3,
      color,
      ...style,
    }}
  >
    {children}
  </div>
);

export const Accent: React.FC<{
  children: React.ReactNode;
  color?: string;
}> = ({ children, color = C.mint }) => (
  <span
    style={{
      fontFamily: F.serif,
      fontStyle: "italic",
      fontWeight: 400,
      letterSpacing: -1,
      color,
    }}
  >
    {children}
  </span>
);

export const Support: React.FC<{
  children: React.ReactNode;
  color?: string;
  size?: number;
  style?: React.CSSProperties;
}> = ({ children, color = C.inkSoft, size = 46, style }) => (
  <div
    style={{
      fontSize: size,
      lineHeight: 1.32,
      fontWeight: 500,
      color,
      ...style,
    }}
  >
    {children}
  </div>
);

export const Logo: React.FC<{ size?: number; color?: string; mark?: string }> = ({
  size = 96,
  color = C.blue,
  mark = C.paper,
}) => (
  <div
    style={{
      width: size,
      height: size,
      borderRadius: size * 0.28,
      backgroundColor: color,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      color: mark,
      fontSize: size * 0.56,
      fontWeight: 800,
      letterSpacing: -2,
      flexShrink: 0,
    }}
  >
    M
  </div>
);

export const PlaneIcon: React.FC<{ size?: number; color?: string }> = ({
  size = 64,
  color = C.blue,
}) => (
  <svg width={size} height={size} viewBox="0 0 48 48" fill="none">
    <path
      d="M44 6L4 22.5l14.2 4.6L38 12.5 22.8 29.4l.6 12.6 7.2-8.7L40 38.8 44 6z"
      fill={color}
    />
  </svg>
);
