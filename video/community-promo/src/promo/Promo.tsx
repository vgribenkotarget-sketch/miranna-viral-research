import { linearTiming, TransitionSeries } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { Cta } from "./scenes/Cta";
import { Gadgets } from "./scenes/Gadgets";
import { Gap } from "./scenes/Gap";
import { Guides } from "./scenes/Guides";
import { Noise } from "./scenes/Noise";
import { Research } from "./scenes/Research";
import { Reveal } from "./scenes/Reveal";
import { Voices } from "./scenes/Voices";
import { C, SCENES, TOTAL, TRANSITION } from "./theme";

const SCENE_COMPONENTS = {
  noise: Noise,
  gap: Gap,
  reveal: Reveal,
  research: Research,
  gadgets: Gadgets,
  guides: Guides,
  voices: Voices,
  cta: Cta,
} as const;

const TRANSITIONS = [
  slide({ direction: "from-bottom" }),
  slide({ direction: "from-bottom" }),
  fade(),
  slide({ direction: "from-right" }),
  slide({ direction: "from-right" }),
  slide({ direction: "from-bottom" }),
  slide({ direction: "from-bottom" }),
];

const ProgressBar: React.FC = () => {
  const frame = useCurrentFrame();
  const progress = Math.min(1, frame / TOTAL);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start" }}>
      <div style={{ height: 10, width: "100%", backgroundColor: "rgba(0,0,0,0.07)" }}>
        <div
          style={{
            height: "100%",
            width: `${progress * 100}%`,
            backgroundColor: C.mint,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

export const Promo: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: C.paper }}>
      <TransitionSeries>
        {SCENES.map((scene, i) => {
          const Component = SCENE_COMPONENTS[scene.id];
          return (
            <React.Fragment key={scene.id}>
              <TransitionSeries.Sequence durationInFrames={scene.duration}>
                <Component />
              </TransitionSeries.Sequence>
              {i < SCENES.length - 1 ? (
                <TransitionSeries.Transition
                  presentation={TRANSITIONS[i]}
                  timing={linearTiming({ durationInFrames: TRANSITION })}
                />
              ) : null}
            </React.Fragment>
          );
        })}
      </TransitionSeries>
      <ProgressBar />
    </AbsoluteFill>
  );
};
