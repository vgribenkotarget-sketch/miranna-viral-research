import React from "react";
import { useCurrentFrame } from "remotion";
import { enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Headline, Kicker, Stage, Support } from "../ui";

const ROWS = [
  { name: "Apple Watch 10", price: "$399", best: "ECG · cycle · workouts" },
  { name: "Samsung Watch 7", price: "$250–300", best: "ECG · body composition" },
  { name: "Oura Ring 4", price: "$349+", best: "sleep · temperature" },
  { name: "Whoop 5.0", price: "$200+/yr", best: "HRV · recovery" },
];

export const Gadgets: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <Stage>
      <div style={{ ...riseStyle(enter(frame, 0, 14), 20), marginBottom: 40 }}>
        <Kicker dot={C.coral}>Inside, every week</Kicker>
      </div>

      <div style={riseStyle(enter(frame, 6, 18), 44)}>
        <Headline size={104}>
          Gadgets,
          <br />
          compared.
        </Headline>
      </div>

      <div style={{ ...riseStyle(enter(frame, 18, 18), 30), marginTop: 28 }}>
        <Support>Price, accuracy, and what year-long users report.</Support>
      </div>

      <div
        style={{
          marginTop: 56,
          width: "100%",
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}
      >
        {ROWS.map((row, i) => {
          const p = enter(frame, 40 + i * 20, 20);
          return (
            <div
              key={row.name}
              style={{
                opacity: p,
                transform: `translateX(${(1 - p) * 70}px)`,
                backgroundColor: C.soft,
                borderRadius: 28,
                padding: "26px 36px",
                display: "flex",
                alignItems: "center",
                gap: 24,
              }}
            >
              <div style={{ flex: 1, minWidth: 0 }}>
                <div
                  style={{
                    fontSize: 44,
                    fontWeight: 800,
                    letterSpacing: -1.2,
                    color: C.ink,
                    whiteSpace: "nowrap",
                  }}
                >
                  {row.name}
                </div>
                <div
                  style={{
                    marginTop: 6,
                    fontSize: 30,
                    fontWeight: 600,
                    color: C.inkSoft,
                    whiteSpace: "nowrap",
                  }}
                >
                  {row.best}
                </div>
              </div>
              <div
                style={{
                  fontSize: 40,
                  fontWeight: 800,
                  color: C.blue,
                  whiteSpace: "nowrap",
                }}
              >
                {row.price}
              </div>
            </div>
          );
        })}
      </div>
    </Stage>
  );
};
