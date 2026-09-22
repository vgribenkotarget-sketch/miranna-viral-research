import React from "react";
import { AbsoluteFill, interpolate, spring, Easing } from "remotion";
import { COLORS } from "./theme";
import { DISPLAY_FONT, UI_FONT } from "./fonts";

// Closing card. Wipes up over the wreckage, then the copy arrives line by line.
const Line: React.FC<{
  readonly local: number;
  readonly fps: number;
  readonly delay: number;
  readonly children: React.ReactNode;
}> = ({ local, fps, delay, children }) => {
  const enter = spring({
    frame: local - delay,
    fps,
    config: { damping: 16, mass: 0.6, stiffness: 150 },
  });
  return (
    <div
      style={{
        opacity: enter,
        transform: `translateY(${(1 - enter) * 34}px)`,
      }}
    >
      {children}
    </div>
  );
};

export const Payoff: React.FC<{
  readonly local: number;
  readonly fps: number;
}> = ({ local, fps }) => {
  if (local < 0) {
    return null;
  }

  const wipe = spring({
    frame: local,
    fps,
    config: { damping: 200, mass: 0.5, stiffness: 90 },
  });

  // slow push-in keeps the static card from going dead on screen
  const zoom = interpolate(local, [0, 120], [1.04, 1], {
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.quad),
  });

  const ctaPulse = 1 + Math.sin(local / 7) * 0.035;

  return (
    <AbsoluteFill
      style={{
        clipPath: `inset(${(1 - wipe) * 100}% 0 0 0)`,
        background: COLORS.page,
      }}
    >
      <AbsoluteFill
        style={{
          transform: `scale(${zoom})`,
          padding: "0 80px",
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          gap: 34,
        }}
      >
        <Line local={local} fps={fps} delay={6}>
          <div
            style={{
              fontFamily: UI_FONT,
              fontSize: 32,
              fontWeight: 700,
              letterSpacing: 4,
              color: COLORS.roseDeep,
            }}
          >
            HERE&rsquo;S THE ANNOYING PART
          </div>
        </Line>

        <Line local={local} fps={fps} delay={12}>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontSize: 86,
              fontWeight: 700,
              lineHeight: 1.08,
              letterSpacing: -1.5,
              color: COLORS.ink,
            }}
          >
            Nothing in that cart
            <br />
            has the answer.
          </div>
        </Line>

        <Line local={local} fps={fps} delay={26}>
          <div
            style={{
              fontFamily: UI_FONT,
              fontSize: 44,
              fontWeight: 500,
              lineHeight: 1.36,
              color: COLORS.inkSoft,
            }}
          >
            Sleep. Stress. How you eat.
            <br />
            None of it has an Add to Cart button.
          </div>
        </Line>

        <Line local={local} fps={fps} delay={40}>
          <div
            style={{
              height: 3,
              width: 180,
              background: COLORS.rose,
              opacity: 0.6,
              marginTop: 6,
              marginBottom: 6,
            }}
          />
        </Line>

        <Line local={local} fps={fps} delay={48}>
          <div
            style={{
              fontFamily: UI_FONT,
              fontSize: 40,
              fontWeight: 500,
              lineHeight: 1.34,
              color: COLORS.ink,
            }}
          >
            We turn the books on all of it
            <br />
            into 12-minute listens.
          </div>
        </Line>

        <Line local={local} fps={fps} delay={58}>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontSize: 50,
              fontWeight: 700,
              letterSpacing: 10,
              color: COLORS.roseDeep,
              marginTop: 10,
            }}
          >
            MIRANNA
          </div>
        </Line>
      </AbsoluteFill>

      {/* the anchor sits OUTSIDE <Line>: its translateY would otherwise become
          the containing block and pull this off the bottom of the frame */}
      <div
        style={{
          position: "absolute",
          bottom: 150,
          left: 0,
          width: "100%",
          display: "flex",
          justifyContent: "center",
        }}
      >
        <Line local={local} fps={fps} delay={70}>
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: 16,
              padding: "20px 40px",
              borderRadius: 44,
              background: COLORS.ink,
              fontFamily: UI_FONT,
              fontSize: 36,
              fontWeight: 600,
              color: COLORS.white,
              transform: `scale(${ctaPulse})`,
            }}
          >
            read the caption
            <svg width="34" height="34" viewBox="0 0 24 24" fill="none">
              <path
                d="M12 4v15M5.5 12.5L12 19l6.5-6.5"
                stroke="#FFFFFF"
                strokeWidth="2.6"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>
          </div>
        </Line>
      </div>
    </AbsoluteFill>
  );
};
