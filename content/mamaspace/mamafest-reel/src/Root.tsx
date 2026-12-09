import { Composition } from "remotion";
import { Reel, TOTAL } from "./Reel";
import { Dump, DUMP_TOTAL } from "./Dump";
import { Story, STORY_TOTAL } from "./Story";

export const RemotionRoot = () => (
  <>
    <Composition id="MamaFest" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="PhotoDump" component={Dump} durationInFrames={DUMP_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="DoodleStory" component={Story} durationInFrames={STORY_TOTAL} fps={30} width={1080} height={1920} />
  </>
);
