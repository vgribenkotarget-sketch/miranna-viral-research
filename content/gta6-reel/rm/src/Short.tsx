// Короткая версия рилса (20.11.2026): Вера молча удивляется + плашка текста «от блогера» → Лусия (лицо, золотое платье, зал) → финал с плашками.
import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, spring } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Man", url: staticFile("Manrope-ExtraBold.ttf"), weight: "800" });
const PINK = "#FF4FA3", INK = "#120A1E";
const pop = (f: number, d = 0) => spring({ frame: f - d, fps: 30, config: { damping: 14, stiffness: 160 } });

// плашка как в обычном рилсе: белые блоки по строкам, чёрный текст
const Plaque: React.FC<{ lines: string[]; top: number; delay?: number }> = ({ lines, top, delay = 0 }) => {
  const f = useCurrentFrame(); const s = pop(f, delay);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top, display: "flex", flexDirection: "column", alignItems: "center", gap: 0,
      opacity: Math.min(1, s * 2), transform: `translateY(${(1 - s) * 30}px)` }}>
      {lines.map((l, i) => (
        <div key={i} style={{ background: "#fff", color: "#000", fontFamily: "Man", fontSize: 54, lineHeight: 1.18, padding: "8px 22px",
          borderRadius: 14, marginTop: i ? -6 : 0 }}>{l}</div>
      ))}
    </div>
  );
};

const Full: React.FC<{ src: string; at: number; pos?: string; zoom?: number }> = ({ src, at, pos = "50% 50%", zoom = 1.0 }) => {
  const f = useCurrentFrame();
  const z = (src.startsWith("gta6-launch") ? 1.25 : src.startsWith("gta6-") ? 1.12 : 1.0) * zoom + f * 0.0025; // у трейлеров кинорамка
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <OffthreadVideo src={staticFile(src)} startFrom={Math.round(at * 30)} muted
        style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, transform: `scale(${z})` }} />
    </AbsoluteFill>
  );
};

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#fff", opacity: interpolate(f, [0, 5], [0.55, 0], { extrapolateRight: "clamp" }) }} />;
};

const Chip: React.FC<{ text: string; icon: string; delay: number; x: number; y: number; color?: string }> = ({ text, icon, delay, x, y, color }) => {
  const f = useCurrentFrame(); const s = pop(f, delay);
  return (
    <div style={{ position: "absolute", left: x, top: y, display: "flex", alignItems: "center", gap: 14, padding: "16px 28px", borderRadius: 999,
      background: color ?? "#fff", fontFamily: "Man", fontSize: 46, color: INK, opacity: Math.min(1, s * 2),
      transform: `translateY(${(1 - s) * 40}px) scale(${0.8 + 0.2 * s})`, boxShadow: "0 12px 30px #0007" }}>
      <Img src={staticFile(icon)} style={{ width: 52 }} />{text}
    </div>
  );
};

// лайк в центре, как двойной тап в Instagram: сердце «выстреливает», пульсирует, рядом слово «лайк»
const Like: React.FC<{ delay: number; word: string }> = ({ delay, word }) => {
  const f = useCurrentFrame(); const t = f - delay;
  if (t < 0) return null;
  const s = spring({ frame: t, fps: 30, config: { damping: 9, stiffness: 180 } });
  const pulse = 1 + 0.06 * Math.max(0, Math.sin((t - 15) / 4));
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", paddingBottom: 260 }}>
      <Img src={staticFile("red_heart_3d.png")} style={{ width: 380, transform: `scale(${s * pulse}) rotate(${(1 - s) * -20}deg)`,
        filter: "drop-shadow(0 20px 40px #0008)" }} />
      <div style={{ marginTop: 10, fontFamily: "Man", fontSize: 64, color: "#fff", background: PINK, padding: "10px 36px", borderRadius: 999,
        opacity: interpolate(t, [8, 14], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }), transform: `scale(${0.8 + 0.2 * s})` }}>{word}</div>
    </AbsoluteFill>
  );
};

