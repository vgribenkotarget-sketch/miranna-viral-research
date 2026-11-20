import React from "react";
import { Composition } from "remotion";
import { LectureClip, clipFrames } from "./Clip";
import { TERMOSTAT, PENSIYA, RESTORAN, BERECH } from "./clips";
import { TalkClip, talkFrames } from "./Talk";
import { SOYUZNIK } from "./talks";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Termostat" component={LectureClip} defaultProps={{ cfg: TERMOSTAT }} durationInFrames={clipFrames(TERMOSTAT)} fps={30} width={1080} height={1920} />
    <Composition id="Pensiya" component={LectureClip} defaultProps={{ cfg: PENSIYA }} durationInFrames={clipFrames(PENSIYA)} fps={30} width={1080} height={1920} />
    <Composition id="Restoran" component={LectureClip} defaultProps={{ cfg: RESTORAN }} durationInFrames={clipFrames(RESTORAN)} fps={30} width={1080} height={1920} />
    <Composition id="Berech" component={LectureClip} defaultProps={{ cfg: BERECH }} durationInFrames={clipFrames(BERECH)} fps={30} width={1080} height={1920} />
    <Composition id="Soyuznik" component={TalkClip} defaultProps={{ cfg: SOYUZNIK }} durationInFrames={talkFrames(SOYUZNIK)} fps={30} width={1080} height={1920} />
  </>
);
