import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/InterTight";

// Reel "R7": the editing grammar of the owner's 7th reference (typed line with floating icons, whip pan, huge typing,
// dashboard card, sliding pills over a wall of work, flash to one word, screen slabs with italic accents, stacked rows,
// giant typing, sign-off), rebuilt with Reflecto's words, colours, screens and sound. Nothing of theirs is reused.
// 24.8 s at 30 fps. Times below are in seconds. Keep audio/bed_r7.py in step with them.

const { fontFamily } = loadFont("normal", { weights: ["400", "500", "600", "700"], subsets: ["latin"] });
loadFont("italic", { weights: ["500", "600", "700"], subsets: ["latin"] });

const LIME = "#d7ff3a";
const INK = "#0d0e0c";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const outEase = Easing.bezier(0.16, 1, 0.3, 1);
const inOut = Easing.bezier(0.77, 0, 0.18, 1);

const useT = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return frame / fps;
};
const ramp = (t: number, a: number, b: number, e = outEase) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: e });
const typed = (s: string, t: number, start: number, cps: number) => s.slice(0, Math.max(0, Math.floor((t - start) * cps)));

/** horizontal-only blur, for whip pans */
const HBlur: React.FC<{ id: string; x: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ id, x, children, style }) => (
  <AbsoluteFill style={style}>
    <svg width="0" height="0" style={{ position: "absolute" }}>
      <filter id={id} x="-50%" y="-10%" width="200%" height="120%">
        <feGaussianBlur stdDeviation={`${x.toFixed(1)} 0`} />
      </filter>
    </svg>
    <AbsoluteFill style={{ filter: x > 0.5 ? `url(#${id})` : undefined }}>{children}</AbsoluteFill>
  </AbsoluteFill>
);

const LightBG: React.FC<{ drift?: number }> = ({ drift = 0 }) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse 70% 55% at ${98 - drift}% 82%, ${LIME} 0%, rgba(215,255,58,0.55) 45%, rgba(215,255,58,0) 100%),
        radial-gradient(ellipse 80% 40% at ${8 + drift}% -4%, ${LIME} 0%, rgba(215,255,58,0) 90%),
        radial-gradient(ellipse 60% 40% at 0% 100%, rgba(215,255,58,0.35) 0%, rgba(215,255,58,0) 100%), #fdfff5`,
    }}
  />
);

const DarkBG: React.FC<{ glow?: number }> = ({ glow = 1 }) => (
  <AbsoluteFill style={{ background: "#050604" }}>
    <AbsoluteFill style={{ opacity: glow, background: "radial-gradient(ellipse 90% 34% at 50% 108%, rgba(215,255,58,0.62), rgba(215,255,58,0.16) 55%, rgba(215,255,58,0) 100%)" }} />
  </AbsoluteFill>
);

