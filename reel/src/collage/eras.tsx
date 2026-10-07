import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { ArtBox, Captions, CREAM, Cut, Defs, INK, Newsprint, PAPER, Phrase, Ransom, SAFE, Stamp, Strip, wob } from "./kit";
import { Drop, Girl, Mood, Outfit, POSE, Pose } from "./girl";

/* Each era is one newspaper page: masthead of its years, the year pasted in
 * ransom letters, the heroine and her props in the middle, and the voice
 * line as ransom captions along the bottom. Timings are fractions of the
 * scene so the whole thing can be re-timed to the recorded voice. */

/** `warp` maps a beat (fraction of the scene) to its frame; the reel passes
 * one built from the recorded voice so each beat lands on its words. */
export type Props = { len: number; warp?: (x: number) => number };
export const useF = (len: number, warp?: (x: number) => number) => (x: number) => (warp ? warp(x) : Math.round(x * len));

export const Scene: React.FC<{
  year: number;
  title: string;
  issue: string;
  headline: string;
  phrases: Phrase[];
  children: React.ReactNode;
  html?: React.ReactNode;
}> = ({ year, title, issue, headline, phrases, children, html }) => (
  <AbsoluteFill style={{ background: PAPER }}>
    <Newsprint title={title} issue={issue} headline={headline} seed={`p${year}`} />
    <Ransom lines={[String(year)]} at={3} rate={2} size={SAFE.yearSize} seed={`y${year}`} style={{ top: SAFE.yearTop, left: 0, right: 0 }} />
    <ArtBox>
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        {children}
      </svg>
      {html}
    </ArtBox>
    <Captions phrases={phrases} seed={`c${year}`} />
  </AbsoluteFill>
);

/** The heroine walks on as one piece, then stays put. */
export const Her: React.FC<{ x: number; pose: Pose; outfit: Outfit; look?: number; mood?: Mood; over?: React.ReactNode; handR?: React.ReactNode; handL?: React.ReactNode; scale?: number }> = (p) => (
  <Drop at={8} dy={520} dr={5} seed={`her${p.x}`} cx={p.x} cy={1300}>
    <Girl foot={1500} {...p} />
  </Drop>
);

/* ---------------------------------------------------------------- 2005 */

const Cheese: React.FC = () => (
  <>
    <Cut d="M 110 1390 L 400 1390 L 400 1290 L 140 1200 Z" fill="url(#gold)" />
    <circle cx={200} cy={1330} r={20} fill="#C98F14" />
    <circle cx={300} cy={1350} r={14} fill="#C98F14" />
    <circle cx={350} cy={1300} r={11} fill="#C98F14" />
    <circle cx={330} cy={1236} r={62} fill="#C8322B" stroke={CREAM} strokeWidth={8} />
    <text x={330} y={1266} textAnchor="middle" fontFamily="RubikMono" fontSize={82} fill={CREAM}>
      0
    </text>
  </>
);

const PointsCard: React.FC = () => (
  <>
    <Cut d="M 80 650 L 440 640 L 450 1070 L 90 1080 Z" fill="url(#paperW)" />
    <text x={265} y={720} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={54} fill={INK}>
      БАЛЛЫ
    </text>
    {[0, 1, 2, 3, 4, 5].map((i) => (
      <line key={i} x1={110} x2={420} y1={770 + i * 52} y2={768 + i * 52} stroke="#9CC6E4" strokeWidth={3} />
    ))}
    <text x={120} y={815} fontFamily="PTSerif" fontWeight={700} fontSize={36} fill="#2B4C9B">
      сыр ........ 0
    </text>
    <text x={120} y={867} fontFamily="PTSerif" fontWeight={700} fontSize={36} fill="#2B4C9B">
      гречка ..... !!!
    </text>
    {[0, 1, 2].map((i) => (
      <path key={i} d={`M 120 ${910 + i * 52} q 30 -14 60 0 t 60 0 t 60 0 t 60 0`} stroke="#2B4C9B" strokeWidth={4} fill="none" opacity={0.6} />
    ))}
    <Cut d="M 380 980 L 470 830 L 490 842 L 400 992 Z" fill="url(#gold)" edge={5} />
  </>
);

