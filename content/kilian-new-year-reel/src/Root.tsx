import { Composition } from "remotion";
import { Reel, TOTAL } from "./Composition";

export const RemotionRoot: React.FC = () => (
  <Composition id="Reel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
);
