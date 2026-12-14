import React from "react";
import { loadFont as loadOutfit } from "@remotion/google-fonts/Outfit";
import { loadFont as loadScript } from "@remotion/google-fonts/GreatVibes";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";

// "The invite": white studio floor, one unbroken camera, real depth and cast shadows.
// The form, the names, the address and the invite are made up. Beats follow Weekly/2026-12-15/W3-N6-invite/work/vo.json (30 fps).

const { fontFamily: UI } = loadOutfit("normal", { weights: ["500", "700", "800"], subsets: ["latin"] });
const { fontFamily: SCRIPT } = loadScript("normal", { weights: ["400"], subsets: ["latin"] });

const P = { ink: "#141414", grey: "#8b8a87", field: "#f1f0ed", line: "#d9d7d2", blue: "#2450ff", maroon: "#7c1631", gold: "#b98a2e", cream: "#fff7e3" };
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

/** camera keys: frame, target x, focus y (world; lands on screen y 1150), zoom, yaw, pitch */
const KEYS = [
  [0, 106, -545, 0.92, -9, -4],
  [36, 106, -540, 0.95, -8, -4],
  [55, 106, -545, 0.92, -6, -4],
  [95, 0, -585, 0.98, 7, -3],
  [125, 0, -625, 1.12, 4, -2],
  [160, 0, -630, 1.13, 2, -2],
  [196, 106, -614, 1.08, -2, -2],
  [212, 106, -614, 1.08, -3, -2],
  [235, 106, -612, 1.085, -4, -2],
  [285, 106, -614, 1.08, -2, -3],
  [312, 106, -540, 0.93, -8, -4],
  [360, 106, -540, 0.91, -11, -5],
  [398, 80, -530, 0.91, 3, -7],
  [430, 80, -520, 0.95, 8, -6],
  [500, 100, -535, 0.92, 9, -6],
  [576, 100, -540, 0.95, 4, -5],
] as const;

/** the world point (target x, focus y) sits at this screen height */
const FOCUS_Y = 1150;

/** Catmull-Rom through the keys, so the camera never stops dead */
const camera = (frame: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && frame > KEYS[i + 1][0]) i++;
  const k0 = KEYS[Math.max(0, i - 1)], k1 = KEYS[i], k2 = KEYS[i + 1], k3 = KEYS[Math.min(KEYS.length - 1, i + 2)];
  const t = Math.min(1, Math.max(0, (frame - k1[0]) / (k2[0] - k1[0])));
  return [1, 2, 3, 4, 5].map((c) => {
    const p0 = k0[c], p1 = k1[c], p2 = k2[c], p3 = k3[c];
    return 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t * t * t);
  });
};

/** an object in the world; (x, y, z) is its centre, y = 0 is the floor, negative is up */
const Obj: React.FC<{ x: number; y: number; z: number; w: number; h: number; rot?: number; flat?: boolean; style?: React.CSSProperties; children?: React.ReactNode }> = ({ x, y, z, w, h, rot = 0, flat, style, children }) => (
  <div style={{ position: "absolute", left: -w / 2, top: -h / 2, width: w, height: h, transform: `translate3d(${x}px, ${y}px, ${z}px) ${flat ? "rotateX(90deg)" : ""} rotateZ(${rot}deg)`, ...style }}>{children}</div>
);

const Shadow: React.FC<{ x: number; z: number; w: number; d: number; o: number }> = ({ x, z, w, d, o }) => (
  <Obj x={x} y={0} z={z} w={w} h={d} flat style={{ background: `radial-gradient(closest-side, rgba(30,26,20,${o}), rgba(30,26,20,${o * 0.55}) 55%, rgba(30,26,20,0))` }} />
);

const NAME = "Kumari Aaradhya Vaishnavi Sundareshwaran";
const ADDRESS = ["House 14, Sharma Sweets ke peeche,", "blue gate wali gali,", "paani ki tanki ke saamne,", "do dukaan chhod ke,", "peepal wale ped se left."];

const Label: React.FC<{ top: number; children: string }> = ({ top, children }) => (
  <div style={{ position: "absolute", left: 42, top, fontSize: 38, fontWeight: 700, color: P.grey }}>{children}</div>
);
const boxStyle: React.CSSProperties = { position: "absolute", left: 40, background: P.field, border: `3px solid ${P.line}`, borderRadius: 24, boxSizing: "border-box", fontWeight: 500, color: P.ink };

