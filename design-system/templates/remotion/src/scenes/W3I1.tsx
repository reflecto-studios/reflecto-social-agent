import React from "react";
import { AbsoluteFill, Easing, Freeze, interpolate, Sequence, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, MONO, SANS, f } from "../tokens";
import { Flash, Marker, Scene } from "../components/Basics";
import { Phone3D } from "../components/Phone3D";

// W3-I1 "30-second store fix, Ep. 1" (Weekly/2026-12-14/W3-I1-store-fix-ep1/post.md). 26 s, cuts on a 120 BPM grid.
// Fix order is the source of truth for the LinkedIn recut: banner, price, form, video, shipping.
// Text stays inside y 310..1530 so the 4:5 crop (1080x1350 from y 285) keeps it.

type Fix = { b: number; price: number; form: number; video: number; ship: number };
const DONE: Fix = { b: 1, price: 1, form: 1, video: 1, ship: 1 };
const NONE: Fix = { b: 0, price: 0, form: 0, video: 0, ship: 0 };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const ramp = (frame: number, a: number, dur = 12) => interpolate(frame, [a, a + dur], [0, 1], { ...clamp, easing: ease });

const Tin: React.FC = () => (
  <svg width={230} height={290} viewBox="0 0 230 290">
    <ellipse cx={115} cy={276} rx={96} ry={12} fill="rgba(0,0,0,0.14)" />
    <rect x={35} y={40} width={160} height={232} rx={22} fill="#2f4a3a" />
    <rect x={30} y={22} width={170} height={36} rx={14} fill="#1f3327" />
    <rect x={55} y={112} width={120} height={96} rx={10} fill={C.paper} />
    <text x={115} y={152} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={26} fill={C.paperInk}>ASSAM</text>
    <text x={115} y={184} textAnchor="middle" fontFamily={SANS} fontWeight={600} fontSize={22} fill={C.paperInk}>GOLD</text>
  </svg>
);

