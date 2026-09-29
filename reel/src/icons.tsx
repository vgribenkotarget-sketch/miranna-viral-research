import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, mont } from "./theme";

/* Chunky flat-stroke glyphs on a 100×100 grid, drawn to match the heavy
 * outline language of the cutouts. Every one animates off useCurrentFrame. */

type GlyphProps = { color: string; frame: number };

const S = {
  fill: "none",
  strokeWidth: 9,
  strokeLinecap: "round" as const,
  strokeLinejoin: "round" as const,
};

const Dumbbell: React.FC<GlyphProps> = ({ color, frame }) => {
  const lift = Math.sin(frame / 7) * 4;
  return (
    <g stroke={color} {...S} transform={`translate(0 ${lift})`}>
      <line x1="20" y1="50" x2="80" y2="50" />
      <rect x="10" y="33" width="14" height="34" rx="5" />
      <rect x="76" y="33" width="14" height="34" rx="5" />
      <line x1="6" y1="42" x2="6" y2="58" />
      <line x1="94" y1="42" x2="94" y2="58" />
    </g>
  );
};

const Barbell: React.FC<GlyphProps> = ({ color, frame }) => {
  const lift = Math.sin(frame / 8) * 5;
  return (
    <g stroke={color} {...S} transform={`translate(0 ${lift})`}>
      <line x1="10" y1="50" x2="90" y2="50" />
      <rect x="20" y="32" width="11" height="36" rx="4" />
      <rect x="33" y="40" width="8" height="20" rx="3" />
      <rect x="59" y="40" width="8" height="20" rx="3" />
      <rect x="69" y="32" width="11" height="36" rx="4" />
    </g>
  );
};

const TRACE = "8,52 28,52 36,30 48,74 60,44 70,52 92,52";

const Heartbeat: React.FC<GlyphProps> = ({ color, frame }) => {
  const sweep = interpolate(frame % 40, [0, 40], [-40, 140]);
  return (
    <g {...S}>
      <polyline points={TRACE} stroke={color} opacity={0.35} />
      <polyline
        points={TRACE}
        stroke={color}
        strokeDasharray="34 300"
        strokeDashoffset={-sweep}
      />
    </g>
  );
};

const Clock: React.FC<GlyphProps> = ({ color, frame }) => (
  <g stroke={color} {...S}>
    <circle cx="50" cy="52" r="34" />
    <line x1="50" y1="52" x2="64" y2="44" strokeWidth={12} />
    <line
      x1="50"
      y1="52"
      x2={50 + 22 * Math.cos((frame * 9 - 90) * (Math.PI / 180))}
      y2={52 + 22 * Math.sin((frame * 9 - 90) * (Math.PI / 180))}
    />
  </g>
);

const Moon: React.FC<GlyphProps> = ({ color, frame }) => {
  const z = (i: number) => interpolate((frame + i * 12) % 36, [0, 36], [0, -22]);
  const zo = (i: number) => interpolate((frame + i * 12) % 36, [0, 20, 36], [0, 1, 0]);
  return (
    <g stroke={color} {...S}>
      <path d="M64 20 A34 34 0 1 0 82 62 A26 26 0 0 1 64 20 Z" />
      {[0, 1].map((i) => (
        <text
          key={i}
          x={78 + i * 8}
          y={34 + z(i)}
          fill={color}
          stroke="none"
          fontSize={20 - i * 4}
          fontFamily={mont}
          fontWeight={900}
          opacity={zo(i)}
        >
          z
        </text>
      ))}
    </g>
  );
};

const Glove: React.FC<GlyphProps> = ({ color, frame }) => {
  const jab = Math.sin(frame / 5) * 6;
  return (
    <g stroke={color} {...S} transform={`translate(${jab} 0)`}>
      <path d="M26 38 Q26 18 48 18 Q74 18 74 40 L74 60 Q74 76 56 76 L42 76 Q26 76 26 60 Z" />
      <path d="M26 46 Q14 46 14 56 Q14 66 26 64" />
      <line x1="30" y1="62" x2="70" y2="62" />
    </g>
  );
};

