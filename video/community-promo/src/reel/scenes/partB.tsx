import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { bounce, enter, EASE_OUT, riseStyle } from "../../promo/anim";
import { C, F } from "../../promo/theme";
import { Annotate, Clip, Flash, INK, Mark, Motif, Stage } from "../fx";

const Kicker: React.FC<{ children: React.ReactNode; color?: string }> = ({
  children,
  color = C.mint,
}) => (
  <div
    style={{
      fontSize: 30,
      fontWeight: 800,
      letterSpacing: 3,
      textTransform: "uppercase",
      color,
      marginBottom: 30,
    }}
  >
    {children}
  </div>
);

/** Opacity envelope for a footage insert. */
const window = (frame: number, inAt: number, outAt: number, len = 10) =>
  interpolate(frame, [inAt, inAt + len, outAt, outAt + len], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

const STATS = [
  { value: "100+", label: "врачей в команде", at: 198 },
  { value: "35 000+", label: "пациентов в год", at: 262 },
  { value: "20", label: "стран, где она обучает эндокринологов", at: 344 },
];

export const Speaker: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const card = bounce(frame, fps, 4);

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip
        src="clips/doctor-desk.mp4"
        darken={0.46}
        opacity={window(frame, 0, 150, 12)}
        position="center 25%"
      />
      <Clip
        src="clips/doctor-desk.mp4"
        darken={0.5}
        startFrom={260}
        opacity={window(frame, 430, 560, 12)}
        position="center 40%"
      />
      <Stage bg="transparent" grid={false}>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 28,
          opacity: Math.min(1, card * 1.3),
          transform: `translateY(${(1 - card) * 40}px)`,
        }}
      >
        <div
          style={{
            width: 190,
            height: 190,
            borderRadius: 95,
            overflow: "hidden",
            border: `5px solid ${C.mint}`,
            flexShrink: 0,
            boxShadow: "0 20px 50px rgba(0,0,0,0.45)",
          }}
        >
          <Img
            src={staticFile("speaker.png")}
            style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "center 22%" }}
          />
        </div>
        <div>
          <div style={{ fontSize: 60, fontWeight: 800, letterSpacing: -2, color: "#fff", whiteSpace: "nowrap" }}>
            Евгения Соколова
          </div>
          <div style={{ fontSize: 38, fontWeight: 700, color: C.mint, marginTop: 8 }}>
            врач-эндокринолог
          </div>
        </div>
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 108, 16), 30),
          marginTop: 30,
          fontSize: 42,
          fontWeight: 600,
          color: "rgba(255,255,255,0.78)",
          maxWidth: 860,
          lineHeight: 1.25,
        }}
      >
        Главный врач клиники в Санкт-Петербурге
      </div>

      <Annotate
        kind="circle"
        at={280}
        duration={16}
        color={C.mint}
        width={430}
        height={122}
        stroke={9}
        style={{ left: 42, top: 634 }}
      />
      <div style={{ marginTop: 40, display: "flex", flexDirection: "column", gap: 20 }}>
        {STATS.map((s) => {
          const p = bounce(frame, fps, s.at);
          return (
            <div
              key={s.value}
              style={{
                display: "flex",
                alignItems: "baseline",
                gap: 26,
                opacity: Math.min(1, p * 1.4),
                transform: `translateX(${(1 - p) * 60}px)`,
              }}
            >
              <div
                style={{
                  fontSize: 92,
                  fontWeight: 800,
                  color: C.mint,
                  letterSpacing: -3,
                  fontVariantNumeric: "tabular-nums",
                  minWidth: 300,
                }}
              >
                {s.value}
              </div>
              <div style={{ fontSize: 40, fontWeight: 600, color: "#fff", lineHeight: 1.2 }}>
                {s.label}
              </div>
            </div>
          );
        })}
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 462, 18), 34),
          marginTop: 34,
          fontSize: 40,
          fontWeight: 700,
          color: "#fff",
          maxWidth: 880,
          lineHeight: 1.26,
          borderLeft: `6px solid ${C.blue}`,
          paddingLeft: 24,
        }}
      >
        Руководит первой в России магистратурой
        <br />
        по общественному здоровью
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 578, 20), 36),
          marginTop: 34,
          fontFamily: F.serif,
          fontStyle: "italic",
          fontSize: 48,
          lineHeight: 1.24,
          color: C.mint,
          maxWidth: 900,
        }}
      >
        Знает и мировую науку, и то, с чем женщины реально приходят на приём
      </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};

const CHIPS = ["Отёки", "Стресс", "Нарушения насыщения", "Сахарные качели"];

