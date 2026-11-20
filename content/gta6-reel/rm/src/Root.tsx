import React from "react";
import { Composition } from "remotion";
import { Reel, TOTAL } from "./Reel";
import { Short, SHORT_TOTAL } from "./Short";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="GtaReel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="GtaShort" component={Short} durationInFrames={SHORT_TOTAL} fps={30} width={1080} height={1920} />
  </>
);
