import React, { useId } from "react";
import { C, Theme, sans } from "./theme";

// Art lives in a 920×500 box; each piece is a flat "paper cut-out" collage.
const W = 920;
const H = 500;

const useUid = () => useId().replace(/[^a-zA-Z0-9]/g, "");

type ArtProps = { t: Theme };

const Frame: React.FC<{
  children: (id: string) => React.ReactNode;
  dots?: { cx: number; cy: number; r: number; color: string };
}> = ({ children, dots }) => {
  const id = useUid();
  return (
    <svg
      viewBox={`0 0 ${W} ${H}`}
      width="100%"
      height="100%"
      preserveAspectRatio="xMidYMid meet"
      style={{ overflow: "visible" }}
    >
      <defs>
        <filter id={`${id}-cut`} x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="10" stdDeviation="10" floodColor="#2a0616" floodOpacity="0.28" />
        </filter>
        {dots ? (
          <>
            <pattern id={`${id}-dots`} width="16" height="16" patternUnits="userSpaceOnUse">
              <circle cx="8" cy="8" r="4" fill={dots.color} />
            </pattern>
            <radialGradient id={`${id}-fade`}>
              <stop offset="0" stopColor="#fff" stopOpacity="1" />
              <stop offset="0.7" stopColor="#fff" stopOpacity="0.6" />
              <stop offset="1" stopColor="#fff" stopOpacity="0" />
            </radialGradient>
            <mask id={`${id}-mask`}>
              <circle cx={dots.cx} cy={dots.cy} r={dots.r} fill={`url(#${id}-fade)`} />
            </mask>
          </>
        ) : null}
      </defs>
      {dots ? (
        <rect
          x={-200}
          y={-200}
          width={W + 400}
          height={H + 400}
          fill={`url(#${id}-dots)`}
          mask={`url(#${id}-mask)`}
        />
      ) : null}
      {children(id)}
    </svg>
  );
};

// Parallelogram "tape" bars from the reference.
const Bar: React.FC<{ x: number; y: number; w: number; h: number; color: string; filter?: string }> = ({
  x,
  y,
  w,
  h,
  color,
  filter,
}) => <rect x={x} y={y} width={w} height={h} fill={color} transform={`rotate(-38 ${x + w / 2} ${y + h / 2})`} filter={filter} />;

const ArrowUp: React.FC<{ points: [number, number][]; color: string; width: number; filter?: string }> = ({
  points,
  color,
  width,
  filter,
}) => {
  const [x1, y1] = points[points.length - 2];
  const [x2, y2] = points[points.length - 1];
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const head = width * 2.4;
  const p = (a: number, d: number) => `${x2 + Math.cos(a) * d},${y2 + Math.sin(a) * d}`;
  const tip = p(ang, head * 0.9);
  const l = p(ang + Math.PI / 2, head * 0.75);
  const r = p(ang - Math.PI / 2, head * 0.75);
  return (
    <g filter={filter}>
      <polyline
        points={points.map((q) => q.join(",")).join(" ")}
        fill="none"
        stroke={color}
        strokeWidth={width}
        strokeLinejoin="miter"
        strokeLinecap="butt"
      />
      <polygon points={`${tip} ${l} ${r}`} fill={color} />
    </g>
  );
};

// 01 — cover: market rising.
export const ArtRising: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 700, cy: 170, r: 260, color: t.dots }}>
    {(id) => (
      <>
        {[0, 1, 2, 3].map((i) => (
          <Bar key={i} x={120 + i * 185} y={400 - i * 28} w={120 + i * 22} h={44 + i * 6} color={C.berryLight} filter={`url(#${id}-cut)`} />
        ))}
        <ArrowUp
          points={[
            [40, 430],
            [190, 290],
            [280, 350],
            [420, 200],
            [510, 260],
            [660, 110],
            [740, 150],
          ]}
          color={C.cream}
          width={30}
          filter={`url(#${id}-cut)`}
        />
        {[
          [790, 330, -12],
          [720, 420, 8],
          [860, 440, -4],
        ].map(([x, y, r], i) => (
          <g key={i} transform={`translate(${x} ${y}) rotate(${r})`} filter={`url(#${id}-cut)`}>
            <rect x={-80} y={-40} width={160} height={80} rx={6} fill="#CFE3C4" />
            <rect x={-70} y={-30} width={140} height={60} rx={4} fill="none" stroke="#6F9A63" strokeWidth={3} />
            <circle cx={0} cy={0} r={20} fill="none" stroke="#6F9A63" strokeWidth={3} />
            <text x={0} y={9} textAnchor="middle" fontFamily={sans} fontWeight={800} fontSize={26} fill="#4E7A45">
              $
            </text>
          </g>
        ))}
      </>
    )}
  </Frame>
);

