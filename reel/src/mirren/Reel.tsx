import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { C, mont } from "../theme";
import { Chevrons, Chip, Dots, FilmClip, Flash, PunchLine, Rays, Scene, Shake, Sticker, Ticker } from "../components";
import { Icon } from "../icons";
import { Captions, Presenter, Progress } from "./overlay";
import { at, CAPTION_END, TOTAL } from "./script";

/*
 * Helen Mirren — the 12-minute plan. Same grammar as the JLo cut: one
 * outlined photo up front, then her own footage (muted, only shots with her
 * in frame) alternating with graphic cards. Every cut and every badge is
 * pinned to the frame its word is spoken.
 *
 * Text stays below y≈260 so the Reels header never covers it.
 */

const cut = (a: number, b: number): [number, number] => [a, b - a];

const SCENES = {
  hook: cut(0, at(11)),
  twelve: cut(at(11), at(17)),
  since: cut(at(17), at(22)),
  xbx: cut(at(22), at(27)),
  rcaf: cut(at(27), at(41)),
  floor: cut(at(41), at(46)),
  moves: cut(at(46), at(57)),
  clever: cut(at(57), at(61)),
  harder: cut(at(61), at(68)),
  levels: cut(at(68), at(83)),
  quote: cut(at(83), at(93)),
  noHour: cut(at(93), at(101)),
  sixty: cut(at(101), at(108)),
  last: cut(at(108), CAPTION_END),
  outro: cut(CAPTION_END, TOTAL),
};

/** Beat inside a scene: frames from the scene start to caption word i. */
const beat = (scene: keyof typeof SCENES, i: number) => at(i) - SCENES[scene][0];

const TOP = 270;

const Plate: React.FC<{ base: string; ray: string; raySpeed?: number; dot?: string; children?: React.ReactNode }> = ({
  base,
  ray,
  raySpeed = 0.4,
  dot = "rgba(255,255,255,0.22)",
  children,
}) => (
  <AbsoluteFill style={{ background: base, overflow: "hidden" }}>
    <Rays color={ray} count={14} speed={raySpeed} opacity={0.75} />
    <Dots color={dot} size={30} opacity={0.5} />
    {children}
  </AbsoluteFill>
);

const Top: React.FC<{ children: React.ReactNode; pad?: number }> = ({ children, pad = TOP }) => (
  <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: pad }}>{children}</AbsoluteFill>
);

/** Her footage under a dark foot so the clip's own burned-in subtitles sink back. */
const Footage: React.FC<{ src: string; duration: number; trim?: number; from?: number; to?: number; dim?: number; shake?: number }> = ({
  src,
  duration,
  trim = 0,
  from = 1.04,
  to = 1.16,
  dim = 0.35,
  shake = 0,
}) => {
  const clip = <FilmClip src={src} trimBefore={trim} duration={duration} from={from} to={to} saturate={1.2} />;
  return (
    <AbsoluteFill style={{ background: C.ink }}>
      {shake ? <Shake amount={shake} seed={src}>{clip}</Shake> : clip}
      <AbsoluteFill style={{ background: `rgba(10,1,24,${dim})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(10,1,24,0.92) 0%, rgba(10,1,24,0.6) 30%, transparent 52%)" }} />
    </AbsoluteFill>
  );
};

/* 1 — HOOK: the one outlined photo */
const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const bgScale = interpolate(frame, [0, 120], [1.28, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: C.violet, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${bgScale})` }}>
        <Rays color={C.magenta} count={18} speed={0.55} opacity={0.9} />
      </AbsoluteFill>
      <Dots color="rgba(10,1,24,0.28)" size={30} opacity={0.7} />
      <Sticker src="mirren/hook.png" height={1180} x={-60} y={330} delay={2} damping={12} glow={C.cyan} />
      <Top>
        <PunchLine text="HELEN" size={170} color={C.lime} stroke={C.ink} strokeWidth={12} delay={3} rotate={-2.5} />
        <PunchLine text="MIRREN" size={196} color={C.white} stroke={C.ink} strokeWidth={13} delay={9} rotate={2} />
        <div style={{ height: 22 }} />
        <PunchLine text={"81. NO GYM."} size={96} color={C.cyan} stroke={C.ink} strokeWidth={10} delay={at(10) - 4} rotate={-1.5} />
      </Top>
      <Chevrons y={1740} color={C.lime} speed={11} />
      <Flash at={0} color={C.white} len={4} />
    </AbsoluteFill>
  );
};

