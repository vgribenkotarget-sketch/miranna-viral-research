import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, EASE_OUT, enter, riseStyle } from "../../promo/anim";
import { C } from "../../promo/theme";
import { B } from "../beats";
import { Circled, Clip, Flash, INK, Motif, Stage, Sticker, Struck } from "../fx";

/** Opacity envelope for a footage window. */
export const win = (frame: number, inAt: number, outAt: number, len = 10) =>
  interpolate(frame, [inAt, inAt + len, outAt, outAt + len], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const Kicker: React.FC<{ children: React.ReactNode; color?: string }> = ({
  children,
  color = C.mint,
}) => (
  <div
    style={{
      fontSize: 30,
      fontWeight: 800,
      letterSpacing: 3,
      textTransform: "uppercase",
      color,
      marginBottom: 26,
    }}
  >
    {children}
  </div>
);

export const Num: React.FC<{ children: React.ReactNode; size?: number; color?: string }> = ({
  children,
  size = 150,
  color = C.mint,
}) => (
  <span
    style={{
      fontSize: size,
      lineHeight: 0.98,
      fontWeight: 800,
      letterSpacing: -6,
      color,
      fontVariantNumeric: "tabular-nums",
      display: "inline-block",
    }}
  >
    {children}
  </span>
);

// ---------------------------------------------------------------- market
const M0 = 0;
export const Market: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - M0;
  const value = Math.round(
    interpolate(frame, [t(B.numberIn), t(B.mlrd) + 6], [0, 388], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: EASE_OUT,
    }),
  );

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/pills-bowl.mp4" darken={0.44} position="center 40%" />
      <Motif kind="capsules" opacity={0.65} />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.numberIn), 10), 20)}>
          <Kicker>Индустрия похудения · 2026</Kicker>
        </div>

        <div style={{ display: "flex", alignItems: "flex-end", gap: 22 }}>
          <Circled at={t(B.mlrd) + 8} padX={48} padY={36}>
            <Num size={222}>${value}</Num>
          </Circled>
          <div
            style={{
              fontSize: 70,
              fontWeight: 800,
              color: "#fff",
              letterSpacing: -2,
              paddingBottom: 16,
              opacity: enter(frame, t(B.mlrd), 8),
            }}
          >
            млрд
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.earns), 10), 22),
            marginTop: 26,
            fontSize: 44,
            fontWeight: 700,
            color: "rgba(255,255,255,0.82)",
          }}
        >
          за один год
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.forWords), 12), 30),
            marginTop: 40,
            fontSize: 54,
            lineHeight: 1.18,
            fontWeight: 800,
            letterSpacing: -1.4,
            color: "#fff",
            maxWidth: 840,
          }}
        >
          и почти всё это —{" "}
          <span style={{ color: C.coral }}>за слова, которых нет в медицине</span>
        </div>
      </Stage>
      <Flash at={t(B.mlrd)} color={C.mint} len={4} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- trials
