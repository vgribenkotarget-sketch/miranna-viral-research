import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { ArtBox, Captions, Cut, Defs, drop, Newsprint, Ransom, SAFE, useStep, wob } from "./kit";

export const ERA_2007 = 210;

/** A piece that lands by hand at `at`, coming from (dx, dy, dr). */
const Piece: React.FC<{ at: number; dx?: number; dy?: number; dr?: number; seed: string; children: React.ReactNode; cx?: number; cy?: number }> = ({
  at,
  dx = 0,
  dy = -260,
  dr = -14,
  seed,
  cx = 540,
  cy = 960,
  children,
}) => {
  const frame = useCurrentFrame();
  const s = useStep(2);
  const k = drop(frame, at);
  if (k === null) return null;
  const x = dx * k + wob(`${seed}x`, s, 1.2);
  const y = dy * k + wob(`${seed}y`, s, 1.2);
  const r = dr * k + wob(`${seed}r`, s, 0.4);
  return (
    <g transform={`translate(${x} ${y}) rotate(${r} ${cx} ${cy})`}>
      {children}
    </g>
  );
};

/* ---- the television ---------------------------------------------------- */

const TV: React.FC = () => {
  const frame = useCurrentFrame();
  const s = useStep(2);
  const call = Math.floor(frame / 14) % 2 === 0;
  const burst = Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * Math.PI * 2;
    const r = i % 2 ? 78 : 118;
    return `${235 + Math.cos(a) * r * 1.15},${915 + Math.sin(a) * r * 0.8}`;
  }).join(" ");
  return (
    <>
      <Cut d="M 205 772 L 150 640" fill="none" stroke="#1A1A1A" strokeWidth={7} />
      <Cut d="M 265 772 L 335 628" fill="none" stroke="#1A1A1A" strokeWidth={7} />
      <circle cx={150} cy={640} r={11} fill="#1A1A1A" />
      <circle cx={335} cy={628} r={11} fill="#1A1A1A" />
      <Cut d="M 60 790 Q 60 764 88 764 L 442 764 Q 470 764 470 790 L 470 1060 Q 470 1084 444 1084 L 86 1084 Q 60 1084 60 1060 Z" fill="url(#tv)" />
      <Cut d="M 92 800 Q 92 790 104 790 L 368 790 Q 382 790 382 802 L 382 1040 Q 382 1054 368 1054 L 104 1054 Q 92 1054 92 1040 Z" fill="url(#screen)" edge={5} />
      <polygon points={burst} fill="url(#gold)" transform={`rotate(${wob("burst", s, 3)} 235 915)`} />
      <text
        x={235}
        y={call ? 932 : 910}
        textAnchor="middle"
        fontFamily="RubikMono"
        fontSize={call ? 34 : 26}
        fill="#C8322B"
      >
        {call ? "ЗВОНИТЕ!" : "ТОЛЬКО"}
      </text>
      {!call && (
        <text x={235} y={946} textAnchor="middle" fontFamily="RubikMono" fontSize={26} fill="#C8322B">
          СЕГОДНЯ!
        </text>
      )}
      {Array.from({ length: 22 }, (_, i) => (
        <rect key={i} x={92} y={792 + i * 12 + (s % 12)} width={290} height={3} fill="#0b1f45" opacity={0.18} />
      ))}
      <circle cx={426} cy={840} r={22} fill="url(#grey)" stroke="#F4EFE4" strokeWidth={4} />
      <circle cx={426} cy={905} r={22} fill="url(#grey)" stroke="#F4EFE4" strokeWidth={4} />
      {[0, 1, 2, 3].map((i) => (
        <rect key={i} x={408} y={965 + i * 16} width={36} height={6} fill="#2e1c10" />
      ))}
    </>
  );
};

const Table: React.FC = () => (
  <>
    <Cut d="M 110 1110 L 130 1340 L 158 1340 L 150 1110 Z" fill="url(#tv)" edge={6} />
    <Cut d="M 380 1110 L 372 1340 L 400 1340 L 420 1110 Z" fill="url(#tv)" edge={6} />
    <Cut d="M 70 1084 L 460 1084 L 470 1128 L 60 1128 Z" fill="url(#news)" />
  </>
);

/* ---- the sofa (cut from the same newspaper) ---------------------------- */

const Sofa: React.FC = () => (
  <>
    <Cut d="M 500 1060 Q 500 1010 552 1010 L 1030 1010 Q 1082 1010 1082 1060 L 1082 1270 L 500 1270 Z" fill="url(#sofa)" />
    <Cut d="M 520 1256 L 1082 1256 L 1082 1340 L 520 1340 Z" fill="url(#sofaDark)" />
    <Cut d="M 452 1180 Q 452 1140 496 1140 Q 540 1140 540 1180 L 540 1430 L 452 1430 Z" fill="url(#sofa)" />
    <Cut d="M 452 1330 L 1082 1330 L 1082 1430 L 452 1430 Z" fill="url(#sofa)" />
    <path d="M 790 1030 L 790 1250" stroke="#1F4846" strokeWidth={4} opacity={0.6} />
  </>
);

