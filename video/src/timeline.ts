import { T } from "./theme";
import { PRODUCTS } from "./products/catalog";

export type Beat = {
  readonly popAt: number;
  readonly clickAt: number;
  readonly pressAt: number;
  readonly flightFrom: number;
  readonly flightTo: number;
};

// Every product runs the same four-step beat, offset by its index.
export const beatFor = (index: number): Beat => {
  const popAt = T.popFirst + index * T.popEvery;
  const clickAt = T.clickFirst + index * T.clickEvery;
  return {
    popAt,
    clickAt,
    pressAt: clickAt + T.pressAt,
    flightFrom: clickAt + T.flightStart,
    flightTo: clickAt + T.flightStart + T.flightDur,
  };
};

export const BEATS: readonly Beat[] = PRODUCTS.map((_, i) => beatFor(i));
