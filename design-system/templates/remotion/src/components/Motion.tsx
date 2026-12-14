import React from "react";
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, MONO, SANS } from "../tokens";
import { Marker, useBlurIn } from "./Basics";

/** One word (or short chunk) per beat: recipe C. `accent` words get the lime marker (one per scene). */
export const WordByWord: React.FC<{ words: { text: string; accent?: boolean }[]; start?: number; every: number; size?: number; paper?: boolean; weight?: number }> = ({ words, start = 0, every, size = 150, paper, weight = 700 }) => {
  return (
    <div style={{ display: "flex", flexWrap: "wrap", gap: `0 ${size * 0.26}px`, fontFamily: SANS, fontWeight: weight, fontSize: size, letterSpacing: "-0.035em", lineHeight: 1.0, color: paper ? C.paperInk : C.ink }}>
      {words.map((w, i) => <Word key={i} at={start + i * every}>{w.accent ? <Marker>{w.text}</Marker> : w.text}</Word>)}
    </div>
  );
};
const Word: React.FC<{ at: number; children: React.ReactNode }> = ({ at, children }) => <span style={{ ...useBlurIn(at), display: "inline-block" }}>{children}</span>;

/** pills that pop in one by one with a tick; the last one is filled lime (recipe D, patterns R7) */
export const PillLabels: React.FC<{ items: string[]; start?: number; every: number; size?: number }> = ({ items, start = 0, every, size = 56 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 28, alignItems: "flex-start" }}>
      {items.map((t, i) => {
        const at = start + i * every;
        const s = spring({ frame: frame - at, fps, config: { damping: 18, stiffness: 220 } });
        const last = i === items.length - 1;
        return (
          <div key={i} style={{ scale: Math.max(0, s), opacity: Math.min(1, s * 2), transformOrigin: "left center", display: "inline-flex", alignItems: "center", gap: 24, padding: "22px 44px 22px 30px", borderRadius: 999, fontFamily: SANS, fontWeight: 700, fontSize: size, letterSpacing: "-0.02em",
            background: last ? C.accent : C.surface2, color: last ? C.onAccent : C.ink, border: `2px solid ${last ? C.accent : C.line2}` }}>
            <svg width={size * 0.72} height={size * 0.72} viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke={last ? C.onAccent : C.accent} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round" /></svg>
            {t}
          </div>
        );
      })}
    </div>
  );
};

/** notifications / chat bubbles piling up in depth (recipe B, patterns R1) */
export const NotificationStack: React.FC<{ items: { app: string; title: string; text?: string; hot?: boolean }[]; start?: number; every: number; width?: number }> = ({ items, start = 0, every, width = 900 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const shown = items.map((_, i) => start + i * every);
  const n = shown.filter((a) => frame >= a).length;
  return (
    <div style={{ position: "relative", width, height: 900 }}>
      {items.map((it, i) => {
        const at = shown[i];
        const s = spring({ frame: frame - at, fps, config: { damping: 20, stiffness: 170 } });
        const age = Math.max(0, n - 1 - i);           // how many arrived after this one
        const y = (1 - s) * 220 + -age * 118;
        const sc = 1 - Math.min(age, 6) * 0.035;
        return (
          <div key={i} style={{ position: "absolute", left: 0, right: 0, top: 560, translate: `0 ${y}px`, scale: sc, opacity: frame < at ? 0 : Math.max(0.28, 1 - age * 0.13), zIndex: i,
            background: C.surface2, border: `2px solid ${it.hot ? C.accent : C.line2}`, borderRadius: 40, padding: "30px 38px", boxShadow: "0 24px 60px rgba(0,0,0,0.45)" }}>
            <div style={{ display: "flex", justifyContent: "space-between", fontFamily: MONO, fontSize: 26, letterSpacing: "0.1em", textTransform: "uppercase", color: C.muted }}><span>{it.app}</span><span>now</span></div>
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 48, letterSpacing: "-0.02em", marginTop: 10 }}>{it.title}</div>
            {it.text ? <div style={{ fontFamily: SANS, fontSize: 40, color: C.muted, marginTop: 6 }}>{it.text}</div> : null}
          </div>
        );
      })}
    </div>
  );
};

/** panels stacking in depth like proof slabs (recipe H). Each child is one panel. */
export const ProofStack: React.FC<{ children: React.ReactNode[]; start?: number; every: number; panelHeight?: number }> = ({ children, start = 0, every, panelHeight = 360 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div style={{ position: "relative", width: 940, height: 1000, perspective: 2000 }}>
      <div style={{ position: "absolute", inset: 0, transform: "rotateX(52deg) rotateZ(-18deg)", transformStyle: "preserve-3d" }}>
        {children.map((c, i) => {
          const at = start + i * every;
          const s = spring({ frame: frame - at, fps, config: { damping: 22, stiffness: 160 } });
          return (
            <div key={i} style={{ position: "absolute", left: 40, top: 60 + i * (panelHeight * 0.5), width: 840, height: panelHeight, opacity: s, translate: `0 ${(1 - s) * -160}px`,
              background: C.surface2, border: `2px solid ${C.line2}`, borderRadius: 36, boxShadow: "0 40px 80px rgba(0,0,0,0.5)", overflow: "hidden", padding: 36, boxSizing: "border-box" }}>{c}</div>
          );
        })}
      </div>
    </div>
  );
};

/** a number counting up, lime. One per scene. */
export const CountUp: React.FC<{ to: number; start?: number; dur?: number; size?: number; suffix?: string }> = ({ to, start = 0, dur = 30, size = 300, suffix = "" }) => {
  const frame = useCurrentFrame();
  const v = interpolate(frame, [start, start + dur], [0, to], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  return <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: size, letterSpacing: "-0.05em", lineHeight: 0.9, color: C.accent }}>{Math.round(v)}{suffix}</div>;
};
