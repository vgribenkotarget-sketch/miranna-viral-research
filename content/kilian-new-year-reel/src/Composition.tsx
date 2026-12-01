import "./fonts.css";
import { AbsoluteFill, Series, interpolate, useVideoConfig, staticFile } from "remotion";
import { Video, Audio } from "@remotion/media";

// Сцены исходника: start — где начинается кадр в чистом видео (сек), dur — сколько держим (сек),
// y — центр подписи (на месте старой подписи), text — фраза. Время подобрано по длине фразы.
type Scene = { start: number; dur: number; y: number; text: React.ReactNode };
const NB = (t: string) => <span style={{ whiteSpace: "nowrap" }}>{t}</span>;
export const SCENES: Scene[] = [
  { start: 0, dur: 2.8, y: 590, text: (<>Новые {NB("гирлянды-сосульки")} {NB("на ВБ.")} Блин, купить или распутать старые?</>) },
  { start: 3.105, dur: 2.0, y: 950, text: "А шторы перед Новым годом надо стирать?" },
  { start: 6.077, dur: 2.6, y: 1160, text: "Если завтра спорт и ПП, сколько успею скинуть до НГ?" },
  { start: 10.619, dur: 2.8, y: 610, text: "Надо успеть на ёлку с ребёнком, пока он снова не подхватил вирус" },
  { start: 13.858, dur: 2.3, y: 1160, text: (<>В этом году точно сделаю {NB("ПП-оливье")}. По-любому.</>) },
  { start: 17.13, dur: 2.8, y: 1180, text: "Где найти костюм снежинки на 116 см за три дня до утренника?" },
  { start: 20.102, dur: 2.8, y: 1260, text: "Воспитателю купить подарок отдельно или хватит общего от всей группы?" },
  { start: 23.241, dur: 2.2, y: 1230, text: "*ля, ещё же корпоратив" },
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

// Заголовок ниже шапки Instagram (ник + аудио перекрывают верх ~200 px), но выше голов.
// Заголовок «как у обычного человека»: замыленная полоса (bar.py) + полупрозрачная тёмная плашка, белый текст
const Title: React.FC = () => (
  <div
    style={{
      position: "absolute", left: 100, right: 100, top: 214, height: 122,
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
                style={{ width: "100%", height: "100%", objectFit: "cover" }} />
              <Caption y={s.y} text={s.text} />
            </AbsoluteFill>
          </Series.Sequence>
        ))}
      </Series>
      <Audio src={staticFile("audio.m4a")}
        volume={(f) => interpolate(f, [durationInFrames - 18, durationInFrames - 1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
      {/* мягкое затемнение под шапкой Instagram: прячет остаток замыленной полосы на месте старой плашки */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.5) 0px, rgba(0,0,0,.35) 180px, rgba(0,0,0,0) 300px)" }} />
      <Title />
    </AbsoluteFill>
  );
};
