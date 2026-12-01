import React from "react";
import { AbsoluteFill, Img, interpolate, random, spring, staticFile, useCurrentFrame, Easing } from "remotion";
import { loadFont } from "@remotion/fonts";

/*
 * Первая сторис рубрики «Новости дня»: газета быстро пролистывается и раскрывается
 * на странице «Новости сегодня →». 1080×1920, 30 к/с, 6 с.
 */
loadFont({ family: "OS", url: staticFile("fonts/OldStandard-Bold.ttf"), weight: "700" });
loadFont({ family: "OSr", url: staticFile("fonts/OldStandard-Regular.ttf"), weight: "400" });
loadFont({ family: "Unb", url: staticFile("fonts/Unbounded-800-cyrillic.woff2"), weight: "800" });
loadFont({ family: "Golos", url: staticFile("fonts/GolosText-800-cyrillic.woff2"), weight: "800" });
loadFont({ family: "Golos", url: staticFile("fonts/GolosText-500-cyrillic.woff2"), weight: "500" });

const INK = "#1B1B1B", BLUE = "#3D6AE8", PAPER = "#F3F0E8";
export const DATE = "1 декабря 2026";
const PW = 920, PH = 1420, PX = 80, PY = 250;

export const Crumpled: React.FC<{ id: string; seed?: number; tone?: string }> = ({ id, seed = 7, tone = "#D9D7D2" }) => (
  <svg width="100%" height="100%" style={{ position: "absolute", inset: 0 }}>
    <filter id={id} x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.0065" numOctaves="5" seed={seed} result="n" />
      <feDiffuseLighting in="n" lightingColor={tone} surfaceScale="9" result="l"><feDistantLight azimuth="235" elevation="52" /></feDiffuseLighting>
    </filter>
    <rect width="100%" height="100%" filter={`url(#${id})`} />
  </svg>
);

const Masthead: React.FC<{ small?: boolean }> = ({ small }) => (
  <div style={{ textAlign: "center", color: INK }}>
    <div style={{ fontFamily: "OS", fontWeight: 700, fontSize: small ? 92 : 96, lineHeight: 1, letterSpacing: "-0.01em" }}>НОВОСТИ ДНЯ</div>
    <div style={{ borderTop: `5px solid ${INK}`, borderBottom: `2px solid ${INK}`, marginTop: 14, padding: "8px 0", fontFamily: "OSr", fontSize: 19, letterSpacing: "0.1em", whiteSpace: "nowrap" }}>
      ЗДОРОВЬЕ · НАУКА · ОБЩЕСТВО · КУЛЬТУРА · {DATE.toUpperCase()}
    </div>
  </div>
);

/* fake newsprint for the pages that flip by */
const Newsprint: React.FC<{ seed: number }> = ({ seed }) => {
  const heads = ["Здоровье", "Наука", "Общество", "Культура", "Исследование", "Мнение"];
  const r = (k: string) => random(`${seed}-${k}`);
  return (
    <div style={{ position: "absolute", inset: 50, display: "flex", flexDirection: "column", gap: 26 }}>
      <div style={{ fontFamily: "OS", fontSize: 30, letterSpacing: "0.2em", borderBottom: `3px solid ${INK}`, paddingBottom: 8, color: INK }}>НОВОСТИ ДНЯ · {seed + 2}</div>
      <div style={{ fontFamily: "OS", fontSize: 64, lineHeight: 1.05, color: INK }}>{heads[seed % heads.length]}</div>
      <div style={{ display: "flex", gap: 26, flex: 1 }}>
        {[0, 1, 2].map((c) => (
          <div key={c} style={{ flex: 1, display: "flex", flexDirection: "column", gap: 13 }}>
            {r(`img${c}`) > 0.45 && <div style={{ height: 160 + 160 * r(`ih${c}`), background: `linear-gradient(135deg,#9A9893,#5E5C58)`, filter: "grayscale(1)" }} />}
            {Array.from({ length: 34 }, (_, i) => (
              <div key={i} style={{ height: i % 9 === 0 ? 22 : 10, width: `${i % 9 === 0 ? 80 : 70 + 30 * r(`${c}-${i}`)}%`, background: i % 9 === 0 ? "#3A3A3A" : "#8E8C86", borderRadius: 2 }} />
            ))}
          </div>
        ))}
      </div>
    </div>
  );
};

/* flip schedule: start frame, duration — fast at first, slowing to the last page */
const FLIPS: [number, number][] = [[10, 9], [15, 8], [19, 7], [23, 7], [27, 7], [31, 8], [36, 9], [43, 11], [52, 14]];
const LAND = 66;

const Rays: React.FC<{ k: number }> = ({ k }) => (
  <svg width={700} height={700} viewBox="-350 -350 700 700" style={{ position: "absolute", left: 230, top: 540, transform: `scale(${k}) rotate(${-10 + 6 * k}deg)`, opacity: Math.min(1, k * 2) }}>
    {[-84, -64, -44].map((a, i) => (
      <path key={i} d="M 0 -40 L 28 -260 L -28 -260 Z" transform={`rotate(${a})`} fill={i % 2 ? BLUE : "#D4FF3A"} stroke={INK} strokeWidth={3} />
    ))}
  </svg>
);