/** the phone is 720 x 1100 in the world, standing on the floor */
const PY = -550;
const Phone: React.FC<{ name: number; addr: number; frame: number }> = ({ name, addr, frame }) => {
  const full = ADDRESS.join("\n");
  const typedName = NAME.slice(0, Math.round(NAME.length * name));
  const caret = frame % 16 < 8 ? "|" : "";
  return (
    <>
      {[36, 27, 18, 9].map((d) => <Obj key={d} x={0} y={PY} z={-d} w={720} h={1100} style={{ background: d > 27 ? "#2a2a2c" : "#4a4a4e", borderRadius: 92 }} />)}
      <Obj x={0} y={PY} z={0} w={720} h={1100} style={{ background: P.ink, borderRadius: 92 }}>
        <div style={{ position: "absolute", inset: 14, background: "#fff", borderRadius: 80 }} />
        <div style={{ position: "absolute", left: 270, top: 30, width: 180, height: 40, borderRadius: 30, background: P.ink }} />
        <div style={{ position: "absolute", left: 42, top: 88, fontSize: 62, fontWeight: 800, color: P.ink }}>Delivery details</div>
        <Label top={184}>Name</Label>
        {/* the name box keeps growing, out past the edge of the phone */}
        <div style={{ ...boxStyle, top: 236, height: 110, minWidth: 640, fontSize: 40, lineHeight: "104px", padding: "0 24px", whiteSpace: "nowrap", transform: "translateZ(6px)" }}>{typedName}{name > 0 && name < 1 ? caret : ""}</div>
        <Label top={374}>Address</Label>
        <div style={{ ...boxStyle, top: 426, width: 640, height: 342, fontSize: 36, lineHeight: "62px", padding: "12px 22px", whiteSpace: "pre" }}>{full.slice(0, Math.round(full.length * addr))}{addr > 0 && addr < 1 ? caret : ""}</div>
        {/* where Submit used to live */}
        <div style={{ position: "absolute", left: 60, top: 830, width: 600, height: 130, borderRadius: 65, border: `4px dashed ${P.line}`, boxSizing: "border-box" }} />
      </Obj>
    </>
  );
};

const Invite: React.FC = () => (
  <div style={{ position: "absolute", inset: 0, background: P.cream, border: `16px solid ${P.maroon}`, borderRadius: 26, boxShadow: "0 40px 70px rgba(30,20,10,0.35)", color: P.maroon, textAlign: "center", fontWeight: 500 }}>
    <div style={{ position: "absolute", inset: 16, border: `4px solid ${P.gold}`, borderRadius: 12 }} />
    <div style={{ marginTop: 50, fontFamily: SCRIPT, fontSize: 98, whiteSpace: "nowrap", color: P.gold }}>Shubh Vivah</div>
    <div style={{ marginTop: 4, fontFamily: SCRIPT, fontSize: 94, lineHeight: "102px" }}>Bittu<br />weds Guddi</div>
    <div style={{ margin: "24px auto 22px", width: 200, height: 4, background: P.gold }} />
    <div style={{ fontSize: 42, lineHeight: "58px" }}>Dinner 8 pm onwards<br />Shagun Garden, Gate 2<br />Sapariwar padhaariye</div>
  </div>
);

const CAPTIONS: [number, string[]][] = [
  [0, ["Someone pasted", "the whole invite."]],
  [52, ["Ten seconds", "earlier..."]],
  [122, ["\u201CName? Full name,", "of course!\u201D"]],
  [210, ["\u201CBehind the", "sweet shop...\u201D"]],
  [288, ["\u201CCome to the", "wedding!\u201D"]],
  [335, ["Submit: \u201CThat's it.", "I'm leaving.\u201D"]],
  [402, ["Submit: \u201CHello?", "Developer?\u201D"]],
  [454, ["\u201CMadam...", "it is 2 a.m.\u201D"]],
  [510, ["Test your form with", "a real address."]],
];

/** frames where the voice says the word */
const SAID = { off: 30, peace: 100, wedding: 311, leaving: 362, calling: 402, dev: 456, twoAm: 486 };