/** the soft, glowing ribbon behind the dark typing shots */
const Ribbon: React.FC<{ t: number; y?: number }> = ({ t, y = 760 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", filter: "blur(38px)", opacity: 0.55 }}>
    <path d={`M-100 ${y - 40 + Math.sin(t * 1.3) * 30} C 250 ${y - 160}, 560 ${y + 190}, 1200 ${y + 30 + Math.cos(t) * 40}`} stroke={LIME} strokeWidth={90} fill="none" />
  </svg>
);

const center: React.CSSProperties = { position: "absolute", left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center" };
const line = (size: number): React.CSSProperties => ({ fontFamily, fontSize: size, fontWeight: 500, letterSpacing: "-0.045em", color: INK, whiteSpace: "nowrap", lineHeight: 1 });

const Word: React.FC<{ t: number; at: number; children: React.ReactNode; from?: number }> = ({ t, at, children, from = 40 }) => {
  const p = ramp(t, at, at + 0.35);
  return <span style={{ display: "inline-block", opacity: p, translate: `${(1 - p) * from}px 0`, filter: `blur(${(1 - p) * 14}px)` }}>{children}</span>;
};

const Caret: React.FC<{ t: number; h: number; color?: string }> = ({ t, h, color = LIME }) => (
  <span style={{ display: "inline-block", width: Math.max(5, h * 0.07), height: h, marginLeft: h * 0.08, background: color, opacity: Math.floor(t * 3.2) % 2 ? 0.25 : 1, verticalAlign: "-0.12em" }} />
);

// ---------------------------------------------------------------- A: typed line with floating icons (0 to 2.2)
const FloatIcon: React.FC<{ x: number; y: number; s: number; blur: number; t: number; i: number; kind: number }> = ({ x, y, s, blur, t, i, kind }) => {
  const p = ramp(t, 0, 1.2);
  return (
    <div style={{ position: "absolute", left: x + Math.sin(t * 1.7 + i) * 18 - (1 - p) * 90 * (x < 540 ? 1 : -1), top: y - t * 34 + Math.cos(t * 2 + i) * 14, width: s, height: s * 0.74, borderRadius: s * 0.2, rotate: `${(i % 2 ? 1 : -1) * (10 + t * 4)}deg`, filter: `blur(${blur}px)`, opacity: 0.95,
      background: `linear-gradient(145deg, #f6ffd0, ${LIME} 70%, #b9e010)`, boxShadow: `0 ${s * 0.14}px ${s * 0.25}px rgba(120,150,0,0.28), inset 0 ${s * 0.04}px ${s * 0.08}px rgba(255,255,255,0.9)` }}>
      {kind === 0 ? (
        <div style={{ position: "absolute", inset: 0, display: "flex", gap: s * 0.09, justifyContent: "center", alignItems: "center" }}>{[0, 1, 2].map((d) => <div key={d} style={{ width: s * 0.12, height: s * 0.12, borderRadius: s, background: "#fff" }} />)}</div>
      ) : (
        <div style={{ position: "absolute", inset: s * 0.14, display: "flex", flexDirection: "column", gap: s * 0.08 }}>{[1, 0.75, 0.9].map((w, d) => <div key={d} style={{ width: `${w * 100}%`, height: s * 0.08, borderRadius: s, background: "#fff" }} />)}</div>
      )}
    </div>
  );
};

const SceneA: React.FC<{ t: number }> = ({ t }) => {
  const second = t >= 0.82;
  const whip = ramp(t, 1.86, 2.22, inOut);
  const blur = Math.sin(Math.PI * Math.min(1, whip)) * 55;
  const iconDrop = spring({ frame: Math.round((t - 1.0) * 30), fps: 30, config: { damping: 13, stiffness: 170 } });
  return (
    <>
      <LightBG drift={t * 4} />
      {t < 0.95 ? (
        <AbsoluteFill style={{ opacity: 1 - ramp(t, 0.8, 0.95) }}>
          <FloatIcon t={t} i={0} kind={0} x={-90} y={760} s={300} blur={7} />
          <FloatIcon t={t} i={1} kind={1} x={830} y={560} s={230} blur={4} />
          <FloatIcon t={t} i={2} kind={0} x={690} y={1330} s={420} blur={14} />
          <FloatIcon t={t} i={3} kind={1} x={130} y={1520} s={180} blur={2} />
        </AbsoluteFill>
      ) : null}
      <HBlur id="whipA" x={blur} style={{ translate: `${-whip * 1150}px 0` }}>
        <div style={{ ...center, top: 910, height: 110, ...line(104) }}>
          {!second ? (
            <div style={{ display: "flex", gap: 28 }}>
              <Word t={t} at={0.04}>Most</Word>
              <Word t={t} at={0.34} from={120}>stores</Word>
            </div>
          ) : (
            <div style={{ display: "flex", gap: 26, alignItems: "center" }}>
              <Word t={t} at={0.82} from={-20}>look like a</Word>
              <span style={{ display: "inline-flex", width: 112, height: 112, borderRadius: 30, background: INK, alignItems: "center", justifyContent: "center", scale: Math.max(0, iconDrop), translate: `0 ${(1 - iconDrop) * -60}px`, flex: "none" }}>
                <svg width={70} height={70} viewBox="0 0 24 24"><g fill="none" stroke={LIME} strokeWidth={2.2} strokeLinejoin="round"><rect x={3} y={3} width={18} height={18} rx={2} /><path d="M3 9h18M10 9v12" /></g></svg>
              </span>
              <Word t={t} at={1.18}>template.</Word>
            </div>
          )}
        </div>
      </HBlur>
    </>
  );
};

// ---------------------------------------------------------------- B and C: whip into huge typing, then a board card (1.86 to 4.35)
const Chevrons: React.FC<{ t: number }> = ({ t }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    {[[790, 1610, 1.0, 0.85], [955, 1730, 0.66, 0.5], [120, 520, 0.8, 0.45], [960, 300, 0.5, 0.35]].map(([x, y, s, o], i) => (
      <path key={i} d="M0 0 L190 -130 L190 130 Z" transform={`translate(${x - (t - 2.6) * 150 * s} ${y}) scale(${s})`} fill="#fff" stroke="#fff" strokeWidth={34} strokeLinejoin="round" opacity={o} style={{ filter: "drop-shadow(0 20px 40px rgba(130,160,0,0.35))" }} />
    ))}
  </svg>
);

const Board: React.FC<{ t: number }> = ({ t }) => {
  const fill = ramp(t, 3.0, 4.2, Easing.out(Easing.cubic));
  return (
    <div style={{ width: 860, borderRadius: 56, background: "#0c0d0b", padding: "56px 60px 60px", boxShadow: "0 70px 120px rgba(80,100,0,0.4)", fontFamily, color: "#f4efe8" }}>
      <div style={{ display: "flex", justifyContent: "space-between", fontSize: 30, color: "#a8a39b" }}><span>Your project board</span><span>example</span></div>
      <div style={{ fontSize: 76, fontWeight: 600, letterSpacing: "-0.04em", marginTop: 16 }}>Milestone {Math.min(3, 1 + Math.floor(fill * 2.4))} <span style={{ color: "#a8a39b" }}>of 4</span></div>
      <svg width={740} height={230} style={{ marginTop: 24, display: "block" }}>
        <path d="M0 210 C 110 200, 160 150, 260 160 S 420 70, 520 92 S 660 30, 740 18" fill="none" stroke={LIME} strokeWidth={7} strokeDasharray={1000} strokeDashoffset={1000 * (1 - fill)} />
        <path d="M0 228 H740" stroke="#262624" strokeWidth={3} />
      </svg>
      {["Scope agreed in writing", "First screens reviewed", "Weekly update sent"].map((s, i) => {
        const p = ramp(t, 3.15 + i * 0.28, 3.45 + i * 0.28);
        return (
          <div key={s} style={{ display: "flex", alignItems: "center", gap: 22, marginTop: 30, fontSize: 38, opacity: 0.25 + 0.75 * p }}>
            <span style={{ width: 46, height: 46, borderRadius: 30, background: p > 0.6 ? LIME : "#262624", display: "inline-flex", alignItems: "center", justifyContent: "center" }}>
              <svg width={28} height={28} viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke={INK} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" opacity={p} /></svg>
            </span>
            {s}
          </div>
        );
      })}
    </div>
  );
};

const SceneBC: React.FC<{ t: number }> = ({ t }) => {
  const inn = ramp(t, 1.86, 2.24, inOut);
  const out = ramp(t, 2.72, 3.08, inOut);
  const card = ramp(t, 2.72, 3.2, outEase);
  const push = ramp(t, 3.0, 4.3, Easing.linear);
  const exit = ramp(t, 4.14, 4.34, inOut);
  const blur = Math.sin(Math.PI * Math.min(1, inn)) * 55 + Math.sin(Math.PI * Math.min(1, out)) * 45;
  const s = typed("We build the", t, 1.98, 17);
  return (
    <>
      <LightBG drift={8 + t * 3} />
      <HBlur id="whipB" x={blur} style={{ translate: `${(1 - inn) * 1150 - out * 1250}px 0` }}>
        <div style={{ position: "absolute", right: 1080 - 940, top: 870, height: 180, display: "flex", alignItems: "center", ...line(168) }}>
          <span style={{ whiteSpace: "pre" }}>{s}</span>
          <Caret t={t} h={160} />
        </div>
      </HBlur>
      {t > 2.7 ? (
        <AbsoluteFill style={{ translate: `${(1 - card) * 1100 - exit * 300}px 0`, filter: `blur(${(1 - card) * 12 + exit * 20}px)` }}>
          <div style={{ position: "absolute", left: 110, top: 520, scale: 0.94 + push * 0.09, rotate: `${(1 - card) * 5}deg` }}><Board t={t} /></div>
          <div style={{ ...center, top: 1390, ...line(118) }}>
            <span style={{ fontStyle: "italic", fontWeight: 600, opacity: ramp(t, 3.35, 3.7), translate: `0 ${(1 - ramp(t, 3.35, 3.7)) * 50}px` }}>whole thing.</span>
          </div>
          <Chevrons t={t} />
        </AbsoluteFill>
      ) : null}
    </>
  );
};

// ---------------------------------------------------------------- D: pills sliding over a wall of work (4.3 to 8.9)
const SHOTS = ["s_d2c", "s_web", "s_services", "s_guides"];
const shot = (n: string) => staticFile(`r7/${n}.png`);

const Pill: React.FC<{ label: string; search?: boolean; t: number; active: number }> = ({ label, search, t, active }) => (
  <div style={{ height: 190, padding: search ? "0 26px 0 58px" : "0 70px", borderRadius: 120, display: "flex", alignItems: "center", gap: 30, flex: "none", fontFamily, fontSize: 92, fontWeight: 500, letterSpacing: "-0.04em",
    background: search ? "#fbfff0" : "linear-gradient(180deg, rgba(255,255,255,0.16), rgba(255,255,255,0.03))", color: search ? INK : "#f6f7ee",
    border: search ? "none" : "2px solid rgba(255,255,255,0.42)", boxShadow: search ? `0 0 90px rgba(215,255,58,0.55)` : "inset 0 2px 18px rgba(255,255,255,0.22), 0 24px 60px rgba(0,0,0,0.5)", scale: 1 + active * 0.08 }}>
    {search ? (
      <>
        <span style={{ minWidth: 410, whiteSpace: "pre" }}>{typed("Websites", t, 6.0, 9)}<Caret t={t} h={84} color="#7a9400" /></span>
        <span style={{ width: 142, height: 142, borderRadius: 90, background: INK, display: "inline-flex", alignItems: "center", justifyContent: "center" }}>
          <svg width={74} height={74} viewBox="0 0 24 24"><g fill="none" stroke={LIME} strokeWidth={2.4} strokeLinecap="round"><circle cx={10.5} cy={10.5} r={6.5} /><path d="M15.5 15.5L20 20" /></g></svg>
        </span>
      </>
    ) : (
      label
    )}
  </div>
);

// widths used to centre each pill in turn (measured from the stills; keep in step with the labels)
const PILLS = [
  { label: "Stores", w: 400 },
  { label: "Apps", w: 330 },
  { label: "Websites", w: 660, search: true },
  { label: "AI agents", w: 520 },
  { label: "Follow-ups", w: 590 },
];
const GAP = 60;
const centres = PILLS.reduce<number[]>((acc, p, i) => [...acc, i === 0 ? p.w / 2 : acc[i - 1] + PILLS[i - 1].w / 2 + GAP + p.w / 2], []);

const SceneD: React.FC<{ t: number }> = ({ t }) => {
  const at = interpolate(t, [4.3, 4.75, 5.3, 5.75, 6.1, 7.35, 7.75], [centres[0] - 330, centres[0], centres[0], centres[1], centres[2], centres[2], centres[3]], { ...clamp, easing: inOut });
  const pull = ramp(t, 7.85, 8.35, inOut);
  const speed = Math.abs(interpolate(t + 1 / 30, [4.3, 4.75, 5.3, 5.75, 6.1, 7.35, 7.75], [centres[0] - 330, centres[0], centres[0], centres[1], centres[2], centres[2], centres[3]], { ...clamp, easing: inOut }) - at);
  const x = interpolate(pull, [0, 1], [at, centres[2]]);
  const k = 1 - pull * 0.5;
  const enter = ramp(t, 4.3, 4.6);
  return (
    <>
      <DarkBG glow={ramp(t, 4.25, 4.8)} />
      <Ribbon t={t} y={620} />
      {/* wall of our own pages, two columns at different depths, scrolling */}
      {[0, 1].map((col) => (
        <div key={col} style={{ position: "absolute", left: col === 0 ? -70 : 190, top: col === 0 ? 260 : 120, width: col === 0 ? 560 : 440, translate: `${(1 - enter) * -500}px ${-(t - 4.3) * (col === 0 ? 135 : 80)}px`, filter: `blur(${col === 0 ? 0.6 : 5}px)`, opacity: col === 0 ? 0.92 : 0.5, rotate: "-6deg" }}>
          {[...SHOTS, ...SHOTS].map((s, i) => (
            <div key={i} style={{ width: "100%", height: 380, borderRadius: 22, overflow: "hidden", marginBottom: 30, border: "2px solid rgba(215,255,58,0.35)", boxShadow: "0 30px 60px rgba(0,0,0,0.6)" }}>
              <Img src={shot(SHOTS[(i + col * 2) % 4])} style={{ height: "112%", display: "block", filter: (i + col) % 2 ? "invert(0.94) hue-rotate(180deg)" : "brightness(1.9) contrast(1.15)" }} />
            </div>
          ))}
        </div>
      ))}
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(5,6,4,0) 55%, rgba(5,6,4,0.7) 90%)" }} />
      <HBlur id="whipD" x={Math.min(26, speed * 0.22)}>
        <div style={{ position: "absolute", top: 865, left: 540, scale: k, transformOrigin: "0 95px" }}>
          <div style={{ display: "flex", gap: GAP, translate: `${-x}px 0` }}>
            {PILLS.map((p, i) => (
              <div key={p.label} style={{ width: p.w, flex: "none", display: "flex", justifyContent: "center" }}>
                <Pill label={p.label} search={p.search} t={t} active={Math.max(0, 1 - Math.abs(centres[i] - x) / 300) * (1 - pull)} />
              </div>
            ))}
          </div>
        </div>
      </HBlur>
      <div style={{ ...center, top: 1180, fontFamily, fontSize: 62, color: "#f6f7ee", letterSpacing: "-0.035em", opacity: ramp(t, 8.0, 8.3) }}>
        <span>one team for <i style={{ color: LIME }}>all of it</i></span>
      </div>
    </>
  );
};

// ---------------------------------------------------------------- E: flash band, then one word in a pill (8.85 to 9.8)
const SceneE: React.FC<{ t: number }> = ({ t }) => {
  const band = ramp(t, 8.84, 9.04, inOut);
  const pill = spring({ frame: Math.round((t - 9.02) * 30), fps: 30, config: { damping: 14, stiffness: 180 } });
  if (t < 9.04) {
    const h = 130 + band * 1800;
    return <div style={{ position: "absolute", left: 0, right: 0, top: 960 - h / 2, height: h, background: "#fdfff5", boxShadow: `0 0 140px 40px rgba(215,255,58,0.6)` }} />;
  }
  const exit = ramp(t, 9.66, 9.84, inOut);
  return (
    <>
      <LightBG drift={20} />
      <Ribbon t={t} y={960} />
      <div style={{ ...center, top: 840, height: 240, scale: (0.6 + 0.4 * pill) * (1 - exit * 0.4), opacity: 1 - exit }}>
        <div style={{ ...line(122), background: "#fff", borderRadius: 160, padding: "56px 90px 62px", minWidth: 330 + 450 * pill, textAlign: "center", boxShadow: "0 40px 90px rgba(120,150,0,0.3), inset 0 0 40px rgba(215,255,58,0.55)" }}>
          <span style={{ opacity: ramp(t, 9.16, 9.36) }}>One team</span>
        </div>
      </div>
    </>
  );
};

// ---------------------------------------------------------------- F: small typed line (9.8 to 11.25)
const SceneF: React.FC<{ t: number }> = ({ t }) => {
  const s = typed("Built by the people you talk to.", t, 9.82, 30);
  const whip = ramp(t, 11.12, 11.45, inOut);
  return (
    <>
      <LightBG drift={24 - (t - 9.8) * 6} />
      <HBlur id="whipF" x={Math.sin(Math.PI * Math.min(1, whip)) * 50} style={{ translate: `${-whip * 1150}px 0` }}>
        <div style={{ ...center, top: 920, height: 90, ...line(68), scale: 0.92 + ramp(t, 9.8, 11.2, Easing.linear) * 0.14 }}>
          <span style={{ whiteSpace: "pre" }}>{s}</span>
          <Caret t={t} h={64} />
        </div>
      </HBlur>
    </>
  );
};

// ---------------------------------------------------------------- G: website slab with italic accents (11.12 to 13.9)
const Slab: React.FC<{ src: string; width: number; style?: React.CSSProperties; bar?: boolean; h?: number; zoom?: number }> = ({ src, width, style, bar = true, h = 640, zoom = 1.55 }) => (
  <div style={{ width, borderRadius: 30, overflow: "hidden", background: "#0b0b0b", boxShadow: "0 60px 110px rgba(60,80,0,0.42), 0 0 0 2px rgba(0,0,0,0.6)", ...style }}>
    {bar ? (
      <div style={{ height: 54, display: "flex", alignItems: "center", gap: 14, padding: "0 24px", background: "#171815" }}>
        {[LIME, "#4b4d45", "#4b4d45"].map((c, i) => <span key={i} style={{ width: 16, height: 16, borderRadius: 10, background: c }} />)}
        <span style={{ marginLeft: 18, fontFamily, fontSize: 24, color: "#a8a39b" }}>reflect-o.studio</span>
      </div>
    ) : null}
    <div style={{ height: h, overflow: "hidden" }}>
      <Img src={src} style={{ width: `${zoom * 100}%`, display: "block" }} />
    </div>
  </div>
);

const Lens: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <svg width={210} height={210} viewBox="0 0 24 24" style={{ position: "absolute", left: x, top: y, filter: "drop-shadow(0 18px 26px rgba(90,110,0,0.45))" }}>
    <circle cx={10} cy={10} r={6.6} fill="rgba(255,255,255,0.22)" stroke={LIME} strokeWidth={2.6} />
    <path d="M15 15l6 6" stroke={LIME} strokeWidth={3.2} strokeLinecap="round" />
  </svg>
);