// 02 — forecast 2030: growing bar chart.
export const ArtForecast: React.FC<ArtProps> = ({ t }) => {
  const years = ["2026", "2027", "2028", "2029", "2030"];
  return (
    <Frame dots={{ cx: 160, cy: 120, r: 240, color: t.dots }}>
      {(id) => (
        <>
          {years.map((y, i) => {
            const h = 150 + i * 62;
            const x = 70 + i * 165;
            const last = i === years.length - 1;
            return (
              <g key={y}>
                <rect x={x} y={470 - h} width={120} height={h} fill={last ? C.berry : C.wine} opacity={last ? 1 : 0.18 + i * 0.12} filter={`url(#${id}-cut)`} />
                <text x={x + 60} y={500} textAnchor="middle" fontFamily={sans} fontWeight={700} fontSize={26} fill={C.wine} opacity={last ? 1 : 0.6}>
                  {y}
                </text>
              </g>
            );
          })}
          <ArrowUp
            points={[
              [40, 280],
              [230, 230],
              [400, 170],
              [560, 110],
              [720, 40],
            ]}
            color={C.wine}
            width={22}
            filter={`url(#${id}-cut)`}
          />
          <g transform="translate(830 40) rotate(8)" filter={`url(#${id}-cut)`}>
            <rect x={-70} y={-30} width={140} height={60} rx={30} fill={C.white} />
            <text x={0} y={11} textAnchor="middle" fontFamily={sans} fontWeight={800} fontSize={30} fill={C.berry}>
              +10%
            </text>
          </g>
        </>
      )}
    </Frame>
  );
};

// 03 — measuring tape.
const Tape: React.FC<{ x: number; y: number; len: number; rot: number; start: number; filter?: string }> = ({
  x,
  y,
  len,
  rot,
  start,
  filter,
}) => {
  const hgt = 74;
  const step = 12;
  const ticks = Math.floor(len / step);
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot})`} filter={filter}>
      <rect x={0} y={0} width={len} height={hgt} fill={C.tape} />
      {Array.from({ length: ticks }).map((_, i) => {
        const big = i % 5 === 0;
        return <line key={i} x1={i * step + 6} x2={i * step + 6} y1={0} y2={big ? 26 : 14} stroke={C.ink} strokeWidth={big ? 3 : 2} />;
      })}
      {Array.from({ length: Math.floor(ticks / 5) }).map((_, i) => (
        <text key={i} x={i * 5 * step + 6} y={58} textAnchor="middle" fontFamily={sans} fontWeight={700} fontSize={20} fill={C.ink}>
          {start + i}
        </text>
      ))}
    </g>
  );
};

export const ArtTape: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 460, cy: 250, r: 300, color: t.dots }}>
    {(id) => (
      <>
        <circle cx={470} cy={250} r={190} fill={C.berry} filter={`url(#${id}-cut)`} />
        <Tape x={-40} y={330} len={1000} rot={-14} start={52} filter={`url(#${id}-cut)`} />
        <Tape x={200} y={-10} len={620} rot={32} start={81} filter={`url(#${id}-cut)`} />
      </>
    )}
  </Frame>
);

