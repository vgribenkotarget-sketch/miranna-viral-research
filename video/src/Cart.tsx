import React from "react";
import { COLORS } from "./theme";
import { CART } from "./products/catalog";

// The wire basket is split in two layers so products can sit *inside* it:
// <CartBack /> renders behind the product layer, <CartFront /> over it.

const VB_W = 620;
const VB_H = 560;

const BACK_WALL = "86,96 534,96 486,470 134,470";
const FRONT_WALL = "8,150 612,150 548,545 72,545";

const Frame: React.FC<{
  readonly children: React.ReactNode;
  readonly opacity: number;
}> = ({ children, opacity }) => (
  <svg
    viewBox={`0 0 ${VB_W} ${VB_H}`}
    width={CART.w}
    height={CART.h}
    style={{
      position: "absolute",
      left: CART.cx - CART.w / 2,
      top: CART.cy - CART.h / 2,
      overflow: "visible",
      opacity,
    }}
  >
    {children}
  </svg>
);

const gridLines = (
  x0: number,
  x1: number,
  y0: number,
  y1: number,
  stepX: number,
  stepY: number,
) => {
  const v: React.ReactElement[] = [];
  for (let x = x0; x <= x1; x += stepX) {
    v.push(<line key={`v${x}`} x1={x} y1={y0 - 40} x2={x} y2={y1 + 40} />);
  }
  for (let y = y0; y <= y1; y += stepY) {
    v.push(<line key={`h${y}`} x1={x0 - 60} y1={y} x2={x1 + 60} y2={y} />);
  }
  return v;
};

export const CartBack: React.FC<{ readonly opacity?: number }> = ({
  opacity = 1,
}) => (
  <Frame opacity={opacity}>
    <defs>
      <clipPath id="cart-back-clip">
        <polygon points={BACK_WALL} />
      </clipPath>
    </defs>
    <polygon points={BACK_WALL} fill={COLORS.roseWash} opacity="0.5" />
    <g
      clipPath="url(#cart-back-clip)"
      stroke={COLORS.rose}
      strokeWidth="3"
      opacity="0.55"
    >
      {gridLines(86, 534, 96, 470, 46, 42)}
    </g>
    <polygon
      points={BACK_WALL}
      fill="none"
      stroke={COLORS.rose}
      strokeWidth="5"
      opacity="0.75"
    />
    {/* side walls linking the back panel to the front rim */}
    <g stroke={COLORS.rose} strokeWidth="5" opacity="0.6">
      <line x1="86" y1="96" x2="8" y2="150" />
      <line x1="534" y1="96" x2="612" y2="150" />
      <line x1="134" y1="470" x2="72" y2="545" />
      <line x1="486" y1="470" x2="548" y2="545" />
    </g>
  </Frame>
);

export const CartFront: React.FC<{ readonly opacity?: number }> = ({
  opacity = 1,
}) => (
  <Frame opacity={opacity}>
    <defs>
      <clipPath id="cart-front-clip">
        <polygon points={FRONT_WALL} />
      </clipPath>
    </defs>
    <g
      clipPath="url(#cart-front-clip)"
      stroke={COLORS.rose}
      strokeWidth="3.5"
      opacity="0.5"
    >
      {gridLines(8, 612, 150, 545, 50, 44)}
    </g>
    <polygon
      points={FRONT_WALL}
      fill="none"
      stroke={COLORS.roseDeep}
      strokeWidth="9"
      strokeLinejoin="round"
    />
    {/* top rim */}
    <rect
      x="-4"
      y="118"
      width="628"
      height="34"
      rx="17"
      fill="none"
      stroke={COLORS.roseDeep}
      strokeWidth="9"
    />
    <path
      d="M86 96h448"
      stroke={COLORS.roseDeep}
      strokeWidth="9"
      strokeLinecap="round"
    />
    {/* folded side handles */}
    <path
      d="M40 186c-26 6-34 40-16 62 14 17 36 18 52 6"
      fill="none"
      stroke={COLORS.roseDeep}
      strokeWidth="9"
      strokeLinecap="round"
    />
    <path
      d="M580 186c26 6 34 40 16 62-14 17-36 18-52 6"
      fill="none"
      stroke={COLORS.roseDeep}
      strokeWidth="9"
      strokeLinecap="round"
    />
  </Frame>
);