const SceneG: React.FC<{ t: number }> = ({ t }) => {
  const inn = ramp(t, 11.12, 11.55, outEase);
  const push = ramp(t, 11.5, 13.7, Easing.linear);
  const swap = ramp(t, 12.55, 12.9, inOut);
  const out = ramp(t, 13.66, 13.95, inOut);
  return (
    <>
      <LightBG drift={6 + (t - 11) * 5} />
      {[[560, 1560, 420, 0.9], [-120, 1700, 380, 0.7], [700, 1760, 300, 0.6]].map(([x, y, w, o], i) => (
        <div key={i} style={{ position: "absolute", left: x - (t - 11) * 60 * (i + 1), top: y - (t - 11) * 40, width: w, height: w * 0.34, borderRadius: w, background: "#fff", opacity: o, filter: "blur(16px)" }} />
      ))}
      <HBlur id="whipG" x={Math.sin(Math.PI * Math.min(1, inn)) * 38 + out * 40} style={{ translate: `${(1 - inn) * 1150}px ${out * -1300}px` }}>
        <div style={{ ...center, top: 420, ...line(112), gap: 30, translate: `${-push * 26}px 0` }}>
          <Word t={t} at={11.55}><i style={{ fontWeight: 700 }}>Nothing</i></Word>
          <Word t={t} at={11.85}>comes</Word>
        </div>
        <div style={{ position: "absolute", left: 50, top: 610, perspective: 1800, scale: 0.95 + push * 0.09 }}>
          <div style={{ transform: `rotateY(${-16 + push * 22}deg) rotateX(${5 - push * 4}deg)`, width: 980, height: 694, position: "relative" }}>
            <Slab src={shot("s_d2c")} width={980} style={{ position: "absolute", translate: `${-swap * 1100}px 0`, filter: `blur(${Math.sin(Math.PI * swap) * 10}px)` }} />
            <Slab src={shot("s_web")} width={980} style={{ position: "absolute", translate: `${(1 - swap) * 1100}px 0`, filter: `blur(${Math.sin(Math.PI * swap) * 10}px)` }} />
          </div>
        </div>
        <Lens x={interpolate(push, [0, 1], [700, 860])} y={1190 + Math.sin(t * 2.6) * 30} />
        <div style={{ ...center, top: 1390, ...line(112), translate: `${push * 26}px 0` }}>
          <Word t={t} at={12.3} from={160}><i style={{ fontWeight: 600 }}>off a shelf.</i></Word>
        </div>
      </HBlur>
    </>
  );
};

