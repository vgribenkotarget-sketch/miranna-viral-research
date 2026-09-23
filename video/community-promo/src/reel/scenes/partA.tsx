import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, EASE_OUT, riseStyle } from "../../promo/anim";
import { C } from "../../promo/theme";
import { Glow, Stage } from "../fx";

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

export const Market: React.FC = () => {
  const frame = useCurrentFrame();
  const value = Math.round(
    interpolate(frame, [26, 95], [0, 388], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: EASE_OUT,
    }),
  );
  const pulse = 1 + Math.max(0, 1 - Math.abs(frame - 95) / 12) * 0.04;

  return (
    <Stage>
      <Glow color="rgba(61,229,168,0.16)" x={430} y={760} size={1000} />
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
            opacity: enter(frame, 80, 16),
          }}
        >
          млрд
        </div>
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 108, 16), 26),
          marginTop: 24,
          fontSize: 46,
          fontWeight: 600,
          color: "rgba(255,255,255,0.72)",
        }}
      >
        заработает в этом году
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 196, 18), 40),
          marginTop: 46,
          paddingTop: 34,
          borderTop: "3px solid rgba(255,255,255,0.16)",
          fontSize: 50,
          lineHeight: 1.22,
          fontWeight: 700,
          color: "#fff",
          maxWidth: 820,
        }}
      >
        Значительная часть — за слова,
        <br />
        <span style={{ color: C.coral }}>которых нет в медицине</span>
      </div>
    </Stage>
  );
};

export const Trials: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const filled = Math.floor(
    interpolate(frame, [12, 150], [0, 120], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
  );
  const collapse = interpolate(frame, [158, 170], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const zero = bounce(frame, fps, 168);

  return (
    <Stage>
      <Glow color="rgba(61,229,168,0.14)" x={430} y={820} size={980} />
      <div style={riseStyle(enter(frame, 0, 10), 20)}>
        <Kicker>Университет Сиднея</Kicker>
      </div>

      <div style={{ position: "relative", height: 620 }}>
        <div style={{ position: "absolute", left: 0, top: 0, right: 0, opacity: collapse }}>
          <Big size={150}>{filled}+</Big>
          <div
            style={{
              fontSize: 44,
              fontWeight: 600,
              color: "rgba(255,255,255,0.74)",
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
                  backgroundColor: i < filled ? "rgba(255,255,255,0.85)" : "rgba(255,255,255,0.12)",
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
          <div
            style={{
              fontSize: 50,
              fontWeight: 700,
              color: "#fff",
              marginTop: 18,
              maxWidth: 820,
              lineHeight: 1.22,
              opacity: enter(frame, 196, 14),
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
              transform: `rotate(-3deg) scale(${bounce(frame, fps, 292)})`,
            }}
          >
            НИ ОДНА
          </div>
        </div>
      </div>
    </Stage>
  );
};

const TERMS = [
  { text: "«Кортизоловый живот»", at: 6 },
  { text: "«Усталость надпочечников»", at: 40 },
  { text: "«Сломанный метаболизм»", at: 74 },
];

const PRODUCTS = [
  { name: "ДЕТОКС", at: 140 },
  { name: "ЖИРОСЖИГАТЕЛЬ", at: 168 },
  { name: "«ОТ КОРТИЗОЛА»", at: 196 },
];

export const Terms: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <Stage>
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

      <div style={{ display: "flex", gap: 18, marginTop: 54 }}>
        {PRODUCTS.map((p) => {
          const s = bounce(frame, fps, p.at);
          return (
            <div
              key={p.name}
              style={{
                flex: 1,
                backgroundColor: "rgba(255,255,255,0.08)",
                border: "2px solid rgba(255,255,255,0.16)",
                borderRadius: 24,
                padding: "30px 22px",
                textAlign: "center",
                opacity: Math.min(1, s * 1.4),
                transform: `translateY(${(1 - s) * 60}px)`,
              }}
            >
              <div style={{ fontSize: 30, fontWeight: 800, color: "#fff", letterSpacing: 0.5 }}>
                {p.name}
              </div>
              <div style={{ fontSize: 26, color: C.mint, marginTop: 12, fontWeight: 700 }}>
                продают
              </div>
            </div>
          );
        })}
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 300, 16), 30),
          marginTop: 46,
          fontSize: 56,
          fontWeight: 800,
          letterSpacing: -1.6,
          color: "#fff",
        }}
      >
        А вес всё так же стоит.
      </div>
    </Stage>
  );
};

export const Doctor: React.FC = () => {
  const frame = useCurrentFrame();
  const sweep = interpolate(frame, [206, 244], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });

  return (
    <Stage bg={C.paper} dark={false}>
      <div
        style={{
          ...riseStyle(enter(frame, 0, 16), 40),
          fontSize: 96,
          lineHeight: 1.04,
          fontWeight: 800,
          letterSpacing: -3.2,
          color: C.ink,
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
            color: C.inkSoft,
            opacity: enter(frame, 198, 16),
          }}
        >
          о том, что действительно{" "}
          <span style={{ color: C.blue, fontWeight: 800 }}>доказано и работает</span>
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
      <div
        style={{
          ...riseStyle(enter(frame, 150, 18), 36),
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
