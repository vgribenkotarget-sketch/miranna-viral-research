import React from "react";
import { AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";
import "../collage/kit"; // Golos

/*
 * «На ком проверяли?» — six animated stories (1080×1920) for RU Instagram.
 * Seven slides; slide 6 is the call to join the community.
 * One visual device throughout: little people. Orange = women, blue = men.
 * Every study gets an ink stamp with who it was actually tested on.
 *
 * Facts: Cowley et al. 2021 (6% female-only, 5,261 papers); Roberts et al.
 * 2015 J Physiol (21 men, 12 weeks, 10 min cold water); Kunutsor et al. 2017
 * (2,210 Finnish men 42–61); DELTA N=1 study as summarised in the Miranna
 * protocol. Text stays inside the story safe zone (250 px top, ~320 bottom).
 */

loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-cyr.woff2"), unicodeRange: "U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116" });
loadFont({ family: "Pangolin", url: staticFile("fonts/pangolin-latin.woff2") });
// Golos here is a Cyrillic-only cut: digits and Latin come from Montserrat.
loadFont({ family: "MontserratL", url: staticFile("fonts/montserrat-latin.woff2"), weight: "100 900" });

export const BIO_FRAMES = 300;
const W = 1080;
const SIDE = 84;
const C = {
  cream: "#F4EEE6",
  ink: "#0E1430",
  blue: "#2F4FEB",
  blueSoft: "#C9D3FB",
  orange: "#E2762E",
  muted: "#DCD5CB",
};
const SANS = "Golos, MontserratL, sans-serif";
const HAND = "Pangolin, sans-serif";
const nb = (t: string) => t.replace(/ —/g, " —").replace(/(^|\s)([А-Яа-яЁё]{1,2}) /g, "$1$2 ");

const usePop = (at: number, damping = 14) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - at, fps, config: { damping, stiffness: 170 } });
};

/** A little person: round head, rounded body. */
const Person: React.FC<{ x: number; y: number; s: number; color: string; scale?: number }> = ({ x, y, s, color, scale = 1 }) => (
  <g transform={`translate(${x + s / 2} ${y + s}) scale(${scale}) translate(${-s / 2} ${-s})`}>
    <circle cx={s / 2} cy={s * 0.2} r={s * 0.17} fill={color} />
    <path
      d={`M ${s * 0.16} ${s} L ${s * 0.16} ${s * 0.66} Q ${s * 0.16} ${s * 0.42} ${s / 2} ${s * 0.42} Q ${s * 0.84} ${s * 0.42} ${s * 0.84} ${s * 0.66} L ${s * 0.84} ${s} Z`}
      fill={color}
    />
  </g>
);

/** Ink rubber stamp that slams in. */
const Stamp: React.FC<{ at: number; text: string; x: number; y: number; size?: number; rot?: number; color?: string }> = ({ at, text, x, y, size = 50, rot = -9, color = C.ink }) => {
  const p = usePop(at, 11);
  if (p <= 0.001) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        padding: "14px 28px",
        border: `7px solid ${color}`,
        borderRadius: 16,
        color,
        fontFamily: SANS,
        fontWeight: 900,
        fontSize: size,
        lineHeight: 1.05,
        letterSpacing: "0.03em",
        textAlign: "center",
        background: "rgba(244,238,230,0.88)",
        opacity: Math.min(1, p * 1.4),
        transform: `rotate(${rot}deg) scale(${2 - p})`,
        transformOrigin: "center",
        whiteSpace: "pre-line",
      }}
    >
      {text}
    </div>
  );
};

const Kicker: React.FC = () => (
  <div style={{ position: "absolute", left: SIDE, right: SIDE, top: 236, display: "flex", justifyContent: "space-between", fontFamily: HAND, fontSize: 40, color: "rgba(14,20,48,0.55)" }}>
    <span>на ком проверяли?</span>
    <span style={{ color: C.blue }}>Miranna</span>
  </div>
);

