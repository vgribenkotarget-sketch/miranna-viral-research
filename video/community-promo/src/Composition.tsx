import { Composition } from "remotion";
import { Promo } from "./promo/Promo";
import { TOTAL } from "./promo/theme";

export const MyComposition = () => {
  return (
    <Composition
      id="CommunityPromo"
      component={Promo}
      durationInFrames={TOTAL}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
