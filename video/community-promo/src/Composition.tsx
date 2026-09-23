import { Composition } from "remotion";
import { Carousel } from "./carousel/Carousel";
import { SLIDES } from "./carousel/content";
import { Promo } from "./promo/Promo";
import { Reel } from "./reel/Reel";
import { DURATION, FPS } from "./reel/timeline";
import { TOTAL } from "./promo/theme";

export const MyComposition = () => {
  return (
    <>
      <Composition
        id="CommunityPromo"
        component={Promo}
        durationInFrames={TOTAL}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="WebinarReel"
        component={Reel}
        durationInFrames={DURATION}
        fps={FPS}
        width={1080}
        height={1920}
      />
      <Composition
        id="Carousel"
        component={Carousel}
        durationInFrames={SLIDES.length}
        fps={1}
        width={1080}
        height={1350}
      />
    </>
  );
};
