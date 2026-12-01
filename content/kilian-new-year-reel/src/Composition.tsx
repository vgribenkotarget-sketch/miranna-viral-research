import "./fonts.css";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing, staticFile } from "remotion";
import { Video } from "@remotion/media";

const BLUE = "#3D6AE8";
const LIME = "#D4FF3A";
const SRC_FPS = 29.947;

// Склейки исходника (сек) и центр по вертикали, где стояла старая подпись (в px 1080×1920)
type Line = { from: number; to: number; y: number; text: React.ReactNode };
const s = (t: number) => Math.round(t * 30);
const LINES: Line[] = [
  { from: 0, to: 3.1, y: 590, text: "На какую ёлку сходить с ребёнком, чтобы успеть между двумя ОРВИ?" },
  { from: 3.1, to: 6.08, y: 950, text: "Подарок ребёнку купить сейчас или ждать скидок и рисковать, что разберут?" },
  { from: 6.08, to: 10.62, y: 1160, text: (<>На ВБ появились <span style={{ whiteSpace: "nowrap" }}>гирлянды-сосульки</span>. Купить для фото или распутывать старые?</>) },
  { from: 10.62, to: 13.86, y: 610, text: "Когда учить стишок к утреннику, если утренник уже в пятницу?" },
  { from: 13.86, to: 17.13, y: 1160, text: "Меню на Новый год: оливье и шуба или в этом году без майонеза?" },
  { from: 17.13, to: 20.1, y: 1180, text: "Где найти костюм снежинки на 116 см за три дня до утренника?" },
  { from: 20.1, to: 23.24, y: 1260, text: "В родительском чате сбор на подарки воспитателю, учителю и тренеру. Сколько скидываем?" },
  {
    from: 23.24, to: 26.4, y: 1230,
    text: (<>А когда в этом списке<br />буду <span style={{ color: LIME }}>я</span>?</>),
  },
];

const Caption: React.FC<{ line: Line }> = ({ line }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, 8], [0, 1], { extrapolateRight: "clamp", easing: Easing.bezier(0.16, 1, 0.3, 1) });
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute", left: 70, right: 70, top: line.y, transform: `translateY(calc(-50% + ${(1 - p) * 24}px))`,
          opacity: p, textAlign: "center", color: "#fff",
          fontFamily: "'Golos Text'", fontWeight: 800, fontSize: 58, lineHeight: 1.18, letterSpacing: "-0.01em",
          textShadow: "0 2px 4px rgba(0,0,0,.75), 0 0 26px rgba(0,0,0,.6), 0 0 60px rgba(0,0,0,.45)",
          textWrap: "balance",
        }}
      >
        {line.text}
      </div>
    </AbsoluteFill>
  );
};

const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 10, right: 10, top: 128, height: 172,
      background: BLUE, borderRadius: 34, boxShadow: "0 18px 40px rgba(10,20,80,.35)",
      display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6,
      color: "#fff", fontFamily: "Unbounded", fontWeight: 800, letterSpacing: "-0.03em", lineHeight: 1.05, textAlign: "center",
    }}
  >
    <div style={{ fontSize: 50 }}>Моё новогоднее настроение</div>
    <div style={{ fontSize: 50, display: "flex", alignItems: "center", gap: 16 }}>
      <span style={{ background: LIME, color: "#14151C", borderRadius: 999, padding: "4px 26px 8px" }}>после 30-ти</span>
    </div>
  </div>
);

export const Reel: React.FC = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Video src={staticFile("clean.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    {LINES.map((l, i) => (
      <Sequence key={i} from={s(l.from)} durationInFrames={s(l.to) - s(l.from)} premountFor={30}>
        <Caption line={l} />
      </Sequence>
    ))}
    <Title />
  </AbsoluteFill>
);
