import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CREAM, Cut, Defs, INK, Newsprint, PAPER, Ransom, Stamp, Strip } from "./kit";
import { Her, Props, Scene, Sweat, useF } from "./eras";
import { Drop, Girl, POSE } from "./girl";

/*
 * Reel 03 — "how millennials worked out", 2008 → 2026.
 * Years checked: Jillian Michaels «30 Day Shred» DVD 18 Mar 2008; Shaun T
 * «Insanity» 2009; 30-day squat challenge viral by spring 2013 (50 → 250);
 * Xiaomi Mi Band, the cheap tracker, July 2014; Pokémon GO July 2016;
 * Chloe Ting «2 Week Shred» lockdown summer 2020 (+8.4M subscribers
 * May–July); 12-3-30 treadmill, TikTok Nov 2020, everywhere in 2021; «pink
 * pilates princess» on TikTok late 2023, reformer pilates most-booked class
 * 2023–2024; Japanese walking and weighted-vest walks, 2025.
 */

const RED = "#C8322B";

/** Old TV with a workout video on it. */
const Tv: React.FC<{ step: number; label: string; trainer: string }> = ({ step, label, trainer }) => (
  <>
    <Cut d="M 80 680 L 470 680 L 470 1010 L 80 1010 Z" fill="url(#tv)" />
    <rect x={104} y={704} width={290} height={282} rx={30} fill="url(#screen)" />
    <circle cx={430} cy={760} r={16} fill="#2A160E" />
    <circle cx={430} cy={820} r={16} fill="#2A160E" />
    {/* the trainer on screen, two frames of a jumping jack */}
    <g transform={`translate(250 ${step % 2 ? 860 : 870})`}>
      <circle cx={0} cy={-80} r={20} fill={trainer} />
      <rect x={-18} y={-58} width={36} height={60} rx={8} fill={trainer} />
      <path d={step % 2 ? "M -18 -50 L -54 -96 M 18 -50 L 54 -96 M -10 2 L -40 70 M 10 2 L 40 70" : "M -18 -50 L -30 6 M 18 -50 L 30 6 M -10 2 L -14 74 M 10 2 L 14 74"} stroke={trainer} strokeWidth={12} strokeLinecap="round" />
    </g>
    <rect x={120} y={940} width={260} height={30} fill="rgba(0,0,0,0.35)" />
    <text x={250} y={963} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={22} fill={CREAM}>
      {label}
    </text>
    <path d="M 160 1010 L 130 1060 M 390 1010 L 420 1060" stroke="#2A160E" strokeWidth={12} strokeLinecap="round" />
  </>
);

/* ---------------------------------------------------------------- 2008 */

const DayCard: React.FC<{ day: number }> = ({ day }) => (
  <g transform="rotate(4 270 1260)">
    <Cut d="M 110 1110 L 430 1110 L 430 1420 L 110 1420 Z" fill="url(#paperW)" />
    <Cut d="M 110 1110 L 430 1110 L 430 1180 L 110 1180 Z" fill="url(#red)" edge={5} />
    <text x={270} y={1160} textAnchor="middle" fontFamily="RubikMono" fontSize={36} fill={CREAM}>
      ДЕНЬ
    </text>
    <text x={270} y={1380} textAnchor="middle" fontFamily="OldStd" fontWeight={700} fontSize={200} fill={INK}>
      {day}
    </text>
  </g>
);