// ---------------------------------------------------------------- H: screens sliding past, one italic word each (13.7 to 15.75)
const SceneH: React.FC<{ t: number }> = ({ t }) => {
  const cards = [{ src: "s_services", word: "Scope", zoom: 1.35, h: 660 }, { src: "s_flow", word: "in", zoom: 1.0, h: 660 }, { src: "s_guides", word: "writing.", zoom: 1.6, h: 660 }];
  const times = [13.66, 14.0, 14.55, 14.75, 15.12];
  const pos = interpolate(t, times, [-0.9, 0, 0.08, 1, 2], { ...clamp, easing: inOut });
  const speed = Math.abs(interpolate(t + 1 / 30, times, [-0.9, 0, 0.08, 1, 2], { ...clamp, easing: inOut }) - pos);
  const idx = Math.max(0, Math.min(2, Math.round(pos)));
  return (
    <>
      <LightBG drift={14} />
      <HBlur id="whipH" x={Math.min(34, speed * 130)}>
        {cards.map((c, i) => (
          <div key={c.src} style={{ position: "absolute", left: 70 + (i - pos) * 1010, top: 700, width: 940, height: 714, display: "flex", alignItems: "center", scale: 1 - Math.min(1, Math.abs(i - pos)) * 0.14 }}>
            {c.src === "s_flow" ? <Slab src={shot(c.src)} width={940} zoom={1} h={201} /> : <Slab src={shot(c.src)} width={940} zoom={c.zoom} h={c.h} />}
          </div>
        ))}
        <div style={{ ...center, top: 540, ...line(150) }}>
          <span key={idx} style={{ fontStyle: "italic", fontWeight: 600 }}>{cards[idx].word}</span>
        </div>
      </HBlur>
    </>
  );
};

