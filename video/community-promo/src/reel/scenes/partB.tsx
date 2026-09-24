import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../../promo/anim";
import { C } from "../../promo/theme";
import { B } from "../beats";
import { Circled, Clip, Flash, INK, Motif, Stage, Struck } from "../fx";
import { Kicker, Num, win } from "./partA";

// ---------------------------------------------------------------- speaker
const S0 = 1170;
export const Speaker: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - S0;
  const photo = bounce(frame, fps, t(B.speakerName));

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/doctor-desk.mp4" darken={0.62} position="center 25%" />
      <Stage bg="transparent" grid={false}>
        <div style={{ display: "flex", alignItems: "center", gap: 34 }}>
          <div
            style={{
              width: 320,
              height: 320,
              borderRadius: 160,
              overflow: "hidden",
              border: `8px solid ${C.mint}`,
              flexShrink: 0,
              boxShadow: "0 26px 70px rgba(0,0,0,0.55)",
              opacity: Math.min(1, photo * 1.4),
              transform: `scale(${0.86 + photo * 0.14})`,
            }}
          >
            <Img
              src={staticFile("speaker.png")}
              style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "center 18%" }}
            />
          </div>
          <div style={riseStyle(enter(frame, t(B.speakerName) + 4, 8), 26)}>
            <div style={{ fontSize: 66, fontWeight: 800, letterSpacing: -2.2, color: "#fff", lineHeight: 1.02 }}>
              Евгения
              <br />
              Соколова
            </div>
            <div style={{ fontSize: 40, fontWeight: 800, color: C.mint, marginTop: 10 }}>
              эндокринолог
            </div>
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.chief), 8), 26),
            marginTop: 34,
            fontSize: 52,
            fontWeight: 800,
            letterSpacing: -1.4,
            color: "#fff",
            lineHeight: 1.1,
          }}
        >
          Главный врач клиники
          <br />в Санкт-Петербурге
        </div>

        <div style={{ marginTop: 30, display: "flex", flexWrap: "wrap", gap: 26, alignItems: "baseline" }}>
          <div style={{ opacity: Math.min(1, bounce(frame, fps, t(B.team)) * 1.6) }}>
            <Num size={86}>100+</Num>
            <span style={{ fontSize: 38, fontWeight: 700, color: "#fff", marginLeft: 14 }}>врачей</span>
          </div>
          <div style={{ opacity: Math.min(1, bounce(frame, fps, t(B.patients)) * 1.6) }}>
            <Circled at={t(B.patients) + 10} padX={22} padY={12} stroke={8}>
              <Num size={86}>35 000+</Num>
            </Circled>
            <span style={{ fontSize: 38, fontWeight: 700, color: "#fff", marginLeft: 16 }}>
              пациентов в год
            </span>
          </div>
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.expert), 8), 24),
            marginTop: 26,
            fontSize: 42,
            fontWeight: 800,
            color: "#fff",
          }}
        >
          Международный эксперт · обучает врачей в 20 странах
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- agenda
const A0 = 1918;
const AGENDA = [
  "Отёки, стресс, насыщение, сахарные качели",
  "С чего начинает врач",
  "Силовые после 30: сколько и как",
  "Два кейса: 28 и 35 лет",
];

export const Agenda: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - A0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/apple.mp4" darken={0.6} opacity={win(frame, 0, t(B.strength) - 20, 10)} position="center 30%" />
      <Clip src="clips/wraps.mp4" darken={0.6} opacity={win(frame, t(B.strength) - 20, 600, 10)} position="center 30%" />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.besides) - 8, 8), 18)}>
          <Kicker>Разберём</Kicker>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 22 }}>
          {AGENDA.map((row, i) => {
            const p = enter(frame, t(B.besides) + i * 4, 14);
            return (
              <div
                key={row}
                style={{
                  ...riseStyle(p, 28),
                  fontSize: 58,
                  lineHeight: 1.08,
                  fontWeight: 800,
                  letterSpacing: -1.8,
                  color: "#fff",
                  maxWidth: 900,
                }}
              >
                <span style={{ color: C.mint, marginRight: 14 }}>—</span>
                {row}
              </div>
            );
          })}
        </div>
      </Stage>
      <Flash at={t(B.strength) - 20} len={4} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- takeaways
