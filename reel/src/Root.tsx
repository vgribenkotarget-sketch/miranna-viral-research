import React from "react";
import { Composition } from "remotion";
import { Reel } from "./Reel";
import { TimelineProto, TOTAL_PROTO } from "./webinar/Timeline";
import { TOTAL } from "./script";
import { Era2007, ERA_2007 } from "./collage/Era2007";
import { MapProto, MAP_PROTO } from "./collage/Map";
import { Reel01, REEL01 } from "./collage/Reel01";
import { Reel02, REEL02 } from "./collage/Reel02";
import { Reel03, REEL03 } from "./collage/Reel03";
import { MirrenReel, MIRREN_TOTAL } from "./mirren/Reel";
import { AutumnPanorama, AutumnSlide, PANO_W, SLIDE_FRAMES, SLIDE_H, SLIDE_W } from "./carousel/Autumn";
import { BIO_FRAMES, BiohackStory } from "./biohack/Stories";
import { AdviceBingo, AdviceChat, AdviceReceipt } from "./advice/Mockups";
import { AutumnStory, STORY_FRAMES, STORY_H, STORY_W } from "./carousel/AutumnStory";
import { FPS, H, W } from "./theme";
import "./index.css";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="TimelineProto"
      component={TimelineProto}
      durationInFrames={TOTAL_PROTO}
      fps={FPS}
      width={W}
      height={H}
    />
    <Composition id="Collage2007" component={Era2007} durationInFrames={ERA_2007} fps={FPS} width={W} height={H} />
    <Composition id="MapProto" component={MapProto} durationInFrames={MAP_PROTO} fps={FPS} width={W} height={H} />
    <Composition id="Reel01" component={Reel01} durationInFrames={REEL01} fps={FPS} width={W} height={H} />
    <Composition id="Reel02" component={Reel02} durationInFrames={REEL02} fps={FPS} width={W} height={H} />
    <Composition id="Reel03" component={Reel03} durationInFrames={REEL03} fps={FPS} width={W} height={H} />
    <Composition id="Autumn" component={AutumnPanorama} durationInFrames={1} fps={FPS} width={PANO_W} height={SLIDE_H} />
    <Composition id="AutumnSlide" component={AutumnSlide} durationInFrames={SLIDE_FRAMES} fps={FPS} width={SLIDE_W} height={SLIDE_H} defaultProps={{ slide: 0 }} />
    <Composition id="BiohackStory" component={BiohackStory} durationInFrames={BIO_FRAMES} fps={FPS} width={1080} height={1920} defaultProps={{ slide: 0 }} />
    <Composition id="AdviceChat" component={AdviceChat} durationInFrames={165} fps={FPS} width={1080} height={1920} />
    <Composition id="AdviceBingo" component={AdviceBingo} durationInFrames={120} fps={FPS} width={1080} height={1920} />
    <Composition id="AdviceReceipt" component={AdviceReceipt} durationInFrames={150} fps={FPS} width={1080} height={1920} />
    <Composition id="AutumnStory" component={AutumnStory} durationInFrames={STORY_FRAMES} fps={FPS} width={STORY_W} height={STORY_H} defaultProps={{ story: 0 }} />
    <Composition id="Mirren" component={MirrenReel} durationInFrames={MIRREN_TOTAL} fps={FPS} width={W} height={H} />
    <Composition id="Reel" component={Reel} durationInFrames={TOTAL} fps={FPS} width={W} height={H} />
  </>
);
