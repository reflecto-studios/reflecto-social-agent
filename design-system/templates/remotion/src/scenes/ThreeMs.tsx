import React from "react";
import { loadFont as loadSerif } from "@remotion/google-fonts/BodoniModa";
import { loadFont as loadSans } from "@remotion/google-fonts/Jost";
import { AbsoluteFill, Easing, interpolate, Sequence, useCurrentFrame } from "remotion";
import { f } from "../tokens";

// "Three M's": flat fashion-studio colour blocks, hard swaps, editorial type.
// The joke stays on the garment: the model is drawn the same in every look.
// Brand, sizes and numbers are made up. Act times and word beats follow Weekly/2026-12-15/W3-N5-three-ms/work/vo.json.

const { fontFamily: SERIF } = loadSerif("italic", { weights: ["900"], subsets: ["latin"] });
const { fontFamily: SANS } = loadSans("normal", { weights: ["500", "700"], subsets: ["latin"] });

const P = { tomato: "#ee4b2b", cobalt: "#1d3fbf", butter: "#f6d65a", mint: "#a9dcc4", blush: "#f4b8c1", cream: "#f8f2e6", ink: "#141216", skin: "#b9775a", plum: "#5a1f4a" };
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** kurta around (0,0) = middle of the shoulder line */
type Cut = { sh: number; hem: number; len: number; arm: number; cuff: number; reach: number };
const FIT: Cut = { sh: 210, hem: 300, len: 470, arm: 330, cuff: 58, reach: 150 };
const DOLL: Cut = { sh: 74, hem: 112, len: 150, arm: 100, cuff: 24, reach: 70 };
const CAPE: Cut = { sh: 450, hem: 1000, len: 1010, arm: 780, cuff: 230, reach: 420 };

const Kurta: React.FC<{ c: Cut; color: string; sway?: number; trim?: string }> = ({ c, color, sway = 0, trim = P.cream }) => {
  const h = c.sh / 2;
  const neck = c.sh * 0.17;
  return (
    <g>
      {[-1, 1].map((d) => (
        <path key={d} d={`M${d * h * 0.8} 6L${d * (c.reach + h * 0.55) + sway} ${c.arm * 0.88}l${-d * c.cuff * 0.45} ${c.cuff * 0.75}L${d * h * 0.62} ${c.len * 0.3}Z`} fill={color} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
      ))}
      <path d={`M${-neck} 0L${-h} ${c.len * 0.06}L${-c.hem / 2 + sway} ${c.len}Q${sway} ${c.len + c.hem * 0.09} ${c.hem / 2 + sway} ${c.len}L${h} ${c.len * 0.06}L${neck} 0Q0 ${neck * 1.1} ${-neck} 0Z`} fill={color} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d={`M0 ${neck * 0.56}V${c.len * 0.44}`} stroke={trim} strokeWidth={Math.max(4, c.sh * 0.03)} strokeDasharray="4 22" strokeLinecap="round" />
      <path d={`M${-c.hem / 2 + sway + 14} ${c.len - c.len * 0.06}Q${sway} ${c.len + c.hem * 0.03} ${c.hem / 2 + sway - 14} ${c.len - c.len * 0.06}`} fill="none" stroke={trim} strokeWidth={Math.max(4, c.sh * 0.025)} />
    </g>
  );
};

