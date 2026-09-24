import React from "react";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { C, anton, mont } from "./theme";
import {
  Chevrons,
  Chip,
  Dots,
  FilmClip,
  Flash,
  PunchLine,
  Rays,
  Scene,
  Shake,
  Sticker,
  Ticker,
} from "./components";
import { Icon, IconRow } from "./icons";
import { Captions, Presenter, Progress } from "./overlay";
import { AVATAR_IN, CAPTION_END, span, splitSentence, TOTAL } from "./script";

/* Scene cuts are pinned to sentence boundaries in the script, so picture and
 * words turn over together instead of drifting apart over a minute. */
const P3 = splitSentence(3, 3);
const P5 = splitSentence(5, 3);
const P13 = splitSentence(13, 2);

const SCENES = {
  hook: span(0),
  twoThings: span(1),

  powerCard: span(2),
  powerDose: P3[0],
  powerPress: P3[1],
  powerRows: P3[2],

  discCard: span(4),
  discSchedule: P5[0],
  discCircuit: P5[1],
  discNight: P5[2],
  discAnyway: span(6),
  discCounts: span(7, 8),

  protectIntro: span(9),
  protectFood: span(10),
  protectDrink: span(11),
  protectSleep: span(12),
  protectMind: P13[0],
  protectHead: P13[1],

  outro: [CAPTION_END, TOTAL - CAPTION_END] as [number, number],
};

const CUT_FRAMES = Object.values(SCENES).map(([from]) => from);

/** Shared plate behind the graphic scenes — cheap, no per-frame filters. */
const Plate: React.FC<{
  base: string;
  ray: string;
  raySpeed?: number;
  dot?: string;
  children?: React.ReactNode;
}> = ({ base, ray, raySpeed = 0.4, dot = "rgba(255,255,255,0.22)", children }) => (
  <AbsoluteFill style={{ background: base, overflow: "hidden" }}>
    <Rays color={ray} count={14} speed={raySpeed} opacity={0.75} />
    <Dots color={dot} size={30} opacity={0.5} />
    {children}
  </AbsoluteFill>
);

/** Stacked display lines with the heavy contour, used on the graphic cards. */
const CardTitle: React.FC<{
  kicker?: string;
  text: string;
  size?: number;
  color?: string;
  top?: number;
  delay?: number;
}> = ({ kicker, text, size = 128, color = C.lime, top = 210, delay = 2 }) => (
  <AbsoluteFill
    style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: top, gap: 18 }}
  >
    {kicker ? (
      <div
        style={{
          fontFamily: anton,
          fontSize: 220,
          color: C.white,
          WebkitTextStroke: `14px ${C.ink}`,
          paintOrder: "stroke fill",
          lineHeight: 0.9,
        }}
      >
        {kicker}
      </div>
    ) : null}
    <PunchLine
      text={text}
      size={size}
      color={color}
      stroke={C.ink}
      strokeWidth={13}
      delay={delay}
      rotate={-1.5}
    />
  </AbsoluteFill>
);

/* ------------------------------------------------------------------ *
 * 1 — HOOK. The one bold-outlined photo in the whole cut.
 * ------------------------------------------------------------------ */
