import React from "react";
import { interpolate, Easing } from "remotion";
import { COLORS, SEARCH_QUERY, T } from "./theme";
import { UI_FONT } from "./fonts";

export const Ruble: React.FC<{
  readonly size: number;
  readonly color: string;
}> = ({ size, color }) => (
  <svg
    width={size * 0.62}
    height={size}
    viewBox="0 0 60 96"
    style={{ display: "block", marginLeft: size * 0.26 }}
  >
    <g
      stroke={color}
      strokeWidth="13"
      fill="none"
      strokeLinecap="square"
    >
      <path d="M17 10V86" />
      <path d="M17 10h17a20 20 0 0 1 0 40H17" />
      <path d="M3 64h40" />
    </g>
  </svg>
);

export const PageChrome: React.FC = () => (
  <div
    style={{
      position: "absolute",
      top: 0,
      left: 0,
      width: "100%",
      height: 104,
      background: COLORS.pageEdge,
      borderBottom: `2px solid ${COLORS.hairline}`,
      display: "flex",
      alignItems: "center",
      gap: 24,
      paddingLeft: 40,
      paddingRight: 40,
    }}
  >
    <div style={{ display: "flex", gap: 14 }}>
      {["#DFD5CD", "#DFD5CD", "#DFD5CD"].map((c, i) => (
        <div
          key={i}
          style={{ width: 18, height: 18, borderRadius: 9, background: c }}
        />
      ))}
    </div>
    <div
      style={{
        flex: 1,
        height: 56,
        borderRadius: 28,
        background: COLORS.white,
        border: `2px solid ${COLORS.hairline}`,
        display: "flex",
        alignItems: "center",
        paddingLeft: 24,
        gap: 14,
        fontFamily: UI_FONT,
        fontSize: 26,
        color: COLORS.inkSoft,
      }}
    >
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
        <circle cx="12" cy="12" r="9" stroke={COLORS.inkSoft} strokeWidth="2" />
        <path d="M3 12h18M12 3c4 4.5 4 13.5 0 18C8 16.5 8 7.5 12 3z" stroke={COLORS.inkSoft} strokeWidth="2" />
      </svg>
      поиск
    </div>
  </div>
);

export const SearchBar: React.FC<{ readonly frame: number }> = ({ frame }) => {
  const typed = Math.max(
    0,
    Math.min(
      SEARCH_QUERY.length,
      Math.floor((frame - T.typeStart) / T.typeCharEvery),
    ),
  );
  const text = SEARCH_QUERY.slice(0, typed);
  const doneAt = T.typeStart + SEARCH_QUERY.length * T.typeCharEvery;
  // solid caret while keys are landing, slow blink once the query is complete
  const caretOn = frame < doneAt ? true : Math.floor((frame - doneAt) / 15) % 2 === 0;

  return (
    <div
      style={{
        position: "absolute",
        top: 196,
        left: 90,
        width: 900,
        height: 116,
        borderRadius: 58,
        background: COLORS.white,
        border: `2px solid ${COLORS.hairline}`,
        boxShadow: "0 10px 30px rgba(80,52,42,0.10)",
        display: "flex",
        alignItems: "center",
        paddingLeft: 44,
        paddingRight: 44,
        gap: 26,
      }}
    >
      <svg width="42" height="42" viewBox="0 0 24 24" fill="none">
        <circle cx="11" cy="11" r="7" stroke={COLORS.inkSoft} strokeWidth="2.4" />
        <path d="M16.5 16.5L21 21" stroke={COLORS.inkSoft} strokeWidth="2.4" strokeLinecap="round" />
      </svg>
      <div
        style={{
          flex: 1,
          fontFamily: UI_FONT,
          fontSize: 44,
          fontWeight: 500,
          color: COLORS.ink,
          whiteSpace: "nowrap",
          display: "flex",
          alignItems: "center",
        }}
      >
        {text}
        <span
          style={{
            display: "inline-block",
            width: 3,
            height: 50,
            marginLeft: 4,
            background: COLORS.ink,
            opacity: caretOn ? 1 : 0,
          }}
        />
      </div>
      <svg width="34" height="40" viewBox="0 0 24 24" fill="none">
        <rect x="9" y="2" width="6" height="12" rx="3" fill={COLORS.rose} />
        <path d="M5 11a7 7 0 0 0 14 0M12 18v4" stroke={COLORS.inkSoft} strokeWidth="2.2" strokeLinecap="round" />
      </svg>
    </div>
  );
};

