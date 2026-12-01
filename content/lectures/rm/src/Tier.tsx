// Рилс «Tier list от эндокринолога: как худеть после 30» — голос эндокринолога Евгении Соколовой из записи лекции (вебинар 01).
// Куски записи идут подряд; по ходу речи карточки падают в ряды S / A / D. 1080x1920, 30 к/с.
import React from "react";
import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, spring, Img } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Unb", url: staticFile("Unbounded-800.ttf"), weight: "800" });
loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });
const INK = "#14151C", BLUE = "#3D6AE8", LIME = "#D4FF3A";
const FPS = 30;

type Seg = { file: string; fileFrom: number; s: number; e: number };
type Card = { tier: "S" | "A" | "D"; at: number; txt: string };
export type TierCfg = { segs: Seg[]; caps: [number, string][]; cards: Card[] };

const END = 3.4;
export const tierFrames = (c: TierCfg) => Math.round((c.segs.reduce((a, x) => a + x.e - x.s, 0) + END) * FPS);
const mapT = (c: TierCfg, t: number) => {
  let acc = 0;
  for (const x of c.segs) { if (t >= x.s - 0.01 && t <= x.e + 0.01) return acc + Math.max(0, t - x.s); acc += x.e - x.s; }
  return -1;
};

const ROWS: { k: "S" | "A" | "D"; bg: string; sub: string }[] = [
  { k: "S", bg: LIME, sub: "лучше всего" },
  { k: "A", bg: "#FFD66B", sub: "очень важно" },
  { k: "D", bg: "#FF8E8E", sub: "не делать самой" },
];

const SpeakerTile: React.FC<{ seg: Seg }> = ({ seg }) => {
  // плитка спикера в записи Zoom 1760x900: (1440,0)-(1760,180)
  const s = 300 / 150; // берём верх плитки без подписи Zoom
  return (
    <div style={{ width: 300, height: 300, borderRadius: "50%", overflow: "hidden", position: "relative" }}>
      <OffthreadVideo src={staticFile(seg.file)} startFrom={Math.round((seg.s - seg.fileFrom) * FPS)}
        style={{ position: "absolute", left: -1440 * s - 170, top: -4 * s, width: 1760 * s, height: 900 * s, maxWidth: "none" }} />
    </div>
  );
};

const Captions: React.FC<{ c: TierCfg }> = ({ c }) => {
  const t = useCurrentFrame() / FPS;
  const items = c.caps.map(([s, txt]) => ({ t: mapT(c, s), txt })).filter((x) => x.t >= 0);
  let cur = -1; items.forEach((x, i) => { if (x.t <= t + 0.02) cur = i; });
  if (cur < 0) return null;
  const it = items[cur];
  const sp = spring({ frame: (t - it.t) * FPS, fps: FPS, config: { damping: 16, stiffness: 220 } });
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 1530, display: "flex", justifyContent: "center" }}>
      <div style={{ fontFamily: "Man", fontSize: 58, lineHeight: 1.2, color: INK, textAlign: "center", background: "#fff",
        padding: "18px 30px", borderRadius: 26, boxShadow: "0 16px 40px rgba(20,21,28,.12)", transform: `scale(${0.92 + 0.08 * sp})`, opacity: Math.min(1, sp * 2) }}>
        {it.txt}
      </div>
    </div>
  );
};

const Board: React.FC<{ c: TierCfg }> = ({ c }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top: 830, borderRadius: 28, overflow: "hidden", background: "#fff", boxShadow: "0 24px 60px rgba(20,21,28,.14)" }}>
      {ROWS.map((r, ri) => {
        const cards = c.cards.filter((x) => x.tier === r.k);
        return (
          <div key={r.k} style={{ display: "flex", height: r.k === "D" ? 280 : 190, borderTop: ri ? "4px solid #F1EEF4" : "none" }}>
            <div style={{ width: 170, background: r.bg, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
              <div style={{ fontFamily: "Unb", fontSize: 92, color: INK, lineHeight: 1 }}>{r.k}</div>
              <div style={{ fontFamily: "Man", fontSize: 21, color: INK, marginTop: 8, textAlign: "center", lineHeight: 1.1 }}>{r.sub}</div>
            </div>
            <div style={{ flex: 1, display: "flex", flexWrap: "wrap", alignContent: "center", gap: 12, padding: "14px 18px" }}>
              {cards.map((x, i) => {
                const at = Math.round(mapT(c, x.at) * FPS);
                const sp = spring({ frame: f - at, fps: FPS, config: { damping: 11, stiffness: 180 } });
                if (f < at) return null;
                return (
                  <div key={i} style={{ fontFamily: "Man", fontSize: 31, color: INK, background: r.k === "D" ? "#FFF0F0" : r.k === "A" ? "#FFF8E2" : "#F5FFD6",
                    border: `3px solid ${r.bg}`, borderRadius: 16, padding: "10px 16px", lineHeight: 1.1,
                    transform: `translateY(${(1 - sp) * -160}px) rotate(${(1 - sp) * (i % 2 ? 8 : -8)}deg)`, opacity: Math.min(1, sp * 3),
                    textDecoration: r.k === "D" ? "none" : "none" }}>
                    {x.txt}
                  </div>
                );
              })}
            </div>
          </div>
        );
      })}
    </div>
  );
};

