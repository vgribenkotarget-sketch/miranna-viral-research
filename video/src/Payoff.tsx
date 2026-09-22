import React from "react";
import { AbsoluteFill, interpolate, spring, Easing } from "remotion";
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

const WebinarCard: React.FC<{
  readonly local: number;
  readonly fps: number;
}> = ({ local, fps }) => {
  const wipe = spring({
    frame: local,
    fps,
    config: { damping: 200, mass: 0.5, stiffness: 95 },
  });
  const zoom = interpolate(local, [0, 110], [1.05, 1], {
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
          <Eyebrow>БЕСПЛАТНЫЙ ВЕБИНАР</Eyebrow>
        </Line>

        <Line local={local} fps={fps} delay={12}>
          <div
            style={{
              fontFamily: DISPLAY_FONT,
              fontSize: 82,
              fontWeight: 700,
              lineHeight: 1.1,
              letterSpacing: -1,
              fontVariantNumeric: "lining-nums",
              fontFeatureSettings: '"lnum" 1, "onum" 0',
              color: COLORS.ink,
            }}
          >
            {WEBINAR.headline[0]}
            <br />
            {WEBINAR.headline[1]}
          </div>
        </Line>

        <Line local={local} fps={fps} delay={24}>
          <div style={{ display: "flex", gap: 14, flexWrap: "wrap" }}>
            {[WEBINAR.when, WEBINAR.format].map((chip) => (
              <span
                key={chip}
                style={{
                  padding: "12px 24px",
                  borderRadius: 22,
                  background: COLORS.roseWash,
                  fontFamily: UI_FONT,
                  fontSize: 30,
                  fontWeight: 600,
                  color: COLORS.roseDeep,
                }}
              >
                {chip}
              </span>
            ))}
          </div>
        </Line>

        {/* the clinical half of the promise is the speaker's, so she is named */}
        <Line local={local} fps={fps} delay={34}>
          <div
            style={{
              display: "flex",
              gap: 24,
              alignItems: "stretch",
              marginTop: 4,
            }}
          >
            <div
              style={{ width: 6, borderRadius: 3, background: COLORS.rose }}
            />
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
                  marginTop: 6,
                  fontFamily: UI_FONT,
                  fontSize: 31,
                  fontWeight: 500,
                  lineHeight: 1.34,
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

        {/* the URL bar rhymes with the search field the Reel opened on */}
        <Line local={local} fps={fps} delay={46}>
          <div
            style={{
              marginTop: 10,
              display: "inline-flex",
              alignItems: "center",
              gap: 20,
              alignSelf: "flex-start",
              padding: "20px 38px",
              borderRadius: 48,
              background: COLORS.white,
              border: `3px solid ${COLORS.rose}`,
              boxShadow: "0 14px 30px rgba(80,52,42,0.14)",
            }}
          >
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="9" stroke={COLORS.roseDeep} strokeWidth="2.2" />
              <path
                d="M3 12h18M12 3c4 4.5 4 13.5 0 18C8 16.5 8 7.5 12 3z"
                stroke={COLORS.roseDeep}
                strokeWidth="2.2"
              />
            </svg>
            <span
              style={{
                fontFamily: UI_FONT,
                fontSize: 44,
                fontWeight: 700,
                color: COLORS.ink,
                letterSpacing: -0.5,
              }}
            >
              {WEBINAR.url}
            </span>
          </div>
        </Line>
      </Card>

      <div
        style={{
          position: "absolute",
          bottom: 140,
          left: 0,
          width: "100%",
          display: "flex",
          justifyContent: "center",
        }}
      >
        <Line local={local} fps={fps} delay={58}>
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
            читай кэпшн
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
