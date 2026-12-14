import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C } from "../tokens";

/** A phone at a 3D tilt with a floor shadow (recipe A, patterns R1). Children are the screen (540 x 1100). */
export const Phone3D: React.FC<{
  children: React.ReactNode;
  from?: [number, number, number];   // rotateX, rotateY, rotateZ at frame 0
  to?: [number, number, number];     // at the end of the move
  moveFrames?: number;
  scale?: number;
  dark?: boolean;
  /** explicit keyframed pose; overrides from/to and the entrance fade */
  pose?: { rx: number; ry: number; rz: number; scale: number; x?: number; y?: number };
}> = ({ children, from = [58, 0, -24], to = [14, -16, -4], moveFrames = 40, scale = 1, dark = true, pose }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = interpolate(frame, [0, moveFrames], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.bezier(0.16, 1, 0.3, 1) });
  const drift = interpolate(frame, [0, 300], [0, 1]);   // slow push so no frame is frozen
  const enter = spring({ frame, fps, config: { damping: 200 }, durationInFrames: 24 });
  const rx = pose ? pose.rx : from[0] + (to[0] - from[0]) * t;
  const ry = pose ? pose.ry : from[1] + (to[1] - from[1]) * t + drift * 4;
  const rz = pose ? pose.rz : from[2] + (to[2] - from[2]) * t;
  const sc = pose ? pose.scale : scale * (1 + drift * 0.03);
  return (
    <div style={{ position: "absolute", inset: 0, perspective: 2200, display: "flex", alignItems: "center", justifyContent: "center", opacity: pose ? 1 : enter, translate: `${pose?.x ?? 0}px ${pose?.y ?? 0}px` }}>
      <div style={{ position: "absolute", bottom: 330, width: 620, height: 90, borderRadius: "50%", background: "rgba(0,0,0,0.55)", filter: "blur(40px)", opacity: 0.9 * t + 0.3 }} />
      <div
        style={{
          width: 560, height: 1140, borderRadius: 92, padding: 14, boxSizing: "border-box",
          background: dark ? C.surface2 : "#222", border: `2px solid ${C.line2}`,
          boxShadow: "0 60px 120px rgba(0,0,0,0.55), inset 0 0 0 2px rgba(255,255,255,0.06)",
          transformStyle: "preserve-3d",
          transform: `rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg) scale(${sc})`,
        }}
      >
        <div style={{ width: "100%", height: "100%", borderRadius: 78, overflow: "hidden", background: C.bg, position: "relative" }}>
          <div style={{ position: "absolute", top: 18, left: "50%", translate: "-50% 0", width: 150, height: 40, borderRadius: 24, background: "#000", zIndex: 5 }} />
          {children}
        </div>
      </div>
    </div>
  );
};
