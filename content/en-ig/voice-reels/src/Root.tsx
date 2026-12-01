import React from "react";
import { Composition } from "remotion";
import { VoiceReel, voiceFrames, type VoiceCfg } from "./VoiceReel";
import gottfried from "./cfg/gottfried.json";
import sims from "./cfg/sims.json";
import mckay from "./cfg/mckay.json";
import estrogen from "./cfg/estrogen.json";
import pleasure from "./cfg/pleasure.json";

const R: [string, VoiceCfg][] = [["Ep1Gottfried", gottfried as VoiceCfg], ["Ep2Sims", sims as VoiceCfg], ["Ep3McKay", mckay as VoiceCfg], ["Ep4Estrogen", estrogen as VoiceCfg], ["Pleasure", pleasure as unknown as VoiceCfg]];
export const RemotionRoot: React.FC = () => (
  <>{R.map(([id, c]) => <Composition key={id} id={id} component={VoiceReel} defaultProps={{ cfg: c }} durationInFrames={voiceFrames(c)} fps={30} width={1080} height={1920} />)}</>
);
