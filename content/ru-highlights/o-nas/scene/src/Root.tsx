import React from "react";
import { Composition } from "remotion";
import { Scene, SCENE_FRAMES } from "./Scene";

export const RemotionRoot: React.FC = () => (
  <Composition id="KakObychno" component={Scene} durationInFrames={SCENE_FRAMES} fps={30} width={1080} height={1920} />
);
