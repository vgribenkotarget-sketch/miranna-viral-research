import "./index.css";
import React from "react";
import { AbsoluteFill, Still } from "remotion";
import { CoverCard, FinalCard, StatCard } from "./Card";
import { CARDS } from "./cards";

const W = 1080;
const H = 1350;

const renderCard = (i: number) => {
  const d = CARDS[i];
  if (i === 0) return <CoverCard d={d} />;
  if (i === CARDS.length - 1) return <FinalCard d={d} />;
  return <StatCard d={d} n={i + 1} />;
};

// All cards in a 3-column grid for a quick overview.
const Overview: React.FC = () => {
  const s = 0.36;
  return (
    <AbsoluteFill style={{ background: "#ffffff", padding: 40, display: "flex", flexDirection: "row", flexWrap: "wrap", gap: 24 }}>
      {CARDS.map((_, i) => (
        <div key={i} style={{ width: W * s, height: H * s, position: "relative", overflow: "hidden", borderRadius: 12 }}>
          <div style={{ width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0", position: "absolute" }}>
            {renderCard(i)}
          </div>
        </div>
      ))}
    </AbsoluteFill>
  );
};

export const RemotionRoot: React.FC = () => (
  <>
    {CARDS.map((_, i) => (
      <Still
        key={i}
        id={`Card${String(i + 1).padStart(2, "0")}`}
        component={() => renderCard(i)}
        width={W}
        height={H}
      />
    ))}
    <Still id="Overview" component={Overview} width={Math.ceil(40 * 2 + 3 * W * 0.36 + 2 * 24) + 2} height={Math.round(40 * 2 + 3 * H * 0.36 + 2 * 24)} />
  </>
);
