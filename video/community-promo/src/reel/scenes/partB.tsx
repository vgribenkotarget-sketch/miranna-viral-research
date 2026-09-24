import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, riseStyle } from "../../promo/anim";
import { C, F } from "../../promo/theme";
import { B } from "../beats";
import { Circled, Clip, Flash, INK, Motif, Stage, Struck } from "../fx";
import { Kicker, Num, win } from "./partA";

// ---------------------------------------------------------------- speaker
const S0 = 1477;
const STATS = [
  { value: "100+", label: "врачей в команде", at: B.team },
  { value: "35 000+", label: "пациентов в год", at: B.patients, ring: true },
  { value: "20", label: "стран", at: B.countries },
];

export const Speaker: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - S0;
  const card = bounce(frame, fps, t(B.speakerName));

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip
        src="clips/doctor-desk.mp4"
        darken={0.5}
        opacity={win(frame, 0, t(B.team) - 30, 12)}
        position="center 25%"
      />
      <Clip
        src="clips/doctor-desk.mp4"
        startFrom={300}
        darken={0.52}
        opacity={win(frame, t(B.rare) - 10, t(B.rare) + 200, 12)}
        position="center 40%"
      />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 26,
            opacity: Math.min(1, card * 1.4),
            transform: `translateY(${(1 - card) * 34}px)`,
          }}
        >
          <div
            style={{
              width: 186,
              height: 186,
              borderRadius: 93,
              overflow: "hidden",
              border: `5px solid ${C.mint}`,
              flexShrink: 0,
              boxShadow: "0 20px 50px rgba(0,0,0,0.5)",
            }}
          >
            <Img
              src={staticFile("speaker.png")}
              style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "center 20%" }}
            />
          </div>
          <div>
            <div
              style={{
                fontSize: 58,
                fontWeight: 800,
                letterSpacing: -2,
                color: "#fff",
                whiteSpace: "nowrap",
              }}
            >
              Евгения Соколова
            </div>
            <div style={{ fontSize: 36, fontWeight: 800, color: C.mint, marginTop: 6 }}>
              врач-эндокринолог
            </div>
            <div
              style={{
                fontSize: 34,
                fontWeight: 600,
                color: "rgba(255,255,255,0.82)",
                marginTop: 10,
                opacity: enter(frame, t(B.chief), 8),
              }}
            >
              главный врач клиники, Санкт-Петербург
            </div>
          </div>
        </div>

        <div style={{ marginTop: 34, display: "flex", flexDirection: "column", gap: 14 }}>
          {STATS.map((s) => {
            const p = bounce(frame, fps, t(s.at));
            const number = <Num size={82}>{s.value}</Num>;
            return (
              <div
                key={s.value}
                style={{
                  display: "flex",
                  alignItems: "baseline",
                  gap: 22,
                  opacity: Math.min(1, p * 1.6),
                  transform: `translateX(${(1 - p) * 46}px)`,
                }}
              >
                <div style={{ minWidth: 290 }}>
                  {s.ring ? (
                    <Circled at={t(s.at) + 12} padX={26} padY={12} stroke={9}>
                      {number}
                    </Circled>
                  ) : (
                    number
                  )}
                </div>
                <div style={{ fontSize: 36, fontWeight: 700, color: "#fff" }}>{s.label}</div>
              </div>
            );
          })}
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.masters), 10), 26),
            marginTop: 26,
            fontSize: 34,
            fontWeight: 700,
            color: "#fff",
            borderLeft: `6px solid ${C.blue}`,
            paddingLeft: 20,
            maxWidth: 820,
            lineHeight: 1.2,
          }}
        >
          Магистратура Public Health Sciences, ИТМО
        </div>

        <div
          style={{
            ...riseStyle(enter(frame, t(B.rare), 12), 28),
            marginTop: 24,
            fontFamily: F.serif,
            fontStyle: "italic",
            fontSize: 44,
            lineHeight: 1.2,
            color: C.mint,
            maxWidth: 860,
          }}
        >
          Объясняет биохимию нормальным языком
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- agenda
const A0 = 2225;
const CHIPS = [
  { text: "Отёки", at: B.oedema },
  { text: "Стресс", at: B.stress },
  { text: "Насыщение", at: B.satiety },
  { text: "Сахарные качели", at: B.swings },
];

