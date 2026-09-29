import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Video } from "@remotion/media";
import { C, anton, mont } from "../theme";
import { CAPTION_END, TRACK } from "./script";

type AvatarSource = { kind: "video" | "image"; src: string };

/**
 * Drop the presenter cutout in here once it exists; null renders the slot.
 * e.g. { kind: "video", src: "avatar/presenter.webm" }
 * The `as` keeps TypeScript from narrowing the const away to `never`.
 */
export const AVATAR = { kind: "video", src: "mirren/presenter.webm" } as AvatarSource | null;

const AVATAR_HEIGHT = 780;

/* ------------------------------------------------------------------ *
 * Word-by-word captions, karaoke style
 * ------------------------------------------------------------------ */

export const Captions: React.FC<{ bottom?: number; size?: number }> = ({
  bottom = 900,
  size = 112,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame >= CAPTION_END) return null;

  // TRACK is ordered and contiguous, so a scan is enough at this length.
  const i = TRACK.findIndex((w) => frame >= w.start && frame < w.start + w.duration);
  if (i < 0) return null;
  const w = TRACK[i];

  const local = frame - w.start;
  const s = spring({ frame: local, fps, config: { damping: 10, mass: 0.45 } });
  const scale = interpolate(s, [0, 1], [1.38, 1]);
  const colour = w.accent ? C.lime : C.white;

  return (
    <AbsoluteFill
      style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: bottom }}
    >
      <div
        style={{
          fontFamily: anton,
          fontSize: size,
          lineHeight: 1,
          color: colour,
          textTransform: "uppercase",
          WebkitTextStroke: `10px ${C.ink}`,
          paintOrder: "stroke fill",
          transform: `scale(${scale})`,
          textShadow: `0 0 38px ${w.accent ? C.lime : C.cyan}, 0 8px 0 ${C.ink}`,
          textAlign: "center",
          padding: "0 70px",
          maxWidth: 1080,
        }}
      >
        {w.text}
      </div>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ *
 * Presenter in the bottom-right corner, as in the reference
 * ------------------------------------------------------------------ */

export const Presenter: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 14, mass: 0.8 } });
  const y = interpolate(s, [0, 1], [520, 0]);

  if (!AVATAR) {
    return (
      <div
        style={{
          position: "absolute",
          right: 0,
          bottom: 0,
          width: 470,
          height: AVATAR_HEIGHT,
          border: `8px dashed ${C.cyan}`,
          background: "rgba(10,1,24,0.45)",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          gap: 12,
          transform: `translateY(${y}px)`,
        }}
      >
        <div
          style={{
            fontFamily: anton,
            fontSize: 58,
            color: C.cyan,
            textTransform: "uppercase",
            letterSpacing: "0.04em",
          }}
        >
          Avatar
        </div>
        <div
          style={{
            fontFamily: mont,
            fontWeight: 800,
            fontSize: 26,
            color: C.white,
            letterSpacing: "0.12em",
            textAlign: "center",
            padding: "0 24px",
          }}
        >
          SLOT RESERVED
        </div>
      </div>
    );
  }

  const common: React.CSSProperties = {
    height: AVATAR_HEIGHT,
    filter: "drop-shadow(0 10px 26px rgba(0,0,0,0.55))",
  };

  return (
    <div
      style={{
        position: "absolute",
        right: -20,
        bottom: 0,
        transform: `translateY(${y}px)`,
        display: "flex",
        alignItems: "flex-end",
      }}
    >
      {AVATAR.kind === "video" ? (
        <Video src={staticFile(AVATAR.src)} muted style={common} />
      ) : (
        <Img src={staticFile(AVATAR.src)} style={common} />
      )}
    </div>
  );
};

/* ------------------------------------------------------------------ *
 * Thin progress bar — cheap retention cue
 * ------------------------------------------------------------------ */

export const Progress: React.FC<{ total: number }> = ({ total }) => {
  const frame = useCurrentFrame();
  const pct = interpolate(frame, [0, total], [0, 100], { extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: "100%", height: 10 }}>
      <div style={{ width: `${pct}%`, height: "100%", background: C.lime }} />
    </div>
  );
};