const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const bgScale = interpolate(frame, [0, 120], [1.28, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: C.magenta, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${bgScale})` }}>
        <Rays color={C.lime} count={18} speed={0.55} opacity={0.9} />
      </AbsoluteFill>
      <Dots color="rgba(10,1,24,0.28)" size={30} opacity={0.7} />

      <Sticker src="cut/oscars.png" height={1160} x={40} y={410} delay={2} damping={12} glow={C.cyan} />

      <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 120 }}>
        <PunchLine
          text={"JENNIFER"}
          size={168}
          color={C.lime}
          stroke={C.ink}
          strokeWidth={12}
          delay={3}
          rotate={-2.5}
        />
        <PunchLine
          text={"LOPEZ"}
          size={206}
          color={C.white}
          stroke={C.ink}
          strokeWidth={13}
          delay={10}
          rotate={2}
        />
        <div style={{ height: 26 }} />
        <PunchLine
          text={"HOW IS SHE STILL\nMOVING LIKE THIS AT 50+?"}
          size={72}
          color={C.cyan}
          stroke={C.ink}
          strokeWidth={9}
          delay={22}
        />
      </AbsoluteFill>

      <Chevrons y={1760} color={C.lime} speed={11} />
      <Flash at={0} color={C.white} len={4} />
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ *
 * 2 — "Two things explain it"
 * ------------------------------------------------------------------ */
const TwoThings: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <FilmClip src="clips/ama.mp4" trimBefore={90} duration={duration} from={1.16} to={1.0} />
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.5)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 250 }}>
      <div style={{ display: "flex", gap: 60 }}>
        <Icon name="dumbbell" size={250} bg={C.lime} delay={4} rotate={-5} label="POWER" />
        <Icon name="clock" size={250} bg={C.cyan} delay={14} rotate={5} label="DISCIPLINE" />
      </div>
    </AbsoluteFill>
    <Ticker text="TWO THINGS" y={1640} bg={C.magenta} color={C.white} rotate={-4} speed={8} size={54} />
    <Flash at={0} color={C.lime} len={3} />
  </AbsoluteFill>
);

/* ------------------------------------------------------------------ *
 * 3 — Trains for power
 * ------------------------------------------------------------------ */
const PowerCard: React.FC = () => (
  <Plate base={C.violet} ray={C.magenta} raySpeed={0.5}>
    <CardTitle kicker="01" text={"TRAINS FOR\nPOWER"} size={126} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 1010 }}>
      <IconRow
        items={[
          { name: "dumbbell", bg: C.lime },
          { name: "heartbeat", bg: C.cyan },
        ]}
        size={190}
        startDelay={10}
        stagger={8}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

const PowerPress: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Shake amount={9} seed="pp">
      <FilmClip src="clips/workout.mp4" trimBefore={168} duration={duration} from={1.06} to={1.2} saturate={1.3} />
    </Shake>
    <AbsoluteFill style={{ background: `linear-gradient(0deg, rgba(10,1,24,0.88) 0%, transparent 44%)` }} />
    <Chip text="STRENGTH" bg={C.lime} delay={4} rotate={-4} style={{ left: 80, top: 190 }} />
    <Flash at={0} color={C.magenta} len={3} />
  </AbsoluteFill>
);

const PowerRows: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Shake amount={10} seed="pr">
      <FilmClip src="clips/workout.mp4" trimBefore={468} duration={duration} from={1.2} to={1.04} saturate={1.35} />
    </Shake>
    <AbsoluteFill style={{ background: `linear-gradient(0deg, rgba(10,1,24,0.88) 0%, transparent 44%)` }} />
    <Chip text="NOT LIGHTER — STRONGER" bg={C.cyan} delay={4} rotate={4} style={{ right: 70, top: 190 }} />
    <Flash at={0} color={C.lime} len={3} />
  </AbsoluteFill>
);

const PowerDose: React.FC = () => (
  <Plate base={C.magenta} ray={C.lime} raySpeed={-0.45} dot="rgba(10,1,24,0.3)">
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 190 }}>
      <PunchLine
        text={"4–5×"}
        size={300}
        color={C.lime}
        stroke={C.ink}
        strokeWidth={18}
        delay={2}
        rotate={-3}
      />
      <PunchLine text={"A WEEK"} size={112} color={C.white} stroke={C.ink} strokeWidth={11} delay={10} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 1010 }}>
      <IconRow
        items={[
          { name: "dumbbell", label: "STRENGTH", bg: C.cyan },
          { name: "heartbeat", label: "CARDIO", bg: C.lime },
        ]}
        size={200}
        startDelay={16}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

/* ------------------------------------------------------------------ *
 * 4 — Discipline over motivation
 * ------------------------------------------------------------------ */
const DiscCard: React.FC = () => (
  <Plate base={C.ink} ray={C.violet} raySpeed={0.45}>
    <CardTitle kicker="02" text={"DISCIPLINE\nOVER MOTIVATION"} size={104} color={C.cyan} />
    <Ticker text="SHOW UP ANYWAY" y={1600} bg={C.lime} rotate={4} speed={9} size={52} />
    <Flash at={0} color={C.cyan} len={3} />
  </Plate>
);

const DiscSchedule: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Shake amount={11} seed="ds">
      <FilmClip src="clips/street.mp4" trimBefore={135} duration={duration} from={1.04} to={1.2} saturate={1.35} />
    </Shake>
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.45)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 215 }}>
      <PunchLine text={"A SCHEDULE\nTHIS PACKED"} size={116} color={C.lime} stroke={C.ink} strokeWidth={12} delay={3} rotate={-2} />
    </AbsoluteFill>
    <Ticker text="NO GAPS" y={1620} bg={C.cyan} rotate={-4} speed={10} size={52} />
    <Flash at={0} color={C.white} len={3} />
  </AbsoluteFill>
);

const DiscNight: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <FilmClip src="clips/tour.mp4" trimBefore={1350} duration={duration} from={1.18} to={1.02} saturate={1.3} />
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.74)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 230 }}>
      <div style={{ display: "flex", gap: 54 }}>
        <Icon name="clock" size={230} bg={C.cyan} delay={3} rotate={-5} />
        <Icon name="moon" size={230} bg={C.violet} color={C.white} delay={12} rotate={5} />
      </div>
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 540 }}>
      <PunchLine text={"LATE AT NIGHT"} size={98} color={C.lime} stroke={C.ink} strokeWidth={11} delay={20} rotate={-2} />
    </AbsoluteFill>
    <Flash at={0} color={C.violet} len={3} />
  </AbsoluteFill>
);

const DiscCircuit: React.FC = () => (
  <Plate base={C.violet} ray={C.cyan} raySpeed={-0.5}>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 175 }}>
      <PunchLine text={"THE CIRCUIT"} size={104} color={C.lime} stroke={C.ink} strokeWidth={12} delay={2} rotate={-2} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 278 }}>
      <IconRow
        items={[
          { name: "dumbbell", label: "SUMO WALKS", bg: C.lime },
          { name: "barbell", label: "DEADLIFTS", bg: C.cyan },
          { name: "glove", label: "BOXING", bg: C.magenta },
          { name: "pilates", label: "PILATES", bg: C.lime },
        ]}
        size={195}
        gap={46}
        maxWidth={620}
        startDelay={5}
        stagger={7}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

const DiscAnyway: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Shake amount={9} seed="da">
      <FilmClip src="clips/workout.mp4" trimBefore={366} duration={duration} from={1.04} to={1.18} saturate={1.3} />
    </Shake>
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.42)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 215 }}>
      <PunchLine text={"EXHAUSTED.\nDOES THEM\nANYWAY."} size={122} color={C.lime} stroke={C.ink} strokeWidth={13} delay={3} rotate={-2} />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={4} />
  </AbsoluteFill>
);

const DiscCounts: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Shake amount={12} seed="dc">
      <FilmClip src="clips/dance.mp4" trimBefore={420} duration={duration} from={1.06} to={1.22} saturate={1.45} />
    </Shake>
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.5)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 205 }}>
      <PunchLine text={"LATE STILL\nCOUNTS."} size={128} color={C.lime} stroke={C.ink} strokeWidth={13} delay={2} rotate={-2} />
      <div style={{ height: 28 }} />
      <PunchLine text={"SKIPPED\nDOESN'T."} size={128} color={C.magenta} stroke={C.ink} strokeWidth={13} delay={16} rotate={2} />
    </AbsoluteFill>
    <Flash at={0} color={C.magenta} len={4} />
  </AbsoluteFill>
);

/* ------------------------------------------------------------------ *
 * 5 — Everything else protects those two
 * ------------------------------------------------------------------ */
const ProtectIntro: React.FC<{ duration: number }> = ({ duration }) => (
  <AbsoluteFill style={{ background: C.ink }}>
    <FilmClip src="clips/oscars.mp4" trimBefore={330} duration={duration} from={1.02} to={1.16} />
    <AbsoluteFill style={{ background: "rgba(10,1,24,0.55)" }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 220 }}>
      <PunchLine text={"EVERYTHING ELSE\nPROTECTS\nTHOSE TWO"} size={100} color={C.cyan} stroke={C.ink} strokeWidth={11} delay={3} rotate={-1.5} />
    </AbsoluteFill>
    <Chevrons y={1700} color={C.lime} speed={-9} />
    <Flash at={0} color={C.cyan} len={3} />
  </AbsoluteFill>
);

const ProtectFood: React.FC = () => (
  <Plate base={C.ink} ray={C.lime} raySpeed={0.42}>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 180 }}>
      <PunchLine text={"WHOLE FOODS\nLEAN PROTEIN"} size={104} color={C.lime} stroke={C.ink} strokeWidth={12} delay={2} rotate={-2} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 480 }}>
      <IconRow
        items={[
          { name: "fish", label: "SALMON", bg: C.cyan },
          { name: "drumstick", label: "TURKEY", bg: C.lime },
          { name: "drumstick", label: "CHICKEN", bg: C.magenta },
        ]}
        size={258}
        gap={34}
        startDelay={8}
        stagger={9}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.lime} len={3} />
  </Plate>
);

const ProtectDrink: React.FC = () => (
  <Plate base={C.magenta} ray={C.violet} raySpeed={-0.5} dot="rgba(10,1,24,0.3)">
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 180 }}>
      <PunchLine text={"WATER INSTEAD"} size={116} color={C.lime} stroke={C.ink} strokeWidth={13} delay={2} rotate={-2} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 470 }}>
      <IconRow
        items={[
          { name: "wine", label: "NO ALCOHOL", bg: C.white, crossed: true },
          { name: "cup", label: "NO COFFEE", bg: C.white, crossed: true },
          { name: "drop", label: "WATER", bg: C.cyan },
        ]}
        size={258}
        gap={34}
        startDelay={6}
        stagger={10}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

const ProtectSleep: React.FC = () => (
  <Plate base={C.violet} ray={C.cyan} raySpeed={0.38}>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 175 }}>
      <PunchLine text={"8–9 HRS"} size={230} color={C.lime} stroke={C.ink} strokeWidth={16} delay={2} rotate={-3} />
      <PunchLine text={"GUARDED LIKE\nA REHEARSAL"} size={86} color={C.white} stroke={C.ink} strokeWidth={10} delay={12} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 1000 }}>
      <Icon name="moon" size={230} bg={C.ink} color={C.cyan} delay={18} rotate={4} />
    </AbsoluteFill>
    <Flash at={0} color={C.cyan} len={3} />
  </Plate>
);

const ProtectMind: React.FC = () => (
  <Plate base={C.ink} ray={C.magenta} raySpeed={-0.42}>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 180 }}>
      <PunchLine text={"EVERY SESSION\nOPENS WITH"} size={104} color={C.cyan} stroke={C.ink} strokeWidth={12} delay={2} rotate={-2} />
    </AbsoluteFill>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 490 }}>
      <IconRow
        items={[
          { name: "breath", label: "BREATHING", bg: C.cyan },
          { name: "heart", label: "GRATITUDE", bg: C.magenta },
        ]}
        size={262}
        gap={52}
        startDelay={8}
        stagger={10}
      />
    </AbsoluteFill>
    <Flash at={0} color={C.magenta} len={3} />
  </Plate>
);

const ProtectHead: React.FC = () => (
  <Plate base={C.cyan} ray={C.violet} raySpeed={0.46} dot="rgba(10,1,24,0.28)">
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 260 }}>
      <PunchLine text={"THE HEAD\nGOES FIRST"} size={124} color={C.ink} stroke={C.white} strokeWidth={10} delay={2} rotate={-2} />
      <div style={{ height: 34 }} />
      <PunchLine text={"THE BODY\nFOLLOWS"} size={124} color={C.white} stroke={C.ink} strokeWidth={12} delay={16} rotate={2} />
    </AbsoluteFill>
    <Flash at={0} color={C.white} len={3} />
  </Plate>
);

/* ------------------------------------------------------------------ *
 * 6 — Outro
 * ------------------------------------------------------------------ */
const Outro: React.FC<{ duration: number }> = ({ duration }) => {
  const frame = useCurrentFrame();
  const fade = interpolate(frame, [duration - 16, duration], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ background: C.ink, opacity: fade }}>
      <Rays color={C.violet} count={16} speed={0.5} opacity={0.6} />
      <Dots color="rgba(255,30,142,0.32)" size={32} opacity={0.6} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 300 }}>
        <PunchLine text={"LATE STILL\nCOUNTS."} size={168} color={C.lime} stroke={C.ink} strokeWidth={15} delay={3} rotate={-2} shadow={`0 0 80px ${C.lime}`} />
        <div
          style={{
            marginTop: 40,
            fontFamily: mont,
            fontWeight: 900,
            fontSize: 42,
            letterSpacing: "0.22em",
            color: C.white,
          }}
        >
          SKIPPED DOESN&apos;T
        </div>
      </AbsoluteFill>
      <Ticker text="JENNIFER LOPEZ" y={1560} bg={C.magenta} color={C.white} rotate={3} speed={8} size={52} />
      <Flash at={0} color={C.lime} len={4} />
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ *
 * Reel
 * ------------------------------------------------------------------ */
export const Reel: React.FC = () => (
  <AbsoluteFill style={{ background: C.ink }}>
    <Scene from={SCENES.hook[0]} durationInFrames={SCENES.hook[1]}><Hook /></Scene>
    <Scene from={SCENES.twoThings[0]} durationInFrames={SCENES.twoThings[1]}>
      <TwoThings duration={SCENES.twoThings[1]} />
    </Scene>

    <Scene from={SCENES.powerCard[0]} durationInFrames={SCENES.powerCard[1]}><PowerCard /></Scene>
    <Scene from={SCENES.powerDose[0]} durationInFrames={SCENES.powerDose[1]}><PowerDose /></Scene>
    <Scene from={SCENES.powerPress[0]} durationInFrames={SCENES.powerPress[1]}>
      <PowerPress duration={SCENES.powerPress[1]} />
    </Scene>
    <Scene from={SCENES.powerRows[0]} durationInFrames={SCENES.powerRows[1]}>
      <PowerRows duration={SCENES.powerRows[1]} />
    </Scene>

    <Scene from={SCENES.discCard[0]} durationInFrames={SCENES.discCard[1]}><DiscCard /></Scene>
    <Scene from={SCENES.discSchedule[0]} durationInFrames={SCENES.discSchedule[1]}>
      <DiscSchedule duration={SCENES.discSchedule[1]} />
    </Scene>
    <Scene from={SCENES.discCircuit[0]} durationInFrames={SCENES.discCircuit[1]}><DiscCircuit /></Scene>
    <Scene from={SCENES.discNight[0]} durationInFrames={SCENES.discNight[1]}>
      <DiscNight duration={SCENES.discNight[1]} />
    </Scene>
    <Scene from={SCENES.discAnyway[0]} durationInFrames={SCENES.discAnyway[1]}>
      <DiscAnyway duration={SCENES.discAnyway[1]} />
    </Scene>
    <Scene from={SCENES.discCounts[0]} durationInFrames={SCENES.discCounts[1]}>
      <DiscCounts duration={SCENES.discCounts[1]} />
    </Scene>

    <Scene from={SCENES.protectIntro[0]} durationInFrames={SCENES.protectIntro[1]}>
      <ProtectIntro duration={SCENES.protectIntro[1]} />
    </Scene>
    <Scene from={SCENES.protectFood[0]} durationInFrames={SCENES.protectFood[1]}><ProtectFood /></Scene>
    <Scene from={SCENES.protectDrink[0]} durationInFrames={SCENES.protectDrink[1]}><ProtectDrink /></Scene>
    <Scene from={SCENES.protectSleep[0]} durationInFrames={SCENES.protectSleep[1]}><ProtectSleep /></Scene>
    <Scene from={SCENES.protectMind[0]} durationInFrames={SCENES.protectMind[1]}><ProtectMind /></Scene>
    <Scene from={SCENES.protectHead[0]} durationInFrames={SCENES.protectHead[1]}><ProtectHead /></Scene>

    <Scene from={SCENES.outro[0]} durationInFrames={SCENES.outro[1]}>
      <Outro duration={SCENES.outro[1]} />
    </Scene>

    {/* Overlays that run the whole length */}
    <Captions />
    {/* presenter.webm begins at 4.6s of the recording, where the phone UI clears;
        starting the Sequence at the same offset keeps it in sync with the voiceover. */}
    <Sequence
      from={AVATAR_IN}
      durationInFrames={CAPTION_END - AVATAR_IN}
      premountFor={30}
    >
      <Presenter />
    </Sequence>
    <Progress total={TOTAL} />

    <Audio src={staticFile("voice.m4a")} volume={1} />
    <Audio src={staticFile("bed.m4a")} volume={0.13} />
    {CUT_FRAMES.map((f) => (
      <Sequence key={f} from={f} durationInFrames={20} premountFor={10}>
        <Audio src={staticFile("impact.wav")} volume={0.16} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
