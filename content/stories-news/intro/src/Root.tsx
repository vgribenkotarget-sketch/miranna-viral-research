import React from "react";
import { Composition } from "remotion";
import { Intro } from "./Intro";
export const RemotionRoot: React.FC = () => (<Composition id="NewsIntro" component={Intro} durationInFrames={180} fps={30} width={1080} height={1920} />);
