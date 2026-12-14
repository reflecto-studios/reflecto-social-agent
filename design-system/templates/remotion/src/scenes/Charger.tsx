import React from "react";
import { AbsoluteFill, Easing, interpolate, random, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Fredoka";

// "The one charger": soft clay 3D desk, one lit set on a deep indigo backdrop. No outlines:
// volume comes from gradients, rim light and contact shadows. The office is made up.

const { fontFamily: CLAY } = loadFont("normal", { weights: ["500", "700"], subsets: ["latin"] });

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const K = { back: "#232a6b", cream: "#fff1dc", cable: "#ff7a45", mint: "#7ee8b7", red: "#ff5d6c" };

/** clay tones: [highlight, body, shade] */
const TONES = {
  coral: ["#ffb29a", "#f2785c", "#b4472f"],
  mustard: ["#ffe39a", "#f2b63d", "#b57c12"],
  mint: ["#c2f5dc", "#62c99b", "#2f8564"],
  lilac: ["#ddd0ff", "#a48bea", "#6c52b4"],
  sky: ["#c4e6ff", "#6fb4ea", "#3674ab"],
  skin: ["#ffd9bd", "#e6a580", "#b0714f"],
  skin2: ["#eebd9a", "#c6855c", "#8d5534"],
  hair: ["#6b5550", "#372a2b", "#1a1214"],
  wood: ["#f3c795", "#cf9663", "#8f5f38"],
  putty: ["#f4ead6", "#d8cbb0", "#988a70"],
  cable: ["#ffc09c", "#ff7a45", "#c24a1d"],
} as const;
type Tone = keyof typeof TONES;
const g = (t: Tone) => `url(#clay-${t})`;

const Defs: React.FC = () => (
  <defs>
    {(Object.keys(TONES) as Tone[]).map((t) => (
      <radialGradient key={t} id={`clay-${t}`} cx="0.34" cy="0.28" r="0.85">
        <stop offset="0" stopColor={TONES[t][0]} />
        <stop offset="0.45" stopColor={TONES[t][1]} />
        <stop offset="1" stopColor={TONES[t][2]} />
      </radialGradient>
    ))}
    <radialGradient id="pool" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#8b9bff" stopOpacity="0.55" />
      <stop offset="1" stopColor="#8b9bff" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="top" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#c98f5c" />
      <stop offset="0.55" stopColor="#f0c28d" />
      <stop offset="1" stopColor="#dca874" />
    </linearGradient>
    <radialGradient id="hole" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0.55" stopColor="#000" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="scrim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0.66" stopColor="#232a6b" />
      <stop offset="1" stopColor="#232a6b" stopOpacity="0" />
    </linearGradient>
    <filter id="soft" x="-50%" y="-100%" width="200%" height="300%"><feGaussianBlur stdDeviation="14" /></filter>
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="40" /></filter>
  </defs>
);

const Shadow: React.FC<{ x: number; y: number; rx: number; o?: number }> = ({ x, y, rx, o = 0.45 }) => (
  <ellipse cx={x} cy={y} rx={rx} ry={rx * 0.2} fill="#3a1d10" opacity={o} filter="url(#soft)" />
);

/** a fat rounded clay sausage between points, with a soft highlight along it */
const Tube: React.FC<{ d: string; w: number; tone: Tone }> = ({ d, w, tone }) => (
  <g fill="none" strokeLinecap="round" strokeLinejoin="round">
    <path d={d} stroke={TONES[tone][2]} strokeWidth={w} />
    <path d={d} stroke={TONES[tone][1]} strokeWidth={w * 0.74} transform={`translate(${-w * 0.07} ${-w * 0.09})`} />
    <path d={d} stroke={TONES[tone][0]} strokeWidth={w * 0.26} transform={`translate(${-w * 0.15} ${-w * 0.19})`} />
  </g>
);

type Pt = [number, number];
type Mood = "pull" | "shock" | "calm";
type Who = { x: number; y: number; s: number; body: Tone; skin: Tone; hand: [number, number]; batt: string; hairStyle: number };

const WHO: Who[] = [
  { x: 150, y: 1180, s: 1, body: "coral", skin: "skin", hand: [262, 1096], batt: "4%", hairStyle: 0 },
  { x: 285, y: 920, s: 0.95, body: "mustard", skin: "skin2", hand: [348, 978], batt: "9%", hairStyle: 1 },
  { x: 540, y: 850, s: 0.95, body: "mint", skin: "skin", hand: [540, 1045], batt: "2%", hairStyle: 2 },
  { x: 795, y: 920, s: 0.95, body: "lilac", skin: "skin2", hand: [728, 972], batt: "7%", hairStyle: 1 },
  { x: 930, y: 1180, s: 1, body: "sky", skin: "skin", hand: [822, 1100], batt: "1%", hairStyle: 0 },
];

/** one clay colleague: body, head, face, hair, and a low-battery phone above */
const Colleague: React.FC<{ w: Who; lean: number; mood: Mood; showBatt: boolean }> = ({ w, lean, mood, showBatt }) => {
  const frame = useCurrentFrame();
  const at = FIVE + WHO.indexOf(w) * 4;
  const me = WHO.indexOf(w);
  const talk = speaking(frame, me);
  const five = frame >= at && frame < at + 12 ? Math.sin(((frame - at) / 12) * Math.PI) : 0;
  const hop = talk ? 0.8 + 0.2 * Math.sin(frame / 2) : five;
  const dir = w.x === 540 ? 0 : w.x < 540 ? -1 : 1;
  return (
    <g transform={`translate(${w.x + dir * lean} ${w.y}) scale(${w.s}) rotate(${dir * lean * 0.22})`}>
      <path d="M-100 200C-100 40-55-20 0-20s100 60 100 220q-100 44-200 0z" fill={g(w.body)} />
      <circle cx={0} cy={-78} r={82} fill={g(w.skin)} />
      {w.hairStyle === 0 ? <path d="M-84-90c-6-110 174-110 168 0-30-44-52-34-84-48-18 30-56 24-84 48z" fill={g("hair")} /> : null}
      {w.hairStyle === 1 ? <g fill={g("hair")}><circle cx={-48} cy={-138} r={38} /><circle cx={4} cy={-156} r={44} /><circle cx={52} cy={-136} r={36} /></g> : null}
      {w.hairStyle === 2 ? <g fill={g("hair")}><path d="M-86-80c-8-116 180-116 172 0q-20-56-86-56t-86 56z" /><circle cx={0} cy={-168} r={32} /></g> : null}
      {[-28, 28].map((ex) => (
        <g key={ex}>
          {mood === "shock" ? <circle cx={ex} cy={-76} r={17} fill="#fff" /> : null}
          <ellipse cx={ex} cy={-76} rx={8} ry={mood === "pull" ? 5 : 10} fill="#241a22" />
          {mood === "pull" ? <path d={ex < 0 ? "M-46-104l32 12" : "M46-104l-32 12"} stroke="#241a22" strokeWidth={8} strokeLinecap="round" /> : null}
        </g>
      ))}
      {mood === "shock" ? <ellipse cx={0} cy={-34} rx={15} ry={20} fill="#5a2430" /> : talk ? <ellipse cx={0} cy={-34} rx={22} ry={8 + Math.abs(Math.sin(frame / 2.2)) * 18} fill="#5a2430" /> : mood === "pull" ? <rect x={-24} y={-46} width={48} height={20} rx={10} fill="#fff6ec" stroke="#5a2430" strokeWidth={5} /> : <path d="M-18-42q18 16 36 0" fill="none" stroke="#5a2430" strokeWidth={8} strokeLinecap="round" />}
      {showBatt ? (
        <g transform={`translate(${-dir * 24} ${-238 - hop * 30}) rotate(${-dir * 6}) scale(${1 + hop * 0.35})`}>
          <rect x={-56} y={-30} width={112} height={60} rx={18} fill="#fff6ec" />
          <rect x={-44} y={-18} width={12} height={36} rx={4} fill={K.red} />
          <text x={12} y={14} textAnchor="middle" fontFamily={CLAY} fontWeight={700} fontSize={38} fill="#2b2140">{w.batt}</text>
        </g>
      ) : null}
    </g>
  );
};

/** puffy extruded clay lettering */
const Title: React.FC<{ lines: string[]; size?: number; top?: number; from: number; to: number; color?: string }> = ({ lines, size = 118, top = 360, from, to, color = K.cream }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < from || frame >= to) return null;
  const extrude = [...Array(9)].map((_, i) => `0 ${i + 1}px 0 #7a62c9`).join(",") + ", 0 22px 24px rgba(8,8,40,.55)";
  return (
    <div style={{ position: "absolute", left: 90, right: 90, top, textAlign: "center", fontFamily: CLAY, fontWeight: 700, fontSize: size, lineHeight: 1.08, color, textShadow: extrude }}>
      {lines.map((l, i) => {
        // the first card is already standing at frame 0 (poster)
        const s = from === 0 ? 1 : spring({ frame: frame - from - i * 6, fps, config: { damping: 11, stiffness: 170 } });
        return <div key={l} style={{ scale: s, whiteSpace: "nowrap" }}>{l}</div>;
      })}
    </div>
  );
};

