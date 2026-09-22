import React from "react";
import { AbsoluteFill, interpolate, random, spring, Easing } from "remotion";
import { COLORS } from "./theme";
import { UI_FONT } from "./fonts";
import { Ruble } from "./UI";
import { CART } from "./products/catalog";

// The moment the cart is full: three red flashes, a torn-tape glitch, a strike
// through the basket, then a system alert that slams in and stays.
export const ErrorLayer: React.FC<{
  readonly local: number;
  readonly fps: number;
}> = ({ local, fps }) => {
  if (local < 0) {
    return null;
  }

  const flash =
    interpolate(local, [0, 2, 6, 9], [0, 0.8, 0.1, 0], {
      extrapolateRight: "clamp",
    }) +
    interpolate(local, [10, 12, 15, 18], [0, 0.55, 0.08, 0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });

  const glitch = interpolate(local, [0, 3, 18, 24], [0, 1, 1, 0], {
    extrapolateRight: "clamp",
  });

  const strike = interpolate(local, [6, 20], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });

  const dialog = spring({
    frame: local - 16,
    fps,
    config: { damping: 13, mass: 0.7, stiffness: 190 },
  });

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: COLORS.error, opacity: flash }} />

      {/* torn horizontal slices pulled out of register */}
      {glitch > 0
        ? [0, 1, 2, 3, 4].map((i) => {
            const top = 320 + i * 260 + random(`gy${i}`) * 120;
            const h = 26 + random(`gh${i}`) * 44;
            const shift =
              (random(`gs${i}-${Math.floor(local / 2)}`) - 0.5) * 190 * glitch;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: shift,
                  top,
                  width: "100%",
                  height: h,
                  background: i % 2 === 0 ? COLORS.error : COLORS.ink,
                  opacity: 0.2 * glitch,
                }}
              />
            );
          })
        : null}

      {/* strike through the basket */}
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", left: 0, top: 0 }}
      >
        <g
          stroke={COLORS.error}
          strokeWidth="22"
          strokeLinecap="round"
          opacity={strike > 0 ? 0.95 : 0}
        >
          <line
            x1={CART.cx - CART.w / 2}
            y1={CART.cy - CART.h / 2}
            x2={
              CART.cx - CART.w / 2 + CART.w * Math.min(1, strike * 2)
            }
            y2={
              CART.cy - CART.h / 2 + CART.h * Math.min(1, strike * 2)
            }
          />
          <line
            x1={CART.cx + CART.w / 2}
            y1={CART.cy - CART.h / 2}
            x2={
              CART.cx + CART.w / 2 - CART.w * Math.max(0, strike * 2 - 1)
            }
            y2={
              CART.cy - CART.h / 2 + CART.h * Math.max(0, strike * 2 - 1)
            }
          />
        </g>
      </svg>

      {/* system alert */}
      <div
        style={{
          position: "absolute",
          left: 110,
          top: 360,
          width: 860,
          borderRadius: 30,
          overflow: "hidden",
          background: COLORS.white,
          border: `4px solid ${COLORS.errorDeep}`,
          boxShadow: "0 40px 70px rgba(58,12,6,0.4)",
          opacity: dialog,
          transform: `translateY(${(1 - dialog) * -70}px) scale(${0.86 + dialog * 0.14})`,
          fontFamily: UI_FONT,
        }}
      >
        <div
          style={{
            background: COLORS.error,
            padding: "24px 34px",
            display: "flex",
            alignItems: "center",
            gap: 20,
          }}
        >
          <svg width="46" height="46" viewBox="0 0 24 24" fill="none">
            <path
              d="M12 3l9.5 17H2.5z"
              fill="#FFFFFF"
              stroke="#FFFFFF"
              strokeWidth="1.6"
              strokeLinejoin="round"
            />
            <path
              d="M12 9.5v5"
              stroke={COLORS.error}
              strokeWidth="2.6"
              strokeLinecap="round"
            />
            <circle cx="12" cy="17.4" r="1.5" fill={COLORS.error} />
          </svg>
          <span
            style={{
              fontSize: 42,
              fontWeight: 700,
              letterSpacing: 2,
              color: COLORS.white,
            }}
          >
            ОШИБКА КОРЗИНЫ
          </span>
        </div>
        <div style={{ padding: "40px 40px 34px" }}>
          <div
            style={{
              fontSize: 52,
              fontWeight: 700,
              color: COLORS.ink,
              lineHeight: 1.18,
            }}
          >
            Дело вообще не в этом.
          </div>
          <div
            style={{
              marginTop: 18,
              fontSize: 34,
              fontWeight: 500,
              color: COLORS.inkSoft,
              display: "flex",
              alignItems: "center",
            }}
          >
            6 товаров · 36 550
            <Ruble size={28} color={COLORS.inkSoft} />
            <span style={{ marginLeft: 10 }}>· 0 привычек</span>
          </div>
          <div
            style={{
              marginTop: 34,
              display: "flex",
              justifyContent: "flex-end",
            }}
          >
            <div
              style={{
                padding: "16px 54px",
                borderRadius: 18,
                background: COLORS.pageEdge,
                border: `2px solid ${COLORS.hairline}`,
                fontSize: 34,
                fontWeight: 600,
                color: COLORS.inkSoft,
              }}
            >
              ОК
            </div>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