/** the fictional product page, 528 x 1108, before (0) to after (1) per fix */
const Page: React.FC<{ fix: Fix; secs?: number; ring?: { banner?: number; price?: number; ship?: number } }> = ({ fix, secs = 7, ring = {} }) => {
  const frame = useCurrentFrame();
  const { b, price, video, ship } = fix;
  return (
    <div style={{ position: "absolute", inset: 0, background: C.paper, color: C.paperInk, fontFamily: SANS, overflow: "hidden" }}>
      {/* banner */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 68, height: 176, overflow: "hidden", zIndex: ring.banner ? 3 : 0, boxShadow: `inset 0 0 0 ${9 * (ring.banner ?? 0)}px ${C.accent}`, scale: 1 + 0.06 * Math.sin(Math.PI * Math.min(1, ring.banner ?? 0)) }}>
        <div style={{ position: "absolute", inset: 0, translate: `${-b * 540}px 0`, background: "#7a2e12", color: "#ffe7b0", padding: "22px 28px" }}>
          <div style={{ fontWeight: 800, fontSize: 48, letterSpacing: "-0.03em", lineHeight: 1.05 }}>Happy Diwali<br />Sale!</div>
          {[0, 1, 2].map((i) => (
            <div key={i} style={{ position: "absolute", right: 34 + i * 62, bottom: 30, width: 44, height: 22, borderRadius: "0 0 44px 44px", background: "#c96a2b" }}>
              <div style={{ position: "absolute", left: 15, top: -24, width: 14, height: 24, borderRadius: "50% 50% 45% 45%", background: C.hold, scale: 1 + 0.12 * Math.sin((frame + i * 7) / 4) }} />
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", inset: 0, translate: `${(1 - b) * 540}px 0`, background: C.paperInk, color: C.paper, padding: "40px 28px", fontWeight: 700, fontSize: 44, letterSpacing: "-0.03em" }}>Winter blends<br />are in</div>
        <div style={{ position: "absolute", inset: 0, boxShadow: `inset 0 0 0 ${10 * (ring.banner ?? 0)}px ${C.accent}` }} />
      </div>
      {/* shipping strip, up top */}
      <div style={{ position: "absolute", left: 24, right: 24, top: 256, height: 68, borderRadius: 16, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 28, fontWeight: 700,
        outline: `${8 * (ring.ship ?? 0)}px solid ${C.paperInk}`, scale: 1 + 0.08 * Math.sin(Math.PI * Math.min(1, ring.ship ?? 0)), border: `2px dashed ${ship > 0 ? "transparent" : C.paperLine}`, background: ship > 0 ? C.accent : "transparent", color: C.paperInk, clipPath: ship > 0 ? `inset(0 ${(1 - ship) * 100}% 0 0 round 16px)` : undefined }}>
        {ship > 0 ? "Ships across India · Cash on delivery" : ""}
      </div>
      <div style={{ position: "absolute", left: 28, top: 336, fontFamily: MONO, fontSize: 30, letterSpacing: "0.04em", color: C.paperInk }}>RAAG TEA CO. · FICTIONAL</div>
      {/* hero: 7 second video before, product after */}
      <div style={{ position: "absolute", left: 24, right: 24, top: 378, height: 370, borderRadius: 28, overflow: "hidden" }}>
        <div style={{ position: "absolute", inset: 0, background: "#242424", display: "flex", alignItems: "center", justifyContent: "center", opacity: 1 - video }}>
          <div style={{ width: 104, height: 104, borderRadius: "50%", border: "10px solid rgba(255,255,255,0.18)", borderTopColor: "#fff", rotate: `${frame * 12}deg` }} />
          <div style={{ position: "absolute", right: 22, bottom: 18, fontFamily: MONO, fontSize: 34, color: "#fff" }}>0:0{secs}</div>
          <div style={{ position: "absolute", left: 22, bottom: 24, fontSize: 24, color: "#bbb" }}>intro video loading</div>
        </div>
        <div style={{ position: "absolute", inset: 0, background: "#e6dfd1", display: "flex", alignItems: "center", justifyContent: "center", opacity: video, scale: 0.9 + 0.1 * video }}><Tin /></div>
      </div>
      <div style={{ position: "absolute", left: 28, top: 768, fontWeight: 700, fontSize: 52, letterSpacing: "-0.035em" }}>Assam Gold tea</div>
      {/* price */}
      <div style={{ position: "absolute", left: 28, top: 846, display: "flex", gap: 14, alignItems: "center", opacity: 1 - price, scale: 1 - price * 0.2, transformOrigin: "left center" }}>
        <div style={{ padding: "16px 28px", borderRadius: 999, border: `3px solid ${C.paperInk}`, fontSize: 30, fontWeight: 700 }}>DM for price</div>
      </div>
      <div style={{ position: "absolute", left: 18, right: 18, top: 836, padding: 10, borderRadius: 30, display: "flex", gap: 14, alignItems: "center", opacity: price, outline: `${8 * (ring.price ?? 0)}px solid ${C.accent}`, scale: 1 + 0.08 * Math.sin(Math.PI * Math.min(1, ring.price ?? 0)) }}>
        <div style={{ fontWeight: 800, fontSize: 52, marginRight: 14, whiteSpace: "nowrap" }}>₹ ___</div>
        {["100 g", "250 g"].map((t, i) => (
          <div key={t} style={{ padding: "12px 24px", borderRadius: 999, fontSize: 28, fontWeight: 600, border: `3px solid ${C.paperInk}`, background: i === 0 ? C.paperInk : "transparent", color: i === 0 ? C.paper : C.paperInk, scale: interpolate(price, [0.3 + i * 0.25, 0.7 + i * 0.25], [0, 1], clamp) }}>{t}</div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 28, top: 1062, fontSize: 28, fontWeight: 700, textDecoration: "underline" }}>Contact us</div>
      {/* add to cart */}
      <div style={{ position: "absolute", left: 24, right: 24, top: 946, height: 100, borderRadius: 50, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, fontSize: 34, fontWeight: 700,
        background: video > 0.5 ? C.paperInk : C.paperLine, color: video > 0.5 ? C.paper : C.paperMuted }}>
        {video > 0.5 ? "Add to cart" : (<><svg width={30} height={30} viewBox="0 0 24 24"><rect x={4} y={10} width={16} height={11} rx={2.5} fill={C.paperMuted} /><path d="M8 10V7a4 4 0 018 0v3" fill="none" stroke={C.paperMuted} strokeWidth={2.4} /></svg>Add to cart</>)}
      </div>
    </div>
  );
};

/** fix 3: the form used to feed an inbox nobody opens; now a person gets it. Drawn over the phone screen. */
const FormSheet: React.FC<{ t: number }> = ({ t }) => {
  const up = ramp(t, 0, 10);
  const out = ramp(t, 80, 10);
  const send = ramp(t, 20, 16);
  const reroute = ramp(t, 46, 16);
  return (
    <div style={{ position: "absolute", inset: 0, background: C.bg, color: C.ink, fontFamily: SANS, translate: `0 ${(1 - up) * 1110 + out * 1110}px` }}>
      <div style={{ position: "absolute", left: 28, right: 28, top: 90, padding: 28, borderRadius: 30, background: C.surface2, border: `2px solid ${C.line2}` }}>
        <div style={{ fontSize: 52, fontWeight: 800, letterSpacing: "-0.03em" }}>Contact us</div>
        <div style={{ marginTop: 20, borderRadius: 16, background: C.line, padding: "22px 22px", fontSize: 38 }}>Bulk order, can<br />you help?</div>
        <div style={{ marginTop: 20, height: 92, borderRadius: 46, background: C.ink, color: C.bg, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 42, fontWeight: 800, scale: 1 - 0.08 * Math.sin(Math.PI * ramp(t, 14, 8)) }}>Send</div>
      </div>
      <svg width={130} height={95} viewBox="0 0 48 35" style={{ position: "absolute", left: 70 + reroute * 262, top: 440 + send * 215 - reroute * 40, opacity: t > 18 ? 1 : 0, zIndex: 3 }}>
        <rect x={1} y={1} width={46} height={33} rx={5} fill={C.ink} /><path d="M2 4l22 17L46 4" fill="none" stroke={C.bg} strokeWidth={3} />
      </svg>
      <div style={{ position: "absolute", left: 30, top: 750, width: 220, opacity: 1 - 0.55 * reroute }}>
        {[0, 1, 2].map((i) => <div key={i} style={{ position: "absolute", left: i * 12, top: -i * 30, width: 200, height: 140, borderRadius: 18, background: "#4a463f", border: `3px solid ${C.muted}` }} />)}
        <div style={{ position: "absolute", top: 156, fontSize: 36, fontWeight: 700, color: C.ink, width: 240, lineHeight: 1.1 }}>Nobody<br />opens it</div>
      </div>
      <div style={{ position: "absolute", left: 282, top: 645, width: 230, opacity: 0.3 + 0.7 * reroute, scale: 0.92 + 0.08 * reroute }}>
        <svg width={230} height={265} viewBox="0 0 200 230">
          <circle cx={90} cy={60} r={42} fill={C.ink} /><path d="M20 220c0-62 30-100 70-100s70 38 70 100z" fill={C.ink} />
          <rect x={128} y={112} width={46} height={82} rx={10} fill={C.accent} stroke={C.bg} strokeWidth={5} />
        </svg>
        <div style={{ fontSize: 38, fontWeight: 800, color: C.ink, textAlign: "center", lineHeight: 1.1 }}>A person<br />replies</div>
      </div>
    </div>
  );
};

const FIXES = ["Retire the Diwali banner", "Show price and size", "Form reaches a person", "Product first, video later", "Shipping and COD up top"];
const STARTS = [3, 6, 9, 12, 15].map((s) => f(s));

/** the phone stays between y 560 and 1500 (safe in 9:16 and in the 4:5 crop); it swings to each fix */
const poseAt = (frame: number) => {
  const keys = [0, f(1), f(2.6), ...STARTS.flatMap((s) => [s, s + 16]), f(18.6)];
  const rx = [30, 12, 6, 6, 4, 6, 4, 6, 4, 6, 4, 6, 4, 4];
  const ry = [-18, -12, -9, -10, -6, 10, 6, -10, -6, 10, 6, -10, -6, -4];
  const rz = [-11, -4, -2, -2, -1, 2, 1, -2, -1, 2, 1, -2, -1, -1];
  const sc = [0.76, 0.8, 0.8, 0.8, 0.82, 0.8, 0.82, 0.8, 0.82, 0.8, 0.82, 0.8, 0.82, 0.82];
  const i = (vals: number[]) => interpolate(frame, keys, vals, { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return { rx: i(rx), ry: i(ry) + 2 * Math.sin(frame / 40), rz: i(rz), scale: i(sc), y: 70 };
};

const Headline: React.FC = () => {
  const frame = useCurrentFrame();
  const idx = STARTS.filter((s) => frame >= s).length - 1;
  const at = idx < 0 ? 0 : STARTS[idx];
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, background: `linear-gradient(${C.bg} 88%, rgba(11,11,11,0))` }}>
      <div style={{ position: "absolute", left: 90, right: 90, top: 352, fontFamily: SANS }}>
        <div style={{ fontFamily: MONO, fontSize: 30, letterSpacing: "0.14em", color: C.muted, textTransform: "uppercase" }}>
          [ {idx < 0 ? "30-second store fix · ep. 1" : `fix ${idx + 1} of 5`} ]
        </div>
        <div style={{ marginTop: 14, fontWeight: 800, fontSize: idx < 0 ? 84 : 72, letterSpacing: "-0.04em", lineHeight: 0.98, color: C.ink }}>
          {idx < 0 ? <>5 fixes for<br />this tea page</> : FIXES[idx].split(" ").map((w, k) => <span key={`${idx}-${k}`} style={{ display: "inline-block", marginRight: 18, opacity: ramp(frame, at + k * 4, 8), translate: `0 ${(1 - ramp(frame, at + k * 4, 8)) * 30}px` }}>{w}</span>)}
        </div>
      </div>
    </div>
  );
};

const Stamp: React.FC<{ at: number; until: number }> = ({ at, until }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < at || frame >= until) return null;
  const s = spring({ frame: frame - at, fps, config: { damping: 13, stiffness: 240 } });
  return <div style={{ position: "absolute", right: 34, top: 176, scale: 2.2 - 1.2 * s, rotate: "-12deg", border: `7px solid ${C.deny}`, color: C.deny, background: "rgba(244,239,232,0.94)", borderRadius: 16, padding: "6px 26px", fontFamily: SANS, fontWeight: 800, fontSize: 56, zIndex: 4 }}>OLD</div>;
};

/** 1.2 to 3 s: a numbered dot lands on each of the five problems, in fix order */
const Dots: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame >= f(3)) return null;
  const at = [[470, 96], [262, 858], [196, 1050], [470, 420], [470, 268]];
  return (<>{at.map(([x, y], i) => {
    const s = spring({ frame: frame - (36 + i * 9), fps, config: { damping: 12, stiffness: 240 } });
    return <div key={i} style={{ position: "absolute", left: x - 40, top: y - 40, width: 80, height: 80, borderRadius: 40, background: C.deny, border: `6px solid ${C.paper}`, boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", color: C.paperInk, fontFamily: SANS, fontWeight: 800, fontSize: 40, scale: Math.max(0, s), zIndex: 6 }}>{i + 1}</div>;
  })}</>);
};

/** lime tick beside the fix number once its change has landed */
const Tick: React.FC<{ at: number; until: number }> = ({ at, until }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < at || frame >= until) return null;
  const s = spring({ frame: frame - at, fps, config: { damping: 11, stiffness: 220 } });
  return (
    <div style={{ position: "absolute", left: 420, top: 336, width: 68, height: 68, borderRadius: 34, background: C.accent, display: "flex", alignItems: "center", justifyContent: "center", scale: Math.max(0, s) }}>
      <svg width={42} height={42} viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke={C.onAccent} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" /></svg>
    </div>
  );
};

