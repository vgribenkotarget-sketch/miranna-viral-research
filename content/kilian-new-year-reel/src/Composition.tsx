import "./fonts.css";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing, staticFile } from "remotion";
import { Video } from "@remotion/media";


// Склейки исходника (сек) и центр по вертикали, где стояла старая подпись (в px 1080×1920)
type Line = { from: number; to: number; y: number; text: React.ReactNode };
const s = (t: number) => Math.round(t * 30);
const NB = (t: string) => <span style={{ whiteSpace: "nowrap" }}>{t}</span>;
const LINES: Line[] = [
  { from: 0, to: 3.1, y: 590, text: (<>На ВБ появились {NB("гирлянды-сосульки")}. Купить для фото или распутывать старые?</>) },
  { from: 3.1, to: 6.08, y: 950, text: "А шторы надо стирать перед Новым годом?" },
  { from: 6.08, to: 10.62, y: 1160, text: "Интересно, если сейчас начать заниматься спортом и правильно питаться, сколько килограмм можно скинуть до НГ?" },
  { from: 10.62, to: 13.86, y: 610, text: "Надо успеть сходить с\u00a0ребёнком на ёлку, пока он снова не подхватил вирус" },
  { from: 13.86, to: 17.13, y: 1160, text: (<>В этом году надо сделать {NB("ПП-оливье")}, по-любому.</>) },
  { from: 17.13, to: 20.1, y: 1180, text: "Где найти костюм снежинки на\u00a0116\u00a0см за три дня до утренника?" },
  { from: 20.1, to: 23.24, y: 1260, text: "Воспитателю купить подарок отдельно или хватит общего от всей группы?" },
  { from: 23.24, to: 26.4, y: 1230, text: "*ля, ещё же корпоратив" },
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

// Заголовок «как у обычного человека»: замыленная полоса из bar.py + полупрозрачная тёмная плашка, простой белый текст
const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 30, right: 30, top: 128, height: 170,
      background: "rgba(0,0,0,0.30)", borderRadius: 30,
      display: "flex", alignItems: "center", justifyContent: "center", padding: "0 40px",
      color: "#fff", fontFamily: "'Golos Text'", fontWeight: 800, fontSize: 58, lineHeight: 1.12, textAlign: "center",
      textShadow: "0 2px 6px rgba(0,0,0,.45)", textWrap: "balance",
    }}
  >
    Моё новогоднее настроение после 30-ти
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
