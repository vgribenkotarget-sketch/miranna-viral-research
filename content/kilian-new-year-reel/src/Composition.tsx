import "./fonts.css";
import { AbsoluteFill, Series, interpolate, useVideoConfig, staticFile } from "remotion";
import { Video, Audio } from "@remotion/media";

// Сцены исходника: start — где начинается кадр в чистом видео (сек), dur — сколько держим (сек),
// y — центр подписи (на месте старой подписи с учётом увеличения; ёлка — ниже, чтобы не закрыть лицо), text — фраза. Время подобрано по длине фразы.
// Верх исходника (строки 0–192 из 1280, где была красная плашка) обрезан: кадр чуть увеличен, полосы нет.
const CROP_TOP = 192;
const Z = 1920 / (1280 - CROP_TOP);
const VW = 720 * Z, VH = 1280 * Z;
type Scene = { start: number; dur: number; y: number; text: React.ReactNode };
const NB = (t: string) => <span style={{ whiteSpace: "nowrap" }}>{t}</span>;
export const SCENES: Scene[] = [
  { start: 0, dur: 2.8, y: 425, text: (<>Новые {NB("гирлянды-сосульки")} {NB("на ВБ.")} Блин, купить или распутать старые?</>) },
  { start: 3.105, dur: 2.0, y: 775, text: "А шторы перед Новым годом надо стирать?" },
  { start: 6.077, dur: 2.6, y: 1023, text: "Если завтра спорт и ПП, сколько успею скинуть до НГ?" },
  { start: 10.619, dur: 2.8, y: 1290, text: "Надо успеть на ёлку с ребёнком, пока он снова не подхватил вирус" },
  { start: 13.858, dur: 2.3, y: 1023, text: (<>В этом году точно сделаю {NB("ПП-оливье")}. По-любому.</>) },
  { start: 17.13, dur: 2.8, y: 1047, text: "Где найти костюм снежинки на 116 см за три дня до утренника?" },
  { start: 20.102, dur: 2.8, y: 1141, text: "Воспитателю купить подарок отдельно или хватит общего от всей группы?" },
  { start: 23.241, dur: 2.2, y: 1106, text: "*ля, ещё же корпоратив" },
];
export const TOTAL = SCENES.reduce((a, s) => a + Math.round(s.dur * 30), 0);

// Фраза появляется сразу со сменой кадра (как в референсе): без плавного входа, чтобы под ней не мелькал фон
const Caption: React.FC<{ y: number; text: React.ReactNode }> = ({ y, text }) => (
  <div
    style={{
      // безопасная зона Reels: по 130 px с каждой стороны, текст переносится, а не уходит к краям
      position: "absolute", left: 130, right: 130, top: y, transform: "translateY(-50%)",
      textAlign: "center", color: "#fff",
      fontFamily: "'Golos Text'", fontWeight: 800, fontSize: 52, lineHeight: 1.18, letterSpacing: "-0.01em",
      textShadow: "0 2px 4px rgba(0,0,0,.75), 0 0 26px rgba(0,0,0,.6), 0 0 60px rgba(0,0,0,.45)",
      textWrap: "balance",
    }}
  >
    {text}
  </div>
);

// Заголовок ниже шапки Instagram (ник + аудио перекрывают верх ~200 px), поверх волос, как в референсе.
// Заголовок «как у обычного человека»: замыленная полоса (bar.py) + полупрозрачная тёмная плашка, белый текст
const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 100, right: 100, top: 200, height: 118,
      background: "rgba(20,20,24,0.42)", backdropFilter: "blur(14px)", WebkitBackdropFilter: "blur(14px)", borderRadius: 28,
      display: "flex", alignItems: "center", justifyContent: "center", padding: "0 36px",
      color: "#fff", fontFamily: "'Golos Text'", fontWeight: 800, fontSize: 44, lineHeight: 1.12, textAlign: "center",
      textShadow: "0 2px 6px rgba(0,0,0,.45)", textWrap: "balance",
    }}
  >
    Моё новогоднее настроение после 30-ти
  </div>
);

export const Reel: React.FC = () => {
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Series>
        {SCENES.map((s, i) => (
          <Series.Sequence key={i} durationInFrames={Math.round(s.dur * 30)} premountFor={30}>
            <AbsoluteFill>
              <Video src={staticFile("clean.mp4")} muted trimBefore={Math.round(s.start * 30) + 2}
                style={{ position: "absolute", width: VW, height: VH, left: (1080 - VW) / 2, top: -CROP_TOP * Z }} />
              <Caption y={s.y} text={s.text} />
            </AbsoluteFill>
          </Series.Sequence>
        ))}
      </Series>
      <Audio src={staticFile("audio.m4a")}
        volume={(f) => interpolate(f, [durationInFrames - 18, durationInFrames - 1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
      <Title />
    </AbsoluteFill>
  );
};
