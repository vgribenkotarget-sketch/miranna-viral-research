import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Accent, Headline, Stage } from "../ui";

type Msg = {
  text: string;
  who: string;
  side: "left" | "right";
  color: string;
  at: number;
};

const MSGS: Msg[] = [
  {
    text: "Anyone here stayed on creatine past 6 months?",
    who: "K",
    side: "left",
    color: "#F0B429",
    at: 26,
  },
  {
    text: "Month 9. Happy to tell you how it actually went.",
    who: "S",
    side: "right",
    color: C.blue,
    at: 72,
  },
  {
    text: "Oura or Whoop if you lift heavy?",
    who: "D",
    side: "left",
    color: C.coral,
    at: 122,
  },
  {
    text: "Wore both for a year. Ask me anything.",
    who: "M",
    side: "right",
    color: C.blue,
    at: 168,
  },
];

const Bubble: React.FC<{ msg: Msg; progress: number }> = ({ msg, progress }) => {
  const isRight = msg.side === "right";
  return (
    <div
      style={{
        display: "flex",
        flexDirection: isRight ? "row-reverse" : "row",
        alignItems: "flex-end",
        gap: 20,
        opacity: Math.min(1, progress * 1.5),
        transform: `translateY(${(1 - progress) * 50}px) scale(${0.94 + progress * 0.06})`,
        transformOrigin: isRight ? "bottom right" : "bottom left",
      }}
    >
      <div
        style={{
          width: 76,
          height: 76,
          borderRadius: 38,
          backgroundColor: msg.color,
          color: "#fff",
          fontSize: 34,
          fontWeight: 800,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          flexShrink: 0,
        }}
      >
        {msg.who}
      </div>
      <div
        style={{
          maxWidth: 700,
          backgroundColor: isRight ? C.blue : C.paper,
          color: isRight ? C.paper : C.ink,
          border: isRight ? "none" : `3px solid ${C.line}`,
          borderRadius: 36,
          borderBottomRightRadius: isRight ? 10 : 36,
          borderBottomLeftRadius: isRight ? 36 : 10,
          padding: "30px 38px",
          fontSize: 42,
          lineHeight: 1.25,
          fontWeight: 600,
        }}
      >
        {msg.text}
      </div>
    </div>
  );
};

export const Voices: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lift = interpolate(frame, [186, 212], [0, -40], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <Stage background={C.soft} justify="center">
      <div style={{ ...riseStyle(enter(frame, 0, 16), 36), marginBottom: 54 }}>
        <Headline size={84}>
          And the part you
          <br />
          <Accent color={C.blue}>can&apos;t Google</Accent>:
        </Headline>
      </div>

      <div
        style={{
          width: "100%",
          display: "flex",
          flexDirection: "column",
          gap: 26,
          transform: `translateY(${lift}px)`,
        }}
      >
        {MSGS.map((m) => (
          <Bubble key={m.text} msg={m} progress={bounce(frame, fps, m.at)} />
        ))}
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 196, 22), 40),
          marginTop: 54,
          fontSize: 46,
          fontWeight: 800,
          letterSpacing: -1,
          color: C.ink,
        }}
      >
        Real women. Real experience. No sponsors.
      </div>
    </Stage>
  );
};
