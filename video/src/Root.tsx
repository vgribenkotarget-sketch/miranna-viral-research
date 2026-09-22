import "./index.css";
import { Composition } from "remotion";
import { Reel } from "./Reel";
import { FPS, T } from "./theme";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="CartMyths"
      component={Reel}
      durationInFrames={T.total}
      fps={FPS}
      width={1080}
      height={1920}
    />
  );
};