/** timeline, in frames */
// timed to work/vo.json (frames at 30 fps)
const FIVE = 25; // "पाँच"
// who is speaking: [frame, person, length]
const SPEAK: [number, number, number][] = [[53, 2, 30], [86, 0, 14], [100, 4, 38]];
const RING = 122; // "कॉल"
const SERVER = 262; // "सर्वर"
const GASP = 293; // "अरे!"
const SNAP = 325; // "निकल"
const OFF = 360; // "पूरी दुकान"
const PING = 405; // "हेलो"
const ASK = 443; // "ऐप बंद है"
const REPLY = 473; // "नहीं मैम"
const END = 536;
const WHAT = 570; // "क्या चल रहा"
export const CHARGER_FRAMES = 618;
const speaking = (frame: number, i: number) => SPEAK.some(([at, who, len]) => who === i && frame >= at && frame < at + len);

export const Charger: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const dark = interpolate(frame, [SNAP + 18, SNAP + 30], [0, 1], clamp);
  // the plug creeps out while the voice holds on "और...", then flies
  const creep = interpolate(frame, [GASP, SNAP], [0, 0.09], clamp);
  const fly = frame < SNAP ? creep : interpolate(frame, [SNAP, SNAP + 16], [0.09, 1], { ...clamp, easing: Easing.out(Easing.quad) });
  const recoil = spring({ frame: frame - SNAP, fps, config: { damping: 9, stiffness: 120 } });
  // tug of war: each person yanks in turn, harder as the snap gets closer
  const power = interpolate(frame, [0, 90, SNAP - 20, SNAP], [1, 1.4, 2.6, 3.4], clamp);
  const yank = (i: number) => (frame < SNAP ? 14 * power * Math.max(0, Math.sin(frame / 5.5 - i * 1.3)) + 6 + (speaking(frame, i) ? 26 + 14 * Math.sin(frame / 2.5) : 0) : 40 * recoil);
  const hand = (i: number): [number, number] => {
    const w = WHO[i];
    const dir = w.x === 540 ? 0 : w.x < 540 ? -1 : 1;
    const drop = frame < SNAP ? 0 : 36 * recoil;
    return [w.hand[0] + dir * yank(i) * 0.9, w.hand[1] - (dir === 0 ? yank(i) * 0.8 : 0) + drop];
  };
  const hands = WHO.map((_, i) => hand(i));
  const tremble = frame > 215 && frame < SNAP ? (random(`t${frame}`) - 0.5) * (frame > GASP ? 16 : 7) : 0;

  const port: [number, number] = [665, 1350];
  const plug: [number, number] = [port[0] + 30 + fly * 215, port[1] - Math.sin(fly * Math.PI) * 230 + fly * 40];
  const sag = frame < SNAP ? 0 : 70 * recoil;
  // two fists each, side by side along the cable
  const SLOPE = [-18, -12, 0, 12, 18];
  const fists = hands.map(([x, y], i): [Pt, Pt] => [[x - 30, y - SLOPE[i]], [x + 30, y + SLOPE[i]]]);
  const cableD =
    `M${fists[0][0][0] - 34} ${fists[0][0][1] + 46}L${fists[0][0][0]} ${fists[0][0][1]}L${fists[0][1][0]} ${fists[0][1][1]}` +
    fists.slice(1).map(([a, b], i) => ` Q${(fists[i][1][0] + a[0]) / 2} ${(fists[i][1][1] + a[1]) / 2 + sag + tremble * 3} ${a[0]} ${a[1]}L${b[0]} ${b[1]}`).join("") +
    ` C${hands[4][0] + 70} ${hands[4][1] + 120 + sag} ${plug[0] + 120} ${plug[1] + 10} ${plug[0]} ${plug[1]}`;

  // camera: slow push, close-up on the server, back out for the snap
  const zoom = interpolate(frame, [0, 90, 145, 200, 290, 318, OFF, END - 1, END], [1, 1.04, 1.06, 1.6, 1.76, 1, 1, 1.07, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const shake = frame >= SNAP && frame < SNAP + 14 ? (random(`s${frame}`) - 0.5) * 34 : 0;
  const mood: Mood = frame >= GASP ? "shock" : "pull";
  const end = frame >= END;
  const dead = frame >= SNAP + 6;

  return (
    <AbsoluteFill style={{ background: K.back }}>
      <svg width={1080} height={1920}>
        <Defs />
        <g transform={`translate(${540 + shake} 1290) scale(${zoom}) translate(-540 -1290)`}>
          <ellipse cx={540} cy={1100} rx={760} ry={640} fill="url(#pool)" />
          <ellipse cx={540} cy={1630} rx={520} ry={70} fill="#090b2e" opacity={0.7} filter="url(#glow)" />
          {WHO.slice(1, 4).map((w, i) => <Colleague key={w.x} w={w} lean={yank(i + 1)} mood={mood} showBatt />)}
          {/* desk: lit top, thick front edge, two legs */}
          <rect x={150} y={1500} width={70} height={190} rx={30} fill={g("wood")} />
          <rect x={860} y={1500} width={70} height={190} rx={30} fill={g("wood")} />
          <path d="M190 1010H890Q925 1010 940 1040L1050 1440Q1064 1486 1010 1486H70Q16 1486 30 1440L140 1040Q155 1010 190 1010z" fill="url(#top)" />
          <rect x={22} y={1458} width={1036} height={74} rx={36} fill={g("wood")} />
          {[WHO[0], WHO[4]].map((w, i) => <Colleague key={w.x} w={w} lean={yank(i * 4)} mood={mood} showBatt />)}
          {/* arms: sleeve from each shoulder to the elbow, bare forearm into the fist */}
          {WHO.map((w, i) => {
            const dir = w.x === 540 ? 0 : w.x < 540 ? -1 : 1;
            return (
              <g key={w.x}>
                {([-1, 1] as const).map((side) => {
                  const sx = w.x + dir * yank(i) + side * 72 * w.s;
                  const sy = w.y + 30;
                  const [hx, hy] = fists[i][side < 0 ? 0 : 1];
                  const ex = (sx + hx) / 2 + side * 46;
                  const ey = (sy + hy) / 2 + (dir === 0 ? 6 : 58);
                  return (
                    <g key={side}>
                      <path d={`M${sx} ${sy}L${ex} ${ey}L${hx} ${hy}`} fill="none" stroke="#2a130b" strokeOpacity={0.35} strokeWidth={56} strokeLinecap="round" strokeLinejoin="round" filter="url(#soft)" transform="translate(0 14)" />
                      <Tube d={`M${ex} ${ey}L${hx} ${hy}`} w={34} tone={w.skin} />
                      <Tube d={`M${sx} ${sy}L${ex} ${ey}`} w={52} tone={w.body} />
                      <circle cx={ex} cy={ey} r={20} fill={g(w.body)} />
                    </g>
                  );
                })}
              </g>
            );
          })}

          {/* mug and papers for scale */}
          <Shadow x={160} y={1420} rx={70} />
          <rect x={112} y={1322} width={92} height={100} rx={26} fill={g("coral")} />
          <path d="M204 1346q46 20 0 52" fill="none" stroke="#f2785c" strokeWidth={18} strokeLinecap="round" />
          <ellipse cx={158} cy={1326} rx={40} ry={13} fill="#6b3322" />

          {/* the old laptop that is the server */}
          <Shadow x={500} y={1452} rx={240} o={0.55} />
          <g transform={`translate(${tremble} 0)`}>
            <rect x={340} y={1150} width={320} height={220} rx={28} fill={g("putty")} />
            <rect x={366} y={1174} width={268} height={168} rx={16} fill={dead ? "#171a24" : "#123c3a"} />
            {dead ? (
              <text x={500} y={1270} textAnchor="middle" fontFamily={CLAY} fontWeight={500} fontSize={30} fill="#596080">no power</text>
            ) : (
              <g fontFamily={CLAY} textAnchor="middle">
                <text x={500} y={1232} fontWeight={500} fontSize={34} fill={K.cream}>shop app</text>
                <circle cx={450} cy={1283} r={12} fill={K.mint} />
                <text x={522} y={1298} fontWeight={700} fontSize={48} fill={K.mint}>LIVE</text>
              </g>
            )}
            <path d="M322 1370H678L720 1428Q730 1448 704 1448H296Q270 1448 280 1428z" fill={g("putty")} />
            {[0, 1, 2].map((r) => [0, 1, 2, 3, 4, 5, 6].map((c) => <rect key={`${r}${c}`} x={370 + c * 36 - r * 6} y={1377 + r * 17} width={28} height={11} rx={4} fill="#9c8f76" />))}
            <g transform={`translate(405 1142) rotate(-7) scale(${1 + 0.45 * spring({ frame: frame - SERVER, fps, config: { damping: 8 } }) * (frame < SNAP ? 1 : 0)})`}>
              <rect x={-92} y={-34} width={184} height={68} rx={12} fill="#ffe680" />
              <text y={15} textAnchor="middle" fontFamily={CLAY} fontWeight={700} fontSize={46} fill="#3b2a10">server</text>
            </g>
            <g transform="translate(470 1368) rotate(4)">
              <rect x={-112} y={-26} width={224} height={52} rx={8} fill="#fff6ec" />
              <text y={12} textAnchor="middle" fontFamily={CLAY} fontWeight={700} fontSize={34} fill="#c22d45">battery: dead</text>
            </g>
          </g>

          {/* the one cable */}
          <path d={cableD} fill="none" stroke="#3a1d10" strokeOpacity={0.22} strokeWidth={26} transform="translate(0 30)" filter="url(#soft)" />
          <Tube d={cableD} w={26} tone="cable" />
          <circle cx={port[0]} cy={port[1]} r={13} fill="#4a4032" />
          <rect x={plug[0] - 40} y={plug[1] - 22} width={58} height={44} rx={14} fill={g("cable")} transform={`rotate(${fly * 150} ${plug[0]} ${plug[1]})`} />
          <rect x={plug[0] - 58} y={plug[1] - 9} width={22} height={18} rx={4} fill="#d8dbe6" transform={`rotate(${fly * 150} ${plug[0]} ${plug[1]})`} />
          {/* fists over the cable */}
          {WHO.map((w, i) => (
            <g key={w.x}>
              {fists[i].map(([x, y], j) => (
                <g key={j}>
                  <circle cx={x} cy={y} r={27} fill={g(w.skin)} stroke={TONES[w.skin][2]} strokeWidth={4} />
                  <path d={`M${x - 14} ${y - 6}h28M${x - 14} ${y + 6}h28`} fill="none" stroke={TONES[w.skin][2]} strokeWidth={5} strokeLinecap="round" />
                </g>
              ))}
            </g>
          ))}

          {/* the call comes in */}
          {frame >= RING && frame < 145 ? (
            <g transform={`translate(${880 + Math.sin(frame * 2.4) * 8} 800) rotate(${Math.sin(frame * 2) * 12})`}>
              <rect x={-44} y={-72} width={88} height={144} rx={22} fill="#fff6ec" />
              <circle cy={6} r={28} fill={K.mint} />
              <path d="M-12 -4q4 22 24 22" fill="none" stroke="#10352a" strokeWidth={9} strokeLinecap="round" />
              <path d="M58 -50q24 20 6 56M-58 -50q-24 20 -6 56" fill="none" stroke="#fff6c8" strokeWidth={10} strokeLinecap="round" />
            </g>
          ) : null}

          {/* snap burst */}
          {frame >= SNAP && frame < SNAP + 22 ? (
            <g stroke="#fff6c8" strokeWidth={18} strokeLinecap="round" transform={`translate(${port[0] + 20} ${port[1]})`}>
              {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => {
                const a = (i / 8) * Math.PI * 2 + 0.3;
                const r = 40 + (frame - SNAP) * 6;
                return <path key={i} d={`M${Math.cos(a) * r} ${Math.sin(a) * r}l${Math.cos(a) * 55} ${Math.sin(a) * 55}`} />;
              })}
            </g>
          ) : null}
        </g>

        {/* keep the close-up headline clear of the heads */}
        <rect width={1080} height={700} fill="url(#scrim)" opacity={interpolate(zoom, [1.1, 1.45], [0, 1], clamp)} />

        {/* lights out: the same five faces, lit only by their dead phones */}
        {dark > 0 ? (
          <g>
            <mask id="lit">
              <rect width={1080} height={1920} fill="#fff" />
              {WHO.map((w, i) => <ellipse key={w.x} cx={w.x} cy={w.y - 50} rx={125} ry={145} fill="url(#hole)" opacity={interpolate(frame, [OFF + i * 5, OFF + 8 + i * 5], [0, 1], clamp)} />)}
            </mask>
            <rect width={1080} height={1920} fill="#04051a" opacity={dark * (end ? 0.95 : 0.88)} mask={end ? undefined : "url(#lit)"} />
            {!end ? WHO.map((w, i) => {
              const on = interpolate(frame, [OFF + i * 5, OFF + 8 + i * 5], [0, 1], clamp);
              return (
                <g key={w.x} opacity={on} transform={`translate(${w.x + Math.sin(frame / 6 + i * 2) * 8} ${w.y + 52 + Math.cos(frame / 8 + i) * 9}) rotate(${Math.sin(frame / 10 + i) * 7})`}>
                  <ellipse rx={90} ry={90} fill="#a9c2ff" opacity={0.4} filter="url(#glow)" />
                  <rect x={-34} y={-48} width={68} height={112} rx={16} fill="#e9f0ff" />
                  <path d="M-13 -5l26 26M13 -5l-26 26" stroke={K.red} strokeWidth={9} strokeLinecap="round" />
                </g>
              );
            }) : null}
          </g>
        ) : null}

        {/* the customer notices */}
        {!end && frame >= PING ? (
          <g transform={`translate(${520 + (frame >= ASK && frame < ASK + 16 ? Math.sin(frame * 2.2) * 16 : 0)} ${1395 + (1 - spring({ frame: frame - PING, fps, config: { damping: 13 } })) * 500}) scale(${1 + 0.06 * spring({ frame: frame - ASK, fps, config: { damping: 7 } })})`}>
            <rect x={-400} y={-90} width={800} height={180} rx={50} fill="#fff6ec" />
            <circle cx={-315} cy={0} r={44} fill={K.red} />
            <rect x={-322} y={-24} width={14} height={30} rx={7} fill="#fff" /><circle cx={-315} cy={20} r={8} fill="#fff" />
            <text x={-240} y={-16} fontFamily={CLAY} fontWeight={500} fontSize={38} fill="#6a6284">customer</text>
            <text x={-240} y={44} fontFamily={CLAY} fontWeight={700} fontSize={52} fill="#201a38">your app is down?</text>
          </g>
        ) : null}

        {!end && frame >= REPLY ? (
          <g transform={`translate(560 ${1165 + (1 - spring({ frame: frame - REPLY, fps, config: { damping: 13 } })) * 120}) scale(${spring({ frame: frame - REPLY, fps, config: { damping: 13 } })})`}>
            <rect x={-330} y={-70} width={660} height={140} rx={50} fill="#7ee8b7" />
            <text x={-290} y={17} fontFamily={CLAY} fontWeight={700} fontSize={50} fill="#10352a">charging, ma'am.</text>
            <rect x={150} y={-30} width={130} height={60} rx={14} fill="none" stroke="#10352a" strokeWidth={8} />
            <rect x={284} y={-12} width={14} height={24} rx={5} fill="#10352a" />
            <rect x={162} y={-18} width={interpolate(frame, [REPLY, END], [8, 40], clamp)} height={36} rx={6} fill={K.red} />
          </g>
        ) : null}

        {/* end card: the cable with nothing on it */}
        {end ? (
          <g>
            <ellipse cx={540} cy={1060} rx={360} ry={260} fill="url(#pool)" />
            <Tube d={`M180 1230C300 1230 300 ${1040 + Math.sin(frame / 7) * 55} 470 1060S600 ${1180 - Math.sin(frame / 7) * 55} 690 1080`} w={40} tone="cable" />
            {([["shop app?", 300, 870], ["billing?", 780, 900], ["Wi-Fi?", 560, 1330]] as const).map(([t, x, y], i) => {
              const sp = spring({ frame: frame - WHAT - i * 11, fps, config: { damping: 10 } });
              return (
                <g key={t} transform={`translate(${x} ${y + Math.sin(frame / 9 + i * 2) * 14}) scale(${sp})`}>
                  <rect x={-130} y={-48} width={260} height={96} rx={48} fill="#fff1dc" />
                  <text y={17} textAnchor="middle" fontFamily={CLAY} fontWeight={700} fontSize={50} fill="#2b2140">{t}</text>
                </g>
              );
            })}
            <rect x={668} y={1036} width={130} height={90} rx={28} fill={g("cable")} transform="rotate(-18 690 1080)" />
            <rect x={790} y={1058} width={50} height={40} rx={8} fill="#d8dbe6" transform="rotate(-18 690 1080)" />
          </g>
        ) : null}
      </svg>

      <Title from={0} to={53} lines={["One charger.", "Five people."]} />
      <Title from={53} to={145} lines={["Everyone", "needs it. Now."]} size={108} />
      <Title from={145} to={SERVER} lines={["Guess who else", "is on it."]} size={96} />
      <Title from={SERVER} to={SNAP} lines={["The shop", "server."]} size={130} />
      <Title from={SNAP} to={OFF} lines={["SNAP."]} size={190} />
      <Title from={OFF} to={END} lines={["The whole shop:", "offline."]} size={104} />
      <Title from={END} to={CHARGER_FRAMES} top={430} lines={["What runs on", "your charger?"]} size={118} />
      {end ? (
        <div style={{ position: "absolute", left: 90, right: 140, top: 1440, textAlign: "center", fontFamily: CLAY, fontWeight: 500, fontSize: 40, color: "#c9cdf5" }}>Reflecto Studios · made up office</div>
      ) : null}
    </AbsoluteFill>
  );
};