const Pilates: React.FC<GlyphProps> = ({ color, frame }) => {
  const reach = Math.sin(frame / 8) * 7;
  return (
    <g stroke={color} {...S}>
      <circle cx="34" cy="30" r="9" />
      <path d={`M34 39 L44 58 L${68 + reach} ${52 - reach}`} />
      <path d="M44 58 L30 78 L58 78" />
      <line x1="10" y1="86" x2="90" y2="86" />
    </g>
  );
};

const Fish: React.FC<GlyphProps> = ({ color, frame }) => {
  const swim = Math.sin(frame / 6) * 5;
  return (
    <g stroke={color} {...S}>
      <path d="M14 52 Q40 24 68 52 Q40 80 14 52 Z" />
      <path d={`M68 52 L88 ${40 + swim} L88 ${64 - swim} Z`} />
      <circle cx="30" cy="46" r="4" fill={color} />
    </g>
  );
};

const Drumstick: React.FC<GlyphProps> = ({ color, frame }) => {
  const tilt = Math.sin(frame / 9) * 6;
  return (
    <g transform={`rotate(${tilt} 50 52)`}>
      <ellipse cx="40" cy="37" rx="27" ry="22" transform="rotate(-30 40 37)" fill={color} />
      <line x1="54" y1="52" x2="74" y2="70" stroke={color} strokeWidth={15} strokeLinecap="round" />
      <circle cx="80" cy="70" r="11" fill={color} />
      <circle cx="70" cy="82" r="11" fill={color} />
    </g>
  );
};

const Drop: React.FC<GlyphProps> = ({ color, frame }) => {
  const bob = Math.sin(frame / 7) * 4;
  return (
    <g stroke={color} {...S} transform={`translate(0 ${bob})`}>
      <path d="M50 14 Q76 46 76 60 A26 26 0 0 1 24 60 Q24 46 50 14 Z" />
      <path d="M38 62 A12 12 0 0 0 50 74" />
    </g>
  );
};

const Cup: React.FC<GlyphProps> = ({ color, frame }) => {
  const steam = interpolate(frame % 30, [0, 30], [0, -10]);
  return (
    <g stroke={color} {...S}>
      <path d="M22 42 L26 76 Q28 86 40 86 L58 86 Q70 86 72 76 L76 42 Z" />
      <path d="M76 50 Q90 50 90 60 Q90 70 74 70" />
      <path d={`M40 ${32 + steam} q6 -8 0 -14`} opacity={0.85} />
      <path d={`M56 ${32 + steam} q6 -8 0 -14`} opacity={0.85} />
    </g>
  );
};

const WineGlass: React.FC<GlyphProps> = ({ color }) => (
  <g stroke={color} {...S}>
    <path d="M30 16 L70 16 L64 46 Q60 58 50 58 Q40 58 36 46 Z" />
    <line x1="50" y1="58" x2="50" y2="80" />
    <line x1="34" y1="84" x2="66" y2="84" />
  </g>
);

const Breath: React.FC<GlyphProps> = ({ color, frame }) => {
  const r = interpolate(Math.sin(frame / 12), [-1, 1], [20, 33]);
  return (
    <g stroke={color} {...S}>
      <circle cx="50" cy="52" r={r} />
      <circle cx="50" cy="52" r={r + 12} opacity={0.45} />
    </g>
  );
};

const HeartHands: React.FC<GlyphProps> = ({ color, frame }) => {
  const beat = interpolate(Math.sin(frame / 6), [-1, 1], [0.94, 1.06]);
  return (
    <g stroke={color} {...S} transform={`translate(50 52) scale(${beat}) translate(-50 -52)`}>
      <path d="M50 78 L26 54 A16 16 0 0 1 50 32 A16 16 0 0 1 74 54 Z" />
    </g>
  );
};


/* ---- Reel: Helen Mirren's XBX plan -------------------------------- */

const swing = (frame: number, period: number) => (Math.sin(frame / period) + 1) / 2;

const Stretch: React.FC<GlyphProps> = ({ color, frame }) => {
  const t = swing(frame, 8);
  const hx = 60 + t * 6;
  const hy = 66 + t * 8;
  return (
    <g stroke={color} {...S}>
      <line x1="38" y1="52" x2="38" y2="88" />
      <line x1="38" y1="52" x2={hx} y2={hy} />
      <circle cx={hx + 6} cy={hy + 6} r="7" />
      <line x1={hx - 6} y1={hy - 4} x2="44" y2="88" />
    </g>
  );
};