export const Invite17: React.FC = () => {
  const frame = useCurrentFrame();
  const [tx, fy, zoom, yaw, pitch] = camera(frame);

  // story state: s = how far the invite has shoved, e = how far Submit has escaped
  const s = frame < 54 ? interpolate(frame, [0, SAID.off - 4, SAID.off + 6, 54], [0.56, 0.66, 0.9, 0.94], clamp)
    : frame < 290 ? interpolate(frame, [54, 90], [0.94, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) })
    : interpolate(frame, [292, SAID.wedding, 338], [0, 0.34, 1], clamp);
  const e = interpolate(frame, [SAID.leaving - 4, SAID.leaving + 36], [0, 1], clamp);
  const name = frame < 54 ? 1 : frame < 130 ? interpolate(frame, [54, 90], [1, 0], clamp) : interpolate(frame, [138, 196], [0, 1], clamp);
  const addr = frame < 54 ? 1 : frame < 205 ? interpolate(frame, [54, 90], [1, 0], clamp) : interpolate(frame, [214, 274], [0, 1], clamp);

  const fly = Math.min(1, s / 0.34);
  const push = Math.max(0, (s - 0.34) / 0.66);
  const card = { x: lerp(lerp(900, 480, fly), 170, push), y: lerp(lerp(-1000, -560, fly), -580, push), z: lerp(lerp(320, 70, fly), 80, push), rot: lerp(lerp(30, 12, fly), -7, push) };

  // the empty form is happy on "peace"
  const happy = frame > SAID.peace - 6 && frame < SAID.peace + 30 ? Math.abs(Math.sin((frame - SAID.peace + 6) / 36 * Math.PI * 2)) : 0;
  const fall = Easing.in(Easing.quad)(Math.min(1, e / 0.7));
  const bounce = e > 0.7 ? Math.sin(((e - 0.7) / 0.3) * Math.PI) * 90 : 0;
  const hop = frame > SAID.calling ? Math.abs(Math.sin((frame - SAID.calling) / 7)) * 20 : 0;
  const bx = lerp(-190 * push, -190, e);
  const by = lerp(-205 - 30 * push, -190, fall) - Math.sin(Math.min(1, e / 0.7) * Math.PI) * 190 - bounce - hop - happy * 46;
  const bz = lerp(10 + 90 * push, 190, e);
  const brot = lerp(-13 * push, 4, e) + (frame >= SAID.calling || frame < 50 || (frame > 340 && frame < SAID.leaving) ? Math.sin(frame * 1.7) * 3 : 0);

  const cap = [...CAPTIONS].reverse().find(([a]) => frame >= a) ?? CAPTIONS[0];
  const rise = frame < 4 ? 0 : interpolate(frame - cap[0], [0, 9], [26, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const end = frame >= 510;
  const dev = frame < SAID.dev || end ? 0 : interpolate(frame, [SAID.dev, SAID.dev + 10], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.7)) })
    + (frame > SAID.twoAm && frame < SAID.twoAm + 14 ? Math.sin((frame - SAID.twoAm) / 14 * Math.PI) * 0.14 : 0);

  return (
    <AbsoluteFill style={{ background: "linear-gradient(#fbfbf9 0%, #f1efeb 45%, #d9d6cf 100%)", fontFamily: UI }}>
      <AbsoluteFill style={{ perspective: 2600, perspectiveOrigin: `540px ${FOCUS_Y}px` }}>
        <div style={{ position: "absolute", left: 540, top: FOCUS_Y, width: 0, height: 0, transformStyle: "preserve-3d", transform: `rotateX(${pitch}deg) rotateY(${yaw}deg) scale3d(${zoom}, ${zoom}, ${zoom}) translate3d(${-tx}px, ${-fy}px, 0px)` }}>
          <Obj x={0} y={4} z={0} w={3200} h={3200} flat style={{ background: "radial-gradient(closest-side, #ffffff 0%, rgba(255,255,255,0.85) 45%, rgba(255,255,255,0) 100%)" }} />
          <Shadow x={70} z={-70} w={1150} d={520} o={0.42} />
          <Shadow x={bx + 40} z={bz} w={800} d={300} o={lerp(0.1, 0.45, e)} />
          <Phone name={name} addr={addr} frame={frame} />
          {s > 0.01 ? (
            <Obj x={card.x} y={card.y} z={card.z} w={560} h={720} rot={card.rot}><Invite /></Obj>
          ) : null}
          {frame >= SAID.calling ? [0, 1, 2].map((i) => {
            const k = ((frame - SAID.calling + i * 9) % 27) / 27;
            return <Obj key={i} x={bx} y={by} z={bz - 6} w={560 + k * 260} h={140 + k * 260} rot={brot} style={{ border: `7px solid ${P.blue}`, borderRadius: 400, opacity: 1 - k, boxSizing: "border-box" }} />;
          }) : null}
          <Obj x={bx} y={by} z={bz} w={560} h={140} rot={brot} style={{ background: P.blue, borderRadius: 70, color: "#fff", fontSize: 64, fontWeight: 800, textAlign: "center", lineHeight: "134px", boxShadow: "0 30px 50px rgba(20,30,90,0.35), inset 0 -10px 0 rgba(0,0,0,0.22)" }}>
            {frame >= SAID.calling ? "Calling dev..." : frame < 50 ? "Aaah!" : "Submit"}
          </Obj>
        </div>
      </AbsoluteFill>
      {dev > 0 ? (
        <div style={{ position: "absolute", left: 190, width: 700, top: 760, scale: dev, rotate: `${Math.sin(frame / 6) * 1.5}deg`, background: P.ink, color: "#fff", borderRadius: 48, padding: "34px 0 40px", textAlign: "center", boxShadow: "0 30px 60px rgba(0,0,0,0.35)" }}>
          <div style={{ fontSize: 40, fontWeight: 500, color: "#b9b7b2" }}>Developer</div>
          <div style={{ fontSize: 86, fontWeight: 800, marginTop: 6 }}>{frame < SAID.twoAm ? "zzz..." : "2:00 a.m."}</div>
        </div>
      ) : null}
      <AbsoluteFill style={{ background: "linear-gradient(rgba(251,251,249,1) 0px, rgba(251,251,249,0.98) 605px, rgba(251,251,249,0) 660px)" }} />
      <div style={{ position: "absolute", left: 90, right: 90, top: 350, textAlign: "center", translate: `0px ${rise}px`, fontWeight: 800, fontSize: 86, lineHeight: "96px", letterSpacing: "-0.02em", color: end ? P.blue : P.ink }}>
        {cap[1].map((l) => <div key={l}>{l}</div>)}
      </div>
      <div style={{ position: "absolute", left: 90, right: 90, top: 556, textAlign: "center", fontSize: 34, fontWeight: 500, color: P.grey }}>Made-up form · Reflecto Studios</div>
    </AbsoluteFill>
  );
};
