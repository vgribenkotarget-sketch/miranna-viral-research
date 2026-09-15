import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C, F } from "../theme";
import { Headline, Kicker, Stage, Support } from "../ui";

export const Research: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const card = bounce(frame, fps, 24);

  return (
    <Stage>
      <div style={{ ...riseStyle(enter(frame, 0, 14), 20), marginBottom: 40 }}>
        <Kicker>Inside, every week</Kicker>
      </div>

      <div style={riseStyle(enter(frame, 8, 18), 44)}>
        <Headline size={104}>
          Research,
          <br />
          broken down.
        </Headline>
      </div>

      <div style={{ ...riseStyle(enter(frame, 20, 18), 30), marginTop: 28 }}>
        <Support>We read the studies. You get the plain-English version.</Support>
      </div>

      <div
        style={{
          marginTop: 60,
          width: "100%",
          borderRadius: 40,
          backgroundColor: C.blue,
          padding: 52,
          opacity: card,
          transform: `translateY(${(1 - card) * 60}px) rotate(${(1 - card) * -1.5}deg)`,
        }}
      >
        <div
          style={{
            fontFamily: F.serif,
            fontStyle: "italic",
            fontSize: 62,
            lineHeight: 1.15,
            color: C.paper,
          }}
        >
          &ldquo;Women start with far lower baseline creatine levels than men.&rdquo;
        </div>
        <div
          style={{
            marginTop: 34,
            fontSize: 34,
            fontWeight: 700,
            letterSpacing: 1.4,
            textTransform: "uppercase",
            color: C.mint,
          }}
        >
          Creatine guide · based on 20+ studies · 2020–2026
        </div>
      </div>
    </Stage>
  );
};