export const S2008: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const step = Math.floor(frame / 5);
  const day = Math.min(4, 1 + [0.42, 0.5, 0.58].filter((x) => frame >= f(x)).length);
  const done = frame >= f(0.62);
  return (
    <Scene
      year={2008}
      title="ФИГУРА"
      issue="март 2008 · DVD · фитнес дома"
      headline="ПОХУДЕТЬ ЗА 30 ДНЕЙ? ЛЕГКО!"
      phrases={[
        { at: f(0.03), lines: ["ДЖИЛЛИАН МАЙКЛС"] },
        { at: f(0.2), lines: ["«СТРОЙНАЯ ФИГУРА", "ЗА 30 ДНЕЙ»"] },
        { at: f(0.6), lines: ["ДОШЛИ ДО", "4-ГО ДНЯ"] },
      ]}
    >
      <Drop at={f(0.06)} dx={-460} dy={0} dr={-10} seed="tv08" cx={270} cy={850}>
        <Tv step={step} label="30 ДНЕЙ · УРОВЕНЬ 1" trainer="#1A1A1A" />
      </Drop>
      <Drop at={f(0.4)} dy={-500} dr={12} seed="day08" cx={270} cy={1260}>
        <DayCard day={day} />
      </Drop>
      <Her
        x={770}
        pose={done ? POSE.stand : frame >= f(0.2) ? (step % 2 ? POSE.jump : POSE.stand) : POSE.stand}
        outfit={{ top: "url(#black)", bottom: "url(#greyTop)", shoe: "#F4EFE4" }}
        look={-7}
        mood={done ? "tired" : "smile"}
      />
      {done && <Sweat frame={frame} />}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2009 */

const Discs: React.FC = () => (
  <>
    {Array.from({ length: 10 }, (_, i) => {
      const a = -60 + i * 13;
      return (
        <g key={i} transform={`rotate(${a} 270 1330)`}>
          <circle cx={270} cy={1170} r={78} fill="url(#greyTop)" stroke={CREAM} strokeWidth={6} />
          <circle cx={270} cy={1170} r={20} fill={CREAM} />
          <text x={270} y={1124} textAnchor="middle" fontFamily="RubikMono" fontSize={22} fill={RED}>
            {i + 1}
          </text>
        </g>
      );
    })}
  </>
);

export const S2009: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const step = Math.floor(frame / 4);
  const jumping = frame >= f(0.3);
  const boom = frame >= f(0.62);
  return (
    <Scene
      year={2009}
      title="СПОРТ"
      issue="2009 · программа на 60 дней"
      headline="САМАЯ ЖЁСТКАЯ ТРЕНИРОВКА ДОМА"
      phrases={[
        { at: f(0.03), lines: ["«БЕЗУМИЕ»", "ШОНА ТИ"] },
        { at: f(0.3), lines: ["60 ДНЕЙ,", "10 ДИСКОВ"] },
        { at: f(0.62), lines: ["СОСЕДИ СНИЗУ", "ТОЖЕ В ФОРМЕ"] },
      ]}
      html={boom ? <Stamp text="БУМ! БУМ!" at={f(0.64)} top={760} left={90} rot={-10} size={60} /> : null}
    >
      <Drop at={f(0.3)} dx={-460} dy={0} dr={-10} seed="discs" cx={270} cy={1200}>
        <Discs />
      </Drop>
      <Her
        x={770}
        pose={jumping ? (step % 2 ? POSE.jump : POSE.squat) : POSE.stand}
        outfit={{ top: "url(#red)", bottom: "url(#black)", shoe: "#F4EFE4" }}
        look={0}
        mood={jumping ? "wide" : "smile"}
      />
      {jumping && <Sweat frame={frame} />}
      {boom &&
        [0, 1, 2].map((i) => (
          <path key={i} d={`M ${640 + i * 70} 1530 l ${step % 2 ? 10 : -10} 30`} stroke={INK} strokeWidth={8} strokeLinecap="round" />
        ))}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2013 */

const SquatChart: React.FC<{ upTo: number }> = ({ upTo }) => (
  <g transform="rotate(-4 270 1000)">
    <Cut d="M 70 650 L 480 650 L 480 1380 L 70 1380 Z" fill="url(#paperW)" />
    <text x={275} y={712} textAnchor="middle" fontFamily="RubikMono" fontSize={30} fill={RED}>
      SQUAT CHALLENGE
    </text>
    {Array.from({ length: 30 }, (_, i) => {
      const col = Math.floor(i / 10);
      const row = i % 10;
      const reps = [50, 55, 60, 0, 70, 75, 80, 0, 100, 105, 110, 0, 130, 135, 140, 0, 150, 155, 160, 0, 180, 185, 190, 0, 220, 225, 230, 0, 240, 250][i];
      const x = 96 + col * 130;
      const y = 760 + row * 60;
      return (
        <g key={i}>
          <text x={x} y={y} fontFamily="PTSerif" fontWeight={700} fontSize={26} fill={i < upTo ? "#9a8f7a" : INK}>
            {`${i + 1}: ${reps ? reps : "отдых"}`}
          </text>
          {i < upTo && <path d={`M ${x - 4} ${y - 8} L ${x + 110} ${y - 10}`} stroke={RED} strokeWidth={5} />}
        </g>
      );
    })}
  </g>
);

export const S2013: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const squatting = frame >= f(0.2);
  const upTo = squatting ? Math.min(30, Math.floor((frame - f(0.2)) / 4)) : 0;
  const cycle = [POSE.stand, POSE.squat];
  return (
    <Scene
      year={2013}
      title="ЧЕЛЛЕНДЖ"
      issue="2013 · соцсети · 30 дней"
      headline="ПОПА КАК ОРЕХ ЗА МЕСЯЦ"
      phrases={[
        { at: f(0.03), lines: ["30 ДНЕЙ", "ПРИСЕДАНИЙ"] },
        { at: f(0.4), lines: ["ДЕНЬ 1 — 50,", "ДЕНЬ 30 — 250"] },
      ]}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="chart" cx={270} cy={1000}>
        <SquatChart upTo={upTo} />
      </Drop>
      <Her
        x={780}
        pose={squatting ? cycle[Math.floor(frame / 6) % 2] : POSE.stand}
        outfit={{ top: "url(#pinkDeep)", bottom: "url(#black)", shoe: "#F4EFE4" }}
        look={-7}
        mood={frame >= f(0.7) ? "tired" : squatting ? "wide" : "smile"}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2014 */

const Band: React.FC<{ steps: number }> = ({ steps }) => (
  <>
    <Cut d="M 110 760 Q 110 700 170 700 L 380 700 Q 440 700 440 760 L 440 900 Q 440 960 380 960 L 170 960 Q 110 960 110 900 Z" fill="#1A1A1A" />
    <rect x={150} y={740} width={250} height={180} rx={30} fill="#11161F" />
    <text x={275} y={856} textAnchor="middle" fontFamily="RubikMono" fontSize={76} fill="#9FE2FF">
      {steps}
    </text>
    <text x={275} y={898} textAnchor="middle" fontFamily="Golos" fontWeight={700} fontSize={26} fill="#9FE2FF">
      шагов
    </text>
  </>
);

const SmallFridge: React.FC<{ open: boolean }> = ({ open }) => (
  <>
    <Cut d="M 140 1060 L 400 1060 L 400 1440 L 140 1440 Z" fill="url(#paperW)" />
    <line x1={146} x2={394} y1={1180} y2={1180} stroke="#BDB6A6" strokeWidth={5} />
    {open ? (
      <>
        <rect x={150} y={1190} width={240} height={240} fill="#FFF6CF" />
        <rect x={170} y={1260} width={60} height={70} fill="url(#coral)" />
        <rect x={250} y={1290} width={110} height={40} fill="url(#gold)" />
      </>
    ) : (
      <rect x={370} y={1220} width={12} height={120} rx={6} fill="#A7A39B" />
    )}
  </>
);

export const S2014: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const walking = frame >= f(0.3) && frame < f(0.62);
  const steps = frame < f(0.3) ? 0 : Math.min(37, Math.floor((frame - f(0.3)) / 2));
  const arrived = frame >= f(0.62);
  return (
    <Scene
      year={2014}
      title="ГАДЖЕТЫ"
      issue="июль 2014 · новинки"
      headline="БРАСЛЕТ, КОТОРЫЙ СЧИТАЕТ ВСЁ"
      phrases={[
        { at: f(0.03), lines: ["ФИТНЕС-БРАСЛЕТ"] },
        { at: f(0.3), lines: ["СЧИТАЕМ ШАГИ"] },
        { at: f(0.6), lines: ["ДАЖЕ ДО", "ХОЛОДИЛЬНИКА"] },
      ]}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="band" cx={275} cy={830}>
        <Band steps={steps} />
      </Drop>
      <Drop at={f(0.5)} dx={-460} dy={40} dr={-8} seed="fridge14" cx={270} cy={1250}>
        <SmallFridge open={arrived} />
      </Drop>
      <Her
        x={arrived ? 620 : 800 - Math.max(0, Math.min(180, (frame - f(0.3)) * 2))}
        pose={walking ? (Math.floor(frame / 5) % 2 ? POSE.run1 : POSE.run2) : arrived ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#tee)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={-7}
        mood={arrived ? "happy" : "smile"}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2016 */

const MapPhone: React.FC<{ km: number }> = ({ km }) => (
  <>
    <Cut d="M 110 660 Q 110 640 130 640 L 420 640 Q 440 640 440 660 L 440 1240 Q 440 1260 420 1260 L 130 1260 Q 110 1260 110 1240 Z" fill="#1A1A1A" />
    <rect x={130} y={668} width={290} height={566} fill="url(#mint)" />
    {[0, 1, 2, 3].map((i) => (
      <path key={i} d={`M 130 ${740 + i * 130} L 420 ${700 + i * 140}`} stroke="#F4EFE4" strokeWidth={14} />
    ))}
    <path d="M 180 1180 L 230 1000 L 330 940 L 360 780" stroke="#2B4C9B" strokeWidth={8} strokeDasharray="14 12" fill="none" />
    {/* a red-and-white ball, the game's catch */}
    <circle cx={360} cy={780} r={36} fill="#FFFFFF" stroke="#1A1A1A" strokeWidth={6} />
    <path d="M 324 780 A 36 36 0 0 1 396 780 Z" fill={RED} />
    <line x1={324} x2={396} y1={780} y2={780} stroke="#1A1A1A" strokeWidth={6} />
    <circle cx={360} cy={780} r={9} fill="#FFFFFF" stroke="#1A1A1A" strokeWidth={5} />
    <rect x={150} y={1150} width={150} height={56} rx={14} fill="#FFFFFF" />
    <text x={225} y={1190} textAnchor="middle" fontFamily="RubikMono" fontSize={30} fill={INK}>
      {km.toFixed(1)} КМ
    </text>
  </>
);

export const S2016: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const running = frame >= f(0.3);
  const km = running ? Math.min(10, ((frame - f(0.3)) / (f(0.9) - f(0.3))) * 10) : 0.2;
  return (
    <Scene
      year={2016}
      title="ИГРЫ"
      issue="июль 2016 · приложения"
      headline="ВЕСЬ ГОРОД ЛОВИТ МОНСТРИКОВ"
      phrases={[
        { at: f(0.03), lines: ["«ПОКЕМОН ГО»"] },
        { at: f(0.24), lines: ["ЛОВИМ ПОКЕМОНОВ —"] },
        { at: f(0.5), lines: ["И СЛУЧАЙНО", "ПРОХОДИМ 10 КМ"] },
      ]}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="map16" cx={275} cy={950}>
        <MapPhone km={km} />
      </Drop>
      <Her
        x={780}
        pose={running ? (Math.floor(frame / 5) % 2 ? POSE.run1 : POSE.run2) : POSE.hold}
        outfit={{ top: "url(#yellow)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={-7}
        mood={frame >= f(0.6) ? "wide" : "happy"}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2020 */

const Sofa: React.FC = () => (
  <>
    <Cut d="M 60 1260 L 460 1260 L 460 1440 L 60 1440 Z" fill="url(#sofa)" />
    <Cut d="M 60 1160 L 140 1160 L 140 1440 L 60 1440 Z" fill="url(#sofaDark)" edge={6} />
    <Cut d="M 140 1180 L 460 1180 L 460 1270 L 140 1270 Z" fill="url(#sofaDark)" edge={6} />
  </>
);

export const S2020: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const step = Math.floor(frame / 5);
  const working = frame >= f(0.56);
  return (
    <Scene
      year={2020}
      title="ДОМА"
      issue="лето 2020 · самоизоляция"
      headline="ПРЕСС ЗА ДВЕ НЕДЕЛИ: ВЫ ТОЖЕ?"
      phrases={[
        { at: f(0.03), lines: ["КАРАНТИН"] },
        { at: f(0.16), lines: ["«ПРЕСС ЗА ДВЕ НЕДЕЛИ»", "ОТ ХЛОИ ТИНГ"] },
        { at: f(0.56), lines: ["ТРЕНИРУЕМСЯ МЕЖДУ", "ДИВАНОМ И СТОЛОМ"] },
      ]}
    >
      <Drop at={f(0.16)} dx={-460} dy={0} dr={-10} seed="tv20" cx={270} cy={850}>
        <Tv step={step} label="2 НЕДЕЛИ · ПРЕСС" trainer="#E27FA7" />
      </Drop>
      <Drop at={f(0.5)} dx={-460} dy={60} dr={-8} seed="sofa" cx={260} cy={1320}>
        <Sofa />
      </Drop>
      <Drop at={f(0.54)} dx={500} dy={0} dr={8} seed="table" cx={980} cy={1380}>
        <Cut d="M 900 1300 L 1060 1300 L 1060 1330 L 900 1330 Z" fill="url(#wood)" edge={6} />
        <path d="M 920 1330 L 920 1440 M 1040 1330 L 1040 1440" stroke="#855630" strokeWidth={14} />
      </Drop>
      <Her
        x={700}
        pose={working ? (step % 2 ? POSE.squat : POSE.stand) : POSE.stand}
        outfit={{ top: "url(#lilac)", bottom: "url(#lilac)", shoe: "#F1A3C0" }}
        look={-7}
        mood={working ? "wide" : "smile"}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2021 */

/** Treadmill at 12 % incline, console on the right. */
const Treadmill: React.FC = () => (
  <>
    <path d="M 860 1450 L 900 1150" stroke="#5a5a62" strokeWidth={22} strokeLinecap="round" />
    <Cut d="M 820 1110 L 980 1110 L 980 1190 L 820 1190 Z" fill="#1A1A1A" edge={6} />
    <text x={900} y={1162} textAnchor="middle" fontFamily="RubikMono" fontSize={28} fill="#FF6A3D">
      12·3·30
    </text>
    <Cut d="M 470 1530 L 900 1452 L 904 1490 L 474 1568 Z" fill="#1A1A1A" />
    <path d="M 500 1568 L 500 1600 M 860 1500 L 860 1600" stroke="#5a5a62" strokeWidth={14} />
  </>
);

export const S2021: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const walking = frame >= f(0.14);
  const mins = walking ? Math.min(30, Math.floor((frame - f(0.14)) / 5)) : 0;
  return (
    <Scene
      year={2021}
      title="ЛЕНТА"
      issue="2021 · видео · тренды"
      headline="ТРЕНИРОВКА, О КОТОРОЙ ГОВОРЯТ ВСЕ"
      phrases={[
        { at: f(0.03), lines: ["12-3-30"] },
        { at: f(0.18), lines: ["НАКЛОН 12, СКОРОСТЬ 3,", "30 МИНУТ"] },
        { at: f(0.66), lines: ["В ГОРУ —", "И НИКУДА"] },
      ]}
      html={
        <div style={{ position: "absolute", top: 670, left: 80, fontFamily: "RubikMono", fontSize: 92, color: INK }}>
          {String(mins).padStart(2, "0")}:00
        </div>
      }
    >
      <Treadmill />
      <Her
        x={680}
        pose={walking ? (Math.floor(frame / 7) % 2 ? POSE.run1 : POSE.run2) : POSE.stand}
        outfit={{ top: "url(#black)", bottom: "url(#black)", shoe: "#F4EFE4" }}
        look={6}
        mood={frame >= f(0.66) ? "tired" : "smile"}
      />
      {frame >= f(0.66) && <Sweat frame={frame} />}
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2023 */

const Reformer: React.FC<{ slide: number }> = ({ slide }) => (
  <>
    <Cut d="M 70 1380 L 470 1380 L 470 1420 L 70 1420 Z" fill="url(#wood)" />
    <path d="M 90 1420 L 90 1450 M 450 1420 L 450 1450" stroke="#855630" strokeWidth={14} />
    <Cut d={`M ${150 + slide} 1330 L ${330 + slide} 1330 L ${330 + slide} 1380 L ${150 + slide} 1380 Z`} fill="url(#pink)" edge={6} />
    {[0, 1, 2].map((i) => (
      <path key={i} d={`M 90 ${1350 + i * 8} L ${150 + slide} ${1350 + i * 8}`} stroke="#A7A39B" strokeWidth={4} />
    ))}
    <path d="M 450 1380 L 450 1280" stroke="#A7A39B" strokeWidth={14} strokeLinecap="round" />
  </>
);

const Matcha: React.FC = () => (
  <>
    <Cut d="M 140 700 L 260 700 L 248 920 L 152 920 Z" fill="rgba(220,236,244,0.85)" />
    <rect x={154} y={760} width={92} height={150} fill="#9CC46A" />
    <rect x={140} y={690} width={120} height={18} fill="#F4EFE4" />
    <path d="M 220 690 L 240 600" stroke="#2B4C9B" strokeWidth={10} strokeLinecap="round" />
  </>
);

export const S2023: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const slide = frame >= f(0.2) ? (Math.floor(frame / 8) % 2 ? 60 : 0) : 0;
  return (
    <Scene
      year={2023}
      title="СТИЛЬ"
      issue="2023 · студии · тренды"
      headline="РОЗОВАЯ ПРИНЦЕССА ПИЛАТЕСА"
      phrases={[
        { at: f(0.03), lines: ["ПИЛАТЕС", "НА РЕФОРМЕРЕ"] },
        { at: f(0.48), lines: ["РОЗОВЫЕ ЛОСИНЫ —", "ОБЯЗАТЕЛЬНО"] },
      ]}
      html={<Stamp text="ОБЯЗАТЕЛЬНО" at={f(0.52)} top={960} left={70} rot={-9} size={44} />}
    >
      <Drop at={f(0.1)} dx={-460} dy={0} dr={-8} seed="ref" cx={270} cy={1400}>
        <Reformer slide={slide} />
      </Drop>
      <Drop at={f(0.3)} dy={-500} dr={12} seed="matcha" cx={200} cy={800}>
        <Matcha />
      </Drop>
      <Her
        x={780}
        pose={frame >= f(0.48) ? POSE.raise : POSE.stand}
        outfit={{ top: "url(#pink)", bottom: frame >= f(0.48) ? "url(#pinkDeep)" : "url(#greyTop)", shoe: "#F4EFE4" }}
        look={-7}
        mood={frame >= f(0.48) ? "happy" : "smile"}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2025 */

const Vest: React.FC = () => (
  <>
    <Cut d="M 660 990 L 740 990 L 760 1240 L 640 1240 Z" fill="url(#black)" edge={5} />
    <Cut d="M 800 990 L 880 990 L 900 1240 L 780 1240 Z" fill="url(#black)" edge={5} />
    {[0, 1, 2].map((i) => (
      <rect key={i} x={652} y={1090 + i * 44} width={236} height={14} fill="#5a5a62" />
    ))}
  </>
);

export const S2025: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const walking = frame >= f(0.2);
  const fast = walking && Math.floor((frame - f(0.2)) / 30) % 2 === 0;
  const per = fast ? 4 : 9;
  return (
    <Scene
      year={2025}
      title="ПРОГУЛКИ"
      issue="лето 2025 · тренды"
      headline="ЯПОНСКИЙ МЕТОД ХОДЬБЫ"
      phrases={[
        { at: f(0.03), lines: ["ЯПОНСКАЯ ХОДЬБА"] },
        { at: f(0.2), lines: ["3 МИНУТЫ БЫСТРО,", "3 МЕДЛЕННО"] },
        { at: f(0.6), lines: ["И ЖИЛЕТ", "С УТЯЖЕЛЕНИЕМ"] },
      ]}
      html={
        walking ? (
          <div style={{ position: "absolute", top: 760, left: 100, fontFamily: "RubikMono", fontSize: 58, color: fast ? RED : "#2B4C9B" }}>
            {fast ? "БЫСТРО" : "МЕДЛЕННО"}
          </div>
        ) : null
      }
    >
      <Her
        x={700}
        pose={walking ? (Math.floor(frame / per) % 2 ? POSE.run1 : POSE.run2) : POSE.stand}
        outfit={{ top: "url(#beige)", bottom: "url(#black)", shoe: "#F4EFE4" }}
        look={6}
        mood={frame >= f(0.6) ? "tired" : "smile"}
        over={frame >= f(0.6) ? <Vest /> : null}
      />
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2026 */

export const S2026: React.FC<Props> = ({ len, warp }) => {
  const f = useF(len, warp);
  return (
    <Scene
      year={2026}
      title="СЕГОДНЯ"
      issue="2026 · лента · рекомендации"
      headline="ЭКСПЕРТЫ ИЗ ИНТЕРНЕТА СОВЕТУЮТ"
      phrases={[
        { at: f(0.03), lines: ["И ВОТ МЫ ЗДЕСЬ"] },
        { at: f(0.2), lines: ["И НОВЫЕ СЛОВА:"] },
      ]}
      html={
        <>
          <Strip text="ЗОНА 2" at={f(0.36)} top={660} rot={-5} size={70} bg="#F2C230" />
          <Strip text="VO2MAX" at={f(0.54)} top={1040} rot={4} size={66} bg="#E8B4B8" />
          <Strip text="СИЛОВЫЕ ПОСЛЕ 35" at={f(0.72)} top={1330} rot={-3} size={60} bg="#9ED9C2" />
        </>
      }
    >
      <Her x={540} pose={POSE.stand} outfit={{ top: "url(#lilac)", bottom: "url(#lilac)", shoe: "#F4EFE4" }} mood="tired" />
    </Scene>
  );
};

/* ---------------------------------------------------------------- final */

const Shower: React.FC<{ frame: number; cx: number }> = ({ frame, cx }) => {
  const s = Math.floor(frame / 3);
  return (
    <>
      <path d={`M ${cx} 960 L ${cx} 930 Q ${cx} 900 ${cx + 40} 900 L ${cx + 300} 900`} stroke="#A7A39B" strokeWidth={18} fill="none" strokeLinecap="round" />
      <Cut d={`M ${cx - 90} 960 L ${cx + 90} 960 L ${cx + 70} 1004 L ${cx - 70} 1004 Z`} fill="url(#grey)" edge={6} />
      {Array.from({ length: 11 }, (_, i) => {
        const y = 1020 + ((s * 26 + i * 47) % 260);
        return <path key={i} d={`M ${cx - 70 + (i % 6) * 28} ${y} l -4 28`} stroke="#5FA8E0" strokeWidth={8} strokeLinecap="round" />;
      })}
    </>
  );
};

export const Final03: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  return (
    <AbsoluteFill style={{ background: PAPER }}>
      <Newsprint seed="final03" />
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Cut d="M 50 180 L 1030 196 L 1040 1500 L 40 1486 Z" fill="url(#paperW)" edge={12} />
        <Drop at={f(0.5)} dy={500} dr={6} seed="fin3" cx={540} cy={1440}>
          <Girl x={540} foot={1450} scale={0.42} pose={POSE.raise} outfit={{ top: "url(#tee)", bottom: "url(#jeans)", shoe: "#F4EFE4" }} mood="wide" />
          <Shower frame={frame} cx={545} />
        </Drop>
      </svg>
      <Strip text="СООБЩЕСТВО" at={2} top={250} rot={-2} size={44} bg="#1A1A1A" fg={CREAM} />
      <Ransom lines={["«ХОЛОДНЫЙ", "ДУШ»"]} at={8} rate={1.5} size={100} seed="hd3" style={{ top: 330, left: 0, right: 0 }} />
      <Strip text="РАЗБИРАЕМ ТРЕНИРОВКИ ДЛЯ ЖЕНЩИН:" at={f(0.12)} top={590} rot={-1.5} size={40} />
      <Strip text="ЧТО ГОВОРИТ НАУКА," at={f(0.28)} top={672} rot={1} size={44} bg="#F2C230" />
      <Strip text="А ЧТО — ПРОСТО ТРЕНД" at={f(0.42)} top={754} rot={-1} size={44} bg="#E8B4B8" />
      <Strip text="ВСТУПАЙТЕ — ССЫЛКА В ПРОФИЛЕ" at={f(0.66)} top={848} rot={1.5} size={40} bg="#2B4C9B" fg={CREAM} />
    </AbsoluteFill>
  );
};
