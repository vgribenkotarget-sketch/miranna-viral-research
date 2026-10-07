import React from "react";
import { useCurrentFrame } from "remotion";
import { CREAM, Cut, drop, wob } from "./kit";

/* The heroine as a jointed paper puppet. All coordinates are in "girl
 * space" (the space the 2007 scene was drawn in): head centre (770, 842),
 * ground at y = 1640. Limbs are stroked polylines, so any pose is just a
 * list of joints. */

export type P = [number, number];
export type Pose = {
  dy: number; // torso/head offset (squat pushes it down, jump up)
  la: [P, P]; // left arm (viewer's left): elbow, hand
  ra: [P, P];
  ll: [P, P]; // left leg: knee, ankle
  rl: [P, P];
};

export const POSE: Record<string, Pose> = {
  stand: { dy: 0, la: [[640, 1150], [636, 1300]], ra: [[900, 1150], [904, 1300]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  hold: { dy: 0, la: [[640, 1150], [636, 1300]], ra: [[920, 1170], [850, 1110]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  plate: { dy: 0, la: [[630, 1160], [700, 1130]], ra: [[910, 1160], [840, 1130]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  raise: { dy: 0, la: [[640, 1150], [636, 1300]], ra: [[950, 980], [972, 840]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  fork: { dy: 0, la: [[610, 1130], [630, 1000]], ra: [[930, 1130], [910, 1000]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  squat: { dy: 170, la: [[610, 1290], [660, 1420]], ra: [[930, 1290], [880, 1420]], ll: [[650, 1470], [700, 1610]], rl: [[890, 1470], [840, 1610]] },
  jump: { dy: -150, la: [[610, 860], [600, 720]], ra: [[930, 860], [940, 720]], ll: [[712, 1280], [700, 1460]], rl: [[828, 1280], [840, 1460]] },
  run1: { dy: -10, la: [[620, 1110], [690, 1190]], ra: [[920, 1090], [880, 990]], ll: [[700, 1400], [640, 1540]], rl: [[850, 1370], [846, 1600]] },
  shrug: { dy: 0, la: [[600, 1110], [560, 990]], ra: [[940, 1110], [980, 990]], ll: [[726, 1430], [722, 1610]], rl: [[814, 1430], [818, 1610]] },
  shake1: { dy: 14, la: [[600, 1170], [560, 1300]], ra: [[950, 1150], [1000, 1270]], ll: [[700, 1440], [690, 1610]], rl: [[840, 1420], [850, 1610]] },
  shake2: { dy: -6, la: [[620, 1140], [600, 1270]], ra: [[920, 1170], [960, 1300]], ll: [[716, 1420], [712, 1610]], rl: [[824, 1440], [836, 1610]] },
  run2: { dy: -10, la: [[620, 1090], [660, 990]], ra: [[920, 1110], [850, 1190]], ll: [[690, 1370], [694, 1600]], rl: [[840, 1400], [900, 1540]] },
};

const SHOULDER_L: P = [676, 1004];
const SHOULDER_R: P = [864, 1004];
const HIP_L: P = [726, 1226];
const HIP_R: P = [814, 1226];

const SHADOW = "rgba(29,22,12,0.26)";

const Limb: React.FC<{ pts: P[]; w: number; paint: string }> = ({ pts, w, paint }) => {
  const d = pts.map((p, i) => `${i ? "L" : "M"} ${p[0]} ${p[1]}`).join(" ");
  const common = { d, fill: "none", strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  return (
    <>
      <path {...common} stroke={SHADOW} strokeWidth={w + 10} transform="translate(5 7)" />
      <path {...common} stroke={CREAM} strokeWidth={w + 10} />
      <path {...common} stroke={paint} strokeWidth={w} />
    </>
  );
};

export type Mood = "smile" | "wide" | "chew" | "sad" | "tired" | "skeptic" | "happy";

export const Head: React.FC<{ look?: number; mood?: Mood; hairBack?: boolean }> = ({ look = 0, mood = "smile", hairBack = true }) => {
  const wide = mood === "wide";
  const er = wide ? 1.3 : 1;
  const lid = mood === "tired" ? 0.55 : mood === "sad" ? 0.3 : 0;
  return (
    <>
      {hairBack && <Cut d="M 666 810 Q 666 690 770 686 Q 874 690 874 810 L 890 1010 L 650 1010 Z" fill="url(#hair)" />}
      <ellipse cx={775} cy={849} rx={88} ry={104} fill={SHADOW} />
      <ellipse cx={770} cy={842} rx={88} ry={104} fill="url(#skin)" stroke={CREAM} strokeWidth={8} paintOrder="stroke" />
      <circle cx={718} cy={890} r={17} fill="url(#cheek)" opacity={0.85} />
      <circle cx={824} cy={890} r={17} fill="url(#cheek)" opacity={0.85} />
      {[736, 806].map((ex, i) => {
        const brow =
          mood === "sad" || mood === "tired"
            ? `M ${ex - 22} ${i ? 806 : 818} Q ${ex} ${806} ${ex + 20} ${i ? 818 : 806}`
            : mood === "skeptic" && i === 1
              ? `M ${ex - 22} ${800} Q ${ex} ${786} ${ex + 20} ${796}`
              : `M ${ex - 22} ${812 - (wide ? 10 : 0)} Q ${ex} ${800 - (wide ? 12 : 0)} ${ex + 20} ${814 - (wide ? 10 : 0)}`;
        return (
          <g key={ex}>
            <ellipse cx={ex} cy={846} rx={17 * er} ry={21 * er} fill="#F4EFE4" stroke="#1A1A1A" strokeWidth={3} />
            <circle cx={ex + look} cy={849 + (mood === "sad" ? 4 : 0)} r={9} fill="#1A1A1A" />
            {lid > 0 && (
              <path
                d={`M ${ex - 19} ${846 - 22 + 44 * lid} L ${ex - 19} 822 L ${ex + 19} 822 L ${ex + 19} ${846 - 22 + 44 * lid} Z`}
                fill="#D99B78"
                stroke="#1A1A1A"
                strokeWidth={3}
              />
            )}
            <path d={brow} stroke="#2A160E" strokeWidth={7} fill="none" strokeLinecap="round" />
          </g>
        );
      })}
      <path d="M 772 852 L 760 888 L 780 888" stroke="#9c5a3c" strokeWidth={4} fill="none" strokeLinejoin="round" />
      {wide ? (
        <ellipse cx={772} cy={916} rx={14} ry={17} fill="#5a1620" stroke="#F4EFE4" strokeWidth={3} />
      ) : mood === "chew" ? (
        <ellipse cx={772} cy={914} rx={20} ry={9} fill="#5a1620" />
      ) : mood === "sad" || mood === "tired" ? (
        <path d="M 750 920 Q 772 904 794 920" stroke="#8a2332" strokeWidth={6} fill="none" strokeLinecap="round" />
      ) : mood === "skeptic" ? (
        <path d="M 752 914 L 794 908" stroke="#8a2332" strokeWidth={6} fill="none" strokeLinecap="round" />
      ) : mood === "happy" ? (
        <path d="M 744 904 Q 772 940 800 904 Z" fill="#8a2332" stroke="#8a2332" strokeWidth={4} strokeLinejoin="round" />
      ) : (
        <path d="M 748 908 Q 772 928 796 908" stroke="#8a2332" strokeWidth={6} fill="none" strokeLinecap="round" />
      )}
      <Cut
        d="M 678 832 Q 676 724 776 724 Q 870 728 866 818 Q 842 772 790 772 L 772 796 L 758 774 L 738 804 L 722 780 L 700 822 Z"
        fill="url(#hair)"
      />
    </>
  );
};

export type Outfit = { top: string; bottom: string; shoe: string };

/**
 * The heroine standing on the ground at (x, foot) in scene coordinates.
 * `over` is drawn in girl space after the torso (belts, film, props held
 * at the chest); `hand` is drawn at the right hand.
 */
export const Girl: React.FC<{
  x: number;
  foot: number;
  scale?: number;
  pose: Pose;
  outfit: Outfit;
  look?: number;
  mood?: Mood;
  over?: React.ReactNode;
  handR?: React.ReactNode;
  handL?: React.ReactNode;
}> = ({ x, foot, scale = 0.82, pose, outfit, look, mood, over, handR, handL }) => {
  const add = (p: P): P => [p[0], p[1] + pose.dy];
  const legPaint = outfit.bottom;
  return (
    <g transform={`translate(${x} ${foot}) scale(${scale}) translate(-770 -1640)`}>
      {/* legs */}
      <Limb pts={[add(HIP_L), pose.ll[0], pose.ll[1]]} w={64} paint={legPaint} />
      <Limb pts={[add(HIP_R), pose.rl[0], pose.rl[1]]} w={64} paint={legPaint} />
      {[pose.ll[1], pose.rl[1]].map((a, i) => (
        <Cut key={i} d={`M ${a[0] - 44} ${a[1] + 4} Q ${a[0]} ${a[1] - 26} ${a[0] + 44} ${a[1] + 4} Q ${a[0] + 44} ${a[1] + 32} ${a[0]} ${a[1] + 32} Q ${a[0] - 44} ${a[1] + 32} ${a[0] - 44} ${a[1] + 4} Z`} fill={outfit.shoe} edge={6} />
      ))}
      <g transform={`translate(0 ${pose.dy})`}>
        <Cut d="M 746 924 L 794 924 L 796 990 L 744 990 Z" fill="url(#skin)" edge={6} />
        <Cut d="M 650 1004 Q 656 976 700 970 L 840 970 Q 884 976 890 1004 L 902 1242 L 638 1242 Z" fill={outfit.top} />
        <Cut d="M 700 974 Q 770 1010 840 974 Q 826 956 770 958 Q 714 956 700 974 Z" fill="url(#skin)" edge={4} />
        {over}
      </g>
      {/* arms, in front of the torso */}
      <Limb pts={[add(SHOULDER_L), pose.la[0], pose.la[1]]} w={50} paint={outfit.top} />
      <Limb pts={[add(SHOULDER_R), pose.ra[0], pose.ra[1]]} w={50} paint={outfit.top} />
      <circle cx={pose.la[1][0]} cy={pose.la[1][1]} r={26} fill="url(#skin)" stroke={CREAM} strokeWidth={6} />
      <circle cx={pose.ra[1][0]} cy={pose.ra[1][1]} r={26} fill="url(#skin)" stroke={CREAM} strokeWidth={6} />
      {handL && <g transform={`translate(${pose.la[1][0]} ${pose.la[1][1]})`}>{handL}</g>}
      {handR && <g transform={`translate(${pose.ra[1][0]} ${pose.ra[1][1]})`}>{handR}</g>}
      <g transform={`translate(0 ${pose.dy})`}>
        <Head look={look} mood={mood} />
      </g>
    </g>
  );
};

/** A prop that lands by hand at `at` from offset (dx, dy, dr). */
export const Drop: React.FC<{
  at: number;
  dx?: number;
  dy?: number;
  dr?: number;
  seed: string;
  cx?: number;
  cy?: number;
  until?: number;
  children: React.ReactNode;
}> = ({ at, dx = 0, dy = -260, dr = -14, seed, cx = 540, cy = 960, until, children }) => {
  const frame = useCurrentFrame();
  if (until !== undefined && frame >= until) return null;
  const k = drop(frame, at);
  if (k === null) return null;
  const s = Math.floor(frame / 2) * 2;
  const x = dx * k + wob(`${seed}x`, s, 1.2);
  const y = dy * k + wob(`${seed}y`, s, 1.2);
  const r = dr * k + wob(`${seed}r`, s, 0.4);
  return <g transform={`translate(${x} ${y}) rotate(${r} ${cx} ${cy})`}>{children}</g>;
};
