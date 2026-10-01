import React from "react";
import { AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";
import "../collage/kit"; // Golos

/*
 * Three design directions for the "unsolicited weight-loss advice" stories,
 * one slide each, pure Remotion (type, shapes, motion — no stock, no AI):
 *   A. chat thread      — the advice arrives as messages from a relative
 *   B. bingo card       — every slide stamps one more square
 *   C. receipt          — each piece of advice printed as a till receipt
 * 1080×1920, text inside the story safe zone.
 */

loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-cyr.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-latin.woff2") });
loadFont({ family: "PTMono", url: staticFile("fonts/ptmono-cyrillic.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "PTMono", url: staticFile("fonts/ptmono-latin.woff2") });

const C = { blue: "#2F4FEB", blueSoft: "#DDE4FF", cream: "#F4EEE6", paper: "#FBF8F2", ink: "#0E1430", orange: "#D9621E", grey: "#E9E5DE" };
const SANS = "Golos, sans-serif";
const HAND = "Pangolin, sans-serif";
const MONO = "PTMono, monospace";
const SIDE = 84;

const usePop = (at: number) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - at, fps, config: { damping: 14, stiffness: 160 } });
};

/* ---- A. chat ------------------------------------------------------------ */

const Bubble: React.FC<{ at: number; me?: boolean; children: React.ReactNode }> = ({ at, me, children }) => {
  const p = usePop(at);
  return (
    <div
      style={{
        alignSelf: me ? "flex-end" : "flex-start",
        maxWidth: "78%",
        marginTop: 18,
        padding: "22px 30px",
        borderRadius: 34,
        borderBottomLeftRadius: me ? 34 : 8,
        borderBottomRightRadius: me ? 8 : 34,
        background: me ? C.blue : C.grey,
        color: me ? "#fff" : C.ink,
        fontFamily: SANS,
        fontSize: 46,
        lineHeight: 1.2,
        opacity: p,
        transform: `translateY(${(1 - p) * 30}px) scale(${0.85 + 0.15 * p})`,
        transformOrigin: me ? "right bottom" : "left bottom",
      }}
    >
      {children}
    </div>
  );
};

const Typing: React.FC<{ from: number; to: number; me?: boolean }> = ({ from, to, me }) => {
  const frame = useCurrentFrame();
  if (frame < from || frame >= to) return null;
  return (
    <div style={{ alignSelf: me ? "flex-end" : "flex-start", marginTop: 18, padding: "26px 30px", borderRadius: 34, background: me ? C.blue : C.grey, display: "flex", gap: 12 }}>
      {[0, 1, 2].map((i) => (
        <div
          key={i}
          style={{ width: 16, height: 16, borderRadius: 8, background: me ? "#fff" : C.ink, opacity: 0.3 + 0.7 * Math.max(0, Math.sin((frame - i * 4) / 4)) }}
        />
      ))}
    </div>
  );
};

export const AdviceChat: React.FC = () => {
  const frame = useCurrentFrame();
  const typing = frame < 100;
  const label = usePop(132);
  return (
    <AbsoluteFill style={{ background: C.cream }}>
      <div style={{ position: "absolute", left: SIDE, right: SIDE, top: 250, display: "flex", justifyContent: "space-between", fontFamily: HAND, fontSize: 44, color: "rgba(14,20,48,0.62)" }}>
        <span>советы, о которых никто не просил</span>
        <span>1/5</span>
      </div>
      <div
        style={{
          position: "absolute",
          left: SIDE,
          right: SIDE,
          top: 350,
          background: "#fff",
          borderRadius: 48,
          boxShadow: "0 18px 50px rgba(14,20,48,0.10)",
          padding: "34px 36px",
          display: "flex",
          flexDirection: "column",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 22, paddingBottom: 26, borderBottom: `2px solid ${C.grey}` }}>
          <div style={{ width: 92, height: 92, borderRadius: 46, background: C.blueSoft, color: C.blue, fontFamily: SANS, fontWeight: 800, fontSize: 36, display: "flex", alignItems: "center", justifyContent: "center" }}>
            ТЛ
          </div>
          <div>
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 40, color: C.ink }}>тётя Люда</div>
            <div style={{ fontFamily: SANS, fontSize: 30, color: typing ? C.blue : "rgba(14,20,48,0.45)" }}>{typing ? "печатает…" : "была в сети только что"}</div>
          </div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", paddingTop: 14, paddingBottom: 10, minHeight: 760 }}>
          <Typing from={0} to={14} />
          <Bubble at={14}>ты что, опять худеешь?</Bubble>
          <Typing from={30} to={44} />
          <Bubble at={44}>{"да просто ешь меньше, и\u00A0всё"}</Bubble>
          <Typing from={62} to={76} />
          <Bubble at={76}>{"я вот после шести не ем\u00A0— и\u00A0ничего"}</Bubble>
          <Typing from={100} to={118} me />
          <Bubble at={118} me>
            спасибо, тётя Люда. как я сама не догадалась
          </Bubble>
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: SIDE,
          top: 1330,
          fontFamily: HAND,
          fontSize: 62,
          color: C.orange,
          transform: `rotate(-2deg) scale(${label})`,
          transformOrigin: "left center",
        }}
      >
        совет 1 из 5: “просто ешь меньше”
      </div>
    </AbsoluteFill>
  );
};