const Buckwheat: React.FC = () => (
  <>
    <Cut d="M -70 -200 L 70 -200 L 76 10 L -76 10 Z" fill="url(#beige)" />
    <Cut d="M -60 -120 L 60 -120 L 60 -50 L -60 -50 Z" fill="url(#paperW)" edge={4} />
    <text x={0} y={-72} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={32} fill="#6E4A32">
      ГРЕЧКА
    </text>
    <Cut d="M -54 -206 L -54 -270 L -26 -236 L 0 -284 L 26 -236 L 54 -270 L 54 -206 Z" fill="url(#gold)" edge={6} />
  </>
);

export const E2005: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const late = frame >= f(0.62);
  return (
    <Scene
      year={2005}
      title="ДОМ И БЫТ"
      issue="№ 9 · март 2005 · еженедельник"
      headline="КРЕМЛЁВСКАЯ ДИЕТА: ВСЯ ПРАВДА"
      phrases={[
        { at: f(0.03), lines: ["КРЕМЛЁВСКАЯ", "ДИЕТА"] },
        { at: f(0.27), lines: ["СЧИТАЕМ НЕ КАЛОРИИ,", "А БАЛЛЫ"] },
        { at: f(0.6), lines: ["СЫР — НОЛЬ,", "ГРЕЧКА — РОСКОШЬ"] },
      ]}
    >
      <Drop at={f(0.27)} dx={-420} dy={0} dr={-12} seed="card" cx={265} cy={860}>
        <PointsCard />
      </Drop>
      <Drop at={f(0.62)} dy={420} dr={10} seed="cheese" cx={255} cy={1300}>
        <Cheese />
      </Drop>
      <Her
        x={730}
        pose={late ? POSE.raise : POSE.stand}
        outfit={{ top: "url(#tee)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={late ? 6 : -6}
        mood={late ? "wide" : "smile"}
        handR={late ? <Buckwheat /> : null}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2010 */

const Film: React.FC<{ n: number }> = ({ n }) => (
  <>
    {Array.from({ length: n }, (_, i) => (
      <g key={i} transform={`rotate(${i % 2 ? 3 : -3} 770 ${1020 + i * 40})`}>
        <rect x={622} y={1004 + i * 40} width={296} height={34} fill="rgba(205,232,246,0.62)" stroke="#FFFFFF" strokeWidth={3} />
        <line x1={650} x2={760} y1={1012 + i * 40} y2={1012 + i * 40} stroke="#FFFFFF" strokeWidth={4} opacity={0.9} />
      </g>
    ))}
  </>
);

export const Sweat: React.FC<{ frame: number }> = ({ frame }) => {
  const s = Math.floor(frame / 4);
  const drops: [number, number][] = [
    [390, 760],
    [690, 740],
    [360, 900],
    [720, 880],
  ];
  return (
    <>
      {drops.map(([x, y], i) =>
        (s + i) % 3 !== 0 ? (
          <Cut key={i} d={`M ${x} ${y + (s % 3) * 8} q 16 26 0 36 q -16 -10 0 -36 Z`} fill="#7FB0D6" edge={5} />
        ) : null,
      )}
    </>
  );
};

export const E2010: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const wrapFrom = f(0.1);
  const n = Math.max(0, Math.min(6, Math.floor((frame - wrapFrom) / 4) + 1));
  const running = frame >= f(0.52);
  const pose = running ? (Math.floor(frame / 5) % 2 ? POSE.run1 : POSE.run2) : POSE.stand;
  return (
    <Scene
      year={2010}
      title="ФИТНЕС"
      issue="№ 3 · 2010 · спорт и фигура"
      headline="СЕКРЕТ ПЛОСКОГО ЖИВОТА"
      phrases={[
        { at: f(0.03), lines: ["ОБМАТЫВАЕМСЯ", "ПИЩЕВОЙ ПЛЁНКОЙ"] },
        { at: f(0.52), lines: ["И ИДЁМ", "НА КАРДИО"] },
      ]}
    >
      <Drop at={4} dx={-500} dy={80} dr={-20} seed="roll" cx={200} cy={1300} until={wrapFrom + 26}>
        <g transform={`translate(${frame >= wrapFrom ? 120 : 0} 0)`}>
          <Cut d="M 110 1250 L 330 1250 L 330 1330 L 110 1330 Z" fill="#BFDDEE" />
          <ellipse cx={330} cy={1290} rx={16} ry={40} fill="#8FB9D4" />
        </g>
      </Drop>
      <Her
        x={540}
        pose={pose}
        outfit={{ top: "url(#greyTop)", bottom: "url(#black)", shoe: "#F4EFE4" }}
        mood={running ? "wide" : "skeptic"}
        over={<Film n={n} />}
      />
      {running && <Sweat frame={frame} />}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2012 */

const Egg: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <Cut d={`M ${x} ${y - 44} Q ${x + 34} ${y - 40} ${x + 34} ${y} Q ${x + 32} ${y + 34} ${x} ${y + 34} Q ${x - 32} ${y + 34} ${x - 34} ${y} Q ${x - 34} ${y - 40} ${x} ${y - 44} Z`} fill="url(#paperW)" edge={6} />
);
const Leg: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <>
    <Cut d={`M ${x - 60} ${y} Q ${x - 70} ${y - 50} ${x - 10} ${y - 46} Q ${x + 40} ${y - 40} ${x + 50} ${y - 10} L ${x + 80} ${y - 6} L ${x + 80} ${y + 14} L ${x + 44} ${y + 12} Q ${x} ${y + 30} ${x - 60} ${y} Z`} fill="url(#amber)" edge={6} />
  </>
);
const Fish: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <Cut d={`M ${x - 80} ${y} Q ${x - 20} ${y - 40} ${x + 40} ${y} L ${x + 80} ${y - 26} L ${x + 80} ${y + 26} L ${x + 40} ${y} Q ${x - 20} ${y + 40} ${x - 80} ${y} Z`} fill="url(#grey)" edge={6} />
);
const Curd: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <>
    <Cut d={`M ${x - 60} ${y - 40} L ${x + 60} ${y - 40} L ${x + 54} ${y + 30} L ${x - 54} ${y + 30} Z`} fill="url(#paperW)" edge={6} />
    <text x={x} y={y + 6} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={26} fill="#2B4C9B">
      ТВОРОГ
    </text>
  </>
);

