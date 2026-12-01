import { Composition } from "remotion";
import { Reel } from "./Composition";

export const RemotionRoot: React.FC = () => (
  <Composition id="Reel" component={Reel} durationInFrames={792} fps={30} width={1080} height={1920} />
);