// 04 — calendar full of crossed-out days.
export const ArtCalendar: React.FC<ArtProps> = ({ t }) => {
  const cell = 64;
  const crossed = new Set([2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 16, 17, 18, 19, 20, 23, 24, 25, 26]);
  return (
    <Frame dots={{ cx: 760, cy: 360, r: 240, color: t.dots }}>
      {(id) => (
        <>
          <circle cx={700} cy={210} r={170} fill={C.berry} filter={`url(#${id}-cut)`} />
          <g transform="translate(150 30) rotate(-5)" filter={`url(#${id}-cut)`}>
            <rect x={0} y={0} width={cell * 7 + 40} height={cell * 5 + 110} fill={C.white} />
            <rect x={0} y={0} width={cell * 7 + 40} height={62} fill={C.wine} />
            {Array.from({ length: 9 }).map((_, i) => (
              <rect key={i} x={40 + i * 50} y={-16} width={12} height={34} rx={6} fill="#9a8f95" />
            ))}
            <text x={20} y={44} fontFamily={sans} fontWeight={800} fontSize={28} fill={C.cream} letterSpacing={4}>
              ДИЕТА
            </text>
            {Array.from({ length: 35 }).map((_, i) => {
              const cx = 20 + (i % 7) * cell + cell / 2;
              const cy = 88 + Math.floor(i / 7) * cell + cell / 2;
              const n = i - 1;
              if (n < 1 || n > 30) return null;
              return (
                <g key={i}>
                  <text x={cx} y={cy + 9} textAnchor="middle" fontFamily={sans} fontWeight={600} fontSize={24} fill={C.ink} opacity={0.7}>
                    {n}
                  </text>
                  {crossed.has(n) ? (
                    <g stroke={C.berry} strokeWidth={6} strokeLinecap="round">
                      <line x1={cx - 20} y1={cy - 18} x2={cx + 21} y2={cy + 19} />
                      <line x1={cx + 19} y1={cy - 20} x2={cx - 18} y2={cy + 20} />
                    </g>
                  ) : null}
                </g>
              );
            })}
          </g>
        </>
      )}
    </Frame>
  );
};

// 05 — girls vs boys.
export const ArtCompare: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 780, cy: 120, r: 220, color: t.dots }}>
    {(id) => (
      <>
        {[
          { label: "девочки", w: 800, color: C.berryLight, y: 120 },
          { label: "мальчики — вдвое меньше", w: 400, color: C.cream, y: 300 },
        ].map((b) => (
          <g key={b.label}>
            <text x={40} y={b.y - 24} fontFamily={sans} fontWeight={700} fontSize={44} fill={C.cream}>
              {b.label}
            </text>
            <rect x={40} y={b.y} width={b.w} height={110} fill={b.color} filter={`url(#${id}-cut)`} />
          </g>
        ))}
      </>
    )}
  </Frame>
);

// 06 — fine stamp over a phone.
export const ArtFine: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 250, cy: 260, r: 250, color: t.dots }}>
    {(id) => (
      <>
        <g transform="translate(250 20) rotate(-8)" filter={`url(#${id}-cut)`}>
          <rect x={0} y={0} width={240} height={470} rx={40} fill={C.ink} />
          <rect x={14} y={14} width={212} height={442} rx={28} fill={C.white} />
          <rect x={90} y={26} width={60} height={12} rx={6} fill={C.ink} />
          <circle cx={120} cy={170} r={70} fill={C.pink} />
          <circle cx={120} cy={170} r={40} fill="none" stroke={C.wine} strokeWidth={8} />
          <line x1={120} y1={170} x2={144} y2={146} stroke={C.berry} strokeWidth={8} strokeLinecap="round" />
          <rect x={50} y={280} width={140} height={18} rx={9} fill={C.pink} />
          <rect x={70} y={314} width={100} height={18} rx={9} fill={C.pink} />
          <g transform="translate(60 360)">
            <rect x={0} y={0} width={120} height={60} rx={30} fill={C.berry} />
            <text x={60} y={42} textAnchor="middle" fontFamily={sans} fontWeight={900} fontSize={34} fill={C.white}>
              8+
            </text>
          </g>
        </g>
        <g transform="translate(610 250) rotate(-16)" opacity={0.95}>
          <rect x={-190} y={-80} width={380} height={160} rx={14} fill="none" stroke={C.berry} strokeWidth={10} />
          <rect x={-172} y={-62} width={344} height={124} rx={8} fill="none" stroke={C.berry} strokeWidth={4} />
          <text x={0} y={10} textAnchor="middle" fontFamily={sans} fontWeight={900} fontSize={66} fill={C.berry} letterSpacing={6}>
            ШТРАФ
          </text>
          <text x={0} y={50} textAnchor="middle" fontFamily={sans} fontWeight={800} fontSize={24} fill={C.berry} letterSpacing={8}>
            FTC · 2022
          </text>
        </g>
      </>
    )}
  </Frame>
);

