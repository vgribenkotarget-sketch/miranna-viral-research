import { Easing, interpolate, spring } from "remotion";

export const EASE_OUT = Easing.bezier(0.16, 1, 0.3, 1);
export const EASE_IN_OUT = Easing.bezier(0.45, 0, 0.55, 1);

export const enter = (frame: number, delay = 0, duration = 18) =>
  interpolate(frame, [delay, delay + duration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });

export const pop = (frame: number, fps: number, delay = 0) =>
  spring({
    frame: frame - delay,
    fps,
    config: { damping: 200, mass: 0.6, stiffness: 120 },
  });

export const bounce = (frame: number, fps: number, delay = 0) =>
  spring({
    frame: frame - delay,
    fps,
    config: { damping: 14, mass: 0.7, stiffness: 140 },
  });

// Fade in, hold, fade out — for elements that must clear the frame.
export const lifetime = (
  frame: number,
  inAt: number,
  outAt: number,
  duration = 12,
) =>
  interpolate(
    frame,
    [inAt, inAt + duration, outAt, outAt + duration],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE_IN_OUT },
  );

export const riseStyle = (progress: number, distance = 60) => ({
  opacity: progress,
  transform: `translateY(${(1 - progress) * distance}px)`,
});
