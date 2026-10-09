import React from "react";
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import { ArtBox, Captions, CREAM, Cut, Defs, INK, Phrase, Ransom, SAFE, Stamp, Strip } from "./kit";
import { Her, Props, useF } from "./eras";
import { Drop, Girl, POSE } from "./girl";

/*
 * Reel 02 — "how millennials looked for their «ресурс»", 2008 → 2024.
 * Same puppet and cut-paper language as the series, but its own look: a
 * planner page (spiral, dot grid, washi tape) in a different pastel per
 * year instead of newsprint, and its own letter colours and board. Every
 * year is checked: «Секрет» RU edition 2008 (Эксмо), Симорон's «красные
 * трусы на люстре» from the same years; «Ешь, молись, люби» RU premiere
 * 7 Oct 2010; hygge in Collins' top-10 words of 2016; paid Instagram
 * «марафоны желаний» 2017–2018 (reviews on otzovik); Goop jade-egg
 * settlement Sep 2018 ($145,000; sold to «intensify femininity»); dopamine
 * fasting viral Oct–Nov 2019; pandemic baking 2020; Human Design called a
 * «модное учение» by Dec 2020 (woman.ru), placed at 2021; burnout in ICD-11
 * (occupational phenomenon) from 1 Jan 2022; nervous-system regulation /
 * somatic shaking on TikTok 2024.
 */

const RED = "#C8322B";

loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-cyr.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-latin.woff2") });
const HAND = "Pangolin, sans-serif";

/** Letter colours for this reel: lilac, plum, peach, teal, mustard, mint. */
export const PALETTE_02 = [
  { bg: "#B9A6DD", fg: "#2B1E46" },
  { bg: "#6E4FA6", fg: "#F7F1FF" },
  { bg: "#F4B69C", fg: "#3A1F14" },
  { bg: "#2E6F6A", fg: "#F4EFE4" },
  { bg: "#FBF7EE", fg: "#5A3D8F" },
  { bg: "#E7C65A", fg: "#2B251D" },
  { bg: "#9ED9C2", fg: "#1F3B33" },
];

const TAPES = ["#E8B4B8", "#9ED9C2", "#E7C65A", "#B9A6DD", "#F4B69C"];

/** A planner page: spiral binding, dot grid, margin line, washi tape, a
 * handwritten section title and a note at the bottom. */
export const Planner: React.FC<{ tint: string; seed: string; title?: string; date?: string; note?: string }> = ({ tint, seed, title, date, note }) => {
  const r = (k: string) => random(`${seed}-${k}`);
  const tape = (k: string, x: number, y: number, rot: number, w = 230) => (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        width: w,
        height: 58,
        transform: `rotate(${rot}deg)`,
        background: TAPES[Math.floor(r(k) * TAPES.length)],
        opacity: 0.78,
        backgroundImage: "repeating-linear-gradient(45deg, rgba(255,255,255,0.35) 0 10px, transparent 10px 20px)",
        clipPath: "polygon(2% 0, 98% 4%, 100% 50%, 97% 100%, 3% 96%, 0 50%)",
      }}
    />
  );
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", background: tint }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage: "radial-gradient(rgba(43,37,29,0.22) 1.7px, transparent 2.2px)",
          backgroundSize: "38px 38px",
          backgroundPosition: "12px 18px",
        }}
      />
      <div style={{ position: "absolute", top: 0, bottom: 0, left: 132, width: 4, background: "rgba(214,85,94,0.45)" }} />
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 29 }, (_, i) => (
          <g key={i} transform={`translate(0 ${70 + i * 64})`}>
            <circle cx={58} cy={0} r={13} fill="rgba(43,37,29,0.55)" />
            <path d="M -10 -14 Q 40 -30 62 -2" stroke="#9A968E" strokeWidth={9} fill="none" strokeLinecap="round" />
          </g>
        ))}
        {/* margin doodles */}
        {Array.from({ length: 5 }, (_, i) => {
          const x = 900 + r(`dx${i}`) * 120;
          const y = 300 + i * 300 + r(`dy${i}`) * 120;
          const k = Math.floor(r(`dk${i}`) * 3);
          return k === 0 ? (
            <path key={i} d={`M ${x} ${y - 18} L ${x + 6} ${y - 4} L ${x + 21} ${y - 4} L ${x + 9} ${y + 6} L ${x + 14} ${y + 21} L ${x} ${y + 12} L ${x - 14} ${y + 21} L ${x - 9} ${y + 6} L ${x - 21} ${y - 4} L ${x - 6} ${y - 4} Z`} fill="none" stroke="rgba(43,37,29,0.35)" strokeWidth={3} />
          ) : k === 1 ? (
            <path key={i} d={`M ${x} ${y + 16} C ${x - 30} ${y - 6} ${x - 16} ${y - 26} ${x} ${y - 10} C ${x + 16} ${y - 26} ${x + 30} ${y - 6} ${x} ${y + 16} Z`} fill="none" stroke="rgba(43,37,29,0.35)" strokeWidth={3} />
          ) : (
            <path key={i} d={`M ${x - 26} ${y} q 13 -16 26 0 t 26 0`} fill="none" stroke="rgba(43,37,29,0.35)" strokeWidth={3} />
          );
        })}
      </svg>
      {tape("t1", 160, 34, -6)}
      {tape("t2", 820, 60, 8, 200)}
      {tape("t3", 760, 1810, -4)}
      {title && (
        <div style={{ position: "absolute", top: 70, left: 170, fontFamily: HAND, fontSize: 92, color: "rgba(43,37,29,0.78)", transform: "rotate(-2deg)" }}>
          <span style={{ background: "linear-gradient(transparent 58%, rgba(231,198,90,0.7) 58%)", padding: "0 10px" }}>{title}</span>
        </div>
      )}
      {date && (
        <div style={{ position: "absolute", top: 196, left: 180, fontFamily: HAND, fontSize: 34, color: "rgba(43,37,29,0.55)" }}>{date}</div>
      )}
      {note && (
        <div style={{ position: "absolute", top: 1560, left: 180, right: 80, fontFamily: HAND, fontSize: 46, color: "rgba(43,37,29,0.6)", transform: "rotate(-1.5deg)" }}>
          {note}
        </div>
      )}
      <Img src={staticFile("grainA0.png")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", opacity: 0.6 }} />
    </div>
  );
};

