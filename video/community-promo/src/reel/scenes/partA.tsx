import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, EASE_OUT, riseStyle } from "../../promo/anim";
import { C } from "../../promo/theme";
import { Annotate, Clip, Flash, Glow, INK, Mark, Stage, Sticker } from "../fx";

const Kicker: React.FC<{ children: React.ReactNode; color?: string }> = ({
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
      marginBottom: 34,
    }}
  >
    {children}
  </div>
);

const Big: React.FC<{ children: React.ReactNode; size?: number; color?: string }> = ({
  children,
  size = 150,
  color = "#fff",
}) => (
  <div
    style={{
      fontSize: size,
      lineHeight: 0.98,
      fontWeight: 800,
      letterSpacing: -6,
      color,
      fontVariantNumeric: "tabular-nums",
    }}
  >
    {children}
  </div>
);

/** Opacity envelope for a footage insert. */
const window = (frame: number, inAt: number, outAt: number, len = 10) =>
  interpolate(frame, [inAt, inAt + len, outAt, outAt + len], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const Market: React.FC = () => {
  const frame = useCurrentFrame();
  const value = Math.round(
    interpolate(frame, [8, 68], [0, 388], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: EASE_OUT,
    }),
  );
  const pulse = 1 + Math.max(0, 1 - Math.abs(frame - 68) / 12) * 0.04;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/pills-bowl.mp4" darken={0.46} position="center 40%" />
      <Stage bg="transparent" grid={false}>
        <Glow color="rgba(61,229,168,0.05)" x={430} y={700} size={900} />
        <div style={riseStyle(enter(frame, 0, 12), 24)}>
          <Kicker>Индустрия похудения · 2026</Kicker>
        </div>

        <div style={{ display: "flex", alignItems: "flex-end", gap: 24 }}>
          <div style={{ transform: `scale(${pulse})`, transformOrigin: "left bottom" }}>
            <Big size={230} color={C.mint}>
              ${value}
            </Big>
          </div>
          <div
            style={{
              fontSize: 74,
              fontWeight: 800,
              color: "#fff",
              letterSpacing: -2,
              paddingBottom: 18,
              opacity: enter(frame, 60, 16),
            }}
          >
            млрд
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, 95, 16), 26),
            marginTop: 24,
            fontSize: 46,
            fontWeight: 600,
            color: "rgba(255,255,255,0.78)",
          }}
        >
          заработает в этом году
        </div>

        <Annotate
          kind="circle"
          at={70}
          duration={16}
          color={C.mint}
          width={690}
          height={250}
          stroke={10}
          style={{ left: 34, top: 540 }}
        />
        <div
          style={{
            ...riseStyle(enter(frame, 187, 18), 40),
            marginTop: 46,
            paddingTop: 34,
            borderTop: "3px solid rgba(255,255,255,0.2)",
            fontSize: 50,
            lineHeight: 1.22,
            fontWeight: 700,
            color: "#fff",
            maxWidth: 820,
          }}
        >
          Значительная часть — за слова,
          <br />
          <Mark at={205} color={C.coral} textColor="#fff">
            которых нет в медицине
          </Mark>
        </div>
      </Stage>
      <Flash at={68} color={C.mint} />
    </AbsoluteFill>
  );
};