type Mood = "wide" | "flat" | "smile";
/** a tapered arm with an ink outline */
const Arm: React.FC<{ d: string }> = ({ d }) => (
  <g fill="none" strokeLinecap="round">
    <path d={d} stroke={P.ink} strokeWidth={38} />
    <path d={d} stroke={P.skin} strokeWidth={27} />
  </g>
);
/** the model: head centre (0,-120), shoulders at y 0, feet at y 790. Same body in every look. */
const Model: React.FC<{ mood?: Mood; armOut?: boolean; children?: React.ReactNode }> = ({ mood = "flat", armOut, children }) => {
  const frame = useCurrentFrame();
  const tilt = Math.sin(frame / 14) * 3 - 2;
  const breathe = Math.sin(frame / 9) * 3;
  const blink = frame % 70 > 64;
  return (
    <g>
      <ellipse cx={10} cy={800} rx={170} ry={24} fill={P.ink} opacity={0.2} />
      {/* legs: weight on one side, the other foot stepping out */}
      <path d="M-86 290H6L-22 540L-34 768H-68L-74 540Q-96 420 -86 290Z" fill={P.ink} />
      <path d="M-10 290H88Q96 420 84 540L130 756L96 768L34 548Z" fill={P.ink} />
      <path d="M-72 762h42q6 22 -12 28q-46 12 -56 -2q4 -16 26 -26Z" fill={P.tomato} stroke={P.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M94 762l38 -12q36 16 48 30q-8 16 -52 6q-30 -6 -34 -24Z" fill={P.tomato} stroke={P.ink} strokeWidth={5} strokeLinejoin="round" />
      <g transform={`translate(0 ${breathe})`}>
        <Arm d="M-84 26Q-146 100 -160 180Q-172 250 -188 306" />
        <Arm d={armOut ? "M84 26Q128 130 172 148Q224 126 288 76" : "M84 26Q146 100 160 180Q172 250 188 306"} />
        <ellipse cx={-193} cy={326} rx={15} ry={27} fill={P.skin} stroke={P.ink} strokeWidth={5} transform="rotate(16 -193 326)" />
        <ellipse cx={armOut ? 298 : 193} cy={armOut ? 68 : 326} rx={15} ry={armOut ? 22 : 27} fill={P.skin} stroke={P.ink} strokeWidth={5} transform={armOut ? "rotate(50 298 68)" : "rotate(-16 193 326)"} />
        <path d="M-100 8Q-50 -14 0 -12Q50 -14 100 8Q76 110 62 190Q82 250 92 316Q0 334 -92 316Q-82 250 -62 190Q-76 110 -100 8Z" fill={P.cream} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
        <path d="M-21 -70Q-18 -30 -28 -8Q0 6 28 -8Q18 -30 21 -70Z" fill={P.skin} stroke={P.ink} strokeWidth={5} />
        <g transform={`rotate(${tilt} 0 -30)`}>
          <circle cx={44} cy={-206} r={44} fill={P.ink} />
          <circle cx={-61} cy={-122} r={13} fill={P.skin} stroke={P.ink} strokeWidth={4} />
          <circle cx={61} cy={-122} r={13} fill={P.skin} stroke={P.ink} strokeWidth={4} />
          <circle cx={-64} cy={-98} r={9} fill={P.butter} stroke={P.ink} strokeWidth={4} />
          <circle cx={64} cy={-98} r={9} fill={P.butter} stroke={P.ink} strokeWidth={4} />
          <path d="M-60 -140C-64 -212 64 -212 60 -140C60 -92 28 -46 0 -44C-28 -46 -60 -92 -60 -140Z" fill={P.skin} stroke={P.ink} strokeWidth={5} />
          <path d="M-62 -128C-86 -216 -20 -226 14 -214C62 -212 78 -170 62 -126C46 -168 24 -182 4 -186C-12 -158 -42 -144 -62 -128Z" fill={P.ink} />
          <g stroke={P.ink} strokeWidth={6} strokeLinecap="round" fill="none">
            <path d={mood === "wide" ? "M-40 -152q14 -14 28 -4M12 -156q14 -10 28 4" : "M-40 -141q14 -7 28 0M12 -141q14 -7 28 0"} />
            <path d="M0 -122l-6 24h9" strokeWidth={4} />
          </g>
          {mood === "wide" ? (
            <g fill={P.ink}><circle cx={-25} cy={-122} r={11} /><circle cx={25} cy={-122} r={11} /><ellipse cx={0} cy={-74} rx={12} ry={15} fill={P.tomato} stroke={P.ink} strokeWidth={5} /></g>
          ) : (
            <g>
              {[-25, 25].map((x) => (blink ? <path key={x} d={`M${x - 11} -120h22`} stroke={P.ink} strokeWidth={6} strokeLinecap="round" /> : <g key={x}><ellipse cx={x} cy={-119} rx={7} ry={8} fill={P.ink} /><path d={`M${x - 13} -127q13 -6 26 0`} fill="none" stroke={P.ink} strokeWidth={6} strokeLinecap="round" /></g>))}
              <path d={mood === "smile" ? "M-24 -80Q0 -46 24 -80Q0 -70 -24 -80Z" : "M-18 -74Q-8 -82 0 -76Q8 -82 18 -74Q0 -66 -18 -74Z"} fill={P.tomato} stroke={P.ink} strokeWidth={4} strokeLinejoin="round" />
            </g>
          )}
        </g>
        {children}
      </g>
    </g>
  );
};

/** swing tag, punched hole at (0,0) */
const Tag: React.FC<{ x: number; y: number; letter: string; s?: number; rot?: number }> = ({ x, y, letter, s = 1, rot = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M0 -70Q30 -40 0 0" fill="none" stroke={P.ink} strokeWidth={4} />
    <path d="M-70 26L0 -24L70 26V200H-70Z" fill={P.cream} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
    <circle cx={0} cy={10} r={12} fill={P.ink} />
    <text y={158} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={letter.length > 1 ? 90 : 120} fill={P.ink}>{letter}</text>
  </g>
);

const Head: React.FC<{ kicker: string; lines: string[]; color: string; size?: number; y?: number }> = ({ kicker, lines, color, size = 140, y = 380 }) => (
  <g fill={color} textAnchor="middle">
    <text x={540} y={y} fontFamily={SANS} fontWeight={700} fontSize={36} letterSpacing={9}>{kicker}</text>
    {lines.map((l, i) => (
      <text key={l} x={540} y={y + size * 0.98 + i * size * 0.96} fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={size} letterSpacing={-3}>{l}</text>
    ))}
  </g>
);

/** 0 to 1 over a short window that starts on a spoken word */
const beat = (frame: number, at: number, len = 10) => interpolate(frame, [at, at + len], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
/** a one-off pop, 0 -> 1 -> 0 */
const pop = (frame: number, at: number, len = 14) => (frame < at || frame > at + len ? 0 : Math.sin(((frame - at) / len) * Math.PI));

const Spark: React.FC<{ x: number; y: number; s: number; color?: string }> = ({ x, y, s, color = P.ink }) => (
  <path d="M0 -38L9 -9L38 0L9 9L0 38L-9 9L-38 0L-9 -9Z" fill={color} transform={`translate(${x} ${y}) scale(${s})`} />
);

/** look 1: drowning in a cape of an M (moving from frame 0); the tag jumps on "medium" */
const Cape: React.FC = () => {
  const frame = useCurrentFrame();
  const sway = Math.sin((frame + 8) / 9) * 34;
  const hit = pop(frame, 37, 18) + pop(frame, 100, 18);
  const billow = interpolate(frame, [0, 112], [1, 1.09], clamp) + hit * 0.06;
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.tomato} />
      <rect x={0} y={1180} width={1080} height={740} fill={P.butter} />
      <rect x={0} y={0} width={70} height={1920} fill={P.cobalt} />
      <g transform="translate(540 940)">
        <Model mood="wide" />
        <g transform={`scale(${billow} 1)`}><Kurta c={CAPE} color={P.cobalt} sway={sway} /></g>
        <path d="M-60 -6Q0 40 60 -6" fill="none" stroke={P.ink} strokeWidth={7} />
      </g>
      <Tag x={800} y={1150} letter="M" rot={sway * 0.3 + hit * 14} s={1.15 + hit * 0.35} />
      <Head kicker="LOOK ONE" lines={frame >= 70 ? ["Darling...", "a tent."] : ["This is", "a size M."]} color={P.cream} />
    </svg>
  );
};

/** three racks: columns cut in, tags drop on "three mediums", hems are compared on "why are they all different" */
const Racks: React.FC = () => {
  const frame = useCurrentFrame();
  const cols = [
    { bg: P.blush, color: P.tomato, c: { sh: 90, hem: 130, len: 200, arm: 130, cuff: 28, reach: 70 } },
    { bg: P.mint, color: P.cobalt, c: { sh: 160, hem: 230, len: 370, arm: 280, cuff: 44, reach: 96 } },
    { bg: P.butter, color: P.plum, c: { sh: 220, hem: 320, len: 560, arm: 440, cuff: 70, reach: 56 } },
  ];
  const zero = frame >= 85;
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.cream} />
      {cols.map((col, i) =>
        frame >= i * 7 ? (
          <g key={col.bg}>
            <rect x={i * 360} y={640} width={360} height={1280} fill={col.bg} />
            <g transform={`translate(${zero ? Math.sin(frame * 1.6 + i * 2) * 14 * Math.max(0, 1 - Math.abs(frame - 101) / 18) : 0} 0)`}>
              <rect x={i * 360 + 20} y={720} width={320} height={16} fill={P.ink} />
              <path d={`M${i * 360 + 180} 736v34q22 8 0 30l${-col.c.sh / 2} 44M${i * 360 + 180} 800l${col.c.sh / 2} 44`} fill="none" stroke={P.ink} strokeWidth={8} />
              <g transform={`translate(${i * 360 + 180} 836)`}><Kurta c={col.c} color={col.color} sway={Math.sin((frame + i * 9) / 8) * 14} /></g>
            </g>
            {frame >= 38 + i * 6 ? <Tag x={i * 360 + 180} y={1290 - (1 - beat(frame, 38 + i * 6)) * 420} letter="M" s={0.8} rot={Math.sin((frame + i * 5) / 6) * 10} /> : null}
            {zero ? <path d={`M${i * 360 + 24} ${836 + col.c.len + 22}h${312 * beat(frame, 85 + i * 6, 10)}`} fill="none" stroke={P.ink} strokeWidth={9} strokeDasharray="20 16" /> : null}
          </g>
        ) : null,
      )}
      <Head kicker="THREE RACKS" lines={[zero ? "All different?" : "Three M's."]} color={P.ink} size={zero ? 128 + pop(frame, 101) * 12 : 160} />
    </svg>
  );
};