/* 2 — Her entire workout takes twelve minutes */
const Twelve: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m01.mp4" duration={d} from={1.3} to={1.18} />
    <Top>
      <Icon name="stopwatch" size={250} bg={C.lime} delay={beat("twelve", 15) - 6} rotate={-5} />
      <div style={{ height: 24 }} />
      <PunchLine text="12 MIN" size={200} color={C.lime} stroke={C.ink} strokeWidth={15} delay={beat("twelve", 15)} rotate={-2} />
    </Top>
    <Flash at={0} color={C.lime} len={3} />
  </AbsoluteFill>
);

/* 3 — Same plan since the 1960s */
const Since: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m17.mp4" duration={d} trim={40} from={1.02} to={1.14} dim={0.25} />
    <Top>
      <PunchLine text={"SAME PLAN"} size={120} color={C.white} stroke={C.ink} strokeWidth={12} delay={2} rotate={-2} />
      <div style={{ height: 14 }} />
      <PunchLine text={"SINCE THE\n1960s"} size={150} color={C.cyan} stroke={C.ink} strokeWidth={14} delay={beat("since", 21)} rotate={2} />
    </Top>
    <Flash at={0} color={C.white} len={3} />
  </AbsoluteFill>
);

/* 4 — It's called XBX: ten exercises */
const Xbx: React.FC = () => (
  <Plate base={C.magenta} ray={C.lime} raySpeed={-0.45} dot="rgba(10,1,24,0.3)">
    <Top pad={300}>
      <PunchLine text="XBX" size={330} color={C.lime} stroke={C.ink} strokeWidth={18} delay={beat("xbx", 24)} rotate={-3} />
      <div style={{ height: 20 }} />
      <PunchLine text={"10 BASIC\nEXERCISES"} size={110} color={C.white} stroke={C.ink} strokeWidth={11} delay={beat("xbx", 25)} />
    </Top>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

/* 5 — Royal Canadian Air Force, for its women, late fifties */
const Rcaf: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m18.mp4" duration={d} trim={30} from={1.14} to={1.02} dim={0.3} />
    <Top>
      <Icon name="plane" size={220} bg={C.cyan} delay={beat("rcaf", 28)} rotate={-5} />
      <div style={{ height: 26 }} />
      <PunchLine text={"ROYAL CANADIAN\nAIR FORCE"} size={104} color={C.lime} stroke={C.ink} strokeWidth={11} delay={beat("rcaf", 28) + 2} rotate={-1.5} />
    </Top>
    <Chip text="WRITTEN FOR WOMEN" bg={C.magenta} delay={beat("rcaf", 35)} rotate={-4} style={{ left: 90, top: 820 }} />
    <Chip text="LATE 1950s" bg={C.lime} delay={beat("rcaf", 39)} rotate={4} style={{ right: 90, top: 930 }} />
    <Flash at={0} color={C.cyan} len={3} />
  </AbsoluteFill>
);

/* 6 — No equipment. Just a floor. */
const Floor: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m05.mp4" duration={d} trim={60} dim={0.35} />
    <Top>
      <div style={{ display: "flex", gap: 60 }}>
        <Icon name="dumbbell" size={240} bg={C.white} crossed delay={beat("floor", 41)} rotate={-5} label="NO EQUIPMENT" />
        <Icon name="mat" size={240} bg={C.lime} delay={beat("floor", 43)} rotate={5} label="JUST A FLOOR" />
      </div>
    </Top>
    <Flash at={0} color={C.white} len={3} />
  </AbsoluteFill>
);

/* 7 — the moves, each badge landing on its word */
const Moves: React.FC = () => {
  const b = (i: number) => beat("moves", i);
  const Row: React.FC<{ children: React.ReactNode }> = ({ children }) => (
    <div style={{ display: "flex", gap: 40, justifyContent: "center" }}>{children}</div>
  );
  return (
    <Plate base={C.violet} ray={C.cyan} raySpeed={-0.5}>
      <Top pad={280}>
        <PunchLine text={"THE PLAN"} size={92} color={C.lime} stroke={C.ink} strokeWidth={11} delay={2} rotate={-2} />
        <div style={{ height: 22 }} />
        <Row>
          <Icon name="stretch" size={180} bg={C.lime} delay={b(46)} rotate={-4} label="STRETCHES" />
          <Icon name="situp" size={180} bg={C.cyan} delay={b(49)} rotate={4} label="SIT-UPS" />
          <Icon name="pushup" size={180} bg={C.magenta} delay={b(50)} rotate={-4} label="PUSH-UPS" />
        </Row>
        <div style={{ height: 22 }} />
        <Row>
          <Icon name="legraise" size={180} bg={C.lime} delay={b(51)} rotate={4} label="LEG RAISES" />
          <Icon name="run" size={180} bg={C.cyan} delay={b(54)} rotate={-4} label="RUN IN PLACE" />
        </Row>
      </Top>
      <Flash at={0} color={C.white} len={3} />
    </Plate>
  );
};

