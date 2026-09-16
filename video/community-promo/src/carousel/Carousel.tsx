import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { C, F } from "../promo/theme";
import { SLIDES, Slide } from "./content";

const PAD = 84;
const W = 1080;

const Frame: React.FC<{
  bg: string;
  fg: string;
  index: number;
  children: React.ReactNode;
  swipe?: boolean;
}> = ({ bg, fg, index, children, swipe = true }) => (
  <AbsoluteFill
    style={{
      backgroundColor: bg,
      color: fg,
      fontFamily: F.sans,
      padding: PAD,
      display: "flex",
      flexDirection: "column",
    }}
  >
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        fontSize: 26,
        fontWeight: 700,
        letterSpacing: 2.4,
        textTransform: "uppercase",
        opacity: 0.45,
      }}
    >
      <span>Miranna Club</span>
      <span>
        {String(index + 1).padStart(2, "0")} / {String(SLIDES.length).padStart(2, "0")}
      </span>
    </div>

    <div
      style={{
        flex: 1,
        minHeight: 0,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        paddingTop: 36,
        paddingBottom: 24,
      }}
    >
      {children}
    </div>

    <div
      style={{
        fontSize: 26,
        fontWeight: 700,
        letterSpacing: 2.4,
        textTransform: "uppercase",
        opacity: swipe ? 0.45 : 0,
        textAlign: "right",
      }}
    >
      Свайп →
    </div>
  </AbsoluteFill>
);

const Kicker: React.FC<{ children: React.ReactNode; color: string }> = ({ children, color }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 14,
      alignSelf: "flex-start",
      backgroundColor: color,
      color: "#fff",
      borderRadius: 999,
      padding: "14px 26px",
      fontSize: 28,
      fontWeight: 800,
      letterSpacing: 1.8,
      textTransform: "uppercase",
      marginBottom: 34,
    }}
  >
    {children}
  </div>
);

