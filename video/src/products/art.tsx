import React from "react";

// Vector stand-ins for the product photos. Each one draws inside its own
// viewBox and stretches to whatever box the sticker gives it, so swapping a
// piece of art for a real cut-out PNG is a one-line change in catalog.ts.

type ArtProps = { readonly id: string };

const Svg: React.FC<{
  readonly viewBox: string;
  readonly children: React.ReactNode;
}> = ({ viewBox, children }) => (
  <svg
    viewBox={viewBox}
    width="100%"
    height="100%"
    style={{ display: "block", overflow: "visible" }}
  >
    {children}
  </svg>
);

export const FatBurnerJar: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 240 300">
    <defs>
      <linearGradient id={`${id}-body`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#2A2A31" />
        <stop offset="0.28" stopColor="#4A4A55" />
        <stop offset="0.62" stopColor="#25252C" />
        <stop offset="1" stopColor="#141419" />
      </linearGradient>
      <linearGradient id={`${id}-cap`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#D8D3CD" />
        <stop offset="0.3" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#C4BEB8" />
      </linearGradient>
      <linearGradient id={`${id}-label`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E8452B" />
        <stop offset="0.35" stopColor="#FF7A3D" />
        <stop offset="1" stopColor="#C8321C" />
      </linearGradient>
    </defs>
    <rect x="46" y="18" width="148" height="44" rx="14" fill={`url(#${id}-cap)`} />
    <rect x="46" y="48" width="148" height="12" rx="6" fill="#A9A29B" opacity="0.5" />
    <rect x="38" y="56" width="164" height="226" rx="26" fill={`url(#${id}-body)`} />
    <rect x="38" y="112" width="164" height="112" fill={`url(#${id}-label)`} />
    <path d="M120 130c16 16 24 27 24 40a24 24 0 0 1-48 0c0-9 5-17 12-24 2 8 6 12 9 13-2-11-1-20 3-29z" fill="#FFF3E2" />
    <rect x="62" y="196" width="116" height="9" rx="4.5" fill="#FFFFFF" opacity="0.85" />
    <rect x="80" y="211" width="80" height="7" rx="3.5" fill="#FFFFFF" opacity="0.55" />
    <rect x="52" y="70" width="18" height="198" rx="9" fill="#FFFFFF" opacity="0.14" />
  </Svg>
);

export const MetabolismBottle: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 190 330">
    <defs>
      <linearGradient id={`${id}-glass`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#7BD9B4" />
        <stop offset="0.3" stopColor="#C8F5DF" />
        <stop offset="0.68" stopColor="#5FC79E" />
        <stop offset="1" stopColor="#36916F" />
      </linearGradient>
      <linearGradient id={`${id}-cap2`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#1D3A33" />
        <stop offset="0.35" stopColor="#3E6B5C" />
        <stop offset="1" stopColor="#16302A" />
      </linearGradient>
    </defs>
    <rect x="66" y="10" width="58" height="40" rx="10" fill={`url(#${id}-cap2)`} />
    <rect x="72" y="46" width="46" height="26" rx="8" fill="#2B5248" />
    <path
      d="M62 70h66c14 0 24 12 24 27v196c0 16-11 27-26 27H64c-15 0-26-11-26-27V97c0-15 10-27 24-27z"
      fill={`url(#${id}-glass)`}
    />
    <rect x="38" y="150" width="114" height="104" fill="#FFFFFF" opacity="0.93" />
    <rect x="56" y="172" width="78" height="10" rx="5" fill="#1D3A33" />
    <rect x="66" y="192" width="58" height="8" rx="4" fill="#4E8C76" />
    <path d="M77 214l12 14 24-26" stroke="#E8452B" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" fill="none" />
    <rect x="54" y="88" width="14" height="150" rx="7" fill="#FFFFFF" opacity="0.4" />
  </Svg>
);

export const InfraredLamp: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 230 430">
    <defs>
      <radialGradient id={`${id}-glow`} cx="0.5" cy="0.45" r="0.6">
        <stop offset="0" stopColor="#FFD9C2" />
        <stop offset="0.45" stopColor="#FF6B3D" />
        <stop offset="1" stopColor="#B3210E" />
      </radialGradient>
      <linearGradient id={`${id}-pole`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#9BA0A6" />
        <stop offset="0.35" stopColor="#E4E7EA" />
        <stop offset="1" stopColor="#7C8187" />
      </linearGradient>
    </defs>
    <rect x="104" y="150" width="22" height="212" rx="11" fill={`url(#${id}-pole)`} />
    <path d="M45 382h140" stroke="#5C6167" strokeWidth="16" strokeLinecap="round" />
    <path d="M115 356l-58 30M115 356l58 30" stroke="#6E7379" strokeWidth="14" strokeLinecap="round" />
    <rect x="18" y="14" width="194" height="166" rx="30" fill="#3A3F45" />
    <rect x="30" y="26" width="170" height="142" rx="22" fill={`url(#${id}-glow)`} />
    {[0, 1, 2].map((row) =>
      [0, 1, 2, 3].map((col) => (
        <circle
          key={`${row}-${col}`}
          cx={58 + col * 38}
          cy={58 + row * 38}
          r="11"
          fill="#FFEBDD"
          opacity="0.72"
        />
      )),
    )}
    <rect x="86" y="180" width="58" height="18" rx="9" fill="#4A4F55" />
  </Svg>
);

export const JumpRope: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 320 250">
    <defs>
      <linearGradient id={`${id}-grip`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#F05B72" />
        <stop offset="0.4" stopColor="#D1344E" />
        <stop offset="1" stopColor="#95132A" />
      </linearGradient>
    </defs>
    {/* coiled cord: three loops, each nudged so the coil reads as rope */}
    <g fill="none" strokeLinecap="round">
      <ellipse cx="168" cy="96" rx="104" ry="80" stroke="#2F3237" strokeWidth="15" />
      <ellipse cx="160" cy="108" rx="94" ry="70" stroke="#41454C" strokeWidth="13" />
      <ellipse cx="174" cy="112" rx="84" ry="62" stroke="#2F3237" strokeWidth="12" />
      <path d="M96 150c-14 22-20 44-18 66" stroke="#2F3237" strokeWidth="14" />
      <path d="M126 162c-8 20-11 38-10 56" stroke="#41454C" strokeWidth="13" />
    </g>
    <g transform="rotate(-14 84 206)">
      <rect x="60" y="182" width="42" height="62" rx="21" fill={`url(#${id}-grip)`} />
      <rect x="70" y="194" width="10" height="36" rx="5" fill="#FFFFFF" opacity="0.32" />
    </g>
    <g transform="rotate(9 128 214)">
      <rect x="106" y="192" width="42" height="62" rx="21" fill={`url(#${id}-grip)`} />
      <rect x="116" y="204" width="10" height="36" rx="5" fill="#FFFFFF" opacity="0.32" />
    </g>
  </Svg>
);

export const ProteinBars: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 320 230">
    <defs>
      <linearGradient id={`${id}-wrap-a`} x1="0" y1="0" x2="1" y2="0.4">
        <stop offset="0" stopColor="#4E3B2C" />
        <stop offset="0.4" stopColor="#7A5B41" />
        <stop offset="1" stopColor="#3B2C21" />
      </linearGradient>
      <linearGradient id={`${id}-wrap-b`} x1="0" y1="0" x2="1" y2="0.4">
        <stop offset="0" stopColor="#8FBF6B" />
        <stop offset="0.4" stopColor="#B9E094" />
        <stop offset="1" stopColor="#6C9A4C" />
      </linearGradient>
    </defs>
    <g transform="rotate(-8 160 160)">
      <rect x="28" y="126" width="266" height="70" rx="12" fill={`url(#${id}-wrap-b)`} />
      <rect x="28" y="152" width="266" height="16" fill="#FFFFFF" opacity="0.55" />
      <rect x="96" y="141" width="130" height="12" rx="6" fill="#2F4A1E" opacity="0.65" />
    </g>
    <g transform="rotate(5 160 96)">
      <rect x="18" y="58" width="284" height="78" rx="13" fill={`url(#${id}-wrap-a)`} />
      <rect x="18" y="88" width="284" height="18" fill="#F6E6CE" opacity="0.92" />
      <rect x="92" y="70" width="142" height="13" rx="6.5" fill="#F6E6CE" opacity="0.8" />
      <rect x="120" y="112" width="86" height="11" rx="5.5" fill="#F6E6CE" opacity="0.5" />
      <path d="M18 71v52M302 71v52" stroke="#20160F" strokeWidth="4" opacity="0.35" />
    </g>
  </Svg>
);

export const DetoxTea: React.FC<ArtProps> = ({ id }) => (
  <Svg viewBox="0 0 250 300">
    <defs>
      <linearGradient id={`${id}-box`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#D8B25C" />
        <stop offset="0.3" stopColor="#F3DCA0" />
        <stop offset="0.72" stopColor="#CFA64E" />
        <stop offset="1" stopColor="#9C762F" />
      </linearGradient>
    </defs>
    <path d="M40 48h170l-14 28H54z" fill="#A9822F" />
    <rect x="40" y="70" width="170" height="204" rx="14" fill={`url(#${id}-box)`} />
    <rect x="40" y="70" width="34" height="204" fill="#FFFFFF" opacity="0.2" />
    <rect x="66" y="112" width="118" height="92" rx="10" fill="#2F5B3C" />
    <path
      d="M125 128c26 6 40 24 38 48-24 4-42-8-46-28-12 8-16 20-12 32l-10 3c-6-20 2-40 20-50-10-2-20 0-28 6l-2-11c12-6 26-7 40-0z"
      fill="#CFEBD3"
    />
    <rect x="72" y="222" width="106" height="11" rx="5.5" fill="#6B4F17" opacity="0.6" />
    <rect x="92" y="243" width="66" height="9" rx="4.5" fill="#6B4F17" opacity="0.4" />
  </Svg>
);

export const ART: Record<string, React.FC<ArtProps>> = {
  fatBurner: FatBurnerJar,
  metabolism: MetabolismBottle,
  lamp: InfraredLamp,
  rope: JumpRope,
  bars: ProteinBars,
  tea: DetoxTea,
};