export const Trials: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const filled = Math.floor(
    interpolate(frame, [12, 150], [0, 120], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }),
  );
  const collapse = interpolate(frame, [166, 178], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const zero = bounce(frame, fps, 176);

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip
        src="clips/pour.mp4"
        darken={0.48}
        opacity={window(frame, 0, 80, 8)}
        position="center 45%"
      />
      <Clip
        src="clips/handful.mp4"
        darken={0.48}
        opacity={window(frame, 80, 160, 10)}
        position="center 35%"
      />
      <Stage bg="transparent" grid={false}>
        <Glow color="rgba(61,229,168,0.05)" x={430} y={760} size={900} />
        <div style={riseStyle(enter(frame, 0, 10), 20)}>
          <Kicker>Университет Сиднея</Kicker>
        </div>

        <div style={{ position: "relative", height: 620 }}>
          <div style={{ position: "absolute", left: 0, top: 0, right: 0, opacity: collapse }}>
            <Big size={150}>{filled}+</Big>
            <Annotate
              kind="underline"
              at={150}
              duration={12}
              color={C.coral}
              width={420}
              height={70}
              stroke={9}
              style={{ left: -6, top: 118 }}
            />
            <div
              style={{
                fontSize: 44,
                fontWeight: 600,
                color: "rgba(255,255,255,0.82)",
                marginTop: 14,
                maxWidth: 840,
                lineHeight: 1.25,
              }}
            >
              плацебо-контролируемых испытаний добавок для похудения
            </div>
            <div
              style={{
                marginTop: 34,
                display: "grid",
                gridTemplateColumns: "repeat(20, 1fr)",
                gap: 10,
                maxWidth: 880,
              }}
            >
              {new Array(120).fill(0).map((_, i) => (
                <div
                  key={i}
                  style={{
                    width: 28,
                    height: 14,
                    borderRadius: 7,
                    backgroundColor:
                      i < filled ? "rgba(255,255,255,0.9)" : "rgba(255,255,255,0.16)",
                  }}
                />
              ))}
            </div>
          </div>

          <div style={{ position: "absolute", left: 0, top: 0, right: 0, opacity: 1 - collapse }}>
            <div
              style={{
                fontSize: 300,
                lineHeight: 0.9,
                fontWeight: 800,
                color: C.mint,
                letterSpacing: -12,
                transform: `scale(${0.7 + zero * 0.3})`,
                transformOrigin: "left top",
              }}
            >
              0
            </div>
            <Annotate
              kind="circle"
              at={190}
              duration={16}
              color={C.mint}
              width={360}
              height={330}
              stroke={11}
              style={{ left: -40, top: -20 }}
            />
            <div
              style={{
                fontSize: 50,
                fontWeight: 700,
                color: "#fff",
                marginTop: 18,
                maxWidth: 820,
                lineHeight: 1.22,
                opacity: enter(frame, 190, 14),
              }}
            >
              дали клинически значимое снижение веса
            </div>
            <div
              style={{
                display: "inline-block",
                marginTop: 30,
                backgroundColor: C.coral,
                color: "#fff",
                padding: "16px 30px",
                borderRadius: 16,
                fontSize: 44,
                fontWeight: 800,
                letterSpacing: 1,
                transform: `rotate(-3deg) scale(${bounce(frame, fps, 272)})`,
              }}
            >
              НИ ОДНА
            </div>
          </div>
        </div>
      </Stage>
      <Flash at={168} />
      <Flash at={272} color={C.coral} len={5} />
    </AbsoluteFill>
  );
};

const TERMS = [
  { text: "«Кортизоловый живот»", at: 6 },
  { text: "«Усталость надпочечников»", at: 40 },
  { text: "«Сломанный метаболизм»", at: 74 },
];