const Today: React.FC<{ f: number }> = ({ f }) => {
  const t = f - LAND;
  const pop = spring({ frame: t - 6, fps: 30, config: { damping: 11, stiffness: 140 } });
  const head = spring({ frame: t, fps: 30, config: { damping: 15, stiffness: 160 } });
  const rays = spring({ frame: t - 12, fps: 30, config: { damping: 10, stiffness: 120 } });
  const arrow = t > 26 ? 18 * Math.sin((t - 26) / 4) : 0;
  return (
    <div style={{ position: "absolute", inset: 0, background: PAPER }}>
      <div style={{ position: "absolute", left: 50, right: 50, top: 50 }}><Masthead small /></div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 300, fontFamily: "OS", fontSize: 150, lineHeight: 0.95, color: INK, transform: `translateY(${(1 - head) * 40}px)`, opacity: head }}>
        Новости<br />сегодня
      </div>
      <Rays k={rays} />
      <Img src={staticFile("phone_sticker.png")} style={{ position: "absolute", right: -10, top: 660, width: 500, transform: `translateY(${(1 - pop) * 300}px) rotate(${4 - 4 * pop}deg)`, opacity: Math.min(1, pop * 3), filter: "drop-shadow(0 18px 24px rgba(0,0,0,.35))" }} />
      <div style={{ position: "absolute", left: 60, top: 720, width: 340, fontFamily: "Golos", fontWeight: 500, fontSize: 34, lineHeight: 1.3, color: INK, opacity: interpolate(t, [16, 24], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
        Самое важное о&nbsp;женском здоровье, науке и&nbsp;обществе — за&nbsp;минуту
      </div>
      <div style={{ position: "absolute", left: 60, top: 1080, display: "flex", alignItems: "center", gap: 20, opacity: interpolate(t, [22, 28], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
        <div style={{ background: BLUE, color: "#fff", fontFamily: "Unb", fontWeight: 800, fontSize: 40, padding: "20px 30px", borderRadius: 999, display: "flex", alignItems: "center", gap: 18 }}>
          Листайте <span style={{ display: "inline-block", transform: `translateX(${arrow}px)`, fontSize: 52 }}>→</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, bottom: 60, fontFamily: "OSr", fontSize: 26, color: "#55534E", letterSpacing: "0.1em" }}>MIRANNA</div>
    </div>
  );
};

export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, LAND - 4, LAND + 20], [0.9, 0.97, 1.0], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const shiftX = interpolate(f, [LAND - 6, LAND + 14], [0, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#CFCDC7", overflow: "hidden" }}>
      <Crumpled id="bg" />
      <div style={{ position: "absolute", left: PX, top: PY, width: PW, height: PH, transform: `translateX(${shiftX}px) scale(${zoom})`, transformOrigin: "50% 40%", perspective: 2600 }}>
        {/* the page it opens on */}
        <div style={{ position: "absolute", inset: 0, boxShadow: "0 30px 60px rgba(0,0,0,.35)", overflow: "hidden" }}><Today f={f} /></div>
        {/* pages that flip away, top page = front cover */}
        {FLIPS.map(([s, d], i) => {
          const k = interpolate(f, [s, s + d], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.quad) });
          if (k >= 1) return null;
          const ang = -180 * k;
          const shade = Math.sin(Math.PI * k) * 0.35;
          return (
            <div key={i} style={{ position: "absolute", inset: 0, transformOrigin: "left center", transform: `rotateY(${ang}deg)`, transformStyle: "preserve-3d", zIndex: 100 - i }}>
              <div style={{ position: "absolute", inset: 0, background: PAPER, backfaceVisibility: "hidden", boxShadow: "0 30px 60px rgba(0,0,0,.25)", overflow: "hidden" }}>
                {i === 0 ? (
                  <div style={{ position: "absolute", inset: 50 }}>
                    <Masthead />
                    <div style={{ marginTop: 40, height: 620, background: "linear-gradient(135deg,#A9A7A1,#5A5853)" }} />
                    <div style={{ fontFamily: "OS", fontSize: 60, lineHeight: 1.05, marginTop: 30, color: INK }}>Что произошло за&nbsp;день</div>
                  </div>
                ) : <Newsprint seed={i} />}
                <div style={{ position: "absolute", inset: 0, background: `linear-gradient(90deg, rgba(0,0,0,${shade}) 0%, rgba(0,0,0,0) 60%)` }} />
              </div>
              <div style={{ position: "absolute", inset: 0, background: "#E8E4DA", backfaceVisibility: "hidden", transform: "rotateY(180deg)", overflow: "hidden" }}>
                <Newsprint seed={i + 20} />
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