export const Cursor: React.FC<{
  readonly x: number;
  readonly y: number;
  readonly press: number;
  readonly opacity: number;
}> = ({ x, y, press, opacity }) => {
  const ringScale = interpolate(press, [0, 1], [0.3, 2.1], {
    easing: Easing.out(Easing.quad),
  });

  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        opacity,
        transform: `scale(${1 - press * 0.12})`,
        transformOrigin: "0 0",
      }}
    >
      {press > 0 ? (
        <div
          style={{
            position: "absolute",
            left: -46,
            top: -46,
            width: 92,
            height: 92,
            borderRadius: 46,
            border: `6px solid ${COLORS.roseDeep}`,
            opacity: (1 - press) * 0.9,
            transform: `scale(${ringScale})`,
          }}
        />
      ) : null}
      <svg width="52" height="64" viewBox="0 0 26 32" style={{ display: "block" }}>
        <path
          d="M2 1.5l20.5 15.2h-9.2l-4.3 10.6z"
          fill={COLORS.ink}
          stroke="#FFFFFF"
          strokeWidth="2.4"
          strokeLinejoin="round"
        />
      </svg>
    </div>
  );
};

export const PriceBadge: React.FC<{
  readonly label: string;
  readonly price: string;
  readonly opacity: number;
  readonly lift: number;
}> = ({ label, price, opacity, lift }) => (
  <div
    style={{
      display: "inline-flex",
      flexDirection: "column",
      alignItems: "flex-start",
      gap: 2,
      padding: "12px 20px",
      borderRadius: 20,
      background: COLORS.white,
      border: `2px solid ${COLORS.hairline}`,
      boxShadow: "0 10px 20px rgba(80,52,42,0.16)",
      fontFamily: UI_FONT,
      whiteSpace: "nowrap",
      opacity,
      transform: `translateY(${lift}px)`,
    }}
  >
    <span
      style={{
        fontSize: 23,
        fontWeight: 600,
        letterSpacing: 1.4,
        color: COLORS.inkSoft,
      }}
    >
      {label}
    </span>
    <span
      style={{
        display: "flex",
        alignItems: "center",
        fontSize: 36,
        fontWeight: 700,
        color: COLORS.roseDeep,
      }}
    >
      {price}
      <Ruble size={30} color={COLORS.roseDeep} />
    </span>
  </div>
);

export const AddedChip: React.FC<{
  readonly progress: number;
  readonly count: number;
}> = ({ progress, count }) => {
  const y = interpolate(progress, [0, 1], [30, -18], {
    easing: Easing.out(Easing.cubic),
  });
  const opacity = interpolate(progress, [0, 0.16, 0.74, 1], [0, 1, 1, 0]);

  return (
    <div
      style={{
        position: "absolute",
        top: 1620,
        left: 0,
        width: "100%",
        display: "flex",
        justifyContent: "center",
        opacity,
        transform: `translateY(${y}px)`,
      }}
    >
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 16,
          padding: "18px 34px",
          borderRadius: 40,
          background: COLORS.ink,
          fontFamily: UI_FONT,
          fontSize: 34,
          fontWeight: 600,
          color: COLORS.white,
        }}
      >
        <svg width="34" height="34" viewBox="0 0 24 24" fill="none">
          <path d="M4 7h16l-1.8 10.4a2 2 0 0 1-2 1.6H7.8a2 2 0 0 1-2-1.6z" stroke="#FFFFFF" strokeWidth="2" />
          <path d="M8.6 7a3.4 3.4 0 0 1 6.8 0" stroke="#FFFFFF" strokeWidth="2" />
        </svg>
        В корзину · {count}/6
      </div>
    </div>
  );
};
