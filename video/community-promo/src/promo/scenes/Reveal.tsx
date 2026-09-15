import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Headline, Logo, PlaneIcon, Stage, Support } from "../ui";

export const Reveal: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const card = bounce(frame, fps, 22);

  return (
    <Stage>
      <div style={riseStyle(enter(frame, 0, 16), 40)}>
        <Headline size={92}>So we built a room for that.</Headline>
      </div>

      <div
        style={{
          marginTop: 70,
          width: "100%",
          backgroundColor: C.soft,
          borderRadius: 48,
          padding: 56,
          display: "flex",
          alignItems: "center",
          gap: 32,
          opacity: card,
          transform: `translateY(${(1 - card) * 70}px) scale(${0.96 + card * 0.04})`,
        }}
      >
        <Logo size={110} />
        <div style={{ flex: 1 }}>
          <div
            style={{
              fontSize: 52,
              fontWeight: 800,
              letterSpacing: -1.8,
              color: C.ink,
              whiteSpace: "nowrap",
            }}
          >
            Miranna Community
          </div>
          <Support size={40} style={{ marginTop: 10 }}>
            Free · on Telegram
          </Support>
        </div>
        <div
          style={{
            transform: `translateX(${(1 - enter(frame, 40, 20)) * -30}px)`,
            opacity: enter(frame, 40, 20),
          }}
        >
          <PlaneIcon size={78} />
        </div>
      </div>
    </Stage>
  );
};