const SlideBody: React.FC<{ slide: Slide; index: number }> = ({ slide, index }) => {
  switch (slide.kind) {
    case "cover":
      return (
        <Frame bg={C.ink} fg="#fff" index={index}>
          <div
            style={{
              fontSize: 30,
              fontWeight: 800,
              letterSpacing: 3,
              textTransform: "uppercase",
              color: C.mint,
              marginBottom: 40,
            }}
          >
            {slide.label}
          </div>
          <div style={{ fontSize: 104, lineHeight: 1.03, fontWeight: 800, letterSpacing: -3.5 }}>
            {slide.title}
          </div>
          <div style={{ fontSize: 46, lineHeight: 1.3, marginTop: 40, opacity: 0.74 }}>
            {slide.sub}
          </div>
          <div
            style={{
              marginTop: 56,
              paddingTop: 34,
              borderTop: "2px solid rgba(255,255,255,0.18)",
              fontSize: 34,
              fontWeight: 700,
              color: C.mint,
            }}
          >
            {slide.footer}
          </div>
        </Frame>
      );

    case "myths":
      return (
        <Frame bg={C.paper} fg={C.ink} index={index}>
          <Kicker color={C.blue}>{slide.kicker}</Kicker>
          <div style={{ fontSize: 74, lineHeight: 1.05, fontWeight: 800, letterSpacing: -2.6 }}>
            {slide.title}
          </div>
          <div style={{ marginTop: 40, display: "flex", flexDirection: "column", gap: 26 }}>
            {slide.items.map((m) => (
              <div key={m.term}>
                <div style={{ display: "flex", alignItems: "center", gap: 18, flexWrap: "wrap" }}>
                  <div
                    style={{
                      fontSize: 44,
                      fontWeight: 800,
                      letterSpacing: -1.2,
                      color: C.ink,
                      textDecoration: "line-through",
                      textDecorationColor: C.coral,
                      textDecorationThickness: 5,
                    }}
                  >
                    {m.term}
                  </div>
                  <div
                    style={{
                      backgroundColor: C.coral,
                      color: "#fff",
                      borderRadius: 999,
                      padding: "8px 20px",
                      fontSize: 26,
                      fontWeight: 800,
                      letterSpacing: 1.4,
                      textTransform: "uppercase",
                    }}
                  >
                    {m.stamp}
                  </div>
                </div>
                <div style={{ fontSize: 30, lineHeight: 1.3, color: C.inkSoft, marginTop: 10 }}>
                  {m.source}
                </div>
              </div>
            ))}
          </div>
        </Frame>
      );

    case "stat":
      return (
        <Frame bg={C.ink} fg="#fff" index={index}>
          <Kicker color={C.coral}>{slide.kicker}</Kicker>
          <div
            style={{
              fontFamily: F.serif,
              fontStyle: "italic",
              fontSize: 150,
              lineHeight: 1,
              color: C.mint,
              letterSpacing: -4,
            }}
          >
            {slide.big}
          </div>
          <div style={{ fontSize: 42, lineHeight: 1.3, marginTop: 16, opacity: 0.8 }}>
            {slide.bigNote}
          </div>
          <div
            style={{
              marginTop: 50,
              paddingTop: 40,
              borderTop: "2px solid rgba(255,255,255,0.18)",
              display: "flex",
              gap: 28,
              alignItems: "flex-start",
            }}
          >
            <div
              style={{
                fontSize: 96,
                fontWeight: 800,
                color: "#fff",
                letterSpacing: -3,
                lineHeight: 1,
                flexShrink: 0,
              }}
            >
              {slide.second}
            </div>
            <div style={{ fontSize: 38, lineHeight: 1.3, opacity: 0.8 }}>{slide.secondNote}</div>
          </div>
          <div
            style={{
              marginTop: 40,
              fontSize: 26,
              letterSpacing: 1.6,
              textTransform: "uppercase",
              fontWeight: 700,
              color: C.mint,
              opacity: 0.85,
            }}
          >
            {slide.source}
          </div>
        </Frame>
      );

    case "bridge":
      return (
        <Frame bg={C.blue} fg="#fff" index={index}>
          <div
            style={{
              fontSize: 96,
              lineHeight: 1.04,
              fontWeight: 800,
              letterSpacing: -3.2,
              whiteSpace: "pre-line",
            }}
          >
            {slide.title}
          </div>
          <div style={{ fontSize: 46, lineHeight: 1.32, marginTop: 40, opacity: 0.82 }}>
            {slide.sub}
          </div>
        </Frame>
      );

    case "complex":
      return (
        <Frame bg={C.paper} fg={C.ink} index={index}>
          <Kicker color={C.blue}>{slide.kicker}</Kicker>
          <div style={{ fontSize: 80, lineHeight: 1.05, fontWeight: 800, letterSpacing: -2.8 }}>
            {slide.title}
          </div>
          <div style={{ marginTop: 38, display: "flex", flexDirection: "column", gap: 20 }}>
            {slide.items.map((item) => (
              <div key={item} style={{ display: "flex", gap: 18, alignItems: "flex-start" }}>
                <div
                  style={{
                    width: 14,
                    height: 14,
                    borderRadius: 7,
                    backgroundColor: C.blue,
                    marginTop: 18,
                    flexShrink: 0,
                  }}
                />
                <div style={{ fontSize: 38, lineHeight: 1.28, fontWeight: 600 }}>{item}</div>
              </div>
            ))}
          </div>
          <div
            style={{
              marginTop: 30,
              backgroundColor: C.ink,
              color: "#fff",
              borderRadius: 26,
              padding: "26px 30px",
              fontSize: 36,
              fontWeight: 700,
              lineHeight: 1.25,
            }}
          >
            🔒 {slide.locked}
          </div>
          <div
            style={{
              marginTop: 22,
              fontSize: 34,
              fontWeight: 800,
              color: C.blue,
            }}
          >
            {slide.note}
          </div>
        </Frame>
      );

    case "speaker":
      return (
        <Frame bg={C.soft} fg={C.ink} index={index}>
          <Kicker color={C.blue}>{slide.kicker}</Kicker>
          <div style={{ display: "flex", gap: 34, alignItems: "center" }}>
            <div
              style={{
                width: 220,
                height: 220,
                borderRadius: 32,
                border: `4px dashed ${C.blue}`,
                color: C.blue,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                textAlign: "center",
                fontSize: 28,
                fontWeight: 700,
                lineHeight: 1.3,
                flexShrink: 0,
                backgroundColor: "rgba(255,255,255,0.6)",
              }}
            >
              фото
              <br />
              спикера
            </div>
            <div>
              <div style={{ fontSize: 68, fontWeight: 800, letterSpacing: -2.4, lineHeight: 1.05 }}>
                {slide.name}
              </div>
              <div
                style={{
                  marginTop: 16,
                  display: "inline-block",
                  backgroundColor: "#fff",
                  color: C.blue,
                  borderRadius: 999,
                  padding: "12px 24px",
                  fontSize: 30,
                  fontWeight: 800,
                  letterSpacing: 1.6,
                  textTransform: "uppercase",
                }}
              >
                {slide.role}
              </div>
            </div>
          </div>
          <div style={{ marginTop: 40, display: "flex", flexDirection: "column", gap: 20 }}>
            {slide.bullets.map((b) => (
              <div key={b} style={{ display: "flex", gap: 20, alignItems: "flex-start" }}>
                <div
                  style={{
                    width: 14,
                    height: 14,
                    borderRadius: 7,
                    backgroundColor: C.blue,
                    marginTop: 18,
                    flexShrink: 0,
                  }}
                />
                <div style={{ fontSize: 37, lineHeight: 1.28, fontWeight: 600 }}>{b}</div>
              </div>
            ))}
          </div>
        </Frame>
      );

    case "list":
      return (
        <Frame bg={C.paper} fg={C.ink} index={index}>
          <Kicker color={slide.accent === "mint" ? C.mint : C.blue}>{slide.kicker}</Kicker>
          <div
            style={{
              fontSize: 84,
              lineHeight: 1.03,
              fontWeight: 800,
              letterSpacing: -3,
              whiteSpace: "pre-line",
            }}
          >
            {slide.title}
          </div>
          <div style={{ marginTop: 44, display: "flex", flexDirection: "column", gap: 22 }}>
            {slide.items.map((item) => (
              <div key={item} style={{ display: "flex", gap: 20, alignItems: "flex-start" }}>
                <div
                  style={{
                    fontSize: 36,
                    fontWeight: 900,
                    color: C.blue,
                    marginTop: 2,
                    flexShrink: 0,
                  }}
                >
                  ✓
                </div>
                <div style={{ fontSize: 38, lineHeight: 1.28, fontWeight: 600, color: C.ink }}>
                  {item}
                </div>
              </div>
            ))}
          </div>
        </Frame>
      );

    case "objections":
      return (
        <Frame bg={C.paper} fg={C.ink} index={index}>
          <Kicker color={C.coral}>{slide.kicker}</Kicker>
          <div style={{ fontSize: 76, lineHeight: 1.04, fontWeight: 800, letterSpacing: -2.6 }}>
            {slide.title}
          </div>
          <div style={{ marginTop: 36, display: "flex", flexDirection: "column", gap: 16 }}>
            {slide.pairs.map(([q, a]) => (
              <div
                key={q}
                style={{
                  backgroundColor: C.soft,
                  borderRadius: 26,
                  padding: "24px 30px",
                }}
              >
                <div style={{ fontSize: 34, fontWeight: 800, color: C.inkSoft }}>{q}</div>
                <div
                  style={{
                    fontSize: 36,
                    fontWeight: 700,
                    color: C.blue,
                    marginTop: 8,
                    lineHeight: 1.25,
                  }}
                >
                  → {a}
                </div>
              </div>
            ))}
          </div>
        </Frame>
      );

    case "cta":
      return (
        <Frame bg={C.blue} fg="#fff" index={index} swipe={false}>
          <div style={{ fontSize: 96, lineHeight: 1.04, fontWeight: 800, letterSpacing: -3.4 }}>
            {slide.date}
            <br />
            {slide.time}
          </div>
          <div style={{ fontSize: 44, marginTop: 34, opacity: 0.8, lineHeight: 1.3 }}>
            {slide.format}
          </div>
          <div
            style={{
              marginTop: 40,
              fontFamily: F.serif,
              fontStyle: "italic",
              fontSize: 118,
              color: C.mint,
              letterSpacing: -2,
            }}
          >
            {slide.price}
          </div>
          <div
            style={{
              marginTop: 34,
              fontSize: 38,
              lineHeight: 1.3,
              fontWeight: 700,
              borderLeft: `6px solid ${C.mint}`,
              paddingLeft: 26,
            }}
          >
            {slide.scarcity}
          </div>
          <div
            style={{
              marginTop: 52,
              alignSelf: "flex-start",
              backgroundColor: "#fff",
              color: C.ink,
              borderRadius: 999,
              padding: "30px 46px",
              fontSize: 44,
              fontWeight: 800,
              letterSpacing: -1,
            }}
          >
            {slide.button}
          </div>
        </Frame>
      );
  }
};

export const Carousel: React.FC = () => {
  const index = Math.min(SLIDES.length - 1, Math.max(0, useCurrentFrame()));
  return <SlideBody slide={SLIDES[index]} index={index} />;
};

export const CAROUSEL_W = W;