export const Terms: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const termsOut = interpolate(frame, [126, 140], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const smoothie = window(frame, 135, 215, 10);
  const drink = window(frame, 215, 300, 10);

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/smoothie.mp4" darken={0.4} opacity={smoothie} position="center" />
      <Clip src="clips/drink.mp4" darken={0.4} opacity={drink} position="center" />

      <Stage bg="transparent" grid={false}>
        <div style={{ opacity: termsOut }}>
          <div style={riseStyle(enter(frame, 0, 10), 20)}>
            <Kicker color={C.coral}>Этого нет в медицине</Kicker>
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 18 }}>
            {TERMS.map((t) => {
              const p = enter(frame, t.at, 14);
              const strike = interpolate(frame, [t.at + 12, t.at + 26], [0, 100], {
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
                easing: EASE_OUT,
              });
              return (
                <div key={t.text} style={{ ...riseStyle(p, 30), position: "relative" }}>
                  <div
                    style={{
                      fontSize: 54,
                      fontWeight: 800,
                      letterSpacing: -1.6,
                      color: "#fff",
                      display: "inline-block",
                      position: "relative",
                      whiteSpace: "nowrap",
                    }}
                  >
                    {t.text}
                    <span
                      style={{
                        position: "absolute",
                        left: 0,
                        top: "52%",
                        height: 7,
                        width: `${strike}%`,
                        backgroundColor: C.coral,
                        borderRadius: 4,
                      }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Sticker pass: the word gets slapped onto the footage. */}
        <div style={{ position: "absolute", left: 84, top: 620, opacity: smoothie }}>
          <Sticker scale={bounce(frame, fps, 145)} rotate={-6} size={104}>
            Детокс
          </Sticker>
          <Annotate
            kind="arrow"
            at={152}
            duration={12}
            color={C.mint}
            width={260}
            height={200}
            stroke={9}
            style={{ left: 430, top: -150, transform: "rotate(150deg)" }}
          />
          <div
            style={{
              ...riseStyle(enter(frame, 165, 14), 24),
              marginTop: 28,
              fontSize: 44,
              fontWeight: 700,
              color: "#fff",
            }}
          >
            Вот это нам и продают
          </div>
        </div>

        <div style={{ position: "absolute", left: 84, top: 620, opacity: drink }}>
          <Sticker scale={bounce(frame, fps, 225)} rotate={4} size={104}>
            Детокс
          </Sticker>
          <div style={{ display: "flex", gap: 14, flexWrap: "wrap", marginTop: 30 }}>
            {[
              { t: "жиросжигатели", at: 250 },
              { t: "протоколы «от кортизола»", at: 270 },
            ].map((chip) => (
              <div
                key={chip.t}
                style={{
                  backgroundColor: "rgba(0,0,0,0.55)",
                  border: "2px solid rgba(255,255,255,0.35)",
                  color: "#fff",
                  borderRadius: 999,
                  padding: "16px 28px",
                  fontSize: 36,
                  fontWeight: 700,
                  opacity: enter(frame, chip.at, 12),
                }}
              >
                {chip.t}
              </div>
            ))}
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, 300, 16), 30),
            position: "absolute",
            left: 84,
            top: 980,
            fontSize: 62,
            fontWeight: 800,
            letterSpacing: -1.8,
            color: "#fff",
          }}
        >
          <Mark at={312} color={C.coral} textColor="#fff">
            А вес всё так же стоит.
          </Mark>
        </div>
      </Stage>
      <Flash at={135} len={5} />
      <Flash at={215} len={5} />
    </AbsoluteFill>
  );
};

export const Doctor: React.FC = () => {
  const frame = useCurrentFrame();
  const sweep = interpolate(frame, [168, 200], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/talk.mp4" darken={0.44} position="center 30%" />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, 0, 16), 40),
            fontSize: 96,
            lineHeight: 1.04,
            fontWeight: 800,
            letterSpacing: -3.2,
            color: "#fff",
            maxWidth: 880,
          }}
        >
          Давайте наконец
          <br />
          поговорим с врачом
        </div>
        <div style={{ position: "relative", marginTop: 34, maxWidth: 860 }}>
          <div
            style={{
              fontSize: 52,
              lineHeight: 1.25,
              fontWeight: 600,
              color: "rgba(255,255,255,0.86)",
              opacity: enter(frame, 161, 16),
            }}
          >
            о том, что действительно{" "}
            <span style={{ color: C.mint, fontWeight: 800 }}>доказано и работает</span>
          </div>
          <div
            style={{
              marginTop: 14,
              height: 8,
              width: `${sweep}%`,
              maxWidth: 520,
              backgroundColor: C.mint,
              borderRadius: 4,
            }}
          />
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

export const Event: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const date = bounce(frame, fps, 4);

  return (
    <Stage bg={C.blue} grid={false}>
      <div style={riseStyle(enter(frame, 0, 12), 20)}>
        <Kicker color="rgba(255,255,255,0.7)">Первая встреча биохакинг-клуба</Kicker>
      </div>
      <div
        style={{
          fontSize: 132,
          lineHeight: 0.98,
          fontWeight: 800,
          letterSpacing: -5,
          color: "#fff",
          opacity: Math.min(1, date * 1.4),
          transform: `translateY(${(1 - date) * 50}px)`,
        }}
      >
        8 октября
        <br />
        <span style={{ color: C.mint }}>18:00</span> по Москве
      </div>
      <Annotate
        kind="circle"
        at={40}
        duration={16}
        color={C.mint}
        width={430}
        height={190}
        stroke={10}
        style={{ left: 50, top: 476 }}
      />
      <div
        style={{
          ...riseStyle(enter(frame, 174, 18), 36),
          marginTop: 44,
          fontSize: 50,
          lineHeight: 1.24,
          fontWeight: 700,
          color: "rgba(255,255,255,0.9)",
          maxWidth: 860,
          borderLeft: `6px solid ${C.mint}`,
          paddingLeft: 26,
        }}
      >
        Почему вес встал после 30
        <br />
        и как его сдвинуть
      </div>
    </Stage>
  );
};
