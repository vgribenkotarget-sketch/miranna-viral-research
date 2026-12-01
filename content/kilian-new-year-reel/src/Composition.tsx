import "./fonts.css";
import { AbsoluteFill, Series, interpolate, useVideoConfig, staticFile } from "remotion";
import { Video, Audio } from "@remotion/media";

// Сцены исходника: start — где начинается кадр в чистом видео (сек), dur — сколько держим (сек),
// y — центр подписи (на месте старой подписи; видео сдвинуто вниз на 132 px), text — фраза. Время подобрано по длине фразы.
// Раскладка «мем»: сверху размытый фон из того же кадра с заголовком, ниже — само видео (без верха исходника,
// где была красная плашка: строки 0–192 из 1280). Видео в масштабе 1,5 по ширине кадра, верх видео на VIDEO_TOP.
const CROP_TOP = 192;
const VIDEO_TOP = 420;
const SC = 1080 / 720;
type Scene = { start: number; dur: number; y: number; text: React.ReactNode };
const NB = (t: string) => <span style={{ whiteSpace: "nowrap" }}>{t}</span>;
export const SCENES: Scene[] = [
  { start: 0, dur: 2.8, y: 722, text: (<>Новые {NB("гирлянды-сосульки")} {NB("на ВБ.")} Блин, купить или распутать старые?</>) },
  { start: 3.105, dur: 2.0, y: 1082, text: "А шторы перед Новым годом надо стирать?" },
  { start: 6.077, dur: 2.6, y: 1292, text: "Если завтра спорт и ПП, сколько успею скинуть до НГ?" },
  { start: 10.619, dur: 2.8, y: 742, text: "Надо успеть на ёлку с ребёнком, пока он снова не подхватил вирус" },
  { start: 13.858, dur: 2.3, y: 1292, text: (<>В этом году точно сделаю {NB("ПП-оливье")}. По-любому.</>) },
  { start: 17.13, dur: 2.8, y: 1312, text: "Где найти костюм снежинки на 116 см за три дня до утренника?" },
  { start: 20.102, dur: 2.8, y: 1392, text: "Воспитателю купить подарок отдельно или хватит общего от всей группы?" },
  { start: 23.241, dur: 2.2, y: 1362, text: "*ля, ещё же корпоратив" },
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

// Заголовок на размытом фоне над видео: ниже шапки Instagram (~200 px) и не на лице персонажа.
const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 90, right: 90, top: 200, height: VIDEO_TOP - 200,
      display: "flex", alignItems: "center", justifyContent: "center",
      color: "#fff", fontFamily: "'Golos Text'", fontWeight: 800, fontSize: 54, lineHeight: 1.15, textAlign: "center",
      textShadow: "0 2px 10px rgba(0,0,0,.5)", textWrap: "balance",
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
              <Video src={staticFile("clean.mp4")} muted trimBefore={Math.round(s.start * 30) + 2}
                style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "blur(38px) brightness(0.5)", transform: "scale(1.25)" }} />
              {/* само видео ниже заголовка */}
              <div style={{ position: "absolute", left: 0, right: 0, top: VIDEO_TOP, bottom: 0, overflow: "hidden", boxShadow: "0 -20px 50px rgba(0,0,0,.45)" }}>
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
