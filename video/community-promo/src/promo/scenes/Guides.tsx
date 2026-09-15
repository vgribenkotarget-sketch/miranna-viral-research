import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C, F } from "../theme";
import { Headline, Kicker, Stage } from "../ui";

const GUIDES = [
  {
    title: "Protein\nfor Women",
    sub: "How much you actually need",
    bg: C.blue,
    fg: "#FFFFFF",
    tint: C.mint,
    tilt: -2.5,
  },
  {
    title: "Creatine\nfor Women",
    sub: "Dosing, timing, what research says",
    bg: C.soft,
    fg: C.ink,
    tint: C.blue,
    tilt: 2,
  },
  {
    title: "Sauna\nProtocol",
    sub: "Temperature, duration, frequency",
    bg: C.coral,
    fg: "#FFFFFF",
    tint: "#FFE2DA",
    tilt: 2.4,
  },
  {
    title: "Smart Watches\n& Rings",
    sub: "What to buy in 2026",
    bg: C.ink,
    fg: "#FFFFFF",
    tint: C.mint,
    tilt: -1.8,
  },
];

export const Guides: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <Stage>
      <div style={{ ...riseStyle(enter(frame, 0, 14), 20), marginBottom: 36 }}>
        <Kicker dot={C.mint}>Inside, every week</Kicker>
      </div>

      <div style={riseStyle(enter(frame, 6, 18), 44)}>
        <Headline size={104}>Guides you keep.</Headline>
      </div>

      <div
        style={{
          marginTop: 56,
          width: "100%",
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          gap: 26,
        }}
      >
        {GUIDES.map((g, i) => {
          const p = bounce(frame, fps, 30 + i * 18);
          return (
            <div
              key={g.title}
              style={{
                backgroundColor: g.bg,
                borderRadius: 34,
                padding: 40,
                height: 400,
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                opacity: Math.min(1, p * 1.4),
                transform: `translateY(${(1 - p) * 80}px) rotate(${g.tilt * p}deg) scale(${0.9 + p * 0.1})`,
              }}
            >
              <div
                style={{
                  fontSize: 30,
                  fontWeight: 700,
                  letterSpacing: 1.6,
                  textTransform: "uppercase",
                  color: g.tint,
                }}
              >
                Guide
              </div>
              <div>
                <div
                  style={{
                    fontSize: 54,
                    lineHeight: 1.05,
                    fontWeight: 800,
                    letterSpacing: -1.8,
                    color: g.fg,
                    whiteSpace: "pre-line",
                  }}
                >
                  {g.title}
                </div>
                <div
                  style={{
                    marginTop: 18,
                    fontSize: 28,
                    fontWeight: 500,
                    lineHeight: 1.25,
                    color: g.fg,
                    opacity: 0.72,
                  }}
                >
                  {g.sub}
                </div>
              </div>
              <div
                style={{
                  fontFamily: F.serif,
                  fontStyle: "italic",
                  fontSize: 30,
                  color: g.fg,
                  opacity: 0.6,
                }}
              >
                Summarised by Miranna
              </div>
            </div>
          );
        })}
      </div>
    </Stage>
  );
};