// ---------------------------------------------------------------- I: stacked limit rows (15.72 to 18.4)
const ROWS = [
  "Reads by default",
  "Writes only where agreed",
  "A person signs off risky steps",
  "Never sends without a yes",
  "Never opens a task twice",
  "Never closes a job unconfirmed",
];
const SceneI: React.FC<{ t: number }> = ({ t }) => {
  const head = ramp(t, 16.0, 16.45);
  const focus = interpolate(t, [15.9, 16.4, 16.75, 17.0, 17.3, 17.55, 17.9], [0, 2, 2, 3, 3, 5, 5], { ...clamp, easing: inOut });
  const out = ramp(t, 18.15, 18.42, inOut);
  return (
    <>
      <DarkBG glow={0.25} />
      <Ribbon t={t * 0.6} y={420} />
      <AbsoluteFill style={{ translate: `0 ${-out * 1500}px`, filter: `blur(${out * 22}px)`, scale: 1 + ramp(t, 17.5, 18.2, Easing.linear) * 0.1 }}>
        <div style={{ ...center, top: 420, ...line(86), color: "#f6f7ee", opacity: head, translate: `0 ${(1 - head) * 60}px` }}>
          <span>AI with <i style={{ fontWeight: 700, color: LIME }}>written</i> limits</span>
        </div>
        {ROWS.map((r, i) => {
          const d = i - focus;
          const p = ramp(t, 15.74 + i * 0.07, 16.1 + i * 0.07);
          const on = Math.max(0, 1 - Math.abs(d) * 1.4);
          return (
            <div key={r} style={{ position: "absolute", left: 90, width: 900, height: 148, top: 960 + d * 128 + (1 - p) * 700, scale: 1 - Math.min(3, Math.abs(d)) * 0.085, zIndex: 10 - Math.round(Math.abs(d)), borderRadius: 26,
              background: on > 0.5 ? "#fbfff0" : "#2a2c26", color: on > 0.5 ? INK : "#8f928a", opacity: Math.max(0.22, 1 - Math.abs(d) * 0.24) * p, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 44px", fontFamily, fontSize: 52, fontWeight: 600, letterSpacing: "-0.035em",
              boxShadow: on > 0.5 ? "0 30px 80px rgba(215,255,58,0.35)" : "0 20px 40px rgba(0,0,0,0.55)", border: "1px solid rgba(255,255,255,0.14)" }}>
              <span>{r}</span>
              <span style={{ width: 22, height: 22, borderRadius: 14, background: on > 0.5 ? "#8aab00" : "#55584e", flex: "none" }} />
            </div>
          );
        })}
      </AbsoluteFill>
    </>
  );
};

