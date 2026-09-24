import React from "react";
import {
  AbsoluteFill,
  Audio,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
} from "remotion";
import { C } from "../promo/theme";
import { Avatar, Captions, Clip, Grain, INK, Progress } from "./fx";
import { Agenda, Final, NoDiscipline, Question, Speaker, Takeaways } from "./scenes/partB";
import { Doctor, Event, Market, Terms, Trials } from "./scenes/partA";
import { CUTAWAYS, SCENES, SceneId } from "./timeline";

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

/** Short dip in on every cut — reads as an edit, not a slide change. */
const Cut: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 4], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <AbsoluteFill style={{ opacity }}>{children}</AbsoluteFill>;
};

/** Footage alone, full frame, no layout: the beat breathes between text blocks. */
const Cutaway: React.FC<{ src: string; label?: string; position?: string }> = ({
  src,
  label,
  position,
}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, 5], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ opacity: p }}>
      <Clip src={src} darken={0.26} position={position} zoom={0.08} />
      {label ? (
        <div
          style={{
            position: "absolute",
            left: 84,
            bottom: 980,
            backgroundColor: C.coral,
            color: "#fff",
            borderRadius: 14,
            padding: "16px 28px",
            fontSize: 46,
            fontWeight: 900,
            letterSpacing: 1.5,
            textTransform: "uppercase",
            transform: `rotate(-3deg) scale(${0.9 + p * 0.1})`,
            boxShadow: "0 20px 50px rgba(0,0,0,0.5)",
          }}
        >
          {label}
        </div>
      ) : null}
    </AbsoluteFill>
  );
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

      {CUTAWAYS.map((cut) => (
        <Sequence
          key={`${cut.src}-${cut.from}`}
          from={cut.from}
          durationInFrames={cut.to - cut.from}
          premountFor={20}
        >
          <Cutaway src={cut.src} label={cut.label} position={cut.position} />
        </Sequence>
      ))}

      <Captions />
      <Avatar />
      <Grain opacity={0.12} />
      <Progress />
      <Audio src={staticFile("vo-avatar.mp3")} />
    </AbsoluteFill>
  );
};
