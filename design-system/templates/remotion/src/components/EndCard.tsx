import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, MONO, SANS } from "../tokens";
import { Scene } from "./Basics";

/** 1.5 s end card at most. URL only on BOFU / about-us posts. */
export const EndCard: React.FC<{ url?: string }> = ({ url }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 200 }, durationInFrames: 12 });
  return (
    <Scene>
      <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 26, opacity: s, scale: 0.96 + 0.04 * s }}>
        <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 108, letterSpacing: "-0.04em" }}>Reflecto Studios<span style={{ color: C.accent }}>.</span></div>
        {url ? <div style={{ fontFamily: MONO, fontSize: 38, color: C.muted, letterSpacing: "0.04em" }}>{url}</div> : null}
      </div>
    </Scene>
  );
};