const SitUp: React.FC<GlyphProps> = ({ color, frame }) => {
  const t = swing(frame, 7);
  const a = (-10 - t * 55) * (Math.PI / 180);
  const sx = 40 - Math.cos(a) * 30;
  const sy = 80 + Math.sin(a) * 30;
  return (
    <g stroke={color} {...S}>
      <line x1="8" y1="88" x2="92" y2="88" opacity={0.5} />
      <polyline points="40,80 62,60 80,82" />
      <line x1="40" y1="80" x2={sx} y2={sy} />
      <circle cx={sx - 6} cy={sy - 4} r="7" />
    </g>
  );
};

const PushUp: React.FC<GlyphProps> = ({ color, frame }) => {
  const d = swing(frame, 6) * 12;
  return (
    <g stroke={color} {...S}>
      <line x1="8" y1="86" x2="92" y2="86" opacity={0.5} />
      <line x1="86" y1="80" x2="32" y2={58 + d} />
      <circle cx="22" cy={54 + d} r="7" />
      <polyline points={`32,${58 + d} ${30 - d * 0.3},${70 + d * 0.4} 32,80`} />
    </g>
  );
};

const LegRaise: React.FC<GlyphProps> = ({ color, frame }) => {
  const a = (8 + swing(frame, 7) * 62) * (Math.PI / 180);
  return (
    <g stroke={color} {...S}>
      <line x1="8" y1="86" x2="92" y2="86" opacity={0.5} />
      <circle cx="16" cy="72" r="7" />
      <line x1="24" y1="76" x2="58" y2="78" />
      <line x1="58" y1="78" x2={58 + Math.cos(a) * 34} y2={78 - Math.sin(a) * 34} />
    </g>
  );
};

const Run: React.FC<GlyphProps> = ({ color, frame }) => {
  const k = Math.floor(frame / 5) % 2;
  return (
    <g stroke={color} {...S}>
      <circle cx="56" cy="18" r="8" />
      <line x1="52" y1="30" x2="46" y2="58" />
      {k ? (
        <>
          <polyline points="46,58 62,70 58,88" />
          <polyline points="46,58 34,72 20,72" />
          <polyline points="50,36 66,46 74,38" />
          <polyline points="50,36 36,44 30,56" />
        </>
      ) : (
        <>
          <polyline points="46,58 40,74 50,88" />
          <polyline points="46,58 58,70 72,66" />
          <polyline points="50,36 38,46 34,38" />
          <polyline points="50,36 62,46 66,58" />
        </>
      )}
    </g>
  );
};

const Stairs: React.FC<GlyphProps> = ({ color, frame }) => {
  const step = Math.floor(frame / 8) % 4;
  return (
    <g stroke={color} {...S}>
      <polyline points="10,88 10,70 30,70 30,52 50,52 50,34 70,34 70,16 90,16" />
      <circle cx={20 + step * 20} cy={60 - step * 18} r="6" fill={color} />
    </g>
  );
};

const Stopwatch: React.FC<GlyphProps> = ({ color, frame }) => {
  const a = (frame * 6) % 360;
  return (
    <g stroke={color} {...S}>
      <circle cx="50" cy="56" r="32" />
      <line x1="44" y1="14" x2="56" y2="14" />
      <line x1="50" y1="14" x2="50" y2="24" />
      <line x1="50" y1="56" x2="50" y2="34" transform={`rotate(${a} 50 56)`} />
    </g>
  );
};

const Calendar: React.FC<GlyphProps> = ({ color }) => (
  <g stroke={color} {...S}>
    <rect x="14" y="22" width="72" height="64" rx="8" />
    <line x1="14" y1="40" x2="86" y2="40" />
    <line x1="32" y1="12" x2="32" y2="28" />
    <line x1="68" y1="12" x2="68" y2="28" />
    <circle cx="34" cy="58" r="3" fill={color} />
    <circle cx="50" cy="58" r="3" fill={color} />
    <circle cx="66" cy="58" r="3" fill={color} />
    <circle cx="34" cy="72" r="3" fill={color} />
  </g>
);

const Plane: React.FC<GlyphProps> = ({ color, frame }) => {
  const y = Math.sin(frame / 9) * 3;
  return (
    <g stroke={color} {...S} transform={`translate(0 ${y})`}>
      <path d="M50 10 L56 38 L90 56 L90 64 L56 54 L54 78 L66 88 L34 88 L46 78 L44 54 L10 64 L10 56 L44 38 Z" />
    </g>
  );
};