const T0 = 340;
export const Trials: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - T0;
  const filled = Math.floor(
    interpolate(frame, [t(B.hundredTwenty), t(B.trials) + 10], [0, 120], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }),
  );
  const collapse = interpolate(frame, [t(B.noneGave) - 4, t(B.noneGave) + 8], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip
        src="clips/handful.mp4"
        darken={0.5}
        opacity={win(frame, 0, t(B.noneGave) - 30, 10)}
        position="center 35%"
      />
      <Motif
        kind="rings"
        opacity={interpolate(frame, [t(B.zero) - 6, t(B.zero) + 10], [0, 0.8], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })}
      />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.sydney), 10), 20)}>
          <Kicker>Университет Сиднея</Kicker>
        </div>

        <div style={{ position: "relative", height: 560 }}>
          <div style={{ position: "absolute", inset: 0, opacity: collapse }}>
            <Num size={150} color="#fff">
              {filled}+
            </Num>
            <div
              style={{
                fontSize: 42,
                fontWeight: 700,
                color: "rgba(255,255,255,0.85)",
                marginTop: 12,
                maxWidth: 760,
                lineHeight: 1.2,
                opacity: enter(frame, t(B.trials), 10),
              }}
            >
              испытаний добавок для похудения
            </div>
            <div
              style={{
                marginTop: 30,
                display: "grid",
                gridTemplateColumns: "repeat(20, 1fr)",
                gap: 9,
                maxWidth: 860,
              }}
            >
              {new Array(120).fill(0).map((_, i) => (
                <div
                  key={i}
                  style={{
                    width: 26,
                    height: 13,
                    borderRadius: 7,
                    backgroundColor: i < filled ? "rgba(255,255,255,0.92)" : "rgba(255,255,255,0.16)",
                  }}
                />
              ))}
            </div>
          </div>

          <div style={{ position: "absolute", inset: 0, opacity: 1 - collapse }}>
            <Circled at={t(B.zero) + 6} padX={52} padY={30} stroke={12}>
              <Num size={280}>0</Num>
            </Circled>
            <div
              style={{
                fontSize: 48,
                fontWeight: 800,
                color: "#fff",
                marginTop: 24,
                maxWidth: 780,
                lineHeight: 1.18,
                opacity: enter(frame, t(B.zero) + 14, 10),
              }}
            >
              дали значимый результат
            </div>
            <div
              style={{
                display: "inline-block",
                marginTop: 26,
                backgroundColor: C.coral,
                color: "#fff",
                padding: "14px 28px",
                borderRadius: 14,
                fontSize: 42,
                fontWeight: 900,
                letterSpacing: 1,
                transform: `rotate(-3deg) scale(${bounce(frame, fps, t(B.noneTwice))})`,
              }}
            >
              НИ ОДНА
            </div>
          </div>
        </div>
      </Stage>
      <Flash at={t(B.noneGave)} len={4} />
      <Flash at={t(B.noneTwice)} color={C.coral} len={5} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- terms
const R0 = 645;
const TERMS = [
  { text: "«Кортизоловый живот»", d: 0 },
  { text: "«Усталость надпочечников»", d: 26 },
  { text: "«Сломанный метаболизм»", d: 52 },
];

export const Terms: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - R0;
  const smoothie = win(frame, t(B.sell) - 6, t(B.protocols) - 6, 10);
  const drink = win(frame, t(B.protocols) - 6, t(B.stands) - 14, 10);
  const termsOut = interpolate(frame, [t(B.sell) - 14, t(B.sell) - 2], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/smoothie.mp4" darken={0.38} opacity={smoothie} position="center" />
      <Clip src="clips/drink.mp4" darken={0.38} opacity={drink} position="center" />
      <Motif
        kind="ticker"
        color={C.coral}
        words={["детокс", "жиросжигатель", "протокол от кортизола", "чай для похудения"]}
        opacity={Math.max(smoothie, drink)}
      />

      <Stage bg="transparent" grid={false}>
        <div style={{ opacity: termsOut }}>
          <div style={riseStyle(enter(frame, t(B.terms) - 6, 8), 18)}>
            <Kicker color={C.coral}>Этого нет в медицине</Kicker>
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 20 }}>
            {TERMS.map((item) => (
              <div key={item.text} style={riseStyle(enter(frame, t(B.terms) + item.d, 10), 26)}>
                <Struck at={t(B.terms) + item.d + 8}>
                  <span
                    style={{
                      fontSize: 54,
                      fontWeight: 800,
                      letterSpacing: -1.6,
                      color: "#fff",
                      whiteSpace: "nowrap",
                    }}
                  >
                    {item.text}
                  </span>
                </Struck>
              </div>
            ))}
          </div>
        </div>

        <div style={{ position: "absolute", left: 84, top: 470, opacity: smoothie }}>
          <Sticker scale={bounce(frame, fps, t(B.detox))} rotate={-6} size={100}>
            Детокс
          </Sticker>
        </div>

        <div
          style={{
            position: "absolute",
            left: 84,
            top: 470,
            opacity: win(frame, t(B.burners) - 4, t(B.stands) - 14, 8),
          }}
        >
          <div style={{ display: "flex", flexWrap: "wrap", gap: 14, maxWidth: 820 }}>
            {[
              { text: "жиросжигатели", at: t(B.burners) },
              { text: "протоколы «от кортизола»", at: t(B.protocols) },
            ].map((chip) => (
              <div
                key={chip.text}
                style={{
                  backgroundColor: "rgba(0,0,0,0.6)",
                  border: "2px solid rgba(255,255,255,0.4)",
                  color: "#fff",
                  borderRadius: 999,
                  padding: "16px 28px",
                  fontSize: 38,
                  fontWeight: 800,
                  opacity: enter(frame, chip.at, 8),
                  transform: `scale(${0.9 + enter(frame, chip.at, 8) * 0.1})`,
                }}
              >
                {chip.text}
              </div>
            ))}
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.stands), 10), 26),
            position: "absolute",
            left: 84,
            top: 700,
            fontSize: 66,
            fontWeight: 800,
            letterSpacing: -2,
            color: "#fff",
          }}
        >
          А вес стоит.
        </div>
      </Stage>
      <Flash at={t(B.sell) - 6} len={4} />
      <Flash at={t(B.protocols) - 6} len={4} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- doctor
