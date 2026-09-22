import React from "react";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  random,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { COLORS, T } from "./theme";
import { CART, PRODUCTS } from "./products/catalog";
import { BEATS } from "./timeline";
import { CartBack, CartFront } from "./Cart";
import { DieCutFilterDefs, Sticker } from "./Sticker";
import { AddedChip, Cursor, PageChrome, PriceBadge, SearchBar } from "./UI";
import { ErrorLayer } from "./ErrorLayer";
import { Payoff } from "./Payoff";
import { Soundtrack } from "./Soundtrack";

const CURSOR_REST = { x: 940, y: 1770 };
const EASE_MOVE = Easing.bezier(0.5, 0, 0.2, 1);
const EASE_FLY = Easing.bezier(0.42, 0, 0.18, 1);

export const Reel: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const errorLocal = frame - T.errorStart;
  const payoffLocal = frame - T.payoffStart;

  // --- cursor -------------------------------------------------------------
  let cursorX = CURSOR_REST.x;
  let cursorY = CURSOR_REST.y;
  let press = 0;

  PRODUCTS.forEach((p, i) => {
    const b = BEATS[i];
    if (frame < b.clickAt) {
      return;
    }
    const from = i === 0 ? CURSOR_REST : { x: PRODUCTS[i - 1].x, y: PRODUCTS[i - 1].y };
    const travel = interpolate(
      frame,
      [b.clickAt, b.clickAt + T.cursorTravel],
      [0, 1],
      { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE_MOVE },
    );
    cursorX = interpolate(travel, [0, 1], [from.x, p.x]);
    cursorY = interpolate(travel, [0, 1], [from.y, p.y]);
    if (frame >= b.pressAt && frame < b.pressAt + 11) {
      press = interpolate(frame, [b.pressAt, b.pressAt + 11], [0, 1]);
    }
  });

  const lastBeat = BEATS[BEATS.length - 1];
  const cursorOpacity =
    interpolate(frame, [T.clickFirst - 10, T.clickFirst], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }) *
    interpolate(frame, [lastBeat.flightTo, lastBeat.flightTo + 12], [1, 0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });

  // --- cart reactions -----------------------------------------------------
  let wobble = 0;
  BEATS.forEach((b) => {
    if (frame >= b.flightTo) {
      const d = frame - b.flightTo;
      wobble += Math.sin(d * 0.85) * Math.exp(-d / 7) * 1.6;
    }
  });

  // the loaded cart breathes for a beat before everything goes wrong
  const fullPulse =
    frame >= T.fullBeat && frame < T.errorStart
      ? 1 + Math.sin((frame - T.fullBeat) / 5) * 0.012
      : 1;

  // --- error shake --------------------------------------------------------
  const shakeAmount =
    errorLocal >= 0 && errorLocal < 26
      ? Math.max(0, 1 - errorLocal / 26) * 36
      : 0;
  const shakeX = (random(`sx${frame}`) - 0.5) * shakeAmount;
  const shakeY = (random(`sy${frame}`) - 0.5) * shakeAmount;

  // everything drains of colour once the error lands
  const desaturate = interpolate(errorLocal, [0, 14], [0, 0.45], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // the chip is tied to whichever item most recently landed
  const activeChip = BEATS.reduce<{ progress: number; count: number } | null>(
    (acc, b, i) => {
      const start = b.pressAt;
      const end = b.flightTo + 14;
      if (frame >= start && frame < end) {
        return { progress: (frame - start) / (end - start), count: i + 1 };
      }
      return acc;
    },
    null,
  );

  return (
    <AbsoluteFill style={{ background: COLORS.page }}>
      <DieCutFilterDefs />
      <AbsoluteFill
        style={{
          transform: `translate(${shakeX}px, ${shakeY}px)`,
          filter: desaturate > 0 ? `grayscale(${desaturate})` : undefined,
        }}
      >
        <PageChrome />
        <SearchBar frame={frame} />

        <AbsoluteFill
          style={{
            transform: `rotate(${wobble}deg) scale(${fullPulse})`,
            transformOrigin: `${CART.cx}px ${CART.cy}px`,
          }}
        >
          <CartBack />
        </AbsoluteFill>

        {PRODUCTS.map((p, i) => {
          const b = BEATS[i];
          const pop = spring({
            frame: frame - b.popAt,
            fps,
            config: { damping: 11, mass: 0.55, stiffness: 170 },
          });
          const fly = interpolate(frame, [b.flightFrom, b.flightTo], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: EASE_FLY,
          });
          const squish =
            frame >= b.pressAt && frame < b.pressAt + 7
              ? Math.sin(((frame - b.pressAt) / 7) * Math.PI) * 0.09
              : 0;

          const x = interpolate(fly, [0, 1], [p.x, p.cartX]);
          const y =
            interpolate(fly, [0, 1], [p.y, p.cartY]) -
            Math.sin(Math.PI * fly) * 120;
          const scale =
            pop * interpolate(fly, [0, 1], [1, p.cartScale]) * (1 - squish);
          const rot = interpolate(fly, [0, 1], [p.rot, p.cartRot]);

          const tagOpacity =
            pop *
            interpolate(frame, [b.flightFrom - 5, b.flightFrom + 5], [1, 0], {
              extrapolateLeft: "clamp",
              extrapolateRight: "clamp",
            });

          return (
            <React.Fragment key={p.id}>
              <div
                style={{
                  position: "absolute",
                  left: x,
                  top: y,
                  width: p.w,
                  height: p.h,
                  marginLeft: -p.w / 2,
                  marginTop: -p.h / 2,
                  transform: `rotate(${rot}deg) scale(${scale})`,
                  zIndex: 10 + i,
                }}
              >
                <Sticker product={p} width={p.w} height={p.h} />
              </div>
              {tagOpacity > 0.01 ? (
                <div
                  style={{
                    position: "absolute",
                    // the badge hangs off the sticker's outer corner and grows
                    // inward, so a long label can never leave the frame
                    ...(p.x > 540
                      ? { right: Math.max(80, 1080 - (p.x + p.w / 2 + 6)) }
                      : { left: Math.max(80, p.x - p.w / 2 - 6) }),
                    top: p.y + p.h / 2 - 34,
                    zIndex: 40,
                  }}
                >
                  <PriceBadge
                    label={p.label}
                    price={p.price}
                    opacity={tagOpacity}
                    lift={(1 - pop) * 16}
                  />
                </div>
              ) : null}
            </React.Fragment>
          );
        })}

        <AbsoluteFill
          style={{
            transform: `rotate(${wobble}deg) scale(${fullPulse})`,
            transformOrigin: `${CART.cx}px ${CART.cy}px`,
            zIndex: 30,
          }}
        >
          <CartFront />
        </AbsoluteFill>

        {activeChip ? (
          <AbsoluteFill style={{ zIndex: 50 }}>
            <AddedChip progress={activeChip.progress} count={activeChip.count} />
          </AbsoluteFill>
        ) : null}

        <AbsoluteFill style={{ zIndex: 60 }}>
          <Cursor x={cursorX} y={cursorY} press={press} opacity={cursorOpacity} />
        </AbsoluteFill>

      </AbsoluteFill>

      {/* outside the grayscale wrapper: the error red must stay red */}
      <AbsoluteFill
        style={{
          transform: `translate(${shakeX}px, ${shakeY}px)`,
          zIndex: 70,
        }}
      >
        <ErrorLayer local={errorLocal} fps={fps} />
      </AbsoluteFill>

      <AbsoluteFill style={{ zIndex: 80 }}>
        <Payoff local={payoffLocal} fps={fps} />
      </AbsoluteFill>

      <Soundtrack />
    </AbsoluteFill>
  );
};
