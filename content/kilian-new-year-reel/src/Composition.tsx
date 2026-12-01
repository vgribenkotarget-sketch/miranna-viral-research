import "./fonts.css";
import { AbsoluteFill, Series, interpolate, useVideoConfig, staticFile } from "remotion";
import { Video, Audio } from "@remotion/media";

// Сцены исходника: start — где начинается кадр в чистом видео (сек), dur — сколько держим (сек),
// y — центр подписи (на месте старой подписи; видео сдвинуто вниз на 42 px), text — фраза. Время подобрано по длине фразы.
// Раскладка: видео опущено ниже, сверху и под ним размытый фон из того же кадра, заголовок над головой; само видео (без верха исходника,
// где была красная плашка: строки 0–192 из 1280). Видео в масштабе 1,5 по ширине кадра, верх видео на VIDEO_TOP.
const CROP_TOP = 192;
const VIDEO_TOP = 330;
const SC = 1080 / 720;
type Scene = { start: number; dur: number; y: number; text: React.ReactNode };
const NB = (t: string) => <span style={{ whiteSpace: "nowrap" }}>{t}</span>;
export const SCENES: Scene[] = [
  { start: 0, dur: 2.8, y: 632, text: (<>Новые {NB("гирлянды-сосульки")} {NB("на ВБ.")} Блин, купить или распутать старые?</>) },
  { start: 3.105, dur: 2.0, y: 992, text: "А шторы перед Новым годом надо стирать?" },
  { start: 6.077, dur: 2.6, y: 1202, text: "Если завтра спорт и ПП, сколько успею скинуть до НГ?" },
  { start: 10.619, dur: 2.8, y: 652, text: "Надо успеть на ёлку с ребёнком, пока он снова не подхватил вирус" },
  { start: 13.858, dur: 2.3, y: 1202, text: (<>В этом году точно сделаю {NB("ПП-оливье")}. По-любому.</>) },
  { start: 17.13, dur: 2.8, y: 1222, text: "Где найти костюм снежинки на 116 см за три дня до утренника?" },
  { start: 20.102, dur: 2.8, y: 1302, text: "Воспитателю купить подарок отдельно или хватит общего от всей группы?" },
  { start: 23.241, dur: 2.2, y: 1272, text: "*ля, ещё же корпоратив" },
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

// Заголовок: минималистичная серая полупрозрачная плашка, белый текст; над видео, ниже шапки Instagram, не на лице.
const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 100, right: 100, top: 196, height: 118,
      background: "rgba(0,0,0,0.30)", borderRadius: 28,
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
              {/* фон: тот же кадр, размытый и затемнённый */}
              {/* фон: тот же кадр без верха с красной плашкой, размытый — продолжает картинку вверх */}
              <AbsoluteFill style={{ overflow: "hidden" }}>
                <Video src={staticFile("clean.mp4")} muted trimBefore={Math.round(s.start * 30) + 2}
                  style={{ position: "absolute", width: 1080 * 1.3, height: 1280 * SC * 1.3, left: -162, top: -CROP_TOP * SC * 1.3 - 120,
                    filter: "blur(40px) brightness(0.72)" }} />
              </AbsoluteFill>
              {/* само видео ниже заголовка */}
              <div style={{ position: "absolute", left: 0, right: 0, top: VIDEO_TOP, bottom: 0, overflow: "hidden",
                WebkitMaskImage: "linear-gradient(180deg, transparent 0px, #000 90px)", maskImage: "linear-gradient(180deg, transparent 0px, #000 90px)" }}>
                <Video src={staticFile("clean.mp4")} muted trimBefore={Math.round(s.start * 30) + 2}
                  style={{ position: "absolute", width: 1080, height: 1280 * SC, left: 0, top: -CROP_TOP * SC }} />
              </div>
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
