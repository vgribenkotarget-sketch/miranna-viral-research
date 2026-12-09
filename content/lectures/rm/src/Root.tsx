import React from "react";
import { Composition } from "remotion";
import { LectureClip, clipFrames } from "./Clip";
import { TERMOSTAT, PENSIYA, RESTORAN, BERECH, VPCH, FLUORO } from "./clips";
import { TalkClip, talkFrames } from "./Talk";
import { SOYUZNIK } from "./talks";
import { TierReel, tierFrames, TIER_VES } from "./Tier";
import { QAClip, qaFrames } from "./QA";
import { QA1, QA2, QA4 } from "./qa";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Termostat" component={LectureClip} defaultProps={{ cfg: TERMOSTAT }} durationInFrames={clipFrames(TERMOSTAT)} fps={30} width={1080} height={1920} />
    <Composition id="Pensiya" component={LectureClip} defaultProps={{ cfg: PENSIYA }} durationInFrames={clipFrames(PENSIYA)} fps={30} width={1080} height={1920} />
    <Composition id="Restoran" component={LectureClip} defaultProps={{ cfg: RESTORAN }} durationInFrames={clipFrames(RESTORAN)} fps={30} width={1080} height={1920} />
    <Composition id="Berech" component={LectureClip} defaultProps={{ cfg: BERECH }} durationInFrames={clipFrames(BERECH)} fps={30} width={1080} height={1920} />
    <Composition id="Vpch" component={LectureClip} defaultProps={{ cfg: VPCH }} durationInFrames={clipFrames(VPCH)} fps={30} width={1080} height={1920} />
    <Composition id="Fluoro" component={LectureClip} defaultProps={{ cfg: FLUORO }} durationInFrames={clipFrames(FLUORO)} fps={30} width={1080} height={1920} />
    <Composition id="Soyuznik" component={TalkClip} defaultProps={{ cfg: SOYUZNIK }} durationInFrames={talkFrames(SOYUZNIK)} fps={30} width={1080} height={1920} />
    <Composition id="QA1" component={QAClip} defaultProps={{ cfg: QA1 }} durationInFrames={qaFrames(QA1)} fps={30} width={1080} height={1350} />
    <Composition id="QA2" component={QAClip} defaultProps={{ cfg: QA2 }} durationInFrames={qaFrames(QA2)} fps={30} width={1080} height={1350} />
    <Composition id="QA4" component={QAClip} defaultProps={{ cfg: QA4 }} durationInFrames={qaFrames(QA4)} fps={30} width={1080} height={1350} />
    <Composition id="TierVes" component={TierReel} defaultProps={{ cfg: TIER_VES }} durationInFrames={tierFrames(TIER_VES)} fps={30} width={1080} height={1920} />
  </>
);