// 07 — 1 vs 18.
export const ArtRisk: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 180, cy: 380, r: 220, color: t.dots }}>
    {(id) => (
      <>
        <g>
          <circle cx={130} cy={230} r={36} fill={C.cream} filter={`url(#${id}-cut)`} />
          <text x={130} y={330} textAnchor="middle" fontFamily={sans} fontWeight={700} fontSize={40} fill={C.cream}>
            без диет
          </text>
        </g>
        <line x1={270} y1={80} x2={270} y2={420} stroke={C.cream} strokeOpacity={0.3} strokeWidth={3} strokeDasharray="8 10" />
        {Array.from({ length: 18 }).map((_, i) => (
          <circle key={i} cx={370 + (i % 6) * 92} cy={110 + Math.floor(i / 6) * 92} r={36} fill={C.berryLight} filter={`url(#${id}-cut)`} />
        ))}
        <text x={600} y={440} textAnchor="middle" fontFamily={sans} fontWeight={700} fontSize={40} fill={C.cream}>
          жёсткие ограничения
        </text>
      </>
    )}
  </Frame>
);

// 08 — 91 of 100.
export const ArtHundred: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 800, cy: 400, r: 200, color: t.dots }}>
    {(id) => (
      <g filter={`url(#${id}-cut)`}>
        {Array.from({ length: 100 }).map((_, i) => {
          const on = i < 91;
          const cx = 250 + (i % 10) * 46;
          const cy = 40 + Math.floor(i / 10) * 46;
          return on ? (
            <circle key={i} cx={cx} cy={cy} r={18} fill={C.wine} />
          ) : (
            <circle key={i} cx={cx} cy={cy} r={16} fill="none" stroke={C.wine} strokeWidth={4} />
          );
        })}
      </g>
    )}
  </Frame>
);

// 09 — weight yo-yo that keeps charging you.
export const ArtYoyo: React.FC<ArtProps> = ({ t }) => {
  const pts: [number, number][] = [
    [30, 110],
    [170, 360],
    [300, 130],
    [440, 380],
    [570, 110],
    [710, 370],
    [860, 90],
  ];
  const d = pts
    .map(([x, y], i) => {
      if (i === 0) return `M${x},${y}`;
      const [px, py] = pts[i - 1];
      const mx = (px + x) / 2;
      return `C${mx},${py} ${mx},${y} ${x},${y}`;
    })
    .join(" ");
  return (
    <Frame dots={{ cx: 460, cy: 250, r: 330, color: t.dots }}>
      {(id) => (
        <>
          <path d={d} fill="none" stroke={C.wine} strokeWidth={22} strokeLinecap="round" filter={`url(#${id}-cut)`} />
          {pts
            .filter((_, i) => i % 2 === 1)
            .map(([x, y], i) => (
              <g key={i} transform={`translate(${x} ${y + 60})`} filter={`url(#${id}-cut)`}>
                <circle r={42} fill={C.berry} />
                <text y={16} textAnchor="middle" fontFamily={sans} fontWeight={900} fontSize={46} fill={C.white}>
                  $
                </text>
              </g>
            ))}
        </>
      )}
    </Frame>
  );
};

// 10 — final: soft, calm shapes.
export const ArtFinal: React.FC<ArtProps> = ({ t }) => (
  <Frame dots={{ cx: 700, cy: 220, r: 280, color: t.dots }}>
    {(id) => (
      <>
        <circle cx={560} cy={260} r={200} fill={C.pink} filter={`url(#${id}-cut)`} />
        <circle cx={560} cy={260} r={150} fill="none" stroke={C.wine} strokeWidth={4} opacity={0.35} />
        <path
          d="M560 350 C 470 290, 450 210, 510 190 C 540 180, 555 200, 560 215 C 565 200, 580 180, 610 190 C 670 210, 650 290, 560 350 Z"
          fill={C.berry}
        />
        <Bar x={170} y={330} w={170} h={50} color={C.berryLight} filter={`url(#${id}-cut)`} />
        <Bar x={800} y={120} w={120} h={40} color={C.cream} filter={`url(#${id}-cut)`} />
      </>
    )}
  </Frame>
);