// ---------------------------------------------------------------- J: giant typing that pulls out to the full line (18.4 to 20.2)
const SceneJ: React.FC<{ t: number }> = ({ t }) => {
  const text = "Two projects at a time.";
  const s = typed(text, t, 18.46, 19);
  const pull = ramp(t, 19.25, 19.75, inOut);
  const scale = interpolate(pull, [0, 1], [2.6, 1]);
  // while zoomed, the caret stays near the right of the frame; after the pull the whole line is centred
  const rightZoomed = 1080 - 820;
  return (
    <>
      <DarkBG glow={0.18} />
      <Ribbon t={t} y={930} />
      <HBlur id="whipJ" x={Math.sin(Math.PI * pull) * 16}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 870, height: 180, display: "flex", alignItems: "center", justifyContent: pull > 0.5 ? "center" : "flex-end", paddingRight: pull > 0.5 ? 0 : rightZoomed }}>
          <div style={{ ...line(94), color: "#f6f7ee", scale, transformOrigin: pull > 0.5 ? "50% 50%" : "100% 50%", textShadow: "0 0 40px rgba(215,255,58,0.5)" }}>
            <span style={{ whiteSpace: "pre" }}>{s}</span>
            <Caret t={t} h={90} />
          </div>
        </div>
      </HBlur>
    </>
  );
};