const K0 = 2506;
const TAKEAWAYS = ["Схема застоя веса", "Алгоритм действий", "Привычки без силы воли", "Чек-лист к врачу"];

export const Takeaways: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - K0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/checklist.mp4" darken={0.62} loopFrames={380} position="center 35%" />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.scheme) - 10, 8), 18)}>
          <Kicker>Заберёте с собой</Kicker>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
          {TAKEAWAYS.map((item, i) => {
            const p = enter(frame, t(B.scheme) + i * 4, 14);
            return (
              <div key={item} style={{ ...riseStyle(p, 30), display: "flex", gap: 20, alignItems: "center" }}>
                <div
                  style={{
                    width: 54,
                    height: 54,
                    borderRadius: 27,
                    backgroundColor: C.mint,
                    color: C.ink,
                    fontSize: 32,
                    fontWeight: 900,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    flexShrink: 0,
                  }}
                >
                  ✓
                </div>
                <div style={{ fontSize: 60, lineHeight: 1.06, fontWeight: 800, letterSpacing: -1.8, color: "#fff" }}>
                  {item}
                </div>
              </div>
            );
          })}
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- no discipline
const N0 = 3002;
export const NoDiscipline: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - N0;
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/trx.mp4" darken={0.58} position="center 35%" />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.discipline) - 8, 8), 24)}>
          <Struck at={t(B.discipline) + 4}>
            <span style={{ fontSize: 92, fontWeight: 800, letterSpacing: -3, color: "#fff" }}>
              Дисциплина
            </span>
          </Struck>
        </div>
        <div style={{ ...riseStyle(enter(frame, t(B.discipline) + 10, 8), 24), marginTop: 10 }}>
          <Struck at={t(B.discipline) + 20}>
            <span style={{ fontSize: 92, fontWeight: 800, letterSpacing: -3, color: "#fff" }}>
              Мотивация
            </span>
          </Struck>
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.discipline) + 28, 8), 22),
            marginTop: 24,
            fontSize: 50,
            fontWeight: 800,
            color: C.mint,
          }}
        >
          об этом не будет
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- question
const Q0 = 3133;
export const Question: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - Q0;
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/notebook.mp4" darken={0.5} position="center 30%" />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.question) - 10, 8), 26),
            fontSize: 84,
            lineHeight: 1.04,
            fontWeight: 800,
            letterSpacing: -2.8,
            color: "#fff",
          }}
        >
          Ваш вопрос
        </div>
        <div style={{ marginTop: 12 }}>
          <Circled at={t(B.ownCase) - 6} padX={24} padY={14}>
            <span
              style={{
                fontSize: 84,
                fontWeight: 800,
                letterSpacing: -2.8,
                color: C.mint,
                display: "inline-block",
              }}
            >
              в эфире
            </span>
          </Circled>
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- final
const L0 = 3225;
export const Final: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - L0;
  const pill = bounce(frame, fps, t(B.link));

  return (
    <AbsoluteFill style={{ backgroundColor: C.blue }}>
      <Clip src="clips/laugh.mp4" darken={0.3} position="center 25%" />
      <AbsoluteFill style={{ backgroundColor: "rgba(43,69,240,0.45)" }} />
      <Motif kind="rings" color="rgba(255,255,255,0.35)" opacity={0.5} />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, 0, 8), 24),
            fontSize: 108,
            lineHeight: 1,
            fontWeight: 800,
            letterSpacing: -3.8,
            color: "#fff",
          }}
        >
          8 октября
        </div>
        <div style={{ marginTop: 10 }}>
          <Circled at={t(B.online)} padX={26} padY={14}>
            <span
              style={{
                fontSize: 108,
                lineHeight: 1,
                fontWeight: 800,
                letterSpacing: -3.8,
                color: C.mint,
                display: "inline-block",
              }}
            >
              18:00 МСК
            </span>
          </Circled>
        </div>
        <div
          style={{
            marginTop: 34,
            alignSelf: "flex-start",
            backgroundColor: "#fff",
            color: C.ink,
            borderRadius: 999,
            padding: "26px 44px",
            fontSize: 48,
            fontWeight: 800,
            letterSpacing: -1,
            opacity: Math.min(1, pill * 1.4),
            transform: `translateY(${(1 - pill) * 30}px)`,
          }}
        >
          Ссылка в шапке профиля
        </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};