/* ---- B. bingo ----------------------------------------------------------- */

const CELLS = [
  "просто ешь меньше",
  "не ешь после шести",
  "откажись от сладкого",
  "больше двигайся",
  "добавь белка",
  "пей больше воды",
  "10 000 шагов в день",
  "попробуй голодание",
  "сахар — белая смерть",
  "а ты пробовала ПП?",
  "это всё возраст",
  "ну хоть кусочек, я же старалась",
  "запишись в зал",
  "считай калории",
  "а ты пей кефир на ночь",
  "да ты и так нормальная",
];

/** Hand-drawn marker loop around a square, drawn on from `at`. */
const Loop: React.FC<{ at: number; size: number }> = ({ at, size }) => {
  const frame = useCurrentFrame();
  const draw = interpolate(frame, [at, at + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const r = size / 2;
  const d = `M ${r * 0.2} ${r * 0.55} C ${r * 0.1} ${-r * 0.05}, ${r * 1.95} ${-r * 0.1}, ${r * 1.9} ${r * 0.9} S ${r * 0.3} ${r * 2.15}, ${r * 0.12} ${r * 1.1} S ${r * 0.9} ${r * 0.1}, ${r * 1.5} ${r * 0.3}`;
  return (
    <svg width={size} height={size} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
      <path d={d} fill="none" stroke={C.orange} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
    </svg>
  );
};

export const AdviceBingo: React.FC = () => {
  const cell = 216;
  const gap = 16;
  const marked = [0, 5]; // already stamped on earlier slides
  const now = 1; // this slide's advice
  const pop = usePop(40);
  return (
    <AbsoluteFill style={{ background: C.blue }}>
      <div style={{ position: "absolute", left: SIDE, top: 250, fontFamily: HAND, fontSize: 44, color: "rgba(255,255,255,0.75)" }}>слайд 3 из 5 · отмечай, что слышала</div>
      <div style={{ position: "absolute", left: SIDE, top: 316, fontFamily: SANS, fontWeight: 800, fontSize: 92, lineHeight: 0.98, color: "#fff", letterSpacing: "-0.02em" }}>
        БИНГО
        <br />
        <span style={{ fontFamily: HAND, fontWeight: 400, fontSize: 70, letterSpacing: 0, color: C.cream }}>непрошеных советов</span>
      </div>
      <div style={{ position: "absolute", left: SIDE, top: 560, width: 912, display: "grid", gridTemplateColumns: `repeat(4, ${cell}px)`, gap }}>
        {CELLS.map((t, i) => {
          const done = marked.includes(i) || i === now;
          return (
            <div
              key={i}
              style={{
                position: "relative",
                width: cell,
                height: cell,
                borderRadius: 22,
                background: done ? "#fff" : C.cream,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                textAlign: "center",
                padding: 16,
                fontFamily: SANS,
                fontWeight: 600,
                fontSize: t.length > 22 ? 25 : 29,
                lineHeight: 1.15,
                color: C.ink,
              }}
            >
              {t}
              {marked.includes(i) && <Loop at={-30} size={cell} />}
              {i === now && <Loop at={24} size={cell} />}
            </div>
          );
        })}
      </div>
      <div
        style={{
          position: "absolute",
          left: SIDE,
          right: SIDE,
          top: 1500,
          fontFamily: HAND,
          fontSize: 60,
          lineHeight: 1.1,
          color: "#fff",
          opacity: pop,
          transform: `translateY(${(1 - pop) * 24}px)`,
        }}
      >
        “не ешь после шести”
        <div style={{ fontSize: 38, color: "rgba(255,255,255,0.7)", marginTop: 8 }}>— коллега, которая ест в 23:00</div>
      </div>
    </AbsoluteFill>
  );
};

/* ---- C. receipt --------------------------------------------------------- */

const W = 30; // characters per receipt line
const row = (l: string, r: string) => l + " " + ".".repeat(Math.max(1, W - l.length - r.length - 2)) + " " + r;
const RULE = "-".repeat(W);
const LINES: [string, ("b" | "c" | "big")?][] = [
  ["НЕПРОШЕНЫЕ СОВЕТЫ", "c"],
  ["кассир: тётя Люда", "c"],
  [RULE],
  ["совет №1"],
  ["«просто ешь меньше»", "big"],
  [RULE],
  [row("слышала раз", "100+")],
  [row("кто спрашивал", "0")],
  [row("новизна", "0")],
  [row("польза", "0,00")],
  [RULE],
  ["ИТОГО: спасибо, не надо", "b"],
];

export const AdviceReceipt: React.FC = () => {
  const frame = useCurrentFrame();
  const paperH = 1040;
  const out = interpolate(frame, [6, 84], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const shake = frame < 84 ? Math.sin(frame * 2.1) * 1.5 : 0;
  const stamp = usePop(96);
  const zig = Array.from({ length: 31 }, (_, i) => `${100 - (i * 100) / 30}% ${i % 2 ? 97.6 : 100}%`).join(", ");
  return (
    <AbsoluteFill style={{ background: C.blue }}>
      <div style={{ position: "absolute", left: SIDE, top: 250, fontFamily: HAND, fontSize: 44, color: "rgba(255,255,255,0.78)" }}>чек за совет, которого ты не заказывала · 1/5</div>
      {/* printer slot */}
      <div style={{ position: "absolute", left: 120, right: 120, top: 330, height: 34, borderRadius: 17, background: C.ink }} />
      <div style={{ position: "absolute", left: 160, right: 160, top: 347, height: paperH, overflow: "hidden" }}>
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: 0,
            height: paperH,
            transform: `translate(${shake}px, ${-(1 - out) * paperH}px)`,
            background: C.paper,
            clipPath: `polygon(0 0, 100% 0, ${zig})`,
            padding: "70px 46px",
            fontFamily: MONO,
            fontSize: 36,
            lineHeight: 1.55,
            color: C.ink,
            boxShadow: "inset 0 18px 20px -12px rgba(0,0,0,0.25)",
          }}
        >
          {LINES.map(([t, k], i) => (
            <div
              key={i}
              style={{
                whiteSpace: "pre",
                textAlign: k === "c" ? "center" : "left",
                fontWeight: k === "b" ? 700 : 400,
                fontSize: k === "big" ? 44 : 36,
                margin: k === "big" ? "10px 0" : 0,
                color: k === "big" ? C.blue : C.ink,
              }}
            >
              {t}
            </div>
          ))}
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          left: 400,
          top: 1150,
          padding: "14px 30px",
          border: `7px solid ${C.orange}`,
          borderRadius: 18,
          color: C.orange,
          fontFamily: SANS,
          fontWeight: 900,
          fontSize: 54,
          letterSpacing: "0.04em",
          transform: `rotate(-12deg) scale(${2.2 - 1.2 * stamp})`,
          opacity: stamp,
        }}
      >
        НЕ ПРОСИЛА
      </div>
      <div style={{ position: "absolute", left: SIDE, right: SIDE, top: 1440, fontFamily: HAND, fontSize: 50, lineHeight: 1.15, color: "#fff", opacity: stamp }}>
        сохрани чек — вернёшь при следующем совете
      </div>
    </AbsoluteFill>
  );
};
