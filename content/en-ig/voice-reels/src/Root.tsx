import React from "react";
import { Composition } from "remotion";
import { VoiceReel, voiceFrames, type VoiceCfg } from "./VoiceReel";
import gottfried from "./cfg/gottfried.json";

const R: [string, VoiceCfg][] = [["Gottfried", gottfried as VoiceCfg]];
export const RemotionRoot: React.FC = () => (
  <>{R.map(([id, c]) => <Composition key={id} id={id} component={VoiceReel} defaultProps={{ cfg: c }} durationInFrames={voiceFrames(c)} fps={30} width={1080} height={1920} />)}</>
);