export const Agenda: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/meal.mp4" darken={0.48} opacity={window(frame, 0, 100, 10)} position="center 30%" />
      <Clip src="clips/apple.mp4" darken={0.46} opacity={window(frame, 100, 205, 10)} position="center 30%" />
      <Clip src="clips/wraps.mp4" darken={0.46} opacity={window(frame, 378, 424, 8)} position="center 30%" />
      <Clip src="clips/trx.mp4" darken={0.46} opacity={window(frame, 424, 462, 8)} position="center 35%" />
      <Clip src="clips/boxjump.mp4" darken={0.46} opacity={window(frame, 462, 496, 8)} position="center 40%" />
      <Clip src="clips/tape.mp4" darken={0.44} opacity={window(frame, 496, 640, 10)} position="center 35%" />
      <Motif kind="rings" color={C.mint} opacity={window(frame, 500, 620, 14) * 0.6} />
      <Stage bg="transparent" grid={false}>
      <div style={riseStyle(enter(frame, 0, 12), 20)}>
        <Kicker>Разберём</Kicker>
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 6, 14), 26),
          fontSize: 50,
          fontWeight: 800,
          letterSpacing: -1.6,
          color: "#fff",
          maxWidth: 900,
          lineHeight: 1.1,
        }}
      >
        Что кроме калорий может удерживать вес
      </div>

      <div style={{ display: "flex", flexWrap: "wrap", gap: 12, marginTop: 24 }}>
        {CHIPS.map((chip, i) => {
          const p = bounce(frame, fps, 62 + i * 30);
          return (
            <div
              key={chip}
              style={{
                backgroundColor: i % 2 === 0 ? C.blue : "rgba(255,255,255,0.1)",
                border: "2px solid rgba(255,255,255,0.18)",
                color: "#fff",
                borderRadius: 999,
                padding: "13px 24px",
                fontSize: 31,
                fontWeight: 700,
                opacity: Math.min(1, p * 1.4),
                transform: `scale(${0.86 + p * 0.14})`,
              }}
            >
              {chip}
            </div>
          );
        })}
      </div>

      <div
        style={{
          ...riseStyle(enter(frame, 208, 16), 26),
          marginTop: 22,
          fontSize: 34,
          fontWeight: 600,
          color: "rgba(255,255,255,0.78)",
        }}
      >
        Что из этого правда влияет и как именно
      </div>

      <div style={{ marginTop: 22, display: "flex", flexDirection: "column", gap: 12 }}>
        {[
          { text: "С чего начинает врач, а что проверять бессмысленно", at: 270 },
          { text: "Силовые: сколько нужно и как начать после 30", at: 400 },
        ].map((row) => {
          const p = enter(frame, row.at, 16);
          return (
            <div
              key={row.text}
              style={{
                ...riseStyle(p, 30),
                backgroundColor: "rgba(255,255,255,0.08)",
                borderRadius: 20,
                padding: "18px 24px",
                fontSize: 33,
                fontWeight: 700,
                color: "#fff",
                lineHeight: 1.2,
              }}
            >
              {row.text}
            </div>
          );
        })}
      </div>

      <Annotate
        kind="circle"
        at={512}
        duration={16}
        color={C.mint}
        width={520}
        height={190}
        stroke={10}
        style={{ left: 46, top: 880 }}
      />
      <div
        style={{
          marginTop: 30,
          display: "flex",
          flexDirection: "column",
          alignItems: "flex-start",
          gap: 4,
          opacity: Math.min(1, bounce(frame, fps, 492) * 1.4),
          transform: `translateY(${(1 - bounce(frame, fps, 492)) * 40}px)`,
        }}
      >
        <div
          style={{
            fontSize: 92,
            fontWeight: 800,
            color: C.mint,
            letterSpacing: -3.4,
            fontVariantNumeric: "tabular-nums",
          }}
        >
          28 и 35
        </div>
        <div style={{ fontSize: 36, fontWeight: 600, color: "#fff", maxWidth: 560, lineHeight: 1.2 }}>
          два клинических кейса, с цифрами и сроками
        </div>
      </div>
      </Stage>
      <Flash at={100} len={4} />
      <Flash at={378} len={4} />
      <Flash at={424} len={4} />
      <Flash at={462} len={4} />
      <Flash at={496} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};

const TAKEAWAYS = [
  { text: "Схема застоя веса по симптомам", at: 8, mark: "поймёте, какой сценарий про вас" },
  { text: "Алгоритм: что корректировать первым, а на что не тратить силы и деньги", at: 118 },
  { text: "Приёмы, как закрепить новое действие без силы воли", at: 308 },
  { text: "Чек-лист: когда идти к врачу и что делать не нужно", at: 404 },
];

