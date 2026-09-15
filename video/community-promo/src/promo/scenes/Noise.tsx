import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Headline, Kicker, Stage } from "../ui";

const LINES = [
  { text: "Google gives you 40 tabs.", delay: 10 },
  { text: "The podcast gives you a protocol.", delay: 36 },
  { text: "The ad gives you a discount code.", delay: 62 },
];

export const Noise: React.FC = () => {
  const frame = useCurrentFrame();
  const strike = interpolate(frame, [88, 108], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <Stage>
      <div style={{ ...riseStyle(enter(frame, 0, 14), 20), marginBottom: 56 }}>
        <Kicker>Women&apos;s health · 2026</Kicker>
      </div>

      <div style={{ display: "flex", flexDirection: "column", gap: 34 }}>
        {LINES.map((line, i) => {
          const p = enter(frame, line.delay, 20);
          const isLast = i === LINES.length - 1;
          return (
            <div key={line.text} style={riseStyle(p, 50)}>
              <Headline size={88} color={isLast ? C.ink : C.inkSoft}>
                <span style={{ position: "relative", display: "inline-block" }}>
                  {line.text}
                  {isLast ? (
                    <span
                      style={{
                        position: "absolute",
                        left: 0,
                        top: "52%",
                        height: 8,
                        width: `${strike * 100}%`,
                        backgroundColor: C.coral,
                        borderRadius: 4,
                      }}
                    />
                  ) : null}
                </span>
              </Headline>
            </div>
          );
        })}
      </div>
    </Stage>
  );
};