/** look 2: a doll-sized M arrives on "this one", sparkles on "doll" */
const Doll: React.FC = () => {
  const frame = useCurrentFrame();
  const swing = Math.sin(frame / 7) * 8;
  const come = beat(frame, 10, 14);
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.mint} />
      <rect x={640} y={720} width={440} height={1200} fill={P.cobalt} />
      <g transform="translate(400 940)">
        <Model mood="flat" armOut>
          <g transform={`translate(292 72) rotate(${swing + (1 - come) * 60}) scale(${come * (1 + pop(frame, 44) * 0.25)})`}>
            <path d="M0 0v14q14 6 0 20l-42 26M0 34l42 26" fill="none" stroke={P.ink} strokeWidth={7} />
            <g transform="translate(0 52)"><Kurta c={DOLL} color={P.tomato} /></g>
          </g>
        </Model>
      </g>
      {frame >= 44 ? [[590, 960], [840, 940], [860, 1130]].map(([x, y], i) => <Spark key={i} x={x} y={y} color={P.butter} s={beat(frame, 44 + i * 3) * (0.8 + 0.4 * Math.abs(Math.sin((frame + i * 6) / 6)))} />) : null}
      <Tag x={720} y={1210} letter="M" s={0.85} rot={swing * 1.6} />
      <Head kicker="LOOK TWO" lines={frame >= 42 ? ["Also an M.", "For a doll."] : ["Also an M."]} color={P.ink} size={132} />
    </svg>
  );
};