/** 0 to 17.5 s: one phone carries through the hook and all five fixes */
const Fixes: React.FC = () => {
  const frame = useCurrentFrame();
  const fix: Fix = {
    b: ramp(frame, STARTS[0] + 26),
    price: ramp(frame, STARTS[1] + 26, 18),
    form: ramp(frame, STARTS[2] + 40),
    video: ramp(frame, STARTS[3] + 32),
    ship: ramp(frame, STARTS[4] + 22, 18),
  };
  const secs = frame < STARTS[3] ? 7 : Math.max(0, 7 - Math.floor((frame - STARTS[3] - 2) / 4));
  return (
    <Scene>
      <div style={{ position: "absolute", left: -40, top: 620, fontFamily: SANS, fontWeight: 800, fontSize: 380, lineHeight: 0.84, letterSpacing: "-0.06em", color: "#1a1a1a", translate: `${-frame * 0.35}px 0`, whiteSpace: "nowrap" }}>STORE<br />FIX</div>
      <Phone3D pose={poseAt(frame)}>
        <Page fix={fix} secs={secs} ring={{ banner: frame < STARTS[1] ? ramp(frame, STARTS[0] + 46, 14) : 0, price: frame < STARTS[2] ? ramp(frame, STARTS[1] + 48, 14) : 0, ship: ramp(frame, STARTS[4] + 40, 14) }} />
        <Dots />
        <Stamp at={-12} until={STARTS[0] + 26} />
        <Sequence from={STARTS[2]} durationInFrames={f(3)} layout="none"><Form /></Sequence>
      </Phone3D>
      <Headline />
      <Tick at={STARTS[0] + 46} until={STARTS[1]} />
      <Tick at={STARTS[1] + 48} until={STARTS[2]} />
      <Tick at={STARTS[2] + 62} until={STARTS[3]} />
      <Tick at={STARTS[3] + 46} until={STARTS[4]} />
      <Tick at={STARTS[4] + 40} until={f(18)} />
    </Scene>
  );
};
const Form: React.FC = () => <FormSheet t={useCurrentFrame()} />;