const Mat: React.FC<GlyphProps> = ({ color }) => (
  <g stroke={color} {...S}>
    <path d="M10 70 L70 70 L90 50 L30 50 Z" />
    <path d="M10 70 L10 78 L70 78 L70 70" />
    <path d="M70 78 L90 58 L90 50" />
  </g>
);

const GLYPHS = {
  dumbbell: Dumbbell,
  barbell: Barbell,
  heartbeat: Heartbeat,
  clock: Clock,
  moon: Moon,
  glove: Glove,
  pilates: Pilates,
  fish: Fish,
  drumstick: Drumstick,
  drop: Drop,
  cup: Cup,
  wine: WineGlass,
  breath: Breath,
  heart: HeartHands,
  stretch: Stretch,
  situp: SitUp,
  pushup: PushUp,
  legraise: LegRaise,
  run: Run,
  stairs: Stairs,
  stopwatch: Stopwatch,
  calendar: Calendar,
  plane: Plane,
  mat: Mat,
} as const;

export type IconName = keyof typeof GLYPHS;

/** One glyph on a thick-bordered badge, springing in and optionally struck out. */
export const Icon: React.FC<{
  name: IconName;
  size: number;
  bg?: string;
  color?: string;
  delay?: number;
  rotate?: number;
  crossed?: boolean;
  label?: string;
}> = ({
  name,
  size,
  bg = C.lime,
  color = C.ink,
  delay = 0,
  rotate = 0,
  crossed = false,
  label,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - delay;
  const s = spring({ frame: local, fps, config: { damping: 11, mass: 0.6 } });
  const Glyph = GLYPHS[name];
  const crossLen = interpolate(local, [4, 14], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 14,
        width: size,
        transform: `scale(${interpolate(s, [0, 1], [0.3, 1])}) rotate(${rotate}deg)`,
        opacity: s > 0.02 ? 1 : 0,
      }}
    >
      <div
        style={{
          width: size,
          height: size,
          borderRadius: size * 0.28,
          background: bg,
          border: `${Math.round(size * 0.055)}px solid ${C.ink}`,
          boxShadow: `0 ${size * 0.06}px 0 ${C.ink}`,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <svg viewBox="0 0 100 100" width={size * 0.7} height={size * 0.7}>
          <Glyph color={color} frame={frame} />
          {crossed ? (
            <line
              x1="14"
              y1="86"
              x2={14 + crossLen * 0.72}
              y2={86 - crossLen * 0.72}
              stroke={C.magenta}
              strokeWidth={13}
              strokeLinecap="round"
            />
          ) : null}
        </svg>
      </div>
      {label ? (
        <div
          style={{
            fontFamily: mont,
            fontWeight: 900,
            fontSize: Math.round(size * 0.155),
            letterSpacing: "0.06em",
            color: C.white,
            textTransform: "uppercase",
            WebkitTextStroke: `5px ${C.ink}`,
            paintOrder: "stroke fill",
            textAlign: "center",
            lineHeight: 1.1,
          }}
        >
          {label}
        </div>
      ) : null}
    </div>
  );
};

/** A row of badges popping in one after another. */
export const IconRow: React.FC<{
  items: { name: IconName; label?: string; bg?: string; crossed?: boolean }[];
  size?: number;
  gap?: number;
  stagger?: number;
  startDelay?: number;
  maxWidth?: number;
}> = ({ items, size = 210, gap = 42, stagger = 7, startDelay = 0, maxWidth }) => (
  <div
    style={{
      display: "flex",
      flexWrap: "wrap",
      justifyContent: "center",
      alignItems: "flex-start",
      gap,
      padding: "0 70px",
      maxWidth,
      margin: "0 auto",
    }}
  >
    {items.map((it, i) => (
      <Icon
        key={it.name + i}
        name={it.name}
        size={size}
        bg={it.bg ?? (i % 2 === 0 ? C.lime : C.cyan)}
        crossed={it.crossed}
        label={it.label}
        delay={startDelay + i * stagger}
        rotate={i % 2 === 0 ? -4 : 4}
      />
    ))}
  </div>
);
