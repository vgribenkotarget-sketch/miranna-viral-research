import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { CREAM, Cut, Defs, INK, Newsprint, PAPER, Ransom, Stamp, Strip } from "./kit";
import { Her, Props, Scene, useF } from "./eras";
import { Drop, Girl, POSE } from "./girl";

/*
 * Reel 02 — "how millennials looked for their «ресурс»", 2008 → 2026.
 * Same page language as reel 01: one newspaper page per year, heroine and
 * props as paper cut-outs, the voice line as ransom captions. Every year
 * is checked: «Секрет» RU edition 2008 (Эксмо); «Ешь, молись, люби» RU
 * premiere 7 Oct 2010; «Hygge» RU edition Jan 2017 / Collins top-10 2016;
 * «Тонкое искусство пофигизма» RU 2017 (Альпина); Goop jade-egg settlement
 * Sep 2018 ($145,000; the egg was sold to «intensify femininity»);
 * dopamine fasting went viral Oct–Nov 2019; pandemic baking 2020; burnout
 * in ICD-11 (occupational phenomenon) from 1 Jan 2022; nervous-system
 * regulation / somatic shaking on TikTok 2024; dopamine menu summer 2024.
 */

const RED = "#C8322B";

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

export const R2008: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  return (
    <Scene
      year={2008}
      title="ДУША"
      issue="№ 11 · 2008 · психология"
      headline="ЗАКОН ПРИТЯЖЕНИЯ: КАК ЭТО РАБОТАЕТ"
      phrases={[
        { at: f(0.03), lines: ["«СЕКРЕТ»"] },
        { at: f(0.2), lines: ["ВИЗУАЛИЗИРУЙ —", "И СБУДЕТСЯ"] },
        { at: f(0.56), lines: ["КАРТА ЖЕЛАНИЙ", "НА ХОЛОДИЛЬНИКЕ"] },
      ]}
    >
      <defs>
        <pattern id="sky" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <rect width="11" height="11" fill="#9CC6E4" />
          <circle cx="5.5" cy="5.5" r="2.2" fill="#7FB0D6" />
        </pattern>
      </defs>
      <Drop at={f(0.1)} dx={-460} dy={0} dr={-8} seed="fridge" cx={270} cy={1040}>
        <Fridge />
      </Drop>
      {WISHES.map((w, i) => (
        <Drop key={i} at={f(w.at)} dy={-420} dr={w.r * 3} seed={`w${i}`} cx={w.x} cy={w.y}>
          <g transform={`translate(${w.x} ${w.y}) rotate(${w.r})`}>
            {w.el}
            <circle cx={0} cy={-46} r={11} fill={RED} stroke={CREAM} strokeWidth={4} />
          </g>
        </Drop>
      ))}
      <Her
        x={770}
        pose={frame >= f(0.3) ? POSE.raise : POSE.stand}
        outfit={{ top: "url(#pink)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={-7}
        mood={frame >= f(0.56) ? "happy" : "smile"}
        handR={frame >= f(0.3) ? <Cut d="M -40 -70 L 40 -70 L 40 10 L -40 10 Z" fill="url(#gold)" edge={6} /> : null}
      />
    </Scene>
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

const Book: React.FC<{ lines: string[]; fill: string; w?: number; h?: number; ink?: string }> = ({ lines, fill, w = 150, h = 210, ink = CREAM }) => (
  <>
    <Cut d={`M ${-w / 2} ${-h} L ${w / 2} ${-h} L ${w / 2} 0 L ${-w / 2} 0 Z`} fill={fill} edge={6} />
    <rect x={-w / 2 + 6} y={-h + 4} width={10} height={h - 8} fill="rgba(0,0,0,0.18)" />
    {lines.map((l, i) => (
      <text key={i} x={6} y={-h + 50 + i * (h / (lines.length + 1))} textAnchor="middle" fontFamily="PTSerif" fontWeight={700} fontSize={Math.min(30, (w - 26) / (l.length * 0.55))} fill={ink}>
        {l}
      </text>
    ))}
  </>
);

export const R2010: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const book = frame >= f(0.66);
  return (
    <Scene
      year={2010}
      title="КИНО"
      issue="№ 40 · октябрь 2010 · премьеры"
      headline="ФИЛЬМ, КОТОРЫЙ МЕНЯЕТ ЖИЗНЬ"
      phrases={[
        { at: f(0.03), lines: ["«ЕШЬ, МОЛИСЬ,", "ЛЮБИ»"] },
        { at: f(0.24), lines: ["ЧТОБЫ НАЙТИ СЕБЯ,", "НАДО ЛЕТЕТЬ НА БАЛИ"] },
        { at: f(0.64), lines: ["ИЛИ ХОТЯ БЫ", "КУПИТЬ КНИГУ"] },
      ]}
    >
      <Drop at={f(0.24)} dx={-460} dy={0} dr={-14} seed="ticket" cx={275} cy={790}>
        <Ticket cancelled={frame >= f(0.66)} />
      </Drop>
      <Drop at={f(0.32)} dy={460} dr={10} seed="palm" cx={300} cy={1300}>
        <Palm />
      </Drop>
      <Her
        x={770}
        pose={book ? POSE.hold : POSE.stand}
        outfit={{ top: "url(#coral)", bottom: "url(#beige)", shoe: "#F4EFE4" }}
        look={book ? 6 : -7}
        mood={book ? "smile" : "wide"}
        handR={book ? <Book lines={["ЕШЬ", "МОЛИСЬ", "ЛЮБИ"]} fill="url(#red)" /> : null}
      />
    </Scene>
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
    <Scene
      year={2016}
      title="УЮТ"
      issue="№ 48 · 2016 · стиль жизни"
      headline="ДАТСКИЙ СЕКРЕТ СЧАСТЬЯ"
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
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2017 */

const TODO = ["отчёт", "спортзал", "позвонить маме", "разобрать шкаф"];

const List: React.FC<{ crossed: number }> = ({ crossed }) => (
  <g transform="rotate(4 270 1250)">
    <Cut d="M 80 1060 L 460 1060 L 460 1440 L 80 1440 Z" fill="url(#paperW)" />
    <text x={110} y={1116} fontFamily="PTSerif" fontWeight={700} fontSize={40} fill={INK}>
      ДЕЛА:
    </text>
    {TODO.map((t, i) => (
      <g key={t}>
        <text x={110} y={1180 + i * 64} fontFamily="PTSerif" fontWeight={700} fontSize={36} fill="#2B4C9B">
          {t}
        </text>
        {i < crossed && <path d={`M 100 ${1168 + i * 64} L 440 ${1164 + i * 64}`} stroke={RED} strokeWidth={8} strokeLinecap="round" />}
      </g>
    ))}
  </g>
);

export const R2017: React.FC<Props> = ({ len, warp }) => {
  const frame = useCurrentFrame();
  const f = useF(len, warp);
  const crossed = [0.4, 0.46, 0.52, 0.58].filter((x) => frame >= f(x)).length;
  return (
    <Scene
      year={2017}
      title="КНИГИ"
      issue="2017 · бестселлеры · психология"
      headline="КНИГА, КОТОРУЮ ЧИТАЮТ ВСЕ"
      phrases={[
        { at: f(0.03), lines: ["«ТОНКОЕ ИСКУССТВО", "ПОФИГИЗМА»"] },
        { at: f(0.36), lines: ["РЕСУРС — ЭТО", "НА ВСЁ ЗАБИТЬ"] },
        { at: f(0.72), lines: ["СТРОГО ПО КНИГЕ"] },
      ]}
    >
      <Drop at={f(0.08)} dx={-460} dy={0} dr={-12} seed="book17" cx={270} cy={900}>
        <g transform="translate(270 1010) rotate(-6)">
          <Book lines={["ТОНКОЕ", "ИСКУССТВО", "ПОФИГИЗМА"]} fill="url(#orange)" w={300} h={360} ink={INK} />
        </g>
      </Drop>
      <Drop at={f(0.34)} dx={-460} dy={60} dr={-10} seed="list" cx={270} cy={1250}>
        <List crossed={crossed} />
      </Drop>
      <Her
        x={770}
        pose={frame >= f(0.36) ? POSE.shrug : POSE.stand}
        outfit={{ top: "url(#black)", bottom: "url(#jeans)", shoe: "#F4EFE4" }}
        look={-7}
        mood={frame >= f(0.72) ? "happy" : frame >= f(0.36) ? "skeptic" : "smile"}
      />
    </Scene>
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
    <Scene
      year={2018}
      title="ЗВЁЗДЫ"
      issue="сентябрь 2018 · светская хроника"
      headline="ГВИНЕТ ПЭЛТРОУ И НЕФРИТОВОЕ ЯЙЦО"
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
    </Scene>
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
    <Scene
      year={2019}
      title="ТРЕНДЫ"
      issue="ноябрь 2019 · кремниевая долина"
      headline="ДЕТОКС ОТ УДОВОЛЬСТВИЙ"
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
    </Scene>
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
    <Scene
      year={2020}
      title="ДОМА"
      issue="апрель 2020 · самоизоляция"
      headline="ЧЕМ ЗАНЯТЬСЯ НА КАРАНТИНЕ"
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
    </Scene>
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
    <Scene
      year={2022}
      title="РАБОТА"
      issue="январь 2022 · ВОЗ · карьера"
      headline="ВЫГОРАНИЕ ПРИЗНАНО ОФИЦИАЛЬНО"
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
    </Scene>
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
    <Scene
      year={2024}
      title="ЛЕНТА"
      issue="2024 · тренды · видео"
      headline="ПЕРЕЗАГРУЗИ НЕРВНУЮ СИСТЕМУ"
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
    </Scene>
  );
};

/* ---------------------------------------------------------------- 2026 */

export const R2026: React.FC<Props> = ({ len, warp }) => {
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
          <Strip text="ВАГУСНЫЙ НЕРВ" at={f(0.36)} top={660} rot={-5} size={64} bg="#F2C230" />
          <Strip text="ДОФАМИНОВОЕ МЕНЮ" at={f(0.54)} top={1040} rot={4} size={60} bg="#E8B4B8" />
          <Strip text="РЕСУРС ЗА 21 ДЕНЬ" at={f(0.74)} top={1330} rot={-3} size={60} bg="#9ED9C2" />
        </>
      }
    >
      <Her x={540} pose={POSE.stand} outfit={{ top: "url(#lilac)", bottom: "url(#lilac)", shoe: "#F4EFE4" }} mood="tired" />
    </Scene>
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
    <AbsoluteFill style={{ background: PAPER }}>
      <Newsprint seed="final02" />
      <svg viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Cut d="M 50 180 L 1030 196 L 1040 1500 L 40 1486 Z" fill="url(#paperW)" edge={12} />
        <Drop at={f(0.5)} dy={500} dr={6} seed="fin2" cx={540} cy={1440}>
          <Girl x={540} foot={1450} scale={0.42} pose={POSE.raise} outfit={{ top: "url(#tee)", bottom: "url(#jeans)", shoe: "#F4EFE4" }} mood="wide" />
          <Shower frame={frame} cx={545} />
        </Drop>
      </svg>
      <Strip text="СООБЩЕСТВО" at={2} top={250} rot={-2} size={44} bg="#1A1A1A" fg={CREAM} />
      <Ransom lines={["«ХОЛОДНЫЙ", "ДУШ»"]} at={8} rate={1.5} size={100} seed="hd" style={{ top: 330, left: 0, right: 0 }} />
      <Strip text="РАЗБИРАЕМ ТРЕНДЫ WELLNESS:" at={f(0.12)} top={590} rot={-1.5} size={44} />
      <Strip text="ЧТО ПОДТВЕРЖДЕНО НАУКОЙ," at={f(0.26)} top={672} rot={1} size={44} bg="#F2C230" />
      <Strip text="А ЧТО — МАРКЕТИНГ" at={f(0.42)} top={754} rot={-1} size={44} bg="#E8B4B8" />
      <Strip text="ВСТУПАЙТЕ — ССЫЛКА В ПРОФИЛЕ" at={f(0.66)} top={848} rot={1.5} size={40} bg="#2B4C9B" fg={CREAM} />
    </AbsoluteFill>
  );
};