const LABELS = ["Banner", "Price", "Form", "Video", "Shipping"];

/** two clean states side by side, used by the wipe scene and the cover */
const Pair: React.FC<{ top: number; after: number }> = ({ top, after }) => {
  const k = 0.7;
  const one = (left: number, fix: Fix, label: string, lit: boolean, o: number) => (
    <div style={{ position: "absolute", left, top, width: 528 * k, opacity: o, translate: `0 ${(1 - o) * 60}px` }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 52, textAlign: "center", letterSpacing: "-0.02em", color: C.paperInk, marginBottom: 18 }}>{lit ? <Marker>{label}</Marker> : label}</div>
      <div style={{ width: 528 * k, height: 1108 * k, position: "relative", borderRadius: 48, overflow: "hidden", boxShadow: "0 30px 70px rgba(0,0,0,0.3)", border: `8px solid ${C.paperInk}`, boxSizing: "border-box" }}>
        <div style={{ position: "absolute", left: -8, top: -8, width: 528, height: 1108, scale: k, transformOrigin: "top left" }}><Page fix={fix} /></div>
      </div>
    </div>
  );
  return (<>{one(90, NONE, "Before", false, 1)}{one(990 - 528 * k, DONE, "After", true, after)}</>);
};

const Wipe: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <Scene paper>
      <Pair top={352} after={ramp(frame, 8, 14)} />
      <div style={{ position: "absolute", left: 90, right: 90, top: 1290, display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
        {[[0, 1, 2], [3, 4]].map((row) => (
        <div key={row[0]} style={{ display: "flex", gap: 18 }}>
        {row.map((i) => {
          const t = LABELS[i];
          const s = spring({ frame: frame - (20 + i * 9), fps, config: { damping: 15, stiffness: 220 } });
          const last = i === LABELS.length - 1;
          return (
            <div key={t} style={{ scale: Math.max(0, s), display: "flex", alignItems: "center", gap: 12, padding: "16px 28px", borderRadius: 999, background: last ? C.accent : C.paperInk, color: last ? C.onAccent : C.paper, fontFamily: SANS, fontWeight: 700, fontSize: 42 }}>
              <svg width={30} height={30} viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke={last ? C.onAccent : C.accent} strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" /></svg>{t}
            </div>
          );
        })}
        </div>
        ))}
      </div>
    </Scene>
  );
};

