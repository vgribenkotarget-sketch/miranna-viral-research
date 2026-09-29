import React from "react";
import { Composition } from "remotion";
import { Reel } from "./Reel";
import { TOTAL } from "./script";
import { Reel01, REEL01 } from "./collage/Reel01";
import { MirrenReel, MIRREN_TOTAL } from "./mirren/Reel";
import { AutumnPanorama, AutumnSlide, PANO_W, SLIDE_FRAMES, SLIDE_H, SLIDE_W } from "./carousel/Autumn";
import { FPS, H, W } from "./theme";
import "./index.css";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Reel" component={Reel} durationInFrames={TOTAL} fps={FPS} width={W} height={H} />
    <Composition id="Autumn" component={AutumnPanorama} durationInFrames={1} fps={FPS} width={PANO_W} height={SLIDE_H} />
    <Composition id="AutumnSlide" component={AutumnSlide} durationInFrames={SLIDE_FRAMES} fps={FPS} width={SLIDE_W} height={SLIDE_H} defaultProps={{ slide: 0 }} />
    <Composition id="Mirren" component={MirrenReel} durationInFrames={MIRREN_TOTAL} fps={FPS} width={W} height={H} />
    <Composition id="Reel01" component={Reel01} durationInFrames={REEL01} fps={FPS} width={W} height={H} />
  </>
);