/* ---- the heroine ------------------------------------------------------- */

type Pose = { a1: number; s1: number; a2: number };
const REST: Pose = { a1: 14, s1: 1, a2: -62 };
const EAT: Pose = { a1: 26, s1: 0.5, a2: -158 };

/** Eating arm, held on threes: rest → 2 in-betweens → mouth → back. */
const armPose = (frame: number, from: number): Pose => {
  if (frame < from) return REST;
  const c = (frame - from) % 42;
  const seq = [0, 0, 0, 0, 0, 0, 0.35, 0.75, 1, 1, 1, 1, 0.6, 0.2];
  const t = seq[Math.min(Math.floor(c / 3), seq.length - 1)];
  const mix = (a: number, b: number) => a + (b - a) * t;
  return { a1: mix(REST.a1, EAT.a1), s1: mix(REST.s1, EAT.s1), a2: mix(REST.a2, EAT.a2) };
};

const Arm: React.FC<{ x: number; y: number; pose: Pose; chip?: boolean }> = ({ x, y, pose, chip }) => (
  <g transform={`translate(${x} ${y}) rotate(${pose.a1})`}>
    <g transform={`scale(1 ${pose.s1})`}>
      <Cut d="M -30 -6 Q 0 -22 30 -6 L 28 150 L -28 150 Z" fill="url(#pink)" />
    </g>
    <g transform={`translate(0 ${148 * pose.s1}) rotate(${pose.a2})`}>
      <Cut d="M -27 -4 L 27 -4 L 23 126 L -23 126 Z" fill="url(#pink)" />
      <Cut d="M -22 118 L 22 118 L 22 136 L -22 136 Z" fill="url(#pinkDeep)" edge={5} />
      <Cut d="M -20 140 Q -26 170 0 176 Q 26 170 20 140 Z" fill="url(#skin)" edge={6} />
      {chip && <Cut d="M -6 168 L 26 186 L 2 204 Z" fill="url(#gold)" edge={4} />}
    </g>
  </g>
);

export const HAIR_BACK = "M 666 810 Q 666 690 770 686 Q 874 690 874 810 L 890 1010 L 650 1010 Z";
export const BANGS =
  "M 678 832 Q 676 724 776 724 Q 870 728 866 818 Q 842 772 790 772 L 772 796 L 758 774 L 738 804 L 722 780 L 700 822 Z";

export const Face: React.FC<{ look: number; wide: boolean; chew: boolean }> = ({ look, wide, chew }) => {
  const er = wide ? 1.35 : 1;
  return (
    <>
      <ellipse cx={770} cy={842} rx={88} ry={104} fill="url(#skin)" stroke="#F4EFE4" strokeWidth={8} paintOrder="stroke" />
      <circle cx={718} cy={890} r={17} fill="url(#cheek)" opacity={0.85} />
      <circle cx={824} cy={890} r={17} fill="url(#cheek)" opacity={0.85} />
      {[736, 806].map((ex) => (
        <g key={ex}>
          <ellipse cx={ex} cy={846} rx={17 * er} ry={21 * er} fill="#F4EFE4" stroke="#1A1A1A" strokeWidth={3} />
          <circle cx={ex + look} cy={849} r={9} fill="#1A1A1A" />
          <path d={`M ${ex - 22} ${812 - (wide ? 10 : 0)} Q ${ex} ${800 - (wide ? 12 : 0)} ${ex + 20} ${814 - (wide ? 10 : 0)}`} stroke="#2A160E" strokeWidth={7} fill="none" strokeLinecap="round" />
        </g>
      ))}
      <path d="M 772 852 L 760 888 L 780 888" stroke="#9c5a3c" strokeWidth={4} fill="none" strokeLinejoin="round" />
      {wide ? (
        <ellipse cx={772} cy={916} rx={14} ry={17} fill="#5a1620" stroke="#F4EFE4" strokeWidth={3} />
      ) : chew ? (
        <ellipse cx={772} cy={914} rx={20} ry={9} fill="#5a1620" />
      ) : (
        <path d="M 748 908 Q 772 928 796 908" stroke="#8a2332" strokeWidth={6} fill="none" strokeLinecap="round" />
      )}
    </>
  );
};