export const Agenda: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - A0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/apple.mp4" darken={0.5} opacity={win(frame, 0, t(B.doctorFirst) - 40, 10)} position="center 30%" />
      <Clip src="clips/wraps.mp4" darken={0.48} opacity={win(frame, t(B.strength) - 16, t(B.strength) + 46, 8)} position="center 30%" />
      <Clip src="clips/boxjump.mp4" darken={0.48} opacity={win(frame, t(B.strength) + 46, t(B.cases) - 16, 8)} position="center 40%" />
      <Clip src="clips/tape.mp4" darken={0.44} opacity={win(frame, t(B.cases) - 16, 600, 10)} position="center 35%" />
      <Motif kind="rings" color={C.mint} opacity={win(frame, t(B.ages), 600, 14) * 0.5} />

      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.besides) - 6, 8), 18)}>
          <Kicker>Разберём</Kicker>
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.besides), 10), 24),
            fontSize: 52,
            fontWeight: 800,
            letterSpacing: -1.6,
            color: "#fff",
            maxWidth: 880,
            lineHeight: 1.08,
          }}
        >
          Что ещё держит вес
        </div>

        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, marginTop: 22 }}>
          {CHIPS.map((chip, i) => {
            const p = bounce(frame, fps, t(chip.at));
            return (
              <div
                key={chip.text}
                style={{
                  backgroundColor: i % 2 === 0 ? C.blue : "rgba(255,255,255,0.12)",
                  border: "2px solid rgba(255,255,255,0.22)",
                  color: "#fff",
                  borderRadius: 999,
                  padding: "14px 26px",
                  fontSize: 34,
                  fontWeight: 800,
                  opacity: Math.min(1, p * 1.6),
                  transform: `scale(${0.84 + p * 0.16})`,
                }}
              >
                {chip.text}
              </div>
            );
          })}
        </div>

        <div style={{ marginTop: 24, display: "flex", flexDirection: "column", gap: 12 }}>
          {[
            { text: "С чего начинает врач", at: B.doctorFirst },
            { text: "Силовые после 30: сколько и как", at: B.strength },
          ].map((row) => (
            <div
              key={row.text}
              style={{
                ...riseStyle(enter(frame, t(row.at), 10), 26),
                backgroundColor: "rgba(0,0,0,0.5)",
                borderLeft: `6px solid ${C.mint}`,
                borderRadius: 18,
                padding: "16px 22px",
                fontSize: 36,
                fontWeight: 800,
                color: "#fff",
              }}
            >
              {row.text}
            </div>
          ))}
        </div>

        <div style={{ marginTop: 28, display: "flex", alignItems: "baseline", gap: 20 }}>
          <div
            style={{
              opacity: Math.min(1, bounce(frame, fps, t(B.ages)) * 1.6),
              transform: `translateY(${(1 - bounce(frame, fps, t(B.ages))) * 30}px)`,
            }}
          >
            <Circled at={t(B.ages) + 14} padX={26} padY={12}>
              <Num size={96}>28 и 35</Num>
            </Circled>
          </div>
          <div
            style={{
              fontSize: 34,
              fontWeight: 700,
              color: "#fff",
              maxWidth: 380,
              lineHeight: 1.15,
              opacity: enter(frame, t(B.cases), 10),
            }}
          >
            два кейса с цифрами
          </div>
        </div>
      </Stage>
      <Flash at={t(B.strength) - 16} len={4} />
      <Flash at={t(B.cases) - 16} color={C.mint} len={4} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- takeaways
const K0 = 2814;
const TAKEAWAYS = [
  { text: "Схема застоя веса по симптомам", at: B.scheme },
  { text: "Алгоритм: что корректировать первым", at: B.algorithm },
  { text: "Привычки без силы воли", at: B.habits },
  { text: "Чек-лист: когда идти к врачу", at: B.checklist },
];

