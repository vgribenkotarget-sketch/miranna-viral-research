import React from "react";
import { Img, staticFile } from "remotion";
import { ART } from "./products/art";
import type { Product } from "./products/catalog";

// Die-cut sticker look. A chain of zero-blur CSS drop-shadows draws the same
// keyline, but it costs one filter pass per direction and dominated render
// time; one feMorphology dilate does the job in a single pass.
export const DIE_CUT_FILTER_ID = "die-cut";

export const DieCutFilterDefs: React.FC = () => (
  <svg width="0" height="0" style={{ position: "absolute" }} aria-hidden>
    <defs>
      <filter
        id={DIE_CUT_FILTER_ID}
        x="-20%"
        y="-20%"
        width="140%"
        height="150%"
        colorInterpolationFilters="sRGB"
      >
        <feMorphology in="SourceAlpha" operator="dilate" radius="7" result="fat" />
        <feGaussianBlur in="fat" stdDeviation="1.5" result="fatSoft" />
        {/* push the blurred edge back to full opacity so the keyline stays crisp */}
        <feComponentTransfer in="fatSoft" result="mask">
          <feFuncA type="linear" slope="6" intercept="0" />
        </feComponentTransfer>
        <feFlood floodColor="#FFFFFF" result="white" />
        <feComposite in="white" in2="mask" operator="in" result="keyline" />
        <feDropShadow
          in="keyline"
          dx="0"
          dy="18"
          stdDeviation="11"
          floodColor="#3C241E"
          floodOpacity="0.24"
          result="lifted"
        />
        <feMerge>
          <feMergeNode in="lifted" />
          <feMergeNode in="SourceGraphic" />
        </feMerge>
      </filter>
    </defs>
  </svg>
);

export const Sticker: React.FC<{
  readonly product: Product;
  readonly width: number;
  readonly height: number;
}> = ({ product, width, height }) => {
  const Art = ART[product.art];

  return (
    <div style={{ width, height, filter: `url(#${DIE_CUT_FILTER_ID})` }}>
      {product.photo ? (
        <Img
          src={staticFile(`products/${product.photo}`)}
          style={{ width: "100%", height: "100%", objectFit: "contain" }}
        />
      ) : (
        <Art id={product.id} />
      )}
    </div>
  );
};