/** look 3: the kurta flies in on "oh", the model smiles on "fits" */
const Fits: React.FC = () => {
  const frame = useCurrentFrame();
  const fly = interpolate(frame, [6, 30], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const land = pop(frame, 30, 12);
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.butter} />
      <circle cx={540} cy={1120} r={400 + Math.sin(frame / 10) * 14 + pop(frame, 40) * 60} fill={P.blush} />
      <rect y={1730} width={1080} height={190} fill={P.plum} />
      <g transform="translate(540 940)">
        <Model mood={frame >= 40 ? "smile" : "flat"}>
          <g transform={`translate(${(1 - fly) * 700} ${-Math.sin(fly * Math.PI) * 90}) rotate(${(1 - fly) * 38}) scale(${1 + land * 0.06} ${1 - land * 0.04})`}>
            <Kurta c={FIT} color={P.plum} sway={Math.sin(frame / 8) * 9} />
          </g>
        </Model>
      </g>
      {frame >= 40 ? [[200, 880], [870, 990], [240, 1340], [840, 1420]].map(([x, y], i) => <Spark key={i} x={x} y={y} s={beat(frame, 40 + i * 3) * (0.8 + 0.5 * Math.abs(Math.sin((frame + i * 6) / 6)))} />) : null}
      {frame >= 30 ? <Tag x={760} y={1110} letter="M" s={0.75 * beat(frame, 30)} rot={Math.sin(frame / 6) * 10} /> : null}
      <Head kicker="LOOK THREE" lines={frame >= 38 ? ["Oh!", "It fits!"] : ["Oh!"]} color={P.ink} size={132} />
    </svg>
  );
};