export const E2012: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const plateR: Pose = { ...POSE.stand, ra: [[960, 1160], [1030, 1100]] };
  // Protein lands on the plate on each "белок" and keeps coming.
  const stack: { at: number; el: (y: number) => React.ReactNode }[] = [
    { at: f(0.3), el: (y) => <Egg x={640} y={y} /> },
    { at: f(0.36), el: (y) => <Leg x={700} y={y} /> },
    { at: f(0.46), el: (y) => <Fish x={680} y={y} /> },
    { at: f(0.62), el: (y) => <Curd x={690} y={y} /> },
    { at: f(0.7), el: (y) => <Egg x={660} y={y} /> },
    { at: f(0.76), el: (y) => <Leg x={680} y={y} /> },
    { at: f(0.82), el: (y) => <Egg x={700} y={y} /> },
    { at: f(0.87), el: (y) => <Fish x={690} y={y} /> },
  ];
  const n = stack.filter((s) => frame >= s.at).length;
  return (
    <Scene
      year={2012}
      title="КУХНЯ"
      issue="№ 21 · 2012 · рецепты недели"
      headline="ФРАНЦУЗСКАЯ ДИЕТА: РЕЦЕПТЫ"
      phrases={[
        { at: f(0.03), lines: ["ДИЕТА ДЮКАНА"] },
        { at: f(0.3), lines: ["БЕЛОК, БЕЛОК"] },
        { at: f(0.6), lines: ["И ЕЩЁ РАЗ", "БЕЛОК"] },
      ]}
    >
      <Her
        x={420}
        pose={plateR}
        outfit={{ top: "url(#yellow)", bottom: "url(#jeans)", shoe: "#C8322B" }}
        look={7}
        mood={n >= 5 ? "wide" : "smile"}
        handR={
          <>
            <ellipse cx={46} cy={-8} rx={124} ry={26} fill="rgba(29,22,12,0.26)" transform="translate(5 7)" />
            <ellipse cx={46} cy={-8} rx={124} ry={26} fill="url(#paperW)" stroke={CREAM} strokeWidth={8} />
            <ellipse cx={46} cy={-12} rx={90} ry={16} fill="none" stroke="#9CC6E4" strokeWidth={4} />
          </>
        }
      />
      {stack.map((s, i) => (
        <Drop key={i} at={s.at} dy={-500} dr={i % 2 ? 16 : -16} seed={`st${i}`} cx={680} cy={1000 - i * 64}>
          {s.el(1016 - i * 62)}
        </Drop>
      ))}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2013 */

const Juice: React.FC = () => (
  <>
    <Cut d="M 10 -170 L 30 -172 L 16 -40 L 2 -40 Z" fill="url(#green)" edge={5} />
    <Cut d="M -44 -120 L 44 -120 L 34 20 L -34 20 Z" fill="url(#green)" />
    <path d="M -16 -120 L 0 -176" stroke="#C8322B" strokeWidth={9} strokeLinecap="round" />
    <path d="M -30 -100 L -26 0" stroke="#FFFFFF" strokeWidth={5} opacity={0.6} />
  </>
);

const Calendar: React.FC<{ day: number; flipAt: number }> = ({ day, flipAt }) => {
  const frame = useCurrentFrame();
  const flying = frame - flipAt < 6 && day > 1;
  const page = (d: number, dx: number, dy: number, r: number) => (
    <g transform={`translate(${dx} ${dy}) rotate(${r} 255 900)`}>
      <Cut d="M 100 760 L 410 760 L 410 1060 L 100 1060 Z" fill="url(#paperW)" edge={6} />
      <text x={255} y={990} textAnchor="middle" fontFamily="OldStd" fontWeight={700} fontSize={220} fill={INK}>
        {d}
      </text>
    </g>
  );
  const k = Math.floor((frame - flipAt) / 2);
  return (
    <>
      <Cut d="M 90 690 L 420 690 L 420 1070 L 90 1070 Z" fill="url(#paperW)" />
      <Cut d="M 90 690 L 420 690 L 420 770 L 90 770 Z" fill="url(#red)" edge={5} />
      <text x={255} y={746} textAnchor="middle" fontFamily="RubikMono" fontSize={40} fill={CREAM}>
        ДЕНЬ
      </text>
      {page(day, 0, 0, 0)}
      {flying && page(day - 1, [0, -90, -260][Math.min(k, 2)], [0, -140, -420][Math.min(k, 2)], [0, -14, -30][Math.min(k, 2)])}
    </>
  );
};

export const E2013: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const flips = [f(0.3), f(0.42), f(0.54)];
  const day = flips.filter((t) => frame >= t).length || 1;
  const lastFlip = [...flips].reverse().find((t) => frame >= t) ?? 0;
  const mood: Mood = frame < f(0.3) ? "smile" : frame < f(0.6) ? "sad" : "tired";
  return (
    <Scene
      year={2013}
      title="ЗОЖ"
      issue="№ 6 · 2013 · полезные привычки"
      headline="ГЛАВНЫЙ ТРЕНД СЕЗОНА: СОКИ"
      phrases={[
        { at: f(0.03), lines: ["ДЕТОКС", "НА СОКАХ"] },
        { at: f(0.3), lines: ["ТРИ ДНЯ", "БЕЗ ЕДЫ,"] },
        { at: f(0.6), lines: ["ЗАТО С", "СЕЛЬДЕРЕЕВЫМ", "ФРЕШЕМ"] },
      ]}
      html={
        frame >= f(0.45) ? (
          <div style={{ position: "absolute", top: 1180 + wob("urr", Math.floor(frame / 3), 6), left: 470, transform: `rotate(${wob("urr-r", Math.floor(frame / 3), 6)}deg)`, fontFamily: "RubikMono", fontSize: 40, color: "#C8322B" }}>
            УРРР…
          </div>
        ) : null
      }
    >
      <Drop at={f(0.2)} dx={-420} dy={0} dr={-10} seed="cal" cx={255} cy={880}>
        <Calendar day={day} flipAt={lastFlip} />
      </Drop>
      <Her x={730} pose={POSE.hold} outfit={{ top: "url(#mint)", bottom: "url(#greyTop)", shoe: "#F4EFE4" }} look={frame < f(0.3) ? 4 : -6} mood={mood} handR={<Juice />} />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2014 */

export const Burst: React.FC<{ cx: number; cy: number; r: number; fill: string }> = ({ cx, cy, r, fill }) => {
  const pts = Array.from({ length: 28 }, (_, i) => {
    const a = (i / 28) * Math.PI * 2;
    const rr = i % 2 ? r * 0.72 : r;
    return `${i ? "L" : "M"} ${(cx + Math.cos(a) * rr * 1.2).toFixed(1)} ${(cy + Math.sin(a) * rr * 0.9).toFixed(1)}`;
  }).join(" ");
  return <Cut d={`${pts} Z`} fill={fill} />;
};

const Goji: React.FC = () => (
  <>
    <Cut d="M -70 -200 L 70 -200 L 80 20 L -80 20 Z" fill="url(#coral)" />
    <Cut d="M -50 -140 L 50 -140 L 50 -40 L -50 -40 Z" fill="url(#paperW)" edge={4} />
    {[
      [-24, -110],
      [4, -118],
      [26, -100],
      [-14, -78],
      [14, -70],
      [-30, -60],
    ].map(([x, y], i) => (
      <ellipse key={i} cx={x} cy={y} rx={12} ry={8} fill="#D8342A" transform={`rotate(${i * 30} ${x} ${y})`} />
    ))}
    <text x={0} y={-160} textAnchor="middle" fontFamily="RubikMono" fontSize={30} fill={CREAM}>
      ГОДЖИ
    </text>
  </>
);

export const E2014: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const late = frame >= f(0.62);
  const x = Math.min(1, Math.floor((frame - f(0.64)) / 2) / 3);
  return (
    <Scene
      year={2014}
      title="ЗДОРОВЬЕ"
      issue="№ 17 · 2014 · суперфуды"
      headline="ЯГОДА, О КОТОРОЙ ГОВОРЯТ ВСЕ"
      phrases={[
        { at: f(0.03), lines: ["ЯГОДЫ ГОДЖИ"] },
        { at: f(0.3), lines: ["ОБЕЩАЛИ", "ЖИРОСЖИГАНИЕ,"] },
        { at: f(0.62), lines: ["ОКАЗАЛОСЬ", "МОЧЕГОННОЕ"] },
      ]}
    >
      <Drop at={f(0.3)} dx={-460} dy={0} dr={-16} seed="burst" cx={270} cy={860}>
        <Burst cx={270} cy={860} r={170} fill="url(#gold)" />
        <text x={270} y={850} textAnchor="middle" fontFamily="RubikMono" fontSize={34} fill="#C8322B">
          ЖИРО-
        </text>
        <text x={270} y={892} textAnchor="middle" fontFamily="RubikMono" fontSize={34} fill="#C8322B">
          СЖИГАНИЕ!
        </text>
        {frame >= f(0.64) && (
          <path
            d="M 120 740 L 420 980 M 420 740 L 120 980"
            stroke="#C8322B"
            strokeWidth={16}
            strokeLinecap="round"
            pathLength={2}
            strokeDasharray="2 2"
            strokeDashoffset={2 - 2 * x}
          />
        )}
      </Drop>
      <Drop at={f(0.7)} dx={-400} dy={60} dr={-10} seed="wc" cx={250} cy={1240}>
        <Cut d="M 110 1160 L 390 1160 L 390 1330 L 110 1330 Z" fill="url(#blue)" />
        <text x={250} y={1270} textAnchor="middle" fontFamily="RubikMono" fontSize={90} fill={CREAM}>
          WC
        </text>
        <Cut d="M 400 1230 L 470 1230 L 470 1200 L 520 1250 L 470 1300 L 470 1270 L 400 1270 Z" fill="url(#red)" edge={5} />
      </Drop>
      <Her x={760} pose={POSE.hold} outfit={{ top: "url(#coral)", bottom: "url(#jeans)", shoe: "#F4EFE4" }} look={-7} mood={late ? "wide" : "smile"} handR={<Goji />} />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2015 */

const Phone: React.FC<{ frame: number; from: number; step: number }> = ({ frame, from, step }) => {
  const msgs = ["отчёт сдан", "где фото до?", "минус 300 г!!!", "бёрпи!!!", "девочки, я всё"];
  const n = Math.max(0, Math.min(msgs.length, Math.floor((frame - from) / step) + 1));
  const badge = n < 2 ? "12" : n < 4 ? "47" : "99+";
  return (
    <>
      <Cut d="M 100 660 Q 100 630 130 630 L 400 630 Q 430 630 430 660 L 430 1270 Q 430 1300 400 1300 L 130 1300 Q 100 1300 100 1270 Z" fill="#1A1A1A" />
      <rect x={122} y={680} width={286} height={570} fill="#DCE8F2" />
      <rect x={122} y={680} width={286} height={60} fill="#2B4C9B" />
      <text x={265} y={720} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={26} fill={CREAM}>
        СУШКА · чат
      </text>
      {msgs.slice(0, n).map((m, i) => {
        const mine = i % 2 === 1;
        const y = 770 + i * 90;
        return (
          <g key={i}>
            <rect x={mine ? 180 : 138} y={y} width={210} height={62} rx={20} fill={mine ? "#BDE3A0" : "#FFFFFF"} />
            <text x={mine ? 285 : 243} y={y + 40} textAnchor="middle" fontFamily="Golos" fontWeight={700} fontSize={25} fill={INK}>
              {m}
            </text>
          </g>
        );
      })}
      <circle cx={420} cy={640} r={42} fill="#FF3B30" stroke={CREAM} strokeWidth={6} />
      <text x={420} y={654} textAnchor="middle" fontFamily="Golos" fontWeight={900} fontSize={badge.length > 2 ? 32 : 38} fill="#fff">
        {badge}
      </text>
    </>
  );
};

const Polaroid: React.FC = () => (
  <g transform="rotate(8 390 1250)">
    <Cut d="M 300 1130 L 480 1130 L 480 1370 L 300 1370 Z" fill="url(#paperW)" />
    <rect x={318} y={1148} width={144} height={150} fill="url(#photo)" />
    <ellipse cx={390} cy={1210} rx={30} ry={36} fill="#8a816f" />
    <path d="M 340 1298 Q 390 1230 440 1298 Z" fill="#8a816f" />
    <text x={390} y={1350} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={36} fill="#C8322B">
      ДО
    </text>
  </g>
);

export const E2015: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const burpee = frame >= f(0.58);
  const cycle = [POSE.squat, POSE.jump, POSE.squat, POSE.stand];
  const pose = burpee ? cycle[Math.floor((frame - f(0.58)) / 5) % cycle.length] : POSE.stand;
  return (
    <Scene
      year={2015}
      title="МАРАФОН"
      issue="2015 · чат участниц · отчёты"
      headline="СТАНЬ ЛУЧШЕЙ ВЕРСИЕЙ СЕБЯ"
      phrases={[
        { at: f(0.03), lines: ["БЕШЕНАЯ СУШКА"] },
        { at: f(0.2), lines: ["МАРАФОНЫ, ЧАТЫ,", "ОТЧЁТЫ, ФОТО «ДО»"] },
        { at: f(0.58), lines: ["БЁРПИ!"] },
        { at: f(0.72), lines: ["ВСЕГДА ГОТОВЫ", "К БЁРПИ!"] },
      ]}
    >
      <Drop at={f(0.12)} dx={-440} dy={0} dr={-12} seed="phone" cx={265} cy={960}>
        <Phone frame={frame} from={f(0.22)} step={Math.max(6, f(0.07))} />
      </Drop>
      <Drop at={f(0.44)} dy={-500} dr={20} seed="pol" cx={390} cy={1250}>
        <Polaroid />
      </Drop>
      <Her x={770} pose={pose} outfit={{ top: "url(#black)", bottom: "url(#pinkDeep)", shoe: "#F4EFE4" }} look={burpee ? 0 : -7} mood={burpee ? "wide" : "smile"} />
      {burpee && <Sweat frame={frame} />}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2018 */

const Clock: React.FC<{ minute: number; ring: boolean }> = ({ minute, ring }) => (
  <>
    <circle cx={265} cy={880} r={170} fill="rgba(29,22,12,0.26)" transform="translate(5 7)" />
    <circle cx={265} cy={880} r={170} fill="url(#paperW)" stroke="#C8322B" strokeWidth={22} />
    <circle cx={265} cy={880} r={186} fill="none" stroke={CREAM} strokeWidth={8} />
    {Array.from({ length: 12 }, (_, i) => (
      <rect key={i} x={261} y={728} width={8} height={i % 3 ? 16 : 30} fill={INK} transform={`rotate(${i * 30} 265 880)`} />
    ))}
    <line x1={265} y1={880} x2={265} y2={790} stroke={INK} strokeWidth={14} strokeLinecap="round" transform={`rotate(${minute / 12 - 4} 265 880)`} />
    <line x1={265} y1={880} x2={265} y2={740} stroke={INK} strokeWidth={9} strokeLinecap="round" transform={`rotate(${minute * 6} 265 880)`} />
    <circle cx={265} cy={880} r={12} fill="#C8322B" />
    {ring && (
      <>
        <path d="M 90 700 l -40 -30 M 80 760 l -50 -6 M 440 700 l 40 -30 M 450 760 l 50 -6" stroke="#C8322B" strokeWidth={10} strokeLinecap="round" />
      </>
    )}
  </>
);

export const E2018: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const ring = frame >= f(0.66);
  // The minute hand ticks, held, toward twelve.
  const minute = ring ? 0 : -12 + Math.floor(((frame - f(0.1)) / (f(0.66) - f(0.1))) * 12);
  return (
    <Scene
      year={2018}
      title="ТРЕНДЫ"
      issue="2018 · здоровье · лайфхаки"
      headline="ЕШЬ ПО ЧАСАМ"
      phrases={[
        { at: f(0.03), lines: ["ИНТЕРВАЛЬНОЕ", "ГОЛОДАНИЕ"] },
        { at: f(0.4), lines: ["ВАЖНО НЕ ЧТО ЕДИМ,", "А ВО СКОЛЬКО"] },
      ]}
      html={ring ? <Stamp text="ПОРА!" at={f(0.66)} top={1080} left={110} rot={-10} size={54} /> : null}
    >
      <Drop at={f(0.08)} dx={-440} dy={0} dr={-14} seed="clock" cx={265} cy={880}>
        <Clock minute={Math.min(0, minute)} ring={ring} />
      </Drop>
      <Her
        x={770}
        pose={POSE.fork}
        outfit={{ top: "url(#beige)", bottom: "url(#jeans)", shoe: "#1A1A1A" }}
        look={-7}
        mood={ring ? "happy" : "sad"}
        handL={<Cut d="M -6 0 L -6 -130 L -22 -150 L -22 -190 M -6 -130 L 10 -150 L 10 -190 M -6 -130 L -6 -190" fill="none" stroke="#8C8C8C" strokeWidth={9} />}
        handR={<Cut d="M -6 0 L -6 -110 Q 10 -170 10 -190 L 10 -110 Z" fill="url(#grey)" edge={5} />}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2023 */

const Pen: React.FC = () => (
  <g transform="rotate(-32 270 760)">
    <Cut d="M 90 730 L 400 730 L 400 790 L 90 790 Z" fill="url(#paperW)" />
    <Cut d="M 400 740 L 450 740 L 450 780 L 400 780 Z" fill="url(#blue)" edge={5} />
    <path d="M 450 760 L 480 760" stroke="#8C8C8C" strokeWidth={5} />
    <rect x={200} y={742} width={90} height={36} fill="#E8B4B8" />
  </g>
);

const Card: React.FC<{ sticker: boolean }> = ({ sticker }) => (
  <>
    <Cut d="M 70 900 L 470 900 L 470 1420 L 70 1420 Z" fill="url(#paperW)" />
    <Cut d="M 190 960 L 350 960 L 350 1170 L 190 1170 Z" fill="url(#amber)" edge={5} />
    <rect x={180} y={930} width={180} height={44} fill="#3A7A3A" />
    <rect x={206} y={1030} width={128} height={70} fill="#F4EFE4" />
    <text x={270} y={1076} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={24} fill={INK}>
      БЕРБЕРИН
    </text>
    <text x={100} y={1240} fontFamily="Golos" fontWeight={800} fontSize={34} fill={INK}>
      Берберин
    </text>
    <text x={100} y={1290} fontFamily="Golos" fontWeight={900} fontSize={36} fill="#F2A900">
      ★★★★★
    </text>
    <rect x={100} y={1320} width={340} height={70} rx={20} fill="#7B3FE4" />
    <text x={270} y={1368} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={32} fill="#fff">
      В КОРЗИНУ
    </text>
    {sticker && (
      <g transform="rotate(-9 270 1150)">
        <Cut d="M 60 1110 L 480 1110 L 480 1190 L 60 1190 Z" fill="url(#red)" edge={6} />
        <text x={270} y={1162} textAnchor="middle" fontFamily="RubikMono" fontSize={23} fill={CREAM}>
          ПРИРОДНЫЙ ОЗЕМПИК
        </text>
      </g>
    )}
  </>
);

export const E2023: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  return (
    <Scene
      year={2023}
      title="ЛЕНТА"
      issue="2023 · новости · тренды"
      headline="ГЛАВНАЯ ТЕМА ГОДА"
      phrases={[
        { at: f(0.03), lines: ["ПОЯВИЛСЯ ОЗЕМПИК"] },
        { at: f(0.25), lines: ["И ТУТ ЖЕ РЯДОМ", "БЕРБЕРИН:"] },
        { at: f(0.5), lines: ["«ПРИРОДНЫЙ ОЗЕМПИК»", "С МАРКЕТПЛЕЙСА"] },
        { at: f(0.82), lines: [] },
      ]}
      html={<Stamp text="ВСПОМНИЛИ?" at={f(0.82)} top={1300} left={150} rot={-6} size={72} />}
    >
      <Drop at={f(0.05)} dx={-460} dy={-60} dr={-20} seed="pen" cx={270} cy={760}>
        <Pen />
      </Drop>
      <Drop at={f(0.27)} dx={-460} dy={0} dr={-10} seed="card23" cx={270} cy={1160}>
        <Card sticker={frame >= f(0.52)} />
      </Drop>
      <Her x={780} pose={POSE.stand} outfit={{ top: "url(#beige)", bottom: "url(#black)", shoe: "#F4EFE4" }} look={-7} mood={frame >= f(0.52) ? "skeptic" : "smile"} />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2026 */

export const E2026: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const hop = frame >= f(0.8) && frame < f(0.8) + 8;
  return (
    <Scene
      year={2026}
      title="СЕГОДНЯ"
      issue="2026 · лента · рекомендации"
      headline="ЭКСПЕРТЫ ИЗ ИНТЕРНЕТА СОВЕТУЮТ"
      phrases={[
        { at: f(0.03), lines: ["И ВОТ МЫ ЗДЕСЬ"] },
        { at: f(0.22), lines: ["И НОВЫЕ ШТУКИ:"] },
      ]}
      html={
        <>
          <Strip text="СЛОМАННЫЙ МЕТАБОЛИЗМ" at={f(0.38)} top={660} rot={-5} size={60} bg="#F2C230" />
          <Strip text="КОРТИЗОЛОВЫЙ ЖИВОТ" at={f(0.58)} top={1040} rot={4} size={60} bg="#E8B4B8" />
          <Strip text="ДОФАМИНОВЫЕ ПРЫЖКИ" at={f(0.78)} top={1330} rot={-3} size={60} bg="#9ED9C2" />
        </>
      }
    >
      <Her x={540} pose={hop ? POSE.jump : POSE.stand} outfit={{ top: "url(#lilac)", bottom: "url(#lilac)", shoe: "#F4EFE4" }} mood="tired" />
    </Scene>
  );
};

/* ---------------------------------------------------------------- final */

export const Final: React.FC<Props> = ({ len, warp }) => {
  const f = useF(len, warp);
  return (
    <AbsoluteFill style={{ background: PAPER }}>
      <Newsprint seed="final" />
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Cut d="M 50 180 L 1030 196 L 1040 1500 L 40 1486 Z" fill="url(#paperW)" edge={12} />
        <Drop at={f(0.5)} dy={500} dr={6} seed="fin" cx={540} cy={1500}>
          <Girl x={540} foot={1440} scale={0.4} pose={POSE.stand} outfit={{ top: "url(#pink)", bottom: "url(#pinkDeep)", shoe: "#F4EFE4" }} mood="happy" />
        </Drop>
      </svg>
      <Ransom lines={["8 ОКТЯБРЯ"]} at={4} rate={1.5} size={110} seed="fin8" style={{ top: 280, left: 0, right: 0 }} />
      <Strip text="ВЕБИНАР · ОНЛАЙН · 18:00 МСК" at={f(0.08)} top={450} rot={2} size={36} bg="#1A1A1A" fg={CREAM} />
      <Strip text="ВРАЧ-ЭНДОКРИНОЛОГ РАЗБЕРЁТ," at={f(0.14)} top={560} rot={-1.5} size={46} />
      <Strip text="ЧТО ДЕЙСТВИТЕЛЬНО РАБОТАЕТ" at={f(0.26)} top={650} rot={1} size={46} bg="#F2C230" />
      <Strip text="И ЧТО МОЖЕТ МЕШАТЬ," at={f(0.46)} top={780} rot={-1} size={46} />
      <Strip text="ЕСЛИ ВЫ И ТАК" at={f(0.56)} top={870} rot={1.5} size={46} />
      <Strip text="ВСЁ ДЕЛАЕТЕ ПРАВИЛЬНО" at={f(0.64)} top={960} rot={-1} size={46} bg="#9ED9C2" />
    </AbsoluteFill>
  );
};
