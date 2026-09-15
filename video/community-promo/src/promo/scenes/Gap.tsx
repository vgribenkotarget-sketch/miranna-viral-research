import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../anim";
import { C } from "../theme";
import { Accent, Headline, Stage, Support } from "../ui";

export const Gap: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const scale = 0.94 + bounce(frame, fps, 0) * 0.06;

  return (
    <Stage background={C.blue} footer="light">
      <div style={{ transform: `scale(${scale})`, transformOrigin: "left center" }}>
        <Headline size={104} color={C.paper}>
          Nobody tells you what it&apos;s{" "}
          <Accent>actually like</Accent> to try it.
        </Headline>
      </div>
      <div style={{ ...riseStyle(enter(frame, 26, 18), 40), marginTop: 44 }}>
        <Support size={48} color="rgba(255,255,255,0.72)">
          For a woman your age. In your week. With your body.
        </Support>
      </div>
    </Stage>
  );
};