/** 22 to 24.5 s: the payoff, held, with a slow push */
const Payoff: React.FC = () => {
  const frame = useCurrentFrame();
  const t = ramp(frame, 0, 12);
  const t2 = ramp(frame, 26, 12);
  const push = interpolate(frame, [0, f(3)], [0, 1], clamp);
  return (
    <Scene>
      <Phone3D pose={{ rx: 6 - 3 * push, ry: -12 + 8 * push, rz: -2 + push, scale: 0.76 + 0.03 * push, y: 100 }}><Page fix={DONE} /></Phone3D>
      <div style={{ position: "absolute", left: 90, right: 90, top: 352, fontFamily: SANS, fontWeight: 800, fontSize: 80, letterSpacing: "-0.045em", lineHeight: 1.12 }}>
        <div style={{ opacity: t, filter: `blur(${(1 - t) * 10}px)` }}>Check these five</div>
        <div style={{ opacity: t2, translate: `0 ${(1 - t2) * 24}px` }}><Marker>tonight.</Marker></div>
      </div>
    </Scene>
  );
};

/** 24.5 to 26 s: series line and wordmark, no URL (MOFU) */
const End: React.FC = () => {
  const frame = useCurrentFrame();
  const t = ramp(frame, 0, 10);
  return (
    <Scene>
      <div style={{ position: "absolute", left: 90, right: 90, top: 700, textAlign: "center", fontFamily: SANS, opacity: t, scale: 0.96 + 0.04 * t }}>
        <div style={{ fontWeight: 800, fontSize: 88, letterSpacing: "-0.04em" }}>Ep. 2 next week.</div>
        <div style={{ marginTop: 70, fontWeight: 700, fontSize: 56, letterSpacing: "-0.035em", color: C.muted }}>Reflecto Studios<span style={{ color: C.accent }}>.</span></div>
      </div>
      {/* the last third of a second returns to frame 0, so the reel loops */}
      <AbsoluteFill style={{ opacity: ramp(frame, 34, 10) }}><Freeze frame={0}><Fixes /></Freeze></AbsoluteFill>
    </Scene>
  );
};

export const W3I1: React.FC = () => (
  <AbsoluteFill>
    <Sequence durationInFrames={f(17.5)}><Fixes /></Sequence>
    <Sequence from={f(17.5)} durationInFrames={f(4)} premountFor={30}><Wipe /></Sequence>
    <Sequence from={f(21.5)} durationInFrames={f(3)} premountFor={30}><Payoff /></Sequence>
    <Sequence from={f(24.5)} durationInFrames={f(1.5)} premountFor={30}><End /></Sequence>
    <Flash at={f(17.5) - 3} />
  </AbsoluteFill>
);

export const W3I1Cover: React.FC = () => (
  <Scene paper>
    <div style={{ position: "absolute", left: 90, right: 90, top: 350, fontFamily: SANS, fontWeight: 800, fontSize: 120, letterSpacing: "-0.05em", lineHeight: 0.96, color: C.paperInk }}>5 fixes for<br />this tea page</div>
    <Pair top={650} after={1} />
    <div style={{ position: "absolute", left: 90, top: 1515, fontFamily: MONO, fontSize: 34, letterSpacing: "0.1em", color: C.paperInk }}>[ EP. 1 · FICTIONAL STORE ]</div>
  </Scene>
);
