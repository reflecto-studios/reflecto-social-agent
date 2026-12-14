import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import { C, MONO, SANS } from "../tokens";

/** [ BRACKET EYEBROW ] as on the site */
export const Eyebrow: React.FC<{ text: string; color?: string; style?: React.CSSProperties }> = ({ text, color = C.muted, style }) => (
  <div style={{ fontFamily: MONO, fontSize: 30, letterSpacing: "0.14em", textTransform: "uppercase", color, ...style }}>[ {text} ]</div>
);

/** lime marker behind one phrase: the only accent. On cream use the default (lime on ink text). */
export const Marker: React.FC<{ children: React.ReactNode; dark?: boolean }> = ({ children, dark }) => (
  <span style={{ background: C.accent, color: C.onAccent, padding: "0 0.14em", borderRadius: "0.1em", boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone", ...(dark ? {} : {}) }}>{children}</span>
);

/** Scene background: ink on dark, or the cream "paper" scene (one per reel, at the act break). */
export const Scene: React.FC<{ paper?: boolean; grid?: boolean; children?: React.ReactNode }> = ({ paper, grid = true, children }) => (
  <AbsoluteFill style={{ background: paper ? C.paper : C.bg, color: paper ? C.paperInk : C.ink, fontFamily: SANS }}>
    {!paper && grid ? (
      <AbsoluteFill style={{ backgroundImage: `linear-gradient(${C.line} 1px, transparent 1px), linear-gradient(90deg, ${C.line} 1px, transparent 1px)`, backgroundSize: "90px 90px", opacity: 0.55 }} />
    ) : null}
    {!paper ? <AbsoluteFill style={{ background: "radial-gradient(circle at 85% 8%, rgba(215,255,58,0.10), rgba(215,255,58,0) 45%)" }} /> : null}
    {children}
  </AbsoluteFill>
);

/** blur-in reveal used by the site's display words (blur 12 -> 0, small rise) */
export const useBlurIn = (start: number, dur = 14) => {
  const frame = useCurrentFrame();
  const t = interpolate(frame, [start, start + dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.bezier(0.16, 1, 0.3, 1) });
  return { opacity: t, filter: `blur(${(1 - t) * 12}px)`, translate: `0 ${(1 - t) * 24}px` } as React.CSSProperties;
};

/** hard white flash wipe between acts: use at most once per reel */
export const Flash: React.FC<{ at: number; dur?: number }> = ({ at, dur = 6 }) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [at, at + 1, at + dur], [0, 0.9, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ background: "#fff", opacity: o, pointerEvents: "none" }} />;
};