// клипы Лусии: [файл, секунда, позиция кадра, длительность в кадрах]
const CLIPS: [string, number, string, number][] = [
  ["gta6-launch.mp4", 25.6, "28% 50%", 43],
  ["gta6-trailer2.mp4", 95.0, "52% 50%", 43],
  ["lucia-gym.mp4", 181, "55% 50%", 29],
  ["lucia-gym.mp4", 189, "55% 50%", 29],
  ["lucia-gym.mp4", 329.5, "22% 50%", 29],
  ["lucia-gym.mp4", 337.5, "38% 50%", 28],
  ["gta6-trailer2.mp4", 96.3, "42% 50%", 44],
  ["lucia-gym.mp4", 344.5, "46% 50%", 28],
];
export type Txt = { plaque: string[]; chips: [string, string, string, string]; like: string };
export const RU: Txt = { plaque: ["Я в шоке: даже героиня GTA 6", "доказывает, что сила и мышцы —", "новая роскошь. Смотрите"], chips: ["Главная роль", "Голос", "История", "Штанга"], like: "лайк" };
export const EN: Txt = { plaque: ["Not me shook that even", "the GTA 6 heroine proves", "strength is the new luxury"], chips: ["Lead role", "Voice", "Story", "Lifts heavy"], like: "like" };
export type Cfg = { music: string; vera: number; clips: [string, number, string, number][]; final: number; chips: number[]; like: number; txt?: Txt };
export const VERA = 149; // 4,96 с — 10 долей при 125 BPM
const LUCIA = CLIPS.reduce((a, c) => a + c[3], 0);
// трек 2: под Верой — тихая часть без баса (5,44–10,40 с трека), с первым кадром Лусии — припев с басом (10,40 с), дальше припев зациклен по тактам
export const CFG2: Cfg = { music: "music2c.wav", vera: 149, clips: CLIPS, final: 159, chips: [1, 14, 29, 43], like: 58 };
// трек 3 (живое исполнение): взрыв на 16,88 с трека совпадает с первым кадром Лусии (4,96 с ролика); склейки — каждые 2 удара (0,98 с)
export const CFG3: Cfg = { music: "music3.wav", vera: 149, final: 95, // удар 16,68 с трека = 4,96 с ролика; дальше склейки по сетке ударов (первая через 1,18 с, потом каждые 0,98 с)
  chips: [0, 15, 29, 44], like: 59, clips: [
  ["gta6-launch.mp4", 25.6, "28% 50%", 35], ["gta6-trailer2.mp4", 95.0, "52% 50%", 29], ["lucia-gym.mp4", 181, "55% 50%", 30],
  ["lucia-gym.mp4", 329.5, "22% 50%", 29], ["gta6-trailer2.mp4", 96.3, "42% 50%", 30], ["lucia-gym.mp4", 337.5, "38% 50%", 29], ["lucia-gym.mp4", 344.5, "46% 50%", 30]] };
// студийная запись трека 2: Вера — вступление «You should know I…» (0–2,1 с), Лусия — с «I need someone to hold me close» (слово «I» на 2,12 с по расшифровке Whisper)
export const CFG2S: Cfg = { music: "music2s.wav", vera: 64, final: 103, chips: [0, 14, 29, 43], like: 58, clips: [
  ["gta6-launch.mp4", 25.6, "28% 50%", 43], ["gta6-trailer2.mp4", 95.0, "52% 50%", 43], ["lucia-gym.mp4", 181, "55% 50%", 29],
  ["lucia-gym.mp4", 329.5, "22% 50%", 29], ["gta6-trailer2.mp4", 96.3, "42% 50%", 29], ["lucia-gym.mp4", 344.5, "46% 50%", 29]] };
export const total = (c: Cfg) => c.vera + c.clips.reduce((a, x) => a + x[3], 0) + c.final;
const FINAL = 159; // музыка — 19,3 с; финальные плашки и лайк — на долях
export const SHORT_TOTAL = VERA + LUCIA + FINAL;

export const Short: React.FC<{ cfg?: Cfg }> = ({ cfg = CFG2 }) => {
  let at = cfg.vera; const T = cfg.txt ?? RU;
  return (
    <AbsoluteFill style={{ background: INK }}>
      <Audio src={staticFile(cfg.music)} />
      <Sequence durationInFrames={cfg.vera}>
        <OffthreadVideo src={staticFile("vera2.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        <Plaque top={1180} delay={2} lines={T.plaque} />
      </Sequence>
      {cfg.clips.map(([s, t, pos, d], i) => {
        const from = at; at += d;
        return (
          <Sequence key={i} from={from} durationInFrames={d} premountFor={30}>
            <Full src={s} at={t} pos={pos} /><Flash />
          </Sequence>
        );
      })}
      <Sequence from={at} durationInFrames={cfg.final} premountFor={30}>
        <Full src="lucia-gym.mp4" at={511.5} pos="36% 50%" /><Flash />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 55%, #120A1Ecc 100%)" }} />
        <Chip text={T.chips[0]} icon="check_mark_button_3d.png" delay={cfg.chips[0]} x={80} y={1480} />
        <Chip text={T.chips[1]} icon="check_mark_button_3d.png" delay={cfg.chips[1]} x={600} y={1480} />
        <Chip text={T.chips[2]} icon="check_mark_button_3d.png" delay={cfg.chips[2]} x={80} y={1610} />
        <Chip text={T.chips[3]} icon="woman_lifting_weights_3d_default.png" delay={cfg.chips[3]} x={560} y={1610} color={PINK} />
        <Like delay={cfg.like} word={T.like} />
      </Sequence>
    </AbsoluteFill>
  );
};
