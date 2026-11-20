import React from "react";
import { Composition } from "remotion";
import { Reel, TOTAL } from "./Reel";
import { Short, CFG2, CFG2S, CFG3, EN, total } from "./Short";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="GtaReel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="GtaShort" component={Short} defaultProps={{ cfg: CFG2 }} durationInFrames={total(CFG2)} fps={30} width={1080} height={1920} />
    <Composition id="GtaShortStudio" component={Short} defaultProps={{ cfg: CFG2S }} durationInFrames={total(CFG2S)} fps={30} width={1080} height={1920} />
    <Composition id="GtaShortStudioEN" component={Short} defaultProps={{ cfg: { ...CFG2S, txt: EN } }} durationInFrames={total(CFG2S)} fps={30} width={1080} height={1920} />
    <Composition id="GtaShort3" component={Short} defaultProps={{ cfg: CFG3 }} durationInFrames={total(CFG3)} fps={30} width={1080} height={1920} />
  </>
);