/** the sticker peels on "read the tag", holds, then "extra large" lands */
const Peel: React.FC = () => {
  const frame = useCurrentFrame();
  const k = interpolate(frame, [8, 48], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  // fold line x + y = d sweeps across the sticker from its top right corner
  const W = 440;
  const d = W - k * W * 2.3;
  const swing = frame > 48 ? Math.sin((frame - 48) / 7) * 5 * Math.max(0.35, 1 - (frame - 48) / 60) : Math.sin(frame / 9) * 1.5;
  const thump = pop(frame, 55, 12) + pop(frame, 68, 14);
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.cobalt} />
      <rect y={1600} width={1080} height={320} fill={P.tomato} />
      <g transform={`translate(540 700) rotate(${swing}) scale(${1 + thump * 0.06})`}>
        <path d="M0 -130Q90 -60 0 74" fill="none" stroke={P.cream} strokeWidth={10} />
        <path d="M-320 190L0 0L320 190V960H-320Z" fill={P.cream} stroke={P.ink} strokeWidth={9} strokeLinejoin="round" />
        <circle cx={0} cy={90} r={34} fill={P.cobalt} stroke={P.ink} strokeWidth={8} />
        <text y={650} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={300 + thump * 60} fill={P.tomato} stroke={P.tomato} strokeWidth={9} strokeLinejoin="round">XL</text>
        {/* the sticker: square centred at (0,530) */}
        <g transform="translate(0 530)">
          <clipPath id="keep"><path d={`M${-W} ${-W}L${d + W} ${-W}L${d - W} ${W}L${-W} ${W}Z`} /></clipPath>
          <clipPath id="gone"><path d={`M${d + W} ${-W}L${W * 2} ${-W}L${W * 2} ${W * 2}L${d - W * 2} ${W * 2}Z`} /></clipPath>
          <g clipPath="url(#keep)">
            <rect x={-260} y={-260} width={520} height={520} rx={26} fill={P.butter} stroke={P.ink} strokeWidth={8} />
            <text y={130} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={390} fill={P.ink}>M</text>
          </g>
          {/* the folded-back flap: the peeled part mirrored over the fold and foreshortened, like a curl */}
          {k > 0 && k < 1 ? (
            <g transform={`matrix(0.2 -0.8 -0.8 0.2 ${0.8 * d} ${0.8 * d})`}>
              <g clipPath="url(#gone)"><rect x={-260} y={-260} width={520} height={520} rx={26} fill="#fff1b8" stroke={P.ink} strokeWidth={8} /></g>
            </g>
          ) : null}
        </g>
      </g>
      <Head kicker={frame < 54 ? "HOLD ON." : "PLOT TWIST"} lines={[frame < 54 ? "Read the tag..." : "Extra large?!"]} color={P.cream} size={130} />
    </svg>
  );
};