/* 8 — Here's the clever part */
const Clever: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m04.mp4" duration={d} trim={20} from={1.06} to={1.2} shake={8} />
    <Top>
      <PunchLine text={"THE CLEVER\nPART"} size={140} color={C.lime} stroke={C.ink} strokeWidth={14} delay={beat("clever", 59)} rotate={-2} />
    </Top>
    <Flash at={0} color={C.magenta} len={3} />
  </AbsoluteFill>
);

/* 9 — It never gets longer. It gets harder. */
const Harder: React.FC = () => {
  const turn = beat("harder", 65);
  const frame = useCurrentFrame();
  const second = frame >= turn;
  return (
    <Plate base={second ? C.magenta : C.ink} ray={second ? C.lime : C.violet} raySpeed={0.45}>
      <Top pad={300}>
        {second ? (
          <>
            <Icon name="stairs" size={260} bg={C.lime} delay={turn} rotate={5} />
            <div style={{ height: 30 }} />
            <PunchLine text={"IT GETS\nHARDER"} size={150} color={C.white} stroke={C.ink} strokeWidth={14} delay={turn + 2} rotate={2} />
          </>
        ) : (
          <>
            <Icon name="stopwatch" size={260} bg={C.cyan} delay={2} rotate={-5} />
            <div style={{ height: 30 }} />
            <PunchLine text={"NEVER\nLONGER"} size={150} color={C.cyan} stroke={C.ink} strokeWidth={14} delay={beat("harder", 64)} rotate={-2} />
          </>
        )}
      </Top>
      <Flash at={0} color={C.cyan} len={3} />
      <Flash at={turn} color={C.white} len={3} />
    </Plate>
  );
};

/* 10 — 48 levels; move up only when all ten fit in twelve minutes */
const Levels: React.FC = () => (
  <Plate base={C.violet} ray={C.magenta} raySpeed={0.5}>
    <Top pad={290}>
      <PunchLine text="48" size={330} color={C.lime} stroke={C.ink} strokeWidth={18} delay={2} rotate={-3} />
      <PunchLine text="LEVELS" size={120} color={C.white} stroke={C.ink} strokeWidth={12} delay={beat("levels", 69)} />
    </Top>
    <Top pad={700}>
      <div style={{ display: "flex", gap: 44, alignItems: "flex-start" }}>
        <Icon name="stairs" size={170} bg={C.cyan} delay={beat("levels", 73)} rotate={-4} label="MOVE UP" />
        <Icon name="stopwatch" size={170} bg={C.lime} delay={beat("levels", 78)} rotate={4} label="ALL 10 IN 12:00" />
      </div>
    </Top>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

/* 11 — In her words */
const Quote: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m03.mp4" duration={d} trim={170} from={1.02} to={1.14} dim={0.45} />
    <Top>
      <div style={{ fontFamily: mont, fontWeight: 900, fontSize: 40, letterSpacing: "0.2em", color: C.white, marginBottom: 18 }}>
        IN HER WORDS
      </div>
      <PunchLine text={"“UNTIL YOU CAN,\nYOU CAN'T\nMOVE UP.”"} size={122} color={C.lime} stroke={C.ink} strokeWidth={13} delay={beat("quote", 86)} rotate={-2} />
    </Top>
    <Flash at={0} color={C.white} len={4} />
  </AbsoluteFill>
);

/* 12 — No hour-long sessions. No new program every January. */
const NoHour: React.FC = () => (
  <Plate base={C.ink} ray={C.magenta} raySpeed={-0.42}>
    <Top pad={320}>
      <div style={{ display: "flex", gap: 56, alignItems: "flex-start" }}>
        <Icon name="stopwatch" size={260} bg={C.white} crossed delay={beat("noHour", 94)} rotate={-5} label="HOUR-LONG SESSIONS" />
        <Icon name="calendar" size={260} bg={C.white} crossed delay={beat("noHour", 100)} rotate={5} label="NEW PLAN EVERY JANUARY" />
      </div>
    </Top>
    <Flash at={0} color={C.magenta} len={3} />
  </Plate>
);

/* 13 — One small plan, done for sixty years */
const Sixty: React.FC<{ d: number }> = ({ d }) => (
  <AbsoluteFill>
    <Footage src="mirren/m09.mp4" duration={d} trim={10} from={1.04} to={1.16} dim={0.35} />
    <Top>
      <PunchLine text={"ONE SMALL PLAN"} size={104} color={C.white} stroke={C.ink} strokeWidth={11} delay={beat("sixty", 102)} rotate={-2} />
      <div style={{ height: 16 }} />
      <PunchLine text={"60 YEARS"} size={190} color={C.lime} stroke={C.ink} strokeWidth={16} delay={beat("sixty", 106)} rotate={2} />
    </Top>
    <Flash at={0} color={C.lime} len={3} />
  </AbsoluteFill>
);