// ---------------------------------------------------------------- K and L: sign-off (20.2 to 24.8)
const SceneKL: React.FC<{ t: number }> = ({ t }) => {
  const flash = 1 - ramp(t, 20.2, 20.55);
  const pill = ramp(t, 20.35, 20.95, inOut);
  const lockOut = ramp(t, 21.85, 22.1, inOut);
  const endIn = t >= 23.3;
  const word = "Reflecto Studios";
  return (
    <>
      <LightBG drift={(t - 20) * 5} />
      <Ribbon t={t * 0.7} y={900} />
      {t < 22.1 ? (
        <div style={{ ...center, top: 830, height: 260, opacity: 1 - lockOut, scale: 1 + lockOut * 0.25, filter: `blur(${lockOut * 20}px)` }}>
          <div style={{ position: "relative", ...line(116), fontWeight: 700, padding: "50px 60px 60px", borderRadius: 160 }}>
            <div style={{ position: "absolute", inset: 0, borderRadius: 160, background: "#fff", scale: `${0.2 + 0.8 * pill} 1`, opacity: pill * (1 - ramp(t, 21.0, 21.35)) , boxShadow: "0 30px 80px rgba(120,150,0,0.3)" }} />
            <span style={{ position: "relative" }}>
              {word.split("").map((c, i) => {
                const p = ramp(t, 20.55 + i * 0.04, 20.95 + i * 0.04);
                return <span key={i} style={{ display: "inline-block", whiteSpace: "pre", opacity: p, translate: `0 ${(1 - p) * 70}px`, rotate: `${(1 - p) * 20}deg`, filter: `blur(${(1 - p) * 8}px)` }}>{c}</span>;
              })}
              <span style={{ color: "#8aab00", opacity: ramp(t, 21.2, 21.4) }}>.</span>
            </span>
          </div>
        </div>
      ) : null}
      {t >= 22.1 && !endIn ? (
        <div style={{ ...center, top: 910, height: 100, ...line(70), opacity: 1 - ramp(t, 23.15, 23.3), scale: 0.96 + ramp(t, 22.1, 23.3, Easing.linear) * 0.08 }}>
          <span style={{ whiteSpace: "pre" }}>{typed("Built for you, not rented.", t, 22.12, 30)}</span>
          <Caret t={t} h={66} />
        </div>
      ) : null}
      {endIn ? (
        <>
          <div style={{ ...center, top: 900, height: 120, ...line(116), fontWeight: 600 }}>
            <span style={{ whiteSpace: "pre" }}>{typed("We build yours.", t, 23.36, 20)}</span>
            <Caret t={t} h={108} />
          </div>
          <div style={{ ...center, top: 1100, ...line(54), opacity: ramp(t, 24.1, 24.45) }}>
            <span style={{ background: INK, color: LIME, padding: "22px 46px 28px", borderRadius: 80 }}>reflect-o.studio</span>
          </div>
        </>
      ) : null}
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </>
  );
};