/** measuring lines draw on "inches"; the lone M gets crossed out on "letter" */
const Takeaway: React.FC = () => {
  const frame = useCurrentFrame();
  const draw = interpolate(frame, [56, 72], [0, 1], clamp);
  const cross = interpolate(frame, [76, 86], [0, 1], clamp);
  const rise = beat(frame, 0, 16);
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill={P.cream} />
      <rect y={1560} width={1080} height={360} fill={P.tomato} />
      <g transform={`translate(505 ${750 + (1 - rise) * 500}) scale(1.34)`}><Kurta c={FIT} color={P.cobalt} sway={Math.sin(frame / 8) * 6} /></g>
      {frame >= 56 ? (
        <g>
          <g stroke={P.ink} strokeWidth={8} fill="none">
            <path d={`M360 940h${290 * draw}M360 912v56M${360 + 290 * draw} 912v56`} />
            <path d={`M850 750v${630 * draw}M822 750h56M822 ${750 + 630 * draw}h56`} />
          </g>
          <g fontFamily={SANS} fontWeight={700} fontSize={56} fill={P.ink} textAnchor="middle">
            <g transform={`translate(505 1014) scale(${beat(frame, 63)})`}><rect x={-100} y={-42} width={200} height={84} rx={42} fill={P.butter} /><text y={20}>38 in</text></g>
            <g transform={`translate(851 1062) scale(${beat(frame, 68)})`}><rect x={-92} y={-42} width={184} height={84} rx={42} fill={P.butter} /><text y={20}>44 in</text></g>
          </g>
        </g>
      ) : null}
      <g transform={`translate(215 1240) rotate(${-8 + Math.sin(frame / 7) * 6})`}>
        <Tag x={0} y={0} letter="M" s={0.85} />
        {cross > 0 ? <path d={`M-70 40l${140 * cross} ${140 * cross}`} stroke={P.tomato} strokeWidth={20} strokeLinecap="round" /> : null}
        {cross > 0 ? <path d={`M70 40l${-140 * cross} ${140 * cross}`} stroke={P.tomato} strokeWidth={20} strokeLinecap="round" /> : null}
      </g>
      <Head kicker={frame < 52 ? "FOR ONLINE STORES" : "STORES, PLEASE"} lines={["Print the inches,", "not just M."]} color={P.ink} size={104} />
      <text x={540} y={1495} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={36} fill={P.ink}>Made-up sizes · Reflecto Studios</text>
    </svg>
  );
};

/** seconds, matched to the voice */
const ACTS = [[Cape, 0, 3.75], [Racks, 3.75, 8], [Doll, 8, 10], [Fits, 10, 12.7], [Peel, 12.7, 15.85], [Takeaway, 15.85, 19]] as const;

/** a slow push on every act so nothing sits still */
const Cam: React.FC<{ len: number; children: React.ReactNode }> = ({ len, children }) => {
  const frame = useCurrentFrame();
  return <AbsoluteFill style={{ scale: 1 + 0.035 * (frame / len) }}>{children}</AbsoluteFill>;
};

export const ThreeMs: React.FC = () => (
  <AbsoluteFill>
    {ACTS.map(([Act, a, b]) => <Sequence key={a} from={f(a)} durationInFrames={f(b) - f(a)}><Cam len={f(b) - f(a)}><Act /></Cam></Sequence>)}
  </AbsoluteFill>
);