export const Takeaways: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - K0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/checklist.mp4" darken={0.52} loopFrames={380} position="center 35%" />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.scheme) - 8, 8), 18)}>
          <Kicker>Заберёте с собой</Kicker>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 20 }}>
          {TAKEAWAYS.map((item) => {
            const p = enter(frame, t(item.at), 10);
            return (
              <div
                key={item.text}
                style={{ ...riseStyle(p, 28), display: "flex", gap: 18, alignItems: "center" }}
              >
                <div
                  style={{
                    width: 48,
                    height: 48,
                    borderRadius: 24,
                    backgroundColor: C.mint,
                    color: C.ink,
                    fontSize: 28,
                    fontWeight: 900,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    flexShrink: 0,
                  }}
                >
                  ✓
                </div>
                <div style={{ fontSize: 42, lineHeight: 1.16, fontWeight: 800, color: "#fff", maxWidth: 780 }}>
                  {item.text}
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
const N0 = 3307;
export const NoDiscipline: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - N0;
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/trx.mp4" darken={0.55} position="center 35%" />
      <Stage bg="transparent" grid={false}>
        <div style={riseStyle(enter(frame, t(B.discipline) - 8, 8), 24)}>
          <Struck at={t(B.discipline) + 6}>
            <span style={{ fontSize: 86, fontWeight: 800, letterSpacing: -3, color: "#fff" }}>
              Дисциплина
            </span>
          </Struck>
        </div>
        <div style={{ ...riseStyle(enter(frame, t(B.discipline) + 18, 8), 24), marginTop: 12 }}>
          <Struck at={t(B.discipline) + 30}>
            <span style={{ fontSize: 86, fontWeight: 800, letterSpacing: -3, color: "#fff" }}>
              Мотивация
            </span>
          </Struck>
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.discipline) + 42, 10), 24),
            marginTop: 26,
            fontSize: 46,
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
const Q0 = 3436;
export const Question: React.FC = () => {
  const frame = useCurrentFrame();
  const t = (abs: number) => abs - Q0;
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/notebook.mp4" darken={0.44} position="center 30%" />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.question), 10), 28),
            fontSize: 80,
            lineHeight: 1.06,
            fontWeight: 800,
            letterSpacing: -2.6,
            color: "#fff",
          }}
        >
          Ваш вопрос
        </div>
        <div style={{ marginTop: 14 }}>
          <Circled at={t(B.ownCase)} padX={26} padY={12}>
            <span
              style={{
                fontSize: 80,
                lineHeight: 1.06,
                fontWeight: 800,
                letterSpacing: -2.6,
                color: C.mint,
                display: "inline-block",
                opacity: enter(frame, t(B.ownCase) - 10, 8),
              }}
            >
              в прямом эфире
            </span>
          </Circled>
        </div>
      </Stage>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- final
const L0 = 3532;
export const Final: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = (abs: number) => abs - L0;
  const pill = bounce(frame, fps, t(B.link));

  return (
    <AbsoluteFill style={{ backgroundColor: C.blue }}>
      <Clip src="clips/laugh.mp4" darken={0.28} position="center 25%" />
      <AbsoluteFill style={{ backgroundColor: "rgba(43,69,240,0.45)" }} />
      <Stage bg="transparent" grid={false}>
        <div
          style={{
            ...riseStyle(enter(frame, 0, 10), 26),
            fontSize: 104,
            lineHeight: 1,
            fontWeight: 800,
            letterSpacing: -3.6,
            color: "#fff",
          }}
        >
          8 октября
        </div>
        <div style={{ marginTop: 10 }}>
          <Circled at={t(B.online) + 6} padX={26} padY={12}>
            <span
              style={{
                fontSize: 104,
                lineHeight: 1,
                fontWeight: 800,
                letterSpacing: -3.6,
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
            ...riseStyle(enter(frame, t(B.online), 8), 22),
            marginTop: 26,
            fontSize: 42,
            fontWeight: 800,
            color: "rgba(255,255,255,0.9)",
          }}
        >
          онлайн, в Zoom
        </div>
        <div
          style={{
            marginTop: 34,
            alignSelf: "flex-start",
            backgroundColor: "#fff",
            color: C.ink,
            borderRadius: 999,
            padding: "26px 42px",
            fontSize: 46,
            fontWeight: 800,
            letterSpacing: -1,
            opacity: Math.min(1, pill * 1.4),
            transform: `translateY(${(1 - pill) * 34}px)`,
          }}
        >
          Ссылка в шапке профиля
        </div>
        <div
          style={{
            ...riseStyle(enter(frame, t(B.waiting), 10), 22),
            marginTop: 26,
            fontSize: 44,
            fontWeight: 800,
            color: C.mint,
          }}
        >
          Ждём вас
        </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};
