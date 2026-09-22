import React from "react";
import { Sequence, staticFile, random } from "remotion";
import { Audio } from "@remotion/media";
import { SEARCH_QUERY, T } from "./theme";
import { BEATS } from "./timeline";

// Length of each generated WAV, in frames, so every Sequence is long enough to
// let its sample finish.
const LEN: Record<string, number> = {
  key: 3,
  pop: 6,
  click: 4,
  swoosh: 10,
  cart: 13,
  error: 24,
  chime: 34,
};

const Hit: React.FC<{
  readonly from: number;
  readonly name: keyof typeof LEN;
  readonly volume: number;
}> = ({ from, name, volume }) => (
  <Sequence
    from={Math.max(0, Math.round(from))}
    durationInFrames={LEN[name] + 2}
    layout="none"
  >
    <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
  </Sequence>
);

export const Soundtrack: React.FC = () => (
  <>
    {/* keystrokes */}
    {SEARCH_QUERY.split("").map((_, i) => (
      <Hit
        key={`k${i}`}
        from={T.typeStart + i * T.typeCharEvery}
        name="key"
        volume={0.26 + random(`kv${i}`) * 0.12}
      />
    ))}

    {BEATS.map((b, i) => (
      <React.Fragment key={`b${i}`}>
        <Hit from={b.popAt} name="pop" volume={0.42} />
        <Hit from={b.pressAt} name="click" volume={0.5} />
        <Hit from={b.flightFrom} name="swoosh" volume={0.34} />
        <Hit from={b.flightTo - 2} name="cart" volume={0.46} />
      </React.Fragment>
    ))}

    <Hit from={T.errorStart} name="error" volume={0.9} />
    <Hit from={T.payoffStart} name="chime" volume={0.6} />
    <Hit from={T.payoffStart + T.payoffSecond} name="chime" volume={0.45} />
  </>
);