const D0 = 960;
export const Doctor: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - D0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/talk.mp4" darken={0.42} position="center 30%" />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.confused), 10), 30),
            fontSize: 64,
            fontWeight: 800,
            letterSpacing: -2,
            color: "rgba(255,255,255,0.75)",
          }}
        >
          Запутались?
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.withDoctor), 12), 34),
            marginTop: 18,
            fontSize: 92,
            lineHeight: 1.04,
            fontWeight: 800,
            letterSpacing: -3,
            color: "#fff",
          }}
        >
          Поговорим
          <br />с врачом
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.proven), 10), 26),
            marginTop: 30,
            fontSize: 50,
            fontWeight: 800,
            color: C.mint,
          }}
        >
          о том, что доказано
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- event
const E0 = 1172;
export const Event: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - E0;
  const date = bounce(frame, fps, t(B.date));

  return (
    <Stage bg={C.blue} grid={false}>
      <div style={riseStyle(enter(frame, t(B.date) - 10, 8), 18)}>
        <Kicker color="rgba(255,255,255,0.75)">Первая встреча биохакинг-клуба</Kicker>
      </div>
      <div
        style={{
          fontSize: 124,
          lineHeight: 1,
          fontWeight: 800,
          letterSpacing: -4.5,
          color: "#fff",
          opacity: Math.min(1, date * 1.4),
          transform: `translateY(${(1 - date) * 40}px)`,
        }}
      >
        8 октября
      </div>
      <div style={{ marginTop: 16 }}>
        <Circled at={t(B.time) + 10} color={C.mint} padX={30} padY={16}>
          <span
            style={{
              fontSize: 124,
              lineHeight: 1,
              fontWeight: 800,
              letterSpacing: -4.5,
              color: C.mint,
              opacity: enter(frame, t(B.time), 8),
              display: "inline-block",
            }}
          >
            18:00 МСК
          </span>
        </Circled>
      </div>
      <div
        style={{
          ...riseStyle(enter(frame, t(B.topic), 12), 30),
          marginTop: 44,
          fontSize: 48,
          lineHeight: 1.22,
          fontWeight: 700,
          color: "rgba(255,255,255,0.92)",
          maxWidth: 840,
          borderLeft: `6px solid ${C.mint}`,
          paddingLeft: 24,
        }}
      >
        Почему вес встал после 30
        <br />и как его сдвинуть
      </div>
    </Stage>
  );
};