export const TierReel: React.FC<{ cfg: TierCfg }> = ({ cfg: c }) => {
  const f = useCurrentFrame();
  const body = c.segs.reduce((a, x) => a + x.e - x.s, 0);
  const endF = Math.round(body * FPS);
  const BG = "linear-gradient(170deg,#F7F3EE 0%,#F1E8F6 55%,#E6ECFB 100%)";
  let at = 0;
  const intro = spring({ frame: f, fps: FPS, config: { damping: 14, stiffness: 160 } });
  return (
    <AbsoluteFill style={{ background: BG }}>
      {/* заголовок */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 130, transform: `translateY(${(1 - intro) * 40}px)`, opacity: intro }}>
        <div style={{ fontFamily: "Unb", fontSize: 96, color: BLUE, lineHeight: 1, letterSpacing: "-0.02em" }}>Tier list</div>
        <div style={{ fontFamily: "Unb", fontSize: 52, color: BLUE, lineHeight: 1.1, marginTop: 8, letterSpacing: "-0.02em" }}>от эндокринолога:</div>
        <div style={{ fontFamily: "Unb", fontSize: 70, color: INK, lineHeight: 1.08, marginTop: 10, letterSpacing: "-0.02em" }}>как худеть после 30</div>
      </div>
      {/* спикер */}
      {c.segs.map((x, i) => {
        const from = Math.round(at * FPS); const dur = Math.round((x.e - x.s) * FPS); at += x.e - x.s;
        return (
          <Sequence key={i} from={from} durationInFrames={dur} premountFor={30}>
            <div style={{ position: "absolute", left: 60, top: 480, border: "7px solid #fff", borderRadius: "50%", boxShadow: "0 18px 40px rgba(20,21,28,.22)" }}>
              <SpeakerTile seg={x} />
            </div>
          </Sequence>
        );
      })}
      <div style={{ position: "absolute", left: 400, top: 570 }}>
        <div style={{ fontFamily: "Man", fontSize: 46, color: INK }}>Евгения Соколова</div>
        <div style={{ fontFamily: "Man", fontSize: 34, color: BLUE, marginTop: 6 }}>врач-эндокринолог</div>
      </div>
      <Board c={c} />
      <Sequence durationInFrames={endF}><Captions c={c} /></Sequence>
      <Img src={staticFile("logo.png")} style={{ position: "absolute", right: 60, top: 70, width: 56, borderRadius: 14 }} />
      {/* финал */}
      <Sequence from={endF}>
        <AbsoluteFill style={{ background: BG, alignItems: "center", justifyContent: "center", opacity: interpolate(f - endF, [0, 8], [0, 1], { extrapolateRight: "clamp" }) }}>
          <div style={{ textAlign: "center", padding: "0 80px" }}>
            <div style={{ fontFamily: "Unb", fontSize: 66, lineHeight: 1.15, color: INK }}>Почему вес встал после 30 и как его сдвинуть</div>
            <div style={{ fontFamily: "Man", fontSize: 48, lineHeight: 1.2, color: BLUE, marginTop: 30 }}>Полная лекция эндокринолога — в записи</div>
            <div style={{ fontFamily: "Man", fontSize: 44, lineHeight: 1.2, color: INK, marginTop: 22 }}>Купить запись можно на сайте клуба</div>
            <div style={{ display: "inline-block", marginTop: 50, background: LIME, borderRadius: 999, padding: "22px 44px", fontFamily: "Man", fontSize: 46, color: INK }}>Ссылка в шапке профиля</div>
          </div>
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
};

// Таймкоды — секунды записи лекции (faster-whisper, word timestamps), текст субтитров сверен на слух.
const A = "w01-1710.mp4", B = "w01-2350.mp4";
export const TIER_VES: TierCfg = {
  segs: [
    { file: B, fileFrom: 2350, s: 2356.40, e: 2363.25 }, // что не имеет смысла… «натуральный оземпик»
    { file: B, fileFrom: 2350, s: 2403.95, e: 2408.55 }, // мочегонные, слабительные, детокс
    { file: A, fileFrom: 1710, s: 1716.40, e: 1723.45 }, // недосып → +300–400 ккал
    { file: A, fileFrom: 1710, s: 1726.00, e: 1727.95 }, // сон — часть лечения
    { file: B, fileFrom: 2350, s: 2414.60, e: 2422.15 }, // мышцы — пенсионный фонд метаболизма
    { file: B, fileFrom: 2350, s: 2434.55, e: 2439.10 }, // нужны силовые и белок
  ],
  caps: [
    [2356.40, "Что не имеет смысла делать самой,"], [2359.08, "даже может быть опасно?"],
    [2360.28, "«Разгон метаболизма»,"], [2362.06, "«натуральный оземпик»."],
    [2403.95, "Мочегонные, слабительные,"], [2405.74, "схемы детоксикации для похудения"], [2407.70, "тоже нам не подходят."],
    [1716.40, "Человек, который недополучил"], [1718.34, "необходимого сна,"], [1720.58, "доказанно съедает на 300–400 ккал"], [1722.60, "больше в день."],
    [1726.00, "Сон — это часть лечения."],
    [2414.60, "Мышцы — это настоящий"], [2415.88, "пенсионный фонд метаболизма."], [2417.66, "И каждая диета без силовых тренировок —"],
    [2420.08, "это мы с этого фонда"], [2421.16, "досрочно снимаем деньги."],
    [2434.55, "Чтобы мышцы сохранялись,"], [2435.62, "нужны силовые тренировки"], [2437.17, "и достаточно белка."],
  ],
  cards: [
    { tier: "D", at: 2360.9, txt: "«Разгон метаболизма»" },
    { tier: "D", at: 2362.1, txt: "«Натуральный оземпик»" },
    { tier: "D", at: 2404.1, txt: "Мочегонные, слабительные" },
    { tier: "D", at: 2406.1, txt: "«Детокс»" },
    { tier: "A", at: 1719.0, txt: "Высыпаться" },
    { tier: "S", at: 2418.7, txt: "Силовые тренировки" },
    { tier: "S", at: 2438.2, txt: "Белок" },
  ],
};