export const R7: React.FC = () => {
  const t = useT();
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#fdfff5" }}>
      {t < 1.86 ? <SceneA t={t} /> : t < 2.22 ? (
        // during the whip both lines ride the same strip
        <>
          <SceneBC t={t} />
          <AbsoluteFill style={{ translate: `${-ramp(t, 1.86, 2.22, inOut) * 1150}px 0` }}>
            <div style={{ ...center, top: 910, height: 110, ...line(104), gap: 26, filter: "blur(14px)" }}>
              <span>look like a</span>
              <span style={{ width: 112, height: 112, borderRadius: 30, background: INK, flex: "none" }} />
              <span>template.</span>
            </div>
          </AbsoluteFill>
        </>
      ) : t < 4.3 ? <SceneBC t={t} /> : t < 8.84 ? <SceneD t={t} /> : t < 9.8 ? (
        <>
          {t < 9.04 ? <SceneD t={t} /> : null}
          <SceneE t={t} />
        </>
      ) : t < 11.12 ? <SceneF t={t} /> : t < 11.45 ? (
        <>
          <SceneG t={t} />
          <AbsoluteFill style={{ translate: `${-ramp(t, 11.12, 11.45, inOut) * 1150}px 0` }}>
            <div style={{ ...center, top: 920, height: 90, ...line(68), filter: "blur(10px)" }}>Built by the people you talk to.</div>
          </AbsoluteFill>
        </>
      ) : t < 13.68 ? <SceneG t={t} /> : t < 15.72 ? <SceneH t={t} /> : t < 18.42 ? <SceneI t={t} /> : t < 20.2 ? <SceneJ t={t} /> : <SceneKL t={t} />}
    </AbsoluteFill>
  );
};