/** One year as a planner page: the year in cut letters, the heroine and
 * props in the middle, the voice line as cut-letter captions. */
const Scene02: React.FC<{
  year: number;
  tint: string;
  title: string;
  issue: string;
  headline: string;
  phrases: Phrase[];
  children: React.ReactNode;
  html?: React.ReactNode;
}> = ({ year, tint, title, issue, headline, phrases, children, html }) => (
  <AbsoluteFill style={{ background: tint }}>
    <Planner tint={tint} seed={`pl${year}`} title={title} date={issue} note={headline} />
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

/* ---------------------------------------------------------------- 2008 */

const Fridge: React.FC = () => (
  <>
    <Cut d="M 90 640 L 450 640 L 450 1440 L 90 1440 Z" fill="url(#paperW)" />
    <line x1={96} x2={444} y1={880} y2={880} stroke="#BDB6A6" strokeWidth={6} />
    <rect x={410} y={700} width={14} height={140} rx={7} fill="#A7A39B" />
    <rect x={410} y={920} width={14} height={200} rx={7} fill="#A7A39B" />
  </>
);

/** Pictures cut out of magazines and stuck on the fridge, each with a magnet. */
const WISHES: { at: number; x: number; y: number; r: number; el: React.ReactNode }[] = [
  {
    at: 0.3,
    x: 170,
    y: 700,
    r: -6,
    el: (
      <>
        <Cut d="M -70 -50 L 70 -50 L 70 50 L -70 50 Z" fill="url(#sky)" edge={6} />
        <Cut d="M -50 20 L -40 -4 L -10 -12 L 20 -12 L 44 6 L 54 20 Z" fill="url(#red)" edge={4} />
        <circle cx={-26} cy={24} r={10} fill="#1A1A1A" />
        <circle cx={34} cy={24} r={10} fill="#1A1A1A" />
      </>
    ),
  },
  {
    at: 0.38,
    x: 330,
    y: 760,
    r: 8,
    el: (
      <>
        <Cut d="M -60 -60 L 60 -60 L 60 60 L -60 60 Z" fill="url(#yellow)" edge={6} />
        <path d="M 0 50 L 6 -30" stroke="#6E4A32" strokeWidth={10} />
        <path d="M 6 -30 Q -40 -50 -50 -10 M 6 -30 Q 40 -60 54 -14 M 6 -30 Q 0 -70 -20 -54" stroke="#3A7A3A" strokeWidth={12} fill="none" strokeLinecap="round" />
      </>
    ),
  },
  {
    at: 0.46,
    x: 190,
    y: 1010,
    r: 5,
    el: (
      <>
        <Cut d="M 0 40 C -70 -10 -50 -70 0 -36 C 50 -70 70 -10 0 40 Z" fill="url(#pinkDeep)" edge={6} />
      </>
    ),
  },
  {
    at: 0.62,
    x: 330,
    y: 1060,
    r: -7,
    el: (
      <>
        <Cut d="M -70 -40 L 70 -40 L 70 44 L -70 44 Z" fill="url(#green)" edge={6} />
        <text x={0} y={18} textAnchor="middle" fontFamily="RubikMono" fontSize={52} fill={CREAM}>
          $$$
        </text>
      </>
    ),
  },
  {
    at: 0.7,
    x: 230,
    y: 1260,
    r: 4,
    el: (
      <>
        <Cut d="M -70 -10 L 0 -70 L 70 -10 L 70 60 L -70 60 Z" fill="url(#coral)" edge={6} />
        <rect x={-16} y={14} width={32} height={46} fill="#6E4A32" />
      </>
    ),
  },
];

/** A three-arm chandelier with red knickers hung on one arm (Симорон). */
const Chandelier: React.FC<{ frame: number }> = ({ frame }) => {
  const sw = Math.sin(frame / 6) * 7;
  return (
    <>
      <line x1={800} x2={800} y1={300} y2={560} stroke="#5a5a62" strokeWidth={8} />
      <Cut d="M 600 600 Q 800 670 1000 600 L 1000 622 Q 800 694 600 622 Z" fill="url(#gold)" edge={6} />
      <Cut d="M 760 540 L 840 540 L 826 630 L 774 630 Z" fill="url(#gold)" edge={6} />
      {[600, 800, 1000].map((x) => (
        <g key={x}>
          <Cut d={`M ${x - 34} 610 L ${x + 34} 610 L ${x + 22} 546 L ${x - 22} 546 Z`} fill="url(#paperW)" edge={5} />
          <circle cx={x} cy={536} r={14} fill="#FFE9A8" />
        </g>
      ))}
      <g transform={`translate(990 618) rotate(${10 + sw}) scale(1.7)`}>
        <Cut d="M -50 0 L 50 0 L 46 30 Q 18 36 10 76 L -10 76 Q -18 36 -46 30 Z" fill="url(#red)" edge={5} />
        <rect x={-50} y={0} width={100} height={11} fill="#9E1F24" />
      </g>
    </>
  );
};

export const R2008: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const lamp = frame >= f(0.67);
  return (
    <Scene02
      year={2008}
      tint="#F6E7B8"
      title="душа"
      issue="2008 · закон притяжения"
      headline="визуализировать каждый день!!"
      phrases={[
        { at: f(0.02), lines: ["«СЕКРЕТ»"] },
        { at: f(0.135), lines: ["ВИЗУАЛИЗИРУЙ —", "И СБУДЕТСЯ"] },
        { at: f(0.375), lines: ["КАРТА ЖЕЛАНИЙ", "НА ХОЛОДИЛЬНИКЕ"] },
        { at: f(0.67), lines: ["И КРАСНЫЕ ТРУСЫ", "НА ЛЮСТРЕ"] },
        { at: f(0.86), lines: ["НА ВСЯКИЙ", "СЛУЧАЙ"] },
      ]}
    >
      <defs>
        <pattern id="sky" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <rect width="11" height="11" fill="#9CC6E4" />
          <circle cx="5.5" cy="5.5" r="2.2" fill="#7FB0D6" />
        </pattern>
      </defs>
      <Drop at={f(0.065)} dx={-460} dy={0} dr={-8} seed="fridge" cx={270} cy={1040}>
        <Fridge />
      </Drop>
      {WISHES.map((w, i) => (
        <Drop key={i} at={f(w.at * 0.665)} dy={-420} dr={w.r * 3} seed={`w${i}`} cx={w.x} cy={w.y}>
          <g transform={`translate(${w.x} ${w.y}) rotate(${w.r})`}>
            {w.el}
            <circle cx={0} cy={-46} r={11} fill={RED} stroke={CREAM} strokeWidth={4} />
          </g>
        </Drop>
      ))}
      <Drop at={f(0.68)} dy={-560} dr={4} seed="lamp" cx={800} cy={600}>
        <Chandelier frame={frame} />
      </Drop>
      <Her
        x={770}
        pose={frame >= f(0.2) && !lamp ? POSE.raise : POSE.stand}
        outfit={{ top: "url(#pink)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={lamp ? 6 : -7}
        mood={lamp ? (frame >= f(0.86) ? "skeptic" : "wide") : frame >= f(0.375) ? "happy" : "smile"}
        handR={frame >= f(0.2) && !lamp ? <Cut d="M -40 -70 L 40 -70 L 40 10 L -40 10 Z" fill="url(#gold)" edge={6} /> : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2010 */

const Ticket: React.FC<{ cancelled: boolean }> = ({ cancelled }) => (
  <g transform="rotate(-5 275 790)">
    <Cut d="M 70 690 L 480 690 L 480 900 L 70 900 Z" fill="url(#paperW)" />
    <rect x={70} y={690} width={410} height={50} fill="#2B4C9B" />
    <text x={275} y={726} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={28} fill={CREAM}>
      ПОСАДОЧНЫЙ ТАЛОН
    </text>
    <text x={275} y={808} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={50} fill={INK}>
      МОСКВА — БАЛИ
    </text>
    {Array.from({ length: 26 }, (_, i) => (
      <rect key={i} x={100 + i * 13} y={840} width={i % 3 ? 5 : 9} height={40} fill={INK} />
    ))}
    {cancelled && (
      <g transform="rotate(-14 275 800)">
        <rect x={110} y={760} width={330} height={80} fill="none" stroke={RED} strokeWidth={9} />
        <text x={275} y={820} textAnchor="middle" fontFamily="RubikMono" fontSize={50} fill={RED}>
          ОТМЕНА
        </text>
      </g>
    )}
  </g>
);

const Palm: React.FC = () => (
  <>
    <Cut d="M 240 1440 Q 250 1250 300 1060 L 326 1066 Q 282 1250 280 1440 Z" fill="url(#wood)" />
    {[
      "M 310 1060 Q 200 980 110 1040 Q 220 1020 300 1080 Z",
      "M 312 1058 Q 420 970 500 1030 Q 400 1010 320 1080 Z",
      "M 310 1062 Q 260 960 180 940 Q 270 990 300 1070 Z",
      "M 314 1060 Q 380 950 450 940 Q 370 990 322 1072 Z",
    ].map((d, i) => (
      <Cut key={i} d={d} fill="url(#green)" edge={6} />
    ))}
    <circle cx={300} cy={1080} r={14} fill="#6E4A32" />
    <circle cx={322} cy={1086} r={14} fill="#6E4A32" />
  </>
);

const Elektrichka: React.FC = () => (
  <g transform="rotate(4 275 1010)">
    <Cut d="M 70 930 L 480 930 L 480 1090 L 70 1090 Z" fill="url(#paperW)" />
    <rect x={70} y={930} width={410} height={44} fill="#2E6F6A" />
    <text x={275} y={962} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={26} fill={CREAM}>
      ПРИГОРОДНЫЙ БИЛЕТ
    </text>
    <text x={275} y={1040} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={46} fill={INK}>
      ДО ДАЧИ
    </text>
    <text x={275} y={1074} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={24} fill="#6a5f4e">
      туда и обратно
    </text>
  </g>
);

const Bucket: React.FC = () => (
  <>
    <path d="M -46 -90 Q 0 -150 46 -90" stroke="#5a5a62" strokeWidth={8} fill="none" />
    <Cut d="M -56 -90 L 56 -90 L 44 30 L -44 30 Z" fill="url(#blue)" edge={6} />
    <rect x={-50} y={-70} width={100} height={14} fill="rgba(255,255,255,0.4)" />
  </>
);

export const R2010: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const dacha = frame >= f(0.66);
  return (
    <Scene02
      year={2010}
      tint="#F7D2BF"
      title="кино"
      issue="7 октября 2010 · премьера"
      headline="найти себя. срочно."
      phrases={[
        { at: f(0.03), lines: ["«ЕШЬ, МОЛИСЬ,", "ЛЮБИ»"] },
        { at: f(0.24), lines: ["ЧТОБЫ НАЙТИ СЕБЯ,", "НАДО ЛЕТЕТЬ НА БАЛИ"] },
        { at: f(0.66), lines: ["ЕДЕМ НА ДАЧУ"] },
      ]}
    >
      <Drop at={f(0.24)} dx={-460} dy={0} dr={-14} seed="ticket" cx={275} cy={790}>
        <Ticket cancelled={dacha} />
      </Drop>
      {!dacha && (
        <Drop at={f(0.32)} dy={460} dr={10} seed="palm" cx={300} cy={1300}>
          <Palm />
        </Drop>
      )}
      <Drop at={f(0.68)} dy={-460} dr={-12} seed="elek" cx={275} cy={1010}>
        <Elektrichka />
      </Drop>
      <Her
        x={770}
        pose={dacha ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#coral)", bottom: "url(#beige)", shoe: "#F4EFE4" }}
        look={dacha ? 6 : -7}
        mood={dacha ? "skeptic" : "wide"}
        handR={dacha ? <Bucket /> : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2016 */

const Candle: React.FC<{ x: number; h: number; step: number }> = ({ x, h, step }) => {
  const fl = step % 2 ? 4 : -4;
  return (
    <>
      <Cut d={`M ${x - 34} 1440 L ${x + 34} 1440 L ${x + 34} ${1440 - h} L ${x - 34} ${1440 - h} Z`} fill="url(#paperW)" edge={6} />
      <path d={`M ${x} ${1440 - h} L ${x} ${1440 - h - 18}`} stroke={INK} strokeWidth={5} />
      <Cut d={`M ${x} ${1440 - h - 90} Q ${x + 26 + fl} ${1440 - h - 40} ${x} ${1440 - h - 14} Q ${x - 26 + fl} ${1440 - h - 40} ${x} ${1440 - h - 90} Z`} fill="url(#glow)" edge={5} />
      <path d={`M ${x} ${1440 - h - 60} Q ${x + 10} ${1440 - h - 36} ${x} ${1440 - h - 22}`} stroke="#E98A3B" strokeWidth={8} fill="none" strokeLinecap="round" />
    </>
  );
};

const Mug: React.FC<{ step: number }> = ({ step }) => (
  <>
    {[0, 1].map((i) => (
      <path
        key={i}
        d={`M ${-14 + i * 30} -110 q ${step % 2 ? 16 : -16} -30 0 -60 q ${step % 2 ? -16 : 16} -30 0 -60`}
        stroke="#FFFFFF"
        strokeWidth={8}
        fill="none"
        strokeLinecap="round"
        opacity={0.85}
      />
    ))}
    <Cut d="M -60 -100 L 60 -100 L 52 10 L -52 10 Z" fill="url(#mustard)" edge={6} />
    <path d="M 58 -76 q 44 0 40 34 q -4 30 -44 26" stroke={CREAM} strokeWidth={14} fill="none" />
    <ellipse cx={0} cy={-98} rx={56} ry={10} fill="#6E4A32" />
    <rect x={-22} y={-112} width={22} height={18} rx={4} fill="#FFFFFF" />
    <rect x={8} y={-110} width={20} height={16} rx={4} fill="#F1A3C0" />
  </>
);

const Plaid: React.FC = () => (
  <Cut d="M 630 990 Q 770 1060 910 990 L 930 1250 Q 770 1290 610 1250 Z" fill="url(#plaid)" />
);

export const R2016: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const step = Math.floor(frame / 4);
  return (
    <Scene02
      year={2016}
      tint="#F3DCD3"
      title="уют"
      issue="зима 2016"
      headline="купить свечи. и ещё свечи"
      phrases={[
        { at: f(0.03), lines: ["ХЮГГЕ"] },
        { at: f(0.2), lines: ["ПЛЕД, СВЕЧИ,", "КАКАО —"] },
        { at: f(0.6), lines: ["ТЕПЕРЬ ЭТО", "ФИЛОСОФИЯ"] },
      ]}
    >
      <defs>
        <pattern id="plaid" width="60" height="60" patternUnits="userSpaceOnUse" patternTransform="rotate(8)">
          <rect width="60" height="60" fill="#C8322B" />
          <rect width="60" height="14" y="22" fill="#8E2E1B" opacity={0.8} />
          <rect width="14" height="60" x="22" fill="#8E2E1B" opacity={0.8} />
          <rect width="60" height="4" y="44" fill="#F4EFE4" opacity={0.7} />
          <rect width="4" height="60" x="44" fill="#F4EFE4" opacity={0.7} />
        </pattern>
      </defs>
      {[
        { x: 140, h: 300, at: 0.22 },
        { x: 260, h: 200, at: 0.28 },
        { x: 380, h: 380, at: 0.34 },
      ].map((c, i) => (
        <Drop key={i} at={f(c.at)} dy={-500} dr={i % 2 ? 10 : -10} seed={`cnd${i}`} cx={c.x} cy={1300}>
          <Candle x={c.x} h={c.h} step={step + i} />
        </Drop>
      ))}
      <Her
        x={770}
        pose={frame >= f(0.4) ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#beige)", bottom: "url(#greyTop)", shoe: "#C8322B" }}
        look={frame >= f(0.4) ? 6 : -6}
        mood={frame >= f(0.6) ? "happy" : "smile"}
        over={frame >= f(0.24) ? <Plaid /> : null}
        handR={frame >= f(0.4) ? <Mug step={step} /> : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2017 */

/** The marathon notebook: a header, the day and wishes written in. */
const Notebook: React.FC<{ day: number; lines: number }> = ({ day, lines }) => (
  <g transform="rotate(-4 275 870)">
    <Cut d="M 80 660 L 470 660 L 470 1080 L 80 1080 Z" fill="url(#paperW)" />
    <rect x={80} y={660} width={390} height={56} fill="#6E4FA6" />
    <text x={275} y={698} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={28} fill={CREAM}>
      МАРАФОН ЖЕЛАНИЙ
    </text>
    {[0, 1, 2, 3, 4].map((i) => (
      <line key={i} x1={104} x2={446} y1={830 + i * 56} y2={830 + i * 56} stroke="#B9C6DA" strokeWidth={3} />
    ))}
    <text x={110} y={774} fontFamily={HAND} fontSize={44} fill="#5A3D8F">
      день {day}
    </text>
    {["хочу машину", "хочу в Париж", "хочу любви"].slice(0, lines).map((t, i) => (
      <text key={t} x={112} y={822 + i * 56} fontFamily={HAND} fontSize={40} fill={INK}>
        {i + 1}. {t}
      </text>
    ))}
  </g>
);

/** The marathon chat: reports going in. */
const ChatPhone: React.FC<{ n: number }> = ({ n }) => (
  <g transform="rotate(5 275 870)">
    <Cut d="M 130 640 Q 130 620 150 620 L 400 620 Q 420 620 420 640 L 420 1100 Q 420 1120 400 1120 L 150 1120 Q 130 1120 130 1100 Z" fill="#1A1A1A" />
    <rect x={148} y={646} width={254} height={450} fill="#EFE9F7" />
    <rect x={148} y={646} width={254} height={54} fill="#6E4FA6" />
    <text x={275} y={682} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={24} fill={CREAM}>
      ЧАТ МАРАФОНА
    </text>
    {["день 7: готово", "спасибо, Вселенная", "отчёт сдан"].slice(0, n).map((t, i) => (
      <g key={t}>
        <rect x={162} y={730 + i * 110} width={228} height={74} rx={18} fill={i % 2 ? "#FBF7EE" : "#C9F0D6"} />
        <text x={174} y={776 + i * 110} fontFamily={HAND} fontSize={i === 1 ? 22 : 28} fill={INK}>
          {t}
        </text>
        <path d={`M ${356} ${790 + i * 110} l 8 8 l 16 -18`} stroke="#2E8C5A" strokeWidth={5} fill="none" strokeLinecap="round" />
      </g>
    ))}
  </g>
);

const Star: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Cut d="M 0 -40 L 11 -12 L 40 -12 L 17 6 L 26 36 L 0 18 L -26 36 L -17 6 L -40 -12 L -11 -12 Z" fill="url(#gold)" edge={5} />
  </g>
);

const STARS = [
  [600, 640, 0.9],
  [960, 600, 1.1],
  [1000, 820, 0.7],
  [560, 860, 0.6],
  [870, 500, 0.8],
];

export const R2017: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const writing = frame >= f(0.28) && frame < f(0.56);
  const thanking = frame >= f(0.56) && frame < f(0.77);
  const chat = frame >= f(0.77);
  const day = Math.min(9, 1 + Math.max(0, Math.floor((frame - f(0.1)) / 14)));
  const lines = frame >= f(0.48) ? 3 : frame >= f(0.4) ? 2 : frame >= f(0.32) ? 1 : 0;
  const pen = <Cut d="M -6 -80 L 6 -80 L 6 6 L 0 20 L -6 6 Z" fill="url(#lilac)" edge={4} />;
  const phone = <rect x={-22} y={-74} width={44} height={78} rx={8} fill="#1A1A1A" stroke={CREAM} strokeWidth={4} />;
  return (
    <Scene02
      year={2017}
      tint="#CFE8DA"
      title="марафон"
      issue="2017 · поток открыт"
      headline="сдать отчёт до 23:59"
      phrases={[
        { at: f(0.02), lines: ["МАРАФОН ЖЕЛАНИЙ"] },
        { at: f(0.2), lines: ["ПЛАТИМ —"] },
        { at: f(0.28), lines: ["И КАЖДЫЙ ДЕНЬ", "ПИШЕМ ЖЕЛАНИЯ"] },
        { at: f(0.56), lines: ["БЛАГОДАРИМ", "ВСЕЛЕННУЮ"] },
        { at: f(0.77), lines: ["И ОТЧИТЫВАЕМСЯ", "В ЧАТЕ"] },
      ]}
      html={<Stamp text="ОПЛАЧЕНО" at={f(0.2)} top={1130} left={90} rot={-7} size={58} />}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="note17" cx={275} cy={870} until={f(0.77)}>
        <Notebook day={day} lines={lines} />
      </Drop>
      {chat && (
        <Drop at={f(0.77)} dx={-460} dy={0} dr={-10} seed="chat17" cx={275} cy={870}>
          <ChatPhone n={Math.min(3, 1 + Math.floor((frame - f(0.77)) / 14))} />
        </Drop>
      )}
      {frame >= f(0.56) &&
        STARS.map(([x, y, s], i) => (
          <Drop key={i} at={f(0.57 + i * 0.03)} dy={-400} dr={40} seed={`st${i}`} cx={x} cy={y}>
            <Star x={x} y={y} s={s} />
          </Drop>
        ))}
      <Her
        x={770}
        pose={thanking ? POSE.shrug : writing || chat ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#beige)", bottom: "url(#black)", shoe: "#1A1A1A" }}
        look={thanking ? 0 : -7}
        mood={thanking ? "happy" : "smile"}
        handR={writing ? pen : chat ? phone : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2018 */

const JadeEgg: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Cut d="M 0 -60 Q 44 -56 44 6 Q 42 54 0 54 Q -42 54 -44 6 Q -44 -56 0 -60 Z" fill="url(#jade)" edge={6} />
    <ellipse cx={-14} cy={-24} rx={9} ry={16} fill="#FFFFFF" opacity={0.55} />
  </g>
);

export const R2018: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const inHand = frame >= f(0.3);
  return (
    <Scene02
      year={2018}
      tint="#D9E4C7"
      title="звёзды"
      issue="сентябрь 2018 · новости"
      headline="это вообще законно?"
      phrases={[
        { at: f(0.03), lines: ["НЕФРИТОВОЕ ЯЙЦО", "ОТ ГВИНЕТ ПЭЛТРОУ"] },
        { at: f(0.3), lines: ["ОБЕЩАЛИ «УСИЛИТЬ", "ЖЕНСТВЕННОСТЬ»"] },
        { at: f(0.58), lines: ["А ЗАПЛАТИЛИ", "$145 000 ПО ИСКУ"] },
      ]}
      html={<Stamp text="$145 000" at={f(0.62)} top={1180} left={70} rot={-9} size={64} />}
    >
      <defs>
        <pattern id="jade" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <rect width="9" height="9" fill="#7FBF9A" />
          <circle cx="4.5" cy="4.5" r="2.2" fill="#5A9C78" />
        </pattern>
        <pattern id="velvet" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <rect width="9" height="9" fill="#7A1F2B" />
          <circle cx="4.5" cy="4.5" r="2.4" fill="#5A1420" />
        </pattern>
      </defs>
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="box" cx={270} cy={880}>
        <Cut d="M 90 700 L 450 700 L 450 1060 L 90 1060 Z" fill="url(#velvet)" />
        <Cut d="M 110 720 L 430 720 L 430 1040 L 110 1040 Z" fill="#E9D9C4" edge={4} />
        {!inHand && <JadeEgg x={270} y={880} s={1.6} />}
        {inHand && <ellipse cx={270} cy={890} rx={74} ry={96} fill="#3D0D14" />}
      </Drop>
      <Drop at={f(0.32)} dx={-420} dy={40} dr={-14} seed="sticker" cx={270} cy={1110}>
        <g transform="rotate(-7 270 1110)">
          <Cut d="M 60 1060 L 480 1060 L 480 1160 L 60 1160 Z" fill="url(#gold)" edge={6} />
          <text x={270} y={1100} textAnchor="middle" fontFamily="RubikMono" fontSize={26} fill={INK}>
            УСИЛИТ
          </text>
          <text x={270} y={1140} textAnchor="middle" fontFamily="RubikMono" fontSize={26} fill={INK}>
            ЖЕНСТВЕННОСТЬ
          </text>
        </g>
      </Drop>
      <Her
        x={770}
        pose={inHand ? POSE.raise : POSE.stand}
        outfit={{ top: "url(#paperW)", bottom: "url(#beige)", shoe: "#C8322B" }}
        look={inHand ? 6 : -7}
        mood={frame >= f(0.58) ? "wide" : inHand ? "skeptic" : "smile"}
        handR={inHand ? <JadeEgg x={0} y={-60} s={1.4} /> : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2019 */

const Banned: React.FC<{ y: number; on: boolean; children: React.ReactNode }> = ({ y, on, children }) => (
  <>
    <g transform={`translate(270 ${y})`}>
      <circle r={110} fill="url(#paperW)" stroke={CREAM} strokeWidth={8} />
      {children}
      {on && (
        <>
          <circle r={104} fill="none" stroke={RED} strokeWidth={16} />
          <path d="M -74 -74 L 74 74" stroke={RED} strokeWidth={16} strokeLinecap="round" />
        </>
      )}
    </g>
  </>
);

export const R2019: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const offs = [0.3, 0.4, 0.5].map((x) => frame >= f(x));
  return (
    <Scene02
      year={2019}
      tint="#DCD3EE"
      title="тренды"
      issue="ноябрь 2019"
      headline="не трогать телефон до вечера"
      phrases={[
        { at: f(0.03), lines: ["ДОФАМИНОВОЕ", "ГОЛОДАНИЕ"] },
        { at: f(0.28), lines: ["БЕЗ ТЕЛЕФОНА,", "МУЗЫКИ И РАЗГОВОРОВ"] },
        { at: f(0.66), lines: ["ОТДЫХАЕМ", "ОТ УДОВОЛЬСТВИЙ"] },
      ]}
    >
      <Drop at={f(0.1)} dx={-460} dy={0} dr={-10} seed="b1" cx={270} cy={760}>
        <Banned y={760} on={offs[0]}>
          <rect x={-34} y={-62} width={68} height={124} rx={12} fill="#1A1A1A" />
          <rect x={-26} y={-50} width={52} height={96} fill="#9CC6E4" />
        </Banned>
      </Drop>
      <Drop at={f(0.16)} dx={-460} dy={0} dr={-10} seed="b2" cx={270} cy={1010}>
        <Banned y={1010} on={offs[1]}>
          <path d="M -54 20 Q -54 -60 0 -60 Q 54 -60 54 20" stroke="#1A1A1A" strokeWidth={14} fill="none" />
          <rect x={-66} y={6} width={30} height={52} rx={10} fill="url(#red)" />
          <rect x={36} y={6} width={30} height={52} rx={10} fill="url(#red)" />
        </Banned>
      </Drop>
      <Drop at={f(0.22)} dx={-460} dy={0} dr={-10} seed="b3" cx={270} cy={1260}>
        <Banned y={1260} on={offs[2]}>
          <path d="M -60 -40 L 60 -40 Q 70 -40 70 -30 L 70 22 Q 70 32 60 32 L -10 32 L -40 58 L -34 32 L -60 32 Q -70 32 -70 22 L -70 -30 Q -70 -40 -60 -40 Z" fill="#2B4C9B" />
          <circle cx={-30} cy={-4} r={8} fill={CREAM} />
          <circle cx={0} cy={-4} r={8} fill={CREAM} />
          <circle cx={30} cy={-4} r={8} fill={CREAM} />
        </Banned>
      </Drop>
      <Her
        x={770}
        pose={POSE.stand}
        outfit={{ top: "url(#greyTop)", bottom: "url(#greyTop)", shoe: "#F4EFE4" }}
        look={0}
        mood={frame >= f(0.66) ? "tired" : frame >= f(0.3) ? "sad" : "smile"}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2020 */

const Laptop: React.FC = () => (
  <>
    <Cut d="M 100 700 L 440 700 L 440 920 L 100 920 Z" fill="#1A1A1A" />
    <rect x={118} y={716} width={304} height={188} fill="#DCE8F2" />
    <text x={270} y={800} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={66} fill="#2B4C9B">
      HOLA!
    </text>
    <rect x={150} y={836} width={240} height={22} rx={11} fill="#C9C4BA" />
    <rect x={150} y={836} width={30} height={22} rx={11} fill="#7DB443" />
    <Cut d="M 70 920 L 470 920 L 490 950 L 50 950 Z" fill="url(#grey)" edge={6} />
  </>
);

const Bread: React.FC = () => (
  <>
    <Cut d="M 130 1400 Q 120 1250 270 1240 Q 420 1250 410 1400 Z" fill="url(#amber)" />
    {[0, 1, 2].map((i) => (
      <path key={i} d={`M ${200 + i * 50} 1280 q 20 -10 34 4`} stroke="#F2D9A8" strokeWidth={8} fill="none" strokeLinecap="round" />
    ))}
  </>
);

const Jar: React.FC<{ step: number }> = ({ step }) => (
  <>
    <Cut d="M 330 1060 L 450 1060 L 456 1220 L 324 1220 Z" fill="rgba(220,236,244,0.8)" />
    <rect x={332} y={1120} width={118} height={96} fill="#E8D9B8" />
    {[0, 1, 2, 3].map((i) => (
      <circle key={i} cx={350 + ((i * 29 + step * 7) % 90)} cy={1150 + ((i * 17 + step * 5) % 50)} r={6} fill="#FFFFFF" opacity={0.8} />
    ))}
    <rect x={326} y={1046} width={128} height={20} fill="#B9B2A6" />
  </>
);

export const R2020: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const step = Math.floor(frame / 4);
  return (
    <Scene02
      year={2020}
      tint="#D3E3F0"
      title="дома"
      issue="апрель 2020"
      headline="испанский, хлеб, растяжка, книга..."
      phrases={[
        { at: f(0.03), lines: ["КАРАНТИН"] },
        { at: f(0.2), lines: ["ВЫУЧИМ ИСПАНСКИЙ,", "ИСПЕЧЁМ ХЛЕБ"] },
        { at: f(0.58), lines: ["И СТАНЕМ ЛУЧШЕЙ", "ВЕРСИЕЙ СЕБЯ"] },
      ]}
      html={<Stamp text="ДЕНЬ 47" at={f(0.74)} top={760} left={120} rot={-8} size={58} />}
    >
      <Drop at={f(0.2)} dx={-460} dy={0} dr={-12} seed="laptop" cx={270} cy={820}>
        <Laptop />
      </Drop>
      <Drop at={f(0.34)} dy={-500} dr={14} seed="jar" cx={390} cy={1140}>
        <Jar step={step} />
      </Drop>
      <Drop at={f(0.42)} dy={-500} dr={-14} seed="bread" cx={270} cy={1320}>
        <Bread />
      </Drop>
      <Her
        x={770}
        pose={POSE.stand}
        outfit={{ top: "url(#lilac)", bottom: "url(#lilac)", shoe: "#F1A3C0" }}
        look={-7}
        mood={frame >= f(0.62) ? "tired" : "smile"}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2022 */

const Battery: React.FC<{ bars: number }> = ({ bars }) => (
  <>
    <Cut d="M 110 690 L 400 690 L 400 1010 L 110 1010 Z" fill="url(#paperW)" />
    <rect x={210} y={664} width={90} height={30} rx={6} fill="#A7A39B" />
    {Array.from({ length: bars }, (_, i) => (
      <rect key={i} x={134} y={940 - i * 70} width={242} height={52} rx={6} fill={bars === 1 ? RED : "#7DB443"} />
    ))}
    {bars === 1 && (
      <text x={255} y={860} textAnchor="middle" fontFamily="RubikMono" fontSize={72} fill={RED}>
        1%
      </text>
    )}
  </>
);

const Icd: React.FC = () => (
  <g transform="rotate(5 270 1250)">
    <Cut d="M 90 1080 L 450 1080 L 450 1430 L 90 1430 Z" fill="url(#paperW)" />
    <text x={270} y={1150} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={50} fill={INK}>
      МКБ-11
    </text>
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={120} y={1190 + i * 50} width={300 - (i % 2) * 70} height={14} fill="#BDB6A6" />
    ))}
    <text x={270} y={1400} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={26} fill="#6a5f4e">
      ВОЗ · 1 января 2022
    </text>
  </g>
);

export const R2022: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const bars = Math.max(1, 4 - [0.2, 0.32, 0.44].filter((x) => frame >= f(x)).length);
  return (
    <Scene02
      year={2022}
      tint="#E4DED4"
      title="работа"
      issue="январь 2022"
      headline="отдохнуть (когда-нибудь)"
      phrases={[
        { at: f(0.03), lines: ["ВЫГОРАНИЕ", "ВОШЛО В МКБ-11"] },
        { at: f(0.56), lines: ["РЕСУРСА НЕТ —", "ОФИЦИАЛЬНО"] },
      ]}
      html={<Stamp text="ОФИЦИАЛЬНО" at={f(0.62)} top={1190} left={80} rot={-10} size={48} />}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-10} seed="bat" cx={255} cy={850}>
        <Battery bars={bars} />
      </Drop>
      <Drop at={f(0.3)} dx={-460} dy={40} dr={-12} seed="icd" cx={270} cy={1250}>
        <Icd />
      </Drop>
      <Her
        x={770}
        pose={POSE.stand}
        outfit={{ top: "url(#greyTop)", bottom: "url(#black)", shoe: "#1A1A1A" }}
        look={-6}
        mood={frame >= f(0.4) ? "tired" : "sad"}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2024 */

const Hum: React.FC<{ step: number }> = ({ step }) => (
  <>
    {[0, 1, 2].map((i) => (
      <path
        key={i}
        d={`M ${560 - i * 50} ${880 + i * 10} q -20 ${step % 2 ? 30 : -30} 0 60 q 20 ${step % 2 ? 30 : -30} 0 60`}
        stroke="#2B4C9B"
        strokeWidth={9}
        fill="none"
        strokeLinecap="round"
        opacity={1 - i * 0.25}
      />
    ))}
  </>
);

const Reel: React.FC = () => (
  <>
    <Cut d="M 120 660 Q 120 640 140 640 L 400 640 Q 420 640 420 660 L 420 1160 Q 420 1180 400 1180 L 140 1180 Q 120 1180 120 1160 Z" fill="#1A1A1A" />
    <rect x={140} y={666} width={260} height={490} fill="url(#lilac)" />
    <path d="M 240 860 L 320 910 L 240 960 Z" fill={CREAM} />
    <rect x={160} y={1060} width={220} height={18} rx={9} fill={CREAM} opacity={0.85} />
    <rect x={160} y={1092} width={160} height={18} rx={9} fill={CREAM} opacity={0.6} />
    <text x={270} y={720} textAnchor="middle" fontFamily="Golos" fontWeight={800} fontSize={26} fill={CREAM}>
      #нервнаясистема
    </text>
  </>
);

export const R2024: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const shaking = frame >= f(0.4) && frame < f(0.62);
  const humming = frame >= f(0.62) && frame < f(0.8);
  const breathing = frame >= f(0.8);
  const pose = shaking ? (Math.floor(frame / 3) % 2 ? POSE.shake1 : POSE.shake2) : breathing ? POSE.raise : POSE.stand;
  return (
    <Scene02
      year={2024}
      tint="#CDE7E5"
      title="лента"
      issue="2024"
      headline="сохранить видео про вагусный нерв"
      phrases={[
        { at: f(0.03), lines: ["РЕГУЛИРУЕМ", "НЕРВНУЮ СИСТЕМУ"] },
        { at: f(0.4), lines: ["ТРЯСЁМСЯ,"] },
        { at: f(0.62), lines: ["ГУДИМ,"] },
        { at: f(0.8), lines: ["ДЫШИМ"] },
      ]}
      html={
        humming ? (
          <div style={{ position: "absolute", top: 820, left: 380, transform: `rotate(${frame % 6 < 3 ? -4 : 4}deg)`, fontFamily: "RubikMono", fontSize: 52, color: "#2B4C9B" }}>
            МММММ
          </div>
        ) : null
      }
    >
      <Drop at={f(0.1)} dx={-460} dy={0} dr={-10} seed="reel" cx={270} cy={910}>
        <Reel />
      </Drop>
      {humming && <Hum step={Math.floor(frame / 4)} />}
      <Her x={770} pose={pose} outfit={{ top: "url(#mint)", bottom: "url(#black)", shoe: "#F4EFE4" }} look={0} mood={humming ? "chew" : shaking ? "wide" : "smile"} />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- 2021 */

/** A Human Design bodygraph: nine centres, defined ones coloured. The
 * sacral is left white — that is what makes a «проектор». */
const Bodygraph: React.FC<{ on: number }> = ({ on }) => {
  const C: [string, string][] = [
    ["M 275 690 L 315 744 L 235 744 Z", "#E7C65A"], // head
    ["M 235 762 L 315 762 L 275 816 Z", "#9ED9C2"], // ajna
    ["M 245 840 L 305 840 L 305 900 L 245 900 Z", "#F4B69C"], // throat
    ["M 275 922 L 317 964 L 275 1006 L 233 964 Z", "#E7C65A"], // G
    ["M 140 1020 L 196 1060 L 140 1100 Z", "#B9A6DD"], // spleen
    ["M 410 1020 L 354 1060 L 410 1100 Z", "#FBF7EE"], // solar plexus
    ["M 330 990 L 372 1000 L 346 1030 Z", "#FBF7EE"], // ego
    ["M 245 1040 L 305 1040 L 305 1100 L 245 1100 Z", "#FBF7EE"], // sacral
    ["M 245 1126 L 305 1126 L 305 1186 L 245 1186 Z", "#C8322B"], // root
  ];
  return (
    <>
      <Cut d="M 90 650 L 460 650 L 460 1220 L 90 1220 Z" fill="url(#paperW)" />
      <path d="M 275 744 L 275 762 M 275 816 L 275 840 M 275 900 L 275 922 M 196 1060 L 275 1006 M 168 1040 L 245 880 M 275 1006 L 275 1040 M 275 1100 L 275 1126 M 168 1090 L 245 1150" stroke="#8F8676" strokeWidth={6} fill="none" />
      {C.map(([d, c], i) => (
        <path key={i} d={d} fill={i < on ? c : "#FBF7EE"} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      ))}
    </>
  );
};

const Hourglass: React.FC<{ step: number }> = ({ step }) => (
  <g transform={`rotate(${step % 2 ? -4 : 4}) scale(1.5)`}>
    <rect x={-34} y={-96} width={68} height={10} fill="url(#wood)" />
    <rect x={-34} y={0} width={68} height={10} fill="url(#wood)" />
    <path d="M -26 -86 L 26 -86 L 4 -46 L 26 0 L -26 0 L -4 -46 Z" fill="#E6F2F8" stroke={INK} strokeWidth={3} />
    <path d="M -16 -76 L 16 -76 L 4 -52 L -4 -52 Z" fill="#E7C65A" />
    <path d="M -18 0 L 0 -16 L 18 0 Z" fill="#E7C65A" />
  </g>
);

export const R2021: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const on = Math.max(0, Math.min(9, Math.floor((frame - f(0.08)) / 3)));
  const waiting = frame >= f(0.63);
  return (
    <Scene02
      year={2021}
      tint="#F2D3DE"
      title="самопознание"
      issue="2021 · узнай свой тип"
      headline="мне нельзя инициировать, извините"
      phrases={[
        { at: f(0.02), lines: ["ДИЗАЙН ЧЕЛОВЕКА"] },
        { at: f(0.27), lines: ["УЗНАЛИ, ЧТО МЫ —", "ПРОЕКТОРЫ"] },
        { at: f(0.63), lines: ["ТЕПЕРЬ ЖДЁМ", "ПРИГЛАШЕНИЯ"] },
      ]}
      html={<Stamp text="ПРОЕКТОР" at={f(0.3)} top={1150} left={110} rot={-8} size={58} />}
    >
      <Drop at={f(0.06)} dx={-460} dy={0} dr={-10} seed="bg21" cx={275} cy={930}>
        <Bodygraph on={on} />
      </Drop>
      <Her
        x={770}
        pose={waiting ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#coral)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={waiting ? 6 : -7}
        mood={waiting ? "skeptic" : frame >= f(0.27) ? "wide" : "smile"}
        handR={waiting ? <Hourglass step={Math.floor(frame / 8)} /> : null}
      />
    </Scene02>
  );
};

/* ---------------------------------------------------------------- final */

/** Cold shower over the heroine: the community's name, drawn. */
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

export const Final02: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  return (
    <AbsoluteFill>
      <Planner tint="#D7EAF2" seed="final02" />
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Drop at={f(0.42)} dy={500} dr={6} seed="fin2" cx={540} cy={1440}>
          <Girl x={540} foot={1450} scale={0.42} pose={POSE.raise} outfit={{ top: "url(#tee)", bottom: "url(#jeans)", shoe: "#F4EFE4" }} mood="wide" />
          <Shower frame={frame} cx={545} />
        </Drop>
      </svg>
      <Strip text="ХОТИТЕ РАЗБИРАТЬСЯ," at={f(0.02)} top={260} rot={-1.5} size={46} />
      <Strip text="ЧТО РАБОТАЕТ ПО НАУКЕ?" at={f(0.1)} top={350} rot={1} size={46} bg="#E7C65A" />
      <Strip text="ПРИХОДИТЕ В" at={f(0.24)} top={460} rot={-1} size={40} bg="#2E6F6A" fg={CREAM} />
      <Ransom lines={["«ХОЛОДНЫЙ ДУШ»"]} at={f(0.3)} rate={1.2} size={72} seed="hd" style={{ top: 540, left: 0, right: 0 }} />
      {frame >= f(0.56) && (
        <div style={{ position: "absolute", top: 660, left: 120, right: 120, textAlign: "center", fontFamily: HAND, fontSize: 46, lineHeight: 1.2, color: "rgba(43,37,29,0.8)" }}>
          там мы разбираем wellness-тренды
          <br />
          по исследованиям
        </div>
      )}
    </AbsoluteFill>
  );
};