/* 14 — Twelve minutes you actually do beats an hour you keep skipping */
const Last: React.FC = () => (
  <Plate base={C.cyan} ray={C.violet} raySpeed={0.46} dot="rgba(10,1,24,0.28)">
    <Top pad={300}>
      <PunchLine text={"12 MIN\nYOU DO"} size={118} color={C.ink} stroke={C.white} strokeWidth={10} delay={2} rotate={-2} />
      <div style={{ height: 18 }} />
      <PunchLine text={">"} size={118} color={C.magenta} stroke={C.ink} strokeWidth={12} delay={beat("last", 113)} />
      <div style={{ height: 10 }} />
      <PunchLine text={"1 HOUR\nYOU SKIP"} size={118} color={C.white} stroke={C.ink} strokeWidth={13} delay={beat("last", 115)} rotate={2} />
    </Top>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

const Outro: React.FC<{ d: number }> = ({ d }) => {
  const frame = useCurrentFrame();
  const fade = interpolate(frame, [d - 16, d], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ opacity: fade }}>
      <Footage src="mirren/m13.mp4" duration={d} from={1.0} to={1.1} dim={0.55} />
      <Top pad={360}>
        <PunchLine text={"12 MIN\n> 1 HOUR"} size={176} color={C.lime} stroke={C.ink} strokeWidth={15} delay={3} rotate={-2} shadow={`0 0 80px ${C.lime}`} />
      </Top>
      <Ticker text="HELEN MIRREN" y={1380} bg={C.magenta} color={C.white} rotate={3} speed={8} size={52} />
      <Flash at={0} color={C.lime} len={4} />
    </AbsoluteFill>
  );
};

const CUT_FRAMES = Object.values(SCENES).map(([from]) => from);

export const MirrenReel: React.FC = () => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Scene from={SCENES.hook[0]} durationInFrames={SCENES.hook[1]}><Hook /></Scene>
    <Scene from={SCENES.twelve[0]} durationInFrames={SCENES.twelve[1]}><Twelve d={SCENES.twelve[1]} /></Scene>
    <Scene from={SCENES.since[0]} durationInFrames={SCENES.since[1]}><Since d={SCENES.since[1]} /></Scene>
    <Scene from={SCENES.xbx[0]} durationInFrames={SCENES.xbx[1]}><Xbx /></Scene>
    <Scene from={SCENES.rcaf[0]} durationInFrames={SCENES.rcaf[1]}><Rcaf d={SCENES.rcaf[1]} /></Scene>
    <Scene from={SCENES.floor[0]} durationInFrames={SCENES.floor[1]}><Floor d={SCENES.floor[1]} /></Scene>
    <Scene from={SCENES.moves[0]} durationInFrames={SCENES.moves[1]}><Moves /></Scene>
    <Scene from={SCENES.clever[0]} durationInFrames={SCENES.clever[1]}><Clever d={SCENES.clever[1]} /></Scene>
    <Scene from={SCENES.harder[0]} durationInFrames={SCENES.harder[1]}><Harder /></Scene>
    <Scene from={SCENES.levels[0]} durationInFrames={SCENES.levels[1]}><Levels /></Scene>
    <Scene from={SCENES.quote[0]} durationInFrames={SCENES.quote[1]}><Quote d={SCENES.quote[1]} /></Scene>
    <Scene from={SCENES.noHour[0]} durationInFrames={SCENES.noHour[1]}><NoHour /></Scene>
    <Scene from={SCENES.sixty[0]} durationInFrames={SCENES.sixty[1]}><Sixty d={SCENES.sixty[1]} /></Scene>
    <Scene from={SCENES.last[0]} durationInFrames={SCENES.last[1]}><Last /></Scene>
    <Scene from={SCENES.outro[0]} durationInFrames={SCENES.outro[1]}><Outro d={SCENES.outro[1]} /></Scene>

    <Captions />
    <Sequence from={0} durationInFrames={CAPTION_END} premountFor={30}>
      <Presenter />
    </Sequence>
    <Progress total={TOTAL} />

    <Audio src={staticFile("voice-mirren.m4a")} volume={1} />
    <Audio src={staticFile("mirren/bed.wav")} volume={0.14} />
    {CUT_FRAMES.slice(1).map((f) => (
      <Sequence key={f} from={f} durationInFrames={20} premountFor={10}>
        <Audio src={staticFile("mirren/impact.wav")} volume={0.14} />
      </Sequence>
    ))}
  </AbsoluteFill>
);

export const MIRREN_TOTAL = TOTAL;