/** Text block that rises in. */
const Rise: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ at, children, style }) => {
  const p = usePop(at, 18);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * 28}px)`, ...style }}>{children}</div>;
};

const Title: React.FC<{ at?: number; size?: number; children: React.ReactNode }> = ({ at = 0, size = 80, children }) => (
  <Rise at={at} style={{ fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.04, letterSpacing: "-0.02em", color: C.ink }}>
    {children}
  </Rise>
);

const Body: React.FC<{ at: number; children: React.ReactNode; color?: string; weight?: number; top?: number }> = ({ at, children, color = "rgba(14,20,48,0.86)", weight = 500, top = 30 }) => (
  <Rise at={at} style={{ marginTop: top, fontFamily: SANS, fontWeight: weight, fontSize: 46, lineHeight: 1.24, color }}>
    {children}
  </Rise>
);

const Column: React.FC<{ children: React.ReactNode; top?: number }> = ({ children, top = 320 }) => (
  <div style={{ position: "absolute", left: SIDE, top, width: W - SIDE * 2 }}>{children}</div>
);

const Frame: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ background: C.cream }}>
    <Kicker />
    {children}
  </AbsoluteFill>
);

/** Compact citation: a paper icon, who and when, and where it was published. */
const Source: React.FC<{ at?: number; who: string; where: string }> = ({ at = 20, who, where }) => (
  <Rise at={at} style={{ marginTop: 26, display: "inline-flex", alignItems: "center", gap: 18, padding: "14px 24px 14px 18px", background: "#fff", borderRadius: 18, boxShadow: "0 6px 18px rgba(14,20,48,0.08)" }}>
    <svg width={38} height={46} viewBox="0 0 38 46" style={{ flex: "0 0 auto" }}>
      <path d="M 3 3 H 25 L 35 13 V 43 H 3 Z" fill={C.cream} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
      <path d="M 25 3 V 13 H 35" fill="none" stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
      <path d="M 10 22 H 28 M 10 29 H 28 M 10 36 H 21" stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
    </svg>
    <div style={{ fontFamily: SANS, lineHeight: 1.2 }}>
      <div style={{ fontWeight: 700, fontSize: 30, color: C.ink }}>{who}</div>
      <div style={{ fontWeight: 500, fontSize: 26, color: "rgba(14,20,48,0.55)" }}>{where}</div>
    </div>
  </Rise>
);

/* ---- 1. hook: 6 of 100 -------------------------------------------------- */

const WOMEN_ONLY = new Set([13, 27, 41, 58, 74, 86]);

const S1: React.FC = () => {
  const frame = useCurrentFrame();
  const cell = 64;
  const gx = (W - cell * 10) / 2;
  const gy = 830;
  const light = usePop(70, 10);
  return (
    <Frame>
      <Column>
        <Title size={76}>
          {nb("Из 100 исследований о спорте только в ")}
          <span style={{ color: C.orange }}>6</span>
          {nb(" участвуют одни женщины")}
        </Title>
        <Source who="Cowley et al., 2021 · 5 261 исследование" where="Women in Sport and Physical Activity Journal" />
      </Column>
      <svg width={W} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 100 }, (_, i) => {
          const r = Math.floor(i / 10);
          const c = i % 10;
          const appear = interpolate(frame, [8 + r * 3 + c, 18 + r * 3 + c], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          const w = WOMEN_ONLY.has(i);
          return (
            <Person
              key={i}
              x={gx + c * cell + 6}
              y={gy + r * cell + 4}
              s={cell - 12}
              color={w && light > 0.05 ? C.orange : C.muted}
              scale={w ? appear * (1 + 0.18 * Math.sin(Math.min(light, 1) * Math.PI)) : appear}
            />
          );
        })}
      </svg>
      <Rise at={80} style={{ position: "absolute", left: SIDE, top: 1478, fontFamily: HAND, fontSize: 40, color: C.orange }}>
        ● исследования только на женщинах
      </Rise>
      <Column top={1556}>
        <Body at={110} top={0} weight={600} color={C.ink}>
          {nb("Проверим три популярных биохака: на ком их тестировали?")}
        </Body>
      </Column>
    </Frame>
  );
};

/* ---- 2. ice bath: 21 men ------------------------------------------------ */

const S2: React.FC = () => {
  const frame = useCurrentFrame();
  const cell = 118;
  const gx = (W - cell * 7) / 2;
  const gy = 1010;
  return (
    <Frame>
      <Column>
        <Title>Ледяная ванна после зала</Title>
        <Body at={10}>{nb("12 недель силовых, после каждой тренировки — 10 минут в холодной воде. Мышцы и сила росли хуже, чем без холода.")}</Body>
        <Source who="Roberts et al., 2015" where="The Journal of Physiology" />
      </Column>
      <svg width={W} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 21 }, (_, i) => {
          const p = interpolate(frame, [40 + i * 2, 52 + i * 2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return <Person key={i} x={gx + (i % 7) * cell + 10} y={gy + Math.floor(i / 7) * cell} s={cell - 20} color={C.blue} scale={p} />;
        })}
      </svg>
      <Column top={1390}>
        <Body at={90} top={0} weight={700} color={C.ink}>
          {"Участники: 21 мужчина. "}
          <span style={{ color: C.orange, whiteSpace: "nowrap" }}>{"Женщин — ноль."}</span>
        </Body>
      </Column>
      <Stamp at={120} text={"ПРОВЕРЕНО\nНА МУЖЧИНАХ"} x={470} y={940} />
    </Frame>
  );
};

/* ---- 3. sauna: 2,210 men ------------------------------------------------ */

const S3: React.FC = () => {
  const frame = useCurrentFrame();
  const N = 2210;
  const cols = 65;
  const cell = (W - SIDE * 2) / cols;
  const gy = 1000;
  const shown = Math.round(interpolate(frame, [36, 96], [0, N], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  return (
    <Frame>
      <Column>
        <Title size={74}>{nb("Сауна «на 41% снижает риск болезней лёгких»")}</Title>
        <Body at={10}>{nb("Эту цифру получили на 2 210 финских мужчинах 42–61 года.")}</Body>
        <Source who="Kunutsor, Laukkanen et al., 2017" where="European Journal of Epidemiology" />
      </Column>
      <svg width={W} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: shown }, (_, i) => (
          <circle key={i} cx={SIDE + (i % cols) * cell + cell / 2} cy={gy + Math.floor(i / cols) * cell + cell / 2} r={cell * 0.36} fill={C.blue} />
        ))}
      </svg>
      <div style={{ position: "absolute", left: SIDE, top: 1500, fontFamily: SANS, fontWeight: 800, fontSize: 64, color: C.blue, letterSpacing: "-0.02em" }}>
        {shown.toLocaleString("ru-RU")} мужчин
      </div>
      <Column top={1590}>
        <Body at={110} top={0} weight={700} color={C.orange}>
          Женщин в исследовании не было.
        </Body>
      </Column>
      <Stamp at={120} text={"ПРОВЕРЕНО\nНА МУЖЧИНАХ"} x={470} y={1120} />
    </Frame>
  );
};

/* ---- 4. fasting: one man ------------------------------------------------ */

const S4: React.FC = () => {
  const frame = useCurrentFrame();
  const cx = 330;
  const cy = 1240;
  const R = 200;
  const sweep = interpolate(frame, [30, 70], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const arc = (from: number, to: number) => {
    const a0 = (from / 24) * 2 * Math.PI - Math.PI / 2;
    const a1 = (to / 24) * 2 * Math.PI - Math.PI / 2;
    const large = to - from > 12 ? 1 : 0;
    return `M ${cx + R * Math.cos(a0)} ${cy + R * Math.sin(a0)} A ${R} ${R} 0 ${large} 1 ${cx + R * Math.cos(a1)} ${cy + R * Math.sin(a1)}`;
  };
  const man = usePop(80, 10);
  return (
    <Frame>
      <Column>
        <Title size={72}>{nb("Исследование о голодании, которое растаскивают на советы")}</Title>
        <Body at={10}>{nb("Есть только 4 часа в сутки, иногда голодать по двое суток.")}</Body>
        <Source who="Исследование DELTA, 2026" where="PLOS ONE · Национальный университет Сингапура" />
      </Column>
      <svg width={W} height={1920} style={{ position: "absolute", inset: 0 }}>
        <circle cx={cx} cy={cy} r={R} fill="none" stroke={C.muted} strokeWidth={44} />
        <path d={arc(0, 20 * sweep + 0.001)} fill="none" stroke={C.blueSoft} strokeWidth={44} />
        {sweep > 0.98 && <path d={arc(20, 24)} fill="none" stroke={C.orange} strokeWidth={44} />}
        <Person x={760 - 110} y={1060} s={220} color={C.blue} scale={man} />
      </svg>
      <div style={{ position: "absolute", left: cx - 150, top: cy - 70, width: 300, textAlign: "center", fontFamily: SANS, color: C.ink }}>
        <div style={{ fontWeight: 800, fontSize: 70, lineHeight: 1 }}>20 ч</div>
        <div style={{ fontWeight: 600, fontSize: 34, color: "rgba(14,20,48,0.6)" }}>без еды</div>
      </div>
      <Rise at={74} style={{ position: "absolute", left: cx + 120, top: cy - R - 96, fontFamily: HAND, fontSize: 40, color: C.orange }}>
        4 ч еды
      </Rise>
      <Column top={1520}>
        <Body at={96} top={0} weight={700} color={C.ink}>
          {"Участник один — "}
          <span style={{ color: C.blue }}>{nb("сам автор, мужчина 45 лет.")}</span>
        </Body>
      </Column>
      <Stamp at={124} text={"ПРОВЕРЕНО\nНА ОДНОМ МУЖЧИНЕ"} x={520} y={1310} size={42} rot={-7} />
    </Frame>
  );
};

/* ---- 5. three questions ------------------------------------------------- */

const QUESTIONS = ["Кто участвовал в исследовании?", "Сколько было людей?", "Были ли среди них женщины?"];

const S5: React.FC = () => {
  const frame = useCurrentFrame();
  const ul = interpolate(frame, [110, 128], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <Frame>
      <Column>
        <Title size={76}>{nb("Прежде чем попробовать новый биохак, задайте три вопроса:")}</Title>
      </Column>
      <div style={{ position: "absolute", left: SIDE, top: 760, width: W - SIDE * 2, display: "flex", flexDirection: "column", gap: 54 }}>
        {QUESTIONS.map((q, i) => (
          <Rise key={i} at={30 + i * 22} style={{ display: "flex", alignItems: "center", gap: 34 }}>
            <div
              style={{
                flex: "0 0 auto",
                width: 108,
                height: 108,
                borderRadius: 54,
                background: i === 2 ? C.orange : C.blue,
                color: "#fff",
                fontFamily: SANS,
                fontWeight: 800,
                fontSize: 56,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              {i + 1}
            </div>
            <div style={{ position: "relative", fontFamily: SANS, fontWeight: 700, fontSize: 52, lineHeight: 1.12, color: C.ink }}>
              {nb(q)}
              {i === 2 && (
                <svg style={{ position: "absolute", left: 0, top: "100%", overflow: "visible" }} width={560} height={24}>
                  <path
                    d="M 0 10 Q 70 0 140 10 T 280 10 T 420 10 T 560 10"
                    fill="none"
                    stroke={C.orange}
                    strokeWidth={8}
                    strokeLinecap="round"
                    pathLength={1}
                    strokeDasharray={1}
                    strokeDashoffset={1 - ul}
                  />
                </svg>
              )}
            </div>
          </Rise>
        ))}
      </div>
    </Frame>
  );
};

/* ---- 6. CTA: community -------------------------------------------------- */

const POINTS = ["какие биохаки подходят именно женщинам", "что подтверждено наукой, а\u00A0что\u00A0нет", "в каком исследовании это нашли и на ком проверяли"];

/** The link sticker goes in the empty band under «Вступайте по ссылке ниже». */
export const LINK_TOP = 1290;

const S6: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Frame>
      <Column>
        <Title size={88}>
          {nb("Мы проверяем за вас")}
        </Title>
        <Body at={10} top={28}>
          {nb("В сообществе Miranna разбираем wellness и биохаки для женщин:")}
        </Body>
      </Column>
      <div style={{ position: "absolute", left: SIDE, top: 700, width: W - SIDE * 2, display: "flex", flexDirection: "column", gap: 30 }}>
        {POINTS.map((t, i) => {
          const tick = interpolate(frame, [40 + i * 18, 52 + i * 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <Rise key={i} at={30 + i * 18} style={{ display: "flex", alignItems: "center", gap: 26 }}>
              <svg width={64} height={64} style={{ flex: "0 0 auto" }}>
                <circle cx={32} cy={32} r={30} fill={C.orange} />
                <path d="M 18 33 L 28 43 L 47 22" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - tick} />
              </svg>
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 46, lineHeight: 1.15, color: C.ink }}>{nb(t)}</div>
            </Rise>
          );
        })}
      </div>
      <Stamp at={100} text={"ПРОВЕРЕНО\nДЛЯ ЖЕНЩИН"} x={590} y={398} size={30} rot={-8} color={C.orange} />
      <Rise at={96} style={{ position: "absolute", left: SIDE, top: 1170, fontFamily: SANS, fontWeight: 800, fontSize: 66, lineHeight: 1.05, letterSpacing: "-0.02em", color: C.blue }}>
        {nb("Вступайте по ссылке ниже")}
      </Rise>
    </Frame>
  );
};

/* ---- 7. poll ------------------------------------------------------------ */

/** The poll sticker goes in the empty band between STICKER_TOP and STICKER_BOTTOM. */
export const STICKER_TOP = 720;
export const STICKER_BOTTOM = 1260;

const S7: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Frame>
      <Column>
        <Title size={96}>
          Какой биохак пробовали <span style={{ color: C.orange }}>вы?</span>
        </Title>
      </Column>
      <svg width={W} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 8 }, (_, i) => {
          const p = interpolate(frame, [20 + i * 4, 32 + i * 4], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return <Person key={i} x={SIDE + i * 114} y={1300} s={96} color={i % 2 ? C.blue : C.orange} scale={p} />;
        })}
      </svg>
      <Column top={1470}>
        <Body at={40} top={0} weight={600} color={C.ink}>
          {nb("Сауна и холод для женщин — разбор в ")}
          <span style={{ color: C.blue, fontWeight: 800 }}>Miranna</span>.
        </Body>
      </Column>
    </Frame>
  );
};

const SLIDES = [S1, S2, S3, S4, S5, S6, S7];

export const BiohackStory: React.FC<{ slide: number }> = ({ slide }) => {
  const S = SLIDES[slide];
  return <S />;
};