const Hoodie: React.FC = () => (
  <>
    <Cut d="M 650 1004 Q 656 976 700 970 L 840 970 Q 884 976 890 1004 L 902 1232 L 638 1232 Z" fill="url(#pink)" />
    <Cut d="M 700 974 Q 770 1030 840 974 Q 826 948 770 952 Q 714 948 700 974 Z" fill="url(#pinkDeep)" edge={5} />
    <path d="M 770 1002 L 770 1232" stroke="#8a3a5e" strokeWidth={4} strokeDasharray="7 5" />
    <path d="M 750 1000 L 744 1080 M 790 1000 L 796 1080" stroke="#F4EFE4" strokeWidth={5} strokeLinecap="round" />
  </>
);

const Belt: React.FC<{ on: boolean }> = ({ on }) => {
  const frame = useCurrentFrame();
  const led = on && Math.floor(frame / 4) % 2 === 0;
  return (
    <>
      <Cut d="M 636 1150 L 904 1150 L 906 1198 L 634 1198 Z" fill="#1A1A1A" edge={6} />
      <Cut d="M 766 1172 Q 720 1118 690 1140 Q 672 1172 700 1200 Q 736 1214 766 1180 Z" fill="url(#blue)" edge={6} />
      <Cut d="M 774 1172 Q 820 1118 850 1140 Q 868 1172 840 1200 Q 804 1214 774 1180 Z" fill="url(#blue)" edge={6} />
      <Cut d="M 756 1146 L 784 1146 L 784 1202 L 756 1202 Z" fill="url(#grey)" edge={5} />
      <circle cx={770} cy={1160} r={6} fill={led ? "#FF3B30" : "#5a1a16"} />
    </>
  );
};

const Bolts: React.FC = () => {
  const frame = useCurrentFrame();
  const s = Math.floor(frame / 3);
  const bolt = (x: number, y: number, flip: number) =>
    `M ${x} ${y} l ${34 * flip} -46 l ${-15 * flip} -3 l ${30 * flip} -46 l ${-52 * flip} 55 l ${18 * flip} 3 Z`;
  const show = [s % 2 === 0, s % 3 !== 1, s % 2 === 1];
  return (
    <g>
      {show[0] && <Cut d={bolt(610, 1190, -1)} fill="url(#gold)" edge={5} />}
      {show[1] && <Cut d={bolt(930, 1170, 1)} fill="url(#gold)" edge={5} />}
      {show[2] && <Cut d={bolt(918, 1236, 1)} fill="url(#gold)" edge={5} />}
    </g>
  );
};

const Legs: React.FC = () => (
  <>
    <Cut d="M 676 1300 L 752 1300 L 748 1466 L 682 1466 Z" fill="url(#pinkDeep)" />
    <Cut d="M 790 1300 L 866 1300 L 860 1466 L 794 1466 Z" fill="url(#pinkDeep)" />
    <Cut d="M 660 1462 Q 715 1440 770 1462 Q 772 1500 715 1502 Q 658 1500 660 1462 Z" fill="url(#slipper)" edge={6} />
    <Cut d="M 772 1462 Q 827 1440 882 1462 Q 884 1500 827 1502 Q 770 1500 772 1462 Z" fill="url(#slipper)" edge={6} />
    {/* Thighs come toward the camera: wider at the knee, rounded off. */}
    <Cut d="M 664 1214 L 768 1214 L 772 1296 Q 772 1330 716 1330 Q 654 1330 654 1296 Z" fill="url(#pink)" />
    <Cut d="M 772 1214 L 876 1214 L 886 1296 Q 886 1330 830 1330 Q 772 1330 772 1296 Z" fill="url(#pink)" />
  </>
);

const Bowl: React.FC = () => (
  <>
    {[0, 1, 2, 3, 4].map((i) => (
      <Cut key={i} d={`M ${660 + i * 22} 1226 l 18 -34 l 16 30 Z`} fill="url(#gold)" edge={4} />
    ))}
    <Cut d="M 640 1222 L 800 1222 Q 790 1290 720 1292 Q 650 1290 640 1222 Z" fill="url(#blue)" edge={7} />
  </>
);

