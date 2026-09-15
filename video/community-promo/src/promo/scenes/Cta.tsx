import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Accent, Headline, Logo, PlaneIcon, Stage, Support } from "../ui";

export const Cta: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pill = bounce(frame, fps, 34);
  const pulse = 1 + Math.sin((frame - 34) / 7) * 0.02 * Math.min(1, pill);
  const arrow = interpolate(frame % 30, [0, 15, 30], [0, 14, 0], {
    easing: (t) => t,
  });

  return (
    <Stage background={C.blue} justify="center" footer="none">
      <div style={riseStyle(enter(frame, 0, 16), 40)}>
        <Logo size={104} color="rgba(255,255,255,0.14)" mark={C.paper} />
      </div>

      <div style={{ ...riseStyle(enter(frame, 8, 18), 44), marginTop: 44 }}>
        <Headline size={118} color={C.paper}>
          Free to join.
          <br />
          <Accent>Yours to use.</Accent>
        </Headline>
      </div>

      <div style={{ ...riseStyle(enter(frame, 22, 18), 30), marginTop: 34 }}>
        <Support size={48} color="rgba(255,255,255,0.75)">
          One room. Research, gadgets, guides — and women who have been there.
        </Support>
      </div>

      <div
        style={{
          marginTop: 76,
          display: "flex",
          alignItems: "center",
          gap: 28,
          backgroundColor: C.paper,
          borderRadius: 999,
          padding: "34px 56px",
          opacity: pill,
          transform: `translateY(${(1 - pill) * 60}px) scale(${pulse})`,
        }}
      >
        <PlaneIcon size={56} />
        <div
          style={{
            fontSize: 56,
            fontWeight: 800,
            letterSpacing: -1.6,
            color: C.ink,
          }}
        >
          Link in bio
        </div>
        <div
          style={{
            fontSize: 56,
            fontWeight: 800,
            color: C.blue,
            transform: `translateX(${arrow}px)`,
          }}
        >
          →
        </div>
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 50, 20), 24),
          marginTop: 44,
          fontSize: 34,
          fontWeight: 700,
          letterSpacing: 2.4,
          textTransform: "uppercase",
          color: C.mint,
        }}
      >
        Miranna · on Telegram
      </div>
    </Stage>
  );
};
