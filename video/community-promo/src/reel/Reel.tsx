import React from "react";
import { AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame } from "remotion";
import { Avatar, Grain, INK, Progress } from "./fx";
import { Agenda, Final, NoDiscipline, Question, Speaker, Takeaways } from "./scenes/partB";
import { Doctor, Event, Market, Terms, Trials } from "./scenes/partA";
import { SCENES, SceneId } from "./timeline";

const COMPONENTS: Record<SceneId, React.FC> = {
  market: Market,
  trials: Trials,
  terms: Terms,
  doctor: Doctor,
  event: Event,
  speaker: Speaker,
  agenda: Agenda,
  takeaways: Takeaways,
  nodiscipline: NoDiscipline,
  question: Question,
  final: Final,
};

/** Short dip to black on every cut — reads as an edit, not a slide change. */
const Cut: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 4], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <AbsoluteFill style={{ opacity }}>{children}</AbsoluteFill>;
};

export const Reel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      {SCENES.map((scene) => {
        const Component = COMPONENTS[scene.id];
        return (
          <Sequence
            key={scene.id}
            from={scene.from}
            durationInFrames={scene.to - scene.from}
            premountFor={30}
          >
            <Cut>
              <Component />
            </Cut>
          </Sequence>
        );
      })}
      <Avatar />
      <Grain opacity={0.13} />
      <Progress />
      <Audio src={staticFile("vo-avatar.mp3")} />
    </AbsoluteFill>
  );
};