export const Takeaways: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/checklist.mp4" darken={0.5} loopFrames={380} position="center 35%" />
      <Stage bg="transparent" grid={false}>
      <div style={riseStyle(enter(frame, 0, 12), 20)}>
        <Kicker color={C.mint}>Заберёте с собой</Kicker>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
        {TAKEAWAYS.map((item) => {
          const p = enter(frame, item.at, 16);
          return (
            <div
              key={item.text}
              style={{ ...riseStyle(p, 34), display: "flex", gap: 20, alignItems: "flex-start" }}
            >
              <div
                style={{
                  width: 52,
                  height: 52,
                  borderRadius: 26,
                  backgroundColor: C.mint,
                  color: C.ink,
                  fontSize: 30,
                  fontWeight: 900,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  flexShrink: 0,
                }}
              >
                ✓
              </div>
              <div
                style={{
                  fontSize: 44,
                  lineHeight: 1.24,
                  fontWeight: 700,
                  color: "#fff",
                  maxWidth: 800,
                }}
              >
                {item.text}
                {item.mark ? (
                  <>
                    {" "}
                    <Mark at={item.at + 26} color={C.mint}>
                      {item.mark}
                    </Mark>
                  </>
                ) : null}
              </div>
            </div>
          );
        })}
      </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};

export const NoDiscipline: React.FC = () => {
  const frame = useCurrentFrame();
  const strike = interpolate(frame, [16, 34], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE_OUT,
  });
  return (
    <Stage>
      <div
        style={{
          ...riseStyle(enter(frame, 0, 10), 26),
          fontSize: 92,
          lineHeight: 1.06,
          fontWeight: 800,
          letterSpacing: -3,
          color: "#fff",
          maxWidth: 900,
        }}
      >
        <span style={{ position: "relative", display: "inline-block" }}>
          Дисциплина и мотивация
          <span
            style={{
              position: "absolute",
              left: 0,
              top: "54%",
              height: 8,
              width: `${strike}%`,
              backgroundColor: C.coral,
              borderRadius: 4,
            }}
          />
        </span>
        <br />
        <span style={{ color: C.mint }}>об этом говорить не будем</span>
      </div>
    </Stage>
  );
};

export const Question: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Clip src="clips/notebook.mp4" darken={0.44} position="center 30%" />
      <Stage bg="transparent" grid={false}>
      <div
        style={{
          ...riseStyle(enter(frame, 0, 12), 30),
          fontSize: 88,
          lineHeight: 1.06,
          fontWeight: 800,
          letterSpacing: -3,
          color: "#fff",
          maxWidth: 900,
        }}
      >
        Ваш вопрос —<br />в прямом эфире
      </div>
      <Annotate
        kind="circle"
        at={28}
        duration={16}
        color={C.mint}
        width={640}
        height={170}
        stroke={10}
        style={{ left: 50, top: 570 }}
      />
      <div
        style={{
          ...riseStyle(enter(frame, 62, 16), 28),
          marginTop: 30,
          fontSize: 46,
          fontWeight: 600,
          color: "rgba(255,255,255,0.78)",
          maxWidth: 820,
          lineHeight: 1.25,
        }}
      >
        разберёте собственный случай с доктором
      </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};

export const Final: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pill = bounce(frame, fps, 34);
  return (
    <AbsoluteFill style={{ backgroundColor: C.blue }}>
      <Clip src="clips/laugh.mp4" darken={0.3} position="center 25%" />
      <AbsoluteFill style={{ backgroundColor: "rgba(43,69,240,0.42)" }} />
      <Stage bg="transparent" grid={false}>
      <div
        style={{
          ...riseStyle(enter(frame, 0, 12), 30),
          fontSize: 116,
          lineHeight: 1,
          fontWeight: 800,
          letterSpacing: -4,
          color: "#fff",
        }}
      >
        8 октября
        <br />
        <span style={{ color: C.mint }}>18:00 МСК</span>
      </div>
      <Annotate
        kind="circle"
        at={18}
        duration={16}
        color={C.mint}
        width={590}
        height={118}
        stroke={11}
        style={{ left: 42, top: 578 }}
      />
      <div
        style={{
          ...riseStyle(enter(frame, 30, 14), 26),
          marginTop: 28,
          fontSize: 44,
          fontWeight: 700,
          color: "rgba(255,255,255,0.85)",
        }}
      >
        Онлайн, в Zoom
      </div>
      <div
        style={{
          marginTop: 44,
          alignSelf: "flex-start",
          backgroundColor: "#fff",
          color: C.ink,
          borderRadius: 999,
          padding: "28px 44px",
          fontSize: 48,
          fontWeight: 800,
          letterSpacing: -1,
          opacity: Math.min(1, pill * 1.3),
          transform: `translateY(${(1 - pill) * 40}px)`,
        }}
      >
        Ссылка в шапке профиля
      </div>
      </Stage>
      <Flash at={0} color={C.mint} len={5} />
    </AbsoluteFill>
  );
};
