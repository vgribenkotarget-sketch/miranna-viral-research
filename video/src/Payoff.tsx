import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  spring,
  staticFile,
} from "remotion";
import { COLORS, T, WEBINAR } from "./theme";
import { DISPLAY_FONT, UI_FONT } from "./fonts";

// Closing scene, in two cards: the point, then the webinar that sells it.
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
    <div style={{ opacity: enter, transform: `translateY(${(1 - enter) * 34}px)` }}>
      {children}
    </div>
  );
};

const Eyebrow: React.FC<{ readonly children: React.ReactNode }> = ({
  children,
}) => (
  <div
    style={{
      fontFamily: UI_FONT,
      fontSize: 32,
      fontWeight: 700,
      letterSpacing: 4,
      color: COLORS.roseDeep,
    }}
  >
    {children}
  </div>
);

const Card: React.FC<{
  readonly children: React.ReactNode;
  readonly zoom: number;
}> = ({ children, zoom }) => (
  <AbsoluteFill
    style={{
      transform: `scale(${zoom})`,
      padding: "0 80px",
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
      gap: 32,
    }}
  >
    {children}
  </AbsoluteFill>
);

const PointCard: React.FC<{ readonly local: number; readonly fps: number }> = ({
  local,
  fps,
}) => {
  const zoom = interpolate(local, [0, 90], [1.04, 1], {
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.quad),
  });

  return (
    <Card zoom={zoom}>
      <Line local={local} fps={fps} delay={6}>
        <Eyebrow>САМОЕ ОБИДНОЕ</Eyebrow>
      </Line>

      <Line local={local} fps={fps} delay={12}>
        <div
          style={{
            fontFamily: DISPLAY_FONT,
            fontSize: 86,
            fontWeight: 700,
            lineHeight: 1.1,
            letterSpacing: -1,
            color: COLORS.ink,
          }}
        >
          Главное в корзину
          <br />
          не кладётся.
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
          Сон. Стресс. Силовые.
          <br />
          Как вы едите.
          <br />
          Ни у чего из этого нет
          <br />
          кнопки «В корзину».
        </div>
      </Line>
    </Card>
  );
};

// The portrait is a square studio shot; this box crops in on the face.
const SpeakerPhoto: React.FC = () => (
  <div
    style={{
      position: "relative",
      width: 190,
      height: 190,
      flexShrink: 0,
      borderRadius: 34,
      overflow: "hidden",
      boxShadow: "0 16px 30px rgba(80,52,42,0.22)",
    }}
  >
    <Img
      src={staticFile(WEBINAR.photo)}
      style={{
        position: "absolute",
        width: 300,
        height: 300,
        maxWidth: "none",
        left: -49,
        top: 2,
      }}
    />
  </div>
);

const WebinarCard: React.FC<{
  readonly local: number;
  readonly fps: number;
}> = ({ local, fps }) => {
  const wipe = spring({
    frame: local,
    fps,
    config: { damping: 200, mass: 0.5, stiffness: 95 },
  });
  const zoom = interpolate(local, [0, 120], [1.05, 1], {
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
      <Card zoom={zoom}>
        <Line local={local} fps={fps} delay={6}>
          <Eyebrow>{WEBINAR.club}</Eyebrow>
        </Line>

        <Line local={local} fps={fps} delay={12}>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontSize: 64,
              fontWeight: 700,
              lineHeight: 1.16,
              letterSpacing: -0.5,
              fontVariantNumeric: "lining-nums",
              fontFeatureSettings: '"lnum" 1, "onum" 0',
              color: COLORS.ink,
            }}
          >
            {WEBINAR.lead[0]}
            <br />
            {WEBINAR.lead[1]}
          </div>
        </Line>

        {/* the clinical half of the promise is the speaker's, so she is shown */}
        <Line local={local} fps={fps} delay={26}>
          <div
            style={{
              display: "flex",
              gap: 28,
              alignItems: "center",
              marginTop: 6,
            }}
          >
            <SpeakerPhoto />
            <div>
              <div
                style={{
                  fontFamily: UI_FONT,
                  fontSize: 42,
                  fontWeight: 700,
                  color: COLORS.ink,
                }}
              >
                {WEBINAR.speaker}
              </div>
              <div
                style={{
                  marginTop: 8,
                  fontFamily: UI_FONT,
                  fontSize: 30,
                  fontWeight: 500,
                  lineHeight: 1.36,
                  color: COLORS.inkSoft,
                }}
              >
                {WEBINAR.speakerRole[0]}
                <br />
                {WEBINAR.speakerRole[1]}
              </div>
            </div>
          </div>
        </Line>

        <Line local={local} fps={fps} delay={38}>
          <div
            style={{
              display: "flex",
              gap: 24,
              alignItems: "stretch",
              marginTop: 8,
            }}
          >
            <div style={{ width: 6, borderRadius: 3, background: COLORS.rose }} />
            <div>
              <div
                style={{
                  fontFamily: UI_FONT,
                  fontSize: 40,
                  fontWeight: 600,
                  lineHeight: 1.28,
                  color: COLORS.ink,
                }}
              >
                {WEBINAR.title}
              </div>
              <div
                style={{
                  marginTop: 10,
                  fontFamily: UI_FONT,
                  fontSize: 34,
                  fontWeight: 700,
                  color: COLORS.roseDeep,
                }}
              >
                {WEBINAR.when}
              </div>
            </div>
          </div>
        </Line>
      </Card>

      <div
        style={{
          position: "absolute",
          bottom: 340,
          left: 0,
          width: "100%",
          display: "flex",
          justifyContent: "center",
        }}
      >
        <Line local={local} fps={fps} delay={48}>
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
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none">
              <path
                d="M12 20V5M5.5 11.5L12 5l6.5 6.5"
                stroke="#FFFFFF"
                strokeWidth="2.6"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>
            {WEBINAR.cta}
          </div>
        </Line>
      </div>
    </AbsoluteFill>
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

  return (
    <AbsoluteFill
      style={{
        clipPath: `inset(${(1 - wipe) * 100}% 0 0 0)`,
        background: COLORS.page,
      }}
    >
      <PointCard local={local} fps={fps} />
      <WebinarCard local={local - T.payoffSecond} fps={fps} />
    </AbsoluteFill>
  );
};