const Heroine: React.FC<{ w: (f: number) => number }> = ({ w }) => {
  const frame = useCurrentFrame();
  const s = useStep(2);
  const BELT = w(60);
  const EAT_FROM = w(84);
  const on = frame >= BELT + 6;
  // The belt buzzes her whole upper body; it is the only thing moving on ones.
  const buzz = on ? wob("buzz", frame, 4) : 0;
  const pose = armPose(frame, EAT_FROM);
  const eating = pose.a2 < -140;
  const surprised = on && frame < BELT + 22;
  return (
    <>
      <Piece at={w(26)} dy={320} dr={6} seed="legs" cx={770} cy={1350}>
        <Legs />
      </Piece>
      <Piece at={w(30)} dy={-520} dr={-8} seed="hairback" cx={770} cy={850}>
        <g transform={`translate(${buzz} 0)`}>
          <Cut d={HAIR_BACK} fill="url(#hair)" />
        </g>
      </Piece>
      <Piece at={w(32)} dx={380} dy={0} dr={10} seed="torso" cx={770} cy={1100}>
        <g transform={`translate(${buzz} 0)`}>
          <Cut d="M 746 924 L 794 924 L 796 990 L 744 990 Z" fill="url(#skin)" edge={6} />
          <Hoodie />
          <Arm x={880} y={1000} pose={{ a1: -16, s1: 1, a2: 52 }} />
        </g>
      </Piece>
      <Piece at={w(46)} dy={180} dr={-4} seed="bowl" cx={720} cy={1250}>
        <Bowl />
      </Piece>
      <Piece at={w(36)} dy={-700} dr={-18} seed="head" cx={770} cy={840}>
        <g transform={`translate(${buzz} 0) rotate(${on ? wob("tilt", s, 2) : 0} 770 940)`}>
          <Face look={surprised ? 0 : -7} wide={surprised} chew={frame >= EAT_FROM && !eating && Math.floor(frame / 5) % 2 === 0} />
          <Cut
            d={BANGS}
            fill="url(#hair)"
          />
        </g>
      </Piece>
      <Piece at={BELT} dx={560} dy={-40} dr={24} seed="belt" cx={770} cy={1175}>
        <g transform={`translate(${buzz} 0)`}>
          <Belt on={on} />
        </g>
      </Piece>
      {on && <Bolts />}
      <Piece at={w(40)} dx={-300} dy={60} dr={-20} seed="arm" cx={666} cy={1000}>
        <g transform={`translate(${buzz} 0)`}>
          <Arm x={664} y={1000} pose={pose} chip={frame >= EAT_FROM} />
        </g>
      </Piece>
    </>
  );
};

/* ---- the next page tears in ------------------------------------------- */

const NextPage: React.FC<{ at: number }> = ({ at }) => {
  const frame = useCurrentFrame();
  if (frame < at) return null;
  const k = Math.floor((frame - at) / 2);
  const y = [1920, 1500, 900, 380, 60, 0][Math.min(k, 5)];
  const edge = Array.from({ length: 28 }, (_, i) => `${(i / 27) * 100}% ${((i * 37) % 11) * 0.28 + (i % 2) * 0.6}%`).join(", ");
  return (
    <div
      style={{
        position: "absolute",
        left: -20,
        right: -20,
        top: y,
        height: 2000,
        background: "#C9D1D4",
        clipPath: `polygon(${edge}, 100% 100%, 0% 100%)`,
        filter: "drop-shadow(0 -8px 10px rgba(0,0,0,0.3))",
      }}
    >
      <Ransom lines={["2010"]} at={at + 10} rate={2} size={170} seed="y2010" style={{ top: 336, left: 0, right: 0 }} />
    </div>
  );
};

/** `w` maps a frame of the original 7-second cut to this cut, so the scene can
 * be squeezed or stretched onto a recorded voice without redrawing it. */
export const Era2007: React.FC<{ next?: boolean; w?: (f: number) => number }> = ({ next = true, w = (f) => f }) => (
  <AbsoluteFill style={{ background: "#DCD2BC" }}>
    <Newsprint title="ТЕЛЕГИД" issue="№ 14 · 2–8 апреля 2007 · программа передач" headline="ТЕЛЕМАГАЗИН: ЗВОНИТЕ ПРЯМО СЕЙЧАС" seed="tv07" />
    <Ransom lines={["2007"]} at={w(4)} rate={3} size={SAFE.yearSize} seed="y2007" style={{ top: SAFE.yearTop, left: 0, right: 0 }} />
    <ArtBox>
    <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <Defs />
      <g transform="translate(-26 60) scale(0.9)">
      <Piece at={w(10)} dy={400} dr={4} seed="table" cx={265} cy={1200}>
        <Table />
      </Piece>
      <Piece at={w(14)} dx={-420} dy={-80} dr={-16} seed="tv" cx={265} cy={920}>
        <TV />
      </Piece>
      </g>
      <g transform="translate(770 1500) scale(1.12) translate(-770 -1500)">
      <Piece at={w(20)} dx={0} dy={500} dr={3} seed="sofa" cx={770} cy={1220}>
        <Sofa />
      </Piece>
      <Heroine w={w} />
      </g>
    </svg>
    </ArtBox>
    <Captions
      seed="cap07"
      phrases={[
        { at: w(6), lines: ["ПОЯС-БАБОЧКА", "ИЗ ТЕЛЕМАГАЗИНА"] },
        { at: w(88), lines: ["КАЧАЕМ ПРЕСС,", "ПОКА СМОТРИМ", "ТЕЛЕВИЗОР"] },
      ]}
    />
    {next && <NextPage at={186} />}
  </AbsoluteFill>
);
