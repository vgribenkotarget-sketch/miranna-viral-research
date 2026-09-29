import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { C, THEMES, Theme, ThemeName, sans, serif } from "./theme";

export const TOTAL = 10;
export const LABEL = "Индустрия похудения";

export type CardData = {
  theme: ThemeName;
  Art: React.FC<{ t: Theme }>;
  // Big figure, split so the unit can be set smaller: [pre] BIG [unit]
  pre?: string;
  big: string;
  unit?: string;
  bigSize: number;
  unitBreak?: boolean;
  body: React.ReactNode;
  source: string;
};

const Grain: React.FC = () => {
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  return (
    <svg width="100%" height="100%" style={{ position: "absolute", inset: 0, mixBlendMode: "multiply", opacity: 0.16 }}>
      <filter id={`${id}-g`}>
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter={`url(#${id}-g)`} />
    </svg>
  );
};

const Header: React.FC<{ n: number; t: Theme }> = ({ n, t }) => (
  <div
    style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      fontFamily: sans,
      fontWeight: 700,
      fontSize: 28,
      letterSpacing: "0.22em",
      textTransform: "uppercase",
      color: t.muted,
    }}
  >
    <span>{LABEL}</span>
    <span style={{ letterSpacing: "0.08em" }}>
      {String(n).padStart(2, "0")} / {TOTAL}
    </span>
  </div>
);

const Footer: React.FC<{ t: Theme; source?: string; right?: React.ReactNode }> = ({ t, source, right }) => (
  <div
    style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "flex-end",
      gap: 40,
      fontFamily: sans,
      color: t.muted,
    }}
  >
    <div style={{ fontSize: 26, fontWeight: 600, lineHeight: 1.3, maxWidth: 700 }}>
      {source ? (
        <>
          <span style={{ display: "block", fontSize: 20, letterSpacing: "0.2em", textTransform: "uppercase", marginBottom: 6 }}>
            Источник
          </span>
          {source}
        </>
      ) : null}
    </div>
    {right ?? <Wordmark t={t} />}
  </div>
);

export const Wordmark: React.FC<{ t: Theme }> = ({ t }) => (
  <div style={{ fontFamily: serif, fontStyle: "italic", fontWeight: 700, fontSize: 40, color: t.text, lineHeight: 1 }}>
    Miranna
  </div>
);

// Highlighted phrase inside body copy.
export const Hl: React.FC<{ children: React.ReactNode }> = ({ children }) => <span data-hl>{children}</span>;

const Shell: React.FC<{ t: Theme; children: React.ReactNode }> = ({ t, children }) => (
  <AbsoluteFill style={{ backgroundColor: t.bg }}>
    <AbsoluteFill
      style={{
        padding: "76px 80px 72px",
        display: "flex",
        flexDirection: "column",
      }}
    >
      {children}
    </AbsoluteFill>
    <Grain />
  </AbsoluteFill>
);

const BigFigure: React.FC<{ d: CardData; t: Theme }> = ({ d, t }) => {
  const unitSize = Math.round(d.bigSize * 0.42);
  return (
    <div
      style={{
        fontFamily: sans,
        fontWeight: 900,
        color: t.number,
        lineHeight: 0.9,
        letterSpacing: "-0.045em",
        display: "flex",
        flexWrap: "wrap",
        alignItems: "baseline",
        columnGap: unitSize * 0.3,
      }}
    >
      {d.pre ? <span style={{ fontSize: unitSize, letterSpacing: "-0.02em" }}>{d.pre}</span> : null}
      <span style={{ fontSize: d.bigSize, whiteSpace: "nowrap" }}>{d.big}</span>
      {d.unit ? (
        <span
          style={{
            fontSize: unitSize,
            letterSpacing: "-0.02em",
            flexBasis: d.unitBreak ? "100%" : undefined,
            marginTop: d.unitBreak ? 10 : 0,
          }}
        >
          {d.unit}
        </span>
      ) : null}
    </div>
  );
};

const bodyStyle = (t: Theme, size: number): React.CSSProperties => ({
  fontFamily: sans,
  fontWeight: 600,
  fontSize: size,
  lineHeight: 1.28,
  color: t.text,
  letterSpacing: "-0.01em",
  textWrap: "pretty",
});

const HlStyle: React.FC<{ t: Theme }> = ({ t }) => (
  <style>{`[data-hl]{color:${t.accent};font-family:${serif};font-style:italic;font-weight:700;letter-spacing:0}`}</style>
);

export const StatCard: React.FC<{ d: CardData; n: number }> = ({ d, n }) => {
  const t = THEMES[d.theme];
  return (
    <Shell t={t}>
      <HlStyle t={t} />
      <Header n={n} t={t} />
      <div style={{ flex: 1, minHeight: 0, position: "relative", margin: "36px 0 28px" }}>
        <d.Art t={t} />
      </div>
      <BigFigure d={d} t={t} />
      <div style={{ ...bodyStyle(t, 42), marginTop: 30, maxWidth: 900 }}>{d.body}</div>
      <div style={{ height: 2, background: t.muted, opacity: 0.35, margin: "40px 0 24px" }} />
      <Footer t={t} source={d.source} />
    </Shell>
  );
};

export const CoverCard: React.FC<{ d: CardData }> = ({ d }) => {
  const t = THEMES[d.theme];
  return (
    <Shell t={t}>
      <HlStyle t={t} />
      <Header n={1} t={t} />
      <div style={{ flex: 1, minHeight: 0, position: "relative", margin: "20px -30px 10px" }}>
        <d.Art t={t} />
      </div>
      <BigFigure d={d} t={t} />
      <div style={{ ...bodyStyle(t, 58), fontWeight: 800, lineHeight: 1.12, marginTop: 28, maxWidth: 900 }}>{d.body}</div>
      <div style={{ height: 2, background: t.muted, opacity: 0.35, margin: "40px 0 24px" }} />
      <Footer
        t={t}
        source={d.source}
        right={
          <div
            style={{
              fontFamily: sans,
              fontWeight: 800,
              fontSize: 28,
              color: C.wine,
              background: C.cream,
              borderRadius: 999,
              padding: "16px 30px",
              whiteSpace: "nowrap",
            }}
          >
            Листай →
          </div>
        }
      />
    </Shell>
  );
};

export const FinalCard: React.FC<{ d: CardData }> = ({ d }) => {
  const t = THEMES[d.theme];
  return (
    <Shell t={t}>
      <HlStyle t={t} />
      <Header n={TOTAL} t={t} />
      <div style={{ flex: 1, minHeight: 0, position: "relative", margin: "24px 0 20px" }}>
        <d.Art t={t} />
      </div>
      {d.body}
      <div style={{ height: 32 }} />
      <Footer t={t} />
    </Shell>
  );
};
