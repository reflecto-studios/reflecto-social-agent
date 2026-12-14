import React from "react";
import { loadFont as loadType } from "@remotion/google-fonts/SpecialElite";
import { loadFont as loadHand } from "@remotion/google-fonts/Kalam";
import { AbsoluteFill, interpolate, random, Sequence, useCurrentFrame } from "remotion";

// "The parcel talks": torn-paper map collage shot on threes (stop motion).
// Storyboard pass for the owner's OK. The parcel and its trips are made up.

const { fontFamily: TYPE } = loadType("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: HAND } = loadHand("normal", { weights: ["700"], subsets: ["latin"] });

const P = { map: "#d8c49a", field: "#93a86a", river: "#6f9fb3", road: "#efe4c8", paper: "#f7f0dc", ink: "#2a2018", red: "#b23a2b", card: "#c08a52", cardDark: "#9a6a3a", cardLight: "#d6a46b", tape: "#e8d79a", blue: "#33567a", mustard: "#d99a2b", night: "#44506b" };
export const PARCEL_FRAMES = 597;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** stop motion: everything moves on threes */
const useStep = () => Math.floor(useCurrentFrame() / 3) * 3;
const jit = (key: string, step: number, amp: number) => (random(`${key}-${step}`) - 0.5) * amp;

/** a rectangle with torn edges */
const torn = (x: number, y: number, w: number, h: number, seed: string, rough = 9) => {
  const pts: string[] = [];
  const edge = (x1: number, y1: number, x2: number, y2: number, k: string) => {
    const n = Math.max(2, Math.round(Math.hypot(x2 - x1, y2 - y1) / 26));
    for (let i = 0; i < n; i++) {
      const t = i / n;
      pts.push(`${x1 + (x2 - x1) * t + (random(`${seed}${k}x${i}`) - 0.5) * rough * 2},${y1 + (y2 - y1) * t + (random(`${seed}${k}y${i}`) - 0.5) * rough * 2}`);
    }
  };
  edge(x, y, x + w, y, "t");
  edge(x + w, y, x + w, y + h, "r");
  edge(x + w, y + h, x, y + h, "b");
  edge(x, y + h, x, y, "l");
  return `M${pts.join("L")}Z`;
};

/** a torn scrap: cast shadow, pale fibre edge, then the colour */
const Scrap: React.FC<{ x: number; y: number; w: number; h: number; fill: string; seed: string; rough?: number; lift?: number }> = ({ x, y, w, h, fill, seed, rough, lift = 12 }) => (
  <g>
    <path d={torn(x, y, w, h, seed, rough)} fill="#2a2018" opacity={0.25} transform={`translate(${lift * 0.7} ${lift})`} />
    <path d={torn(x - 6, y - 6, w + 12, h + 12, `${seed}e`, rough)} fill="#fbf7ea" />
    <path d={torn(x, y, w, h, seed, rough)} fill={fill} />
  </g>
);

const Grain: React.FC = () => {
  const step = useStep();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "multiply", opacity: 0.32 }}>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves={3} seed={(step / 3) % 4} /><feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.36  0 0 0 0 0.24  0 0 0 0.75 0" /></filter>
      <rect width={1080} height={1920} filter="url(#grain)" />
    </svg>
  );
};

const CityTag: React.FC<{ x: number; y: number; name: string; rot: number }> = ({ x, y, name, rot }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot})`}>
    <Scrap x={-105} y={-36} w={210} h={72} fill={P.paper} seed={name} rough={4} lift={7} />
    <text textAnchor="middle" y={14} fontFamily={TYPE} fontSize={40} fill={P.ink}>{name}</text>
    <circle cx={0} cy={-46} r={16} fill={P.red} /><circle cx={-5} cy={-51} r={5} fill="#e78a7c" />
  </g>
);

const MapBack: React.FC<{ shift?: number; dim?: string; tags?: boolean }> = ({ shift = 0, dim, tags }) => {
  const step = useStep();
  return (
    <g>
      <rect width={1080} height={1920} fill={P.map} />
      <g transform={`translate(${-shift - step * 0.7} ${jit("map", step, 4)})`}>
        <Scrap x={-60} y={620} w={460} h={360} fill={P.field} seed="f1" rough={20} />
        <Scrap x={700} y={160} w={640} h={420} fill={P.field} seed="f2" rough={22} />
        <Scrap x={820} y={1180} w={560} h={520} fill={P.field} seed="f3" rough={22} />
        <path d="M-80 1760C240 1560 420 1700 640 1420S900 900 1400 860" fill="none" stroke={P.river} strokeWidth={90} strokeLinecap="round" />
        <path d="M-80 420C260 560 400 300 700 640S1100 1020 1400 1100" fill="none" stroke="#fbf7ea" strokeWidth={50} />
        <path d="M-80 420C260 560 400 300 700 640S1100 1020 1400 1100" fill="none" stroke={P.road} strokeWidth={34} />
        <path d="M120 1900C160 1500 520 1500 520 1100S240 700 380 -40" fill="none" stroke={P.road} strokeWidth={34} />
        <path d="M120 1900C160 1500 520 1500 520 1100S240 700 380 -40" fill="none" stroke={P.red} strokeWidth={9} strokeDasharray="26 24" strokeDashoffset={-step * 3} />
      </g>
      {tags ? (
        <g transform={`translate(${jit("tags", step, 4)} 0)`}>
          <CityTag x={180} y={710} name="JAIPUR" rot={-6} />
          <CityTag x={860} y={680} name="NAGPUR" rot={5} />
          <CityTag x={230} y={1640} name="SURAT" rot={4} />
        </g>
      ) : null}
      {dim ? <rect width={1080} height={1920} fill={dim} opacity={0.55} /> : null}
    </g>
  );
};

/** torn note with typed or hand-written lines, centred; drops in on threes */
const Note: React.FC<{ lines: string[]; top: number; size?: number; hand?: boolean; fill?: string; color?: string; rot?: number; delay?: number; width?: number }> = ({ lines, top, size = 68, hand, fill = P.paper, color = P.ink, rot = -2, delay = 0, width }) => {
  const step = useStep();
  if (step < delay) return null;
  const drop = interpolate(step - delay, [0, 3, 6], [1.18, 0.97, 1], clamp);
  const lh = size * (hand ? 1.3 : 1.24);
  const w = width ?? Math.min(830, Math.max(...lines.map((l) => l.length)) * size * (hand ? 0.52 : 0.6) + 100);
  const h = lines.length * lh + 58;
  return (
    <g transform={`translate(540 ${top + h / 2}) rotate(${rot + jit(lines[0], step, 0.9)}) scale(${drop})`}>
      <Scrap x={-w / 2} y={-h / 2} w={w} h={h} fill={fill} seed={lines[0]} rough={6} lift={16} />
      <rect x={-80} y={-h / 2 - 26} width={160} height={50} fill={P.tape} opacity={0.82} transform="rotate(2)" />
      {lines.map((l, i) => (
        <text key={l} textAnchor="middle" y={-h / 2 + 46 + lh * i + size * 0.48} fontFamily={hand ? HAND : TYPE} fontWeight={hand ? 700 : 400} fontSize={size} fill={color}>{l}</text>
      ))}
    </g>
  );
};

type Mood = "tired" | "shock" | "bliss";
/** the parcel, drawn around (0,0) at its centre, about 460 x 430 */
const Box: React.FC<{ x: number; y: number; s?: number; mood?: Mood; stamps?: number; rot?: number; slippers?: boolean }> = ({ x, y, s = 1, mood = "tired", stamps = 2, rot = 0, slippers }) => {
  const step = useStep();
  const blink = step % 60 === 30;
  return (
    <g transform={`translate(${x + jit("bx", step, 7)} ${y + jit("by", step, 7)}) rotate(${rot + jit("br", step, 2)}) scale(${s})`}>
      <ellipse cx={0} cy={232} rx={270} ry={34} fill="#2a2018" opacity={0.25} />
      {slippers ? null : (
        <g stroke={P.ink} strokeWidth={16} strokeLinecap="round" fill="none">
          <path d={`M-90 190l${jit("l1", step, 40)} 74h-40`} />
          <path d={`M90 190l${jit("l2", step, 40)} 74h40`} />
        </g>
      )}
      <path d="M-220 -130L-160 -205L240 -205L200 -130Z" fill={P.cardLight} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M200 -130L240 -205L240 140L200 215Z" fill={P.cardDark} stroke={P.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d={torn(-220, -130, 420, 345, "boxface", 3)} fill={P.card} stroke={P.ink} strokeWidth={6} />
      <path d="M-60 -130L0 -205h80l-60 75v70l-22 -14l-18 16l-20 -16l-20 12Z" fill={P.tape} opacity={0.9} />
      {/* eyes */}
      {[-92, 92].map((ex) => (
        <g key={ex} transform={`translate(${ex} -32)`}>
          {mood === "bliss" ? (
            <path d="M-42 0q42 40 84 0" fill="none" stroke={P.ink} strokeWidth={11} strokeLinecap="round" />
          ) : (
            <>
              <ellipse rx={48} ry={mood === "shock" ? 52 : 42} fill="#fdf8ea" stroke={P.ink} strokeWidth={6} />
              <circle cx={jit("eye", step, 5)} cy={mood === "shock" ? 2 : 14} r={mood === "shock" ? 13 : 17} fill={P.ink} />
              {mood === "tired" ? <path d={blink ? "M-50 14C-48 -48 48 -48 50 14Z" : "M-50 0C-48 -54 48 -54 50 0Z"} fill={P.cardDark} stroke={P.ink} strokeWidth={6} /> : null}
              {mood === "tired" ? <path d="M-34 54q34 16 68 0" fill="none" stroke={P.cardDark} strokeWidth={9} strokeLinecap="round" /> : null}
            </>
          )}
        </g>
      ))}
      {mood === "shock" ? <ellipse cx={0} cy={66} rx={28} ry={34} fill={P.ink} /> : <path d={mood === "bliss" ? "M-52 52q52 46 104 0" : "M-48 74q48 -28 96 0"} fill="none" stroke={P.ink} strokeWidth={10} strokeLinecap="round" />}
      {/* label */}
      <g transform="translate(-10 160) rotate(-2)">
        <rect x={-170} y={-34} width={340} height={66} fill={P.paper} stroke={P.ink} strokeWidth={4} />
        <text textAnchor="middle" y={11} fontFamily={TYPE} fontSize={30} fill={P.ink}>CASH ON DELIVERY</text>
      </g>
      {Array.from({ length: stamps }).map((_, i) => (
        <g key={i} transform={`translate(${[-152, 140][i % 2]} ${[84, -108][i % 2]}) rotate(${[-16, 13][i % 2]})`} opacity={0.92}>
          <ellipse rx={76} ry={38} fill="none" stroke={P.red} strokeWidth={6} />
          <text textAnchor="middle" y={9} fontFamily={TYPE} fontSize={29} fill={P.red}>NAGPUR</text>
        </g>
      ))}
      {slippers ? (
        <g>
          {[-112, 112].map((sx, i) => (
            <g key={sx} transform={`translate(${sx} 232) rotate(${i ? 8 : -8})`}>
              <ellipse rx={92} ry={42} fill={P.blue} stroke={P.ink} strokeWidth={6} />
              <path d="M-60 -8q60 -66 120 0q-60 -22 -120 0z" fill={P.mustard} stroke={P.ink} strokeWidth={6} />
              <circle cx={0} cy={-36} r={17} fill={P.paper} stroke={P.ink} strokeWidth={5} />
            </g>
          ))}
        </g>
      ) : null}
    </g>
  );
};

const Stamp: React.FC<{ x: number; y: number; text: string; at: number; rot?: number }> = ({ x, y, text, at, rot = -12 }) => {
  const step = useStep();
  if (step < at) return null;
  const s = interpolate(step - at, [0, 3, 6], [2, 0.92, 1], clamp);
  const w = text.length * 52 + 70;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      <rect x={-w / 2} y={-62} width={w} height={124} rx={12} fill={P.paper} stroke={P.red} strokeWidth={12} />
      <text textAnchor="middle" y={28} fontFamily={TYPE} fontSize={82} fill={P.red}>{text}</text>
    </g>
  );
};

// local frames in each act are timed to work/vo.json
const Hook: React.FC = () => {
  const step = useStep();
  return (
    <svg width={1080} height={1920}>
      <MapBack tags />
      <Box x={520} y={1100 - Math.abs(Math.sin((step + 6) / 7)) * 40} s={1.5} />
      {/* slams on "नागपुर" */}
      <Stamp x={730} y={730} text="NAGPUR" at={33} rot={9} />
      <Note top={360} lines={["Main teesri baar", "Nagpur ja raha hoon."]} size={66} />
    </svg>
  );
};

const TRIM = { fill: "none", stroke: P.mustard, strokeWidth: 8, strokeDasharray: "4 14", strokeLinecap: "round" as const };
/** a straight kurta: band collar, button placket, long sleeves, knee length with side slits; drawn down from the collar at (0,0) */
const Kurta: React.FC = () => (
  <g strokeLinejoin="round" strokeLinecap="round">
    <path d="M-52 0L-126 26L-214 318L-160 336L-104 150L-122 420L-150 660Q0 690 150 660L122 420L104 150L160 336L214 318L126 26L52 0Q0 26-52 0Z" fill={P.blue} stroke="#fbf7ea" strokeWidth={10} />
    {/* sleeve seams and side slits */}
    <path d="M-104 150L-92 44M104 150L92 44" fill="none" stroke="#24435f" strokeWidth={7} />
    <path d="M-124 470L-118 664M124 470L118 664" fill="none" stroke="#fbf7ea" strokeWidth={7} />
    {/* band collar */}
    <path d="M-54 0L-48-34Q0-16 48-34L54 0Q0 26-54 0Z" fill="#24435f" stroke="#fbf7ea" strokeWidth={6} />
    {/* placket and buttons */}
    <rect x={-20} y={14} width={40} height={210} rx={6} fill="#24435f" stroke={P.mustard} strokeWidth={5} />
    {[46, 92, 138, 184].map((y) => <circle key={y} cx={0} cy={y} r={8} fill={P.paper} />)}
    <path d="M-44-20Q0-4 44-20M-206 300L-156 316M206 300L156 316M-138 636Q0 664 138 636" {...TRIM} />
  </g>
);

const WrongSize: React.FC = () => {
  const step = useStep();
  const back = interpolate(step, [84, 108], [0, 1], clamp);
  // out of the box on "मेरा कुर्ता", swells to a tent on "तंबू"
  const grow = interpolate(step, [6, 18, 45, 54, 60, 81], [0, 0.66, 0.7, 1.16, 1.1, 1.14], clamp);
  return (
    <svg width={1080} height={1920}>
      <MapBack shift={220} />
      <Box x={720 + back * 24} y={1330} s={0.85} rot={back * 10} stamps={1} />
      <g transform={`translate(${interpolate(grow, [0, 0.62, 1.16], [720, 330, 340], clamp)} ${interpolate(grow, [0, 0.62, 1.16], [1280, 800, 690], clamp) + jit("k", step, 5)}) rotate(-5) scale(${grow})`}>
        <Kurta />
      </g>
      {step >= 39 ? (
        <g transform="translate(400 990) rotate(8)">
          <Scrap x={-20} y={0} w={330} h={96} fill={P.paper} seed="sizetag" rough={3} lift={8} />
          <text x={145} y={64} textAnchor="middle" fontFamily={HAND} fontWeight={700} fontSize={46} fill={P.ink}>M manga tha?</text>
        </g>
      ) : null}
      <Note top={360} lines={["Pehli baar:", "galat size."]} size={84} rot={2} />
      <Stamp x={720} y={760} text="WAPAS" at={84} />
    </svg>
  );
};

const Locked: React.FC = () => {
  const step = useStep();
  const knock = ((step >= 45 && step < 75) || (step >= 87 && step < 105)) && (step - 45) % 12 < 6;
  const arrive = interpolate(step, [0, 39], [0, 1], clamp);
  // the lock drops onto the door on "ताला"
  const drop = interpolate(step, [105, 111, 117], [-420, 18, 0], clamp);
  return (
    <svg width={1080} height={1920}>
      <MapBack shift={460} dim={P.night} />
      <Scrap x={170} y={660} w={560} h={820} fill="#7c4a35" seed="door" rough={7} lift={22} />
      <Scrap x={230} y={730} w={440} h={300} fill="#94593f" seed="panel1" rough={4} lift={6} />
      <Scrap x={230} y={1080} w={440} h={340} fill="#94593f" seed="panel2" rough={4} lift={6} />
      {step >= 105 ? (
        <g transform={`translate(620 ${1060 + drop}) rotate(${jit("lock", step, knock ? 20 : 7)})`}>
          <path d="M-44 0v-40a44 50 0 0 1 88 0V0" fill="none" stroke="#d8d2c4" strokeWidth={24} />
          <rect x={-72} y={-6} width={144} height={120} rx={22} fill={P.mustard} stroke={P.ink} strokeWidth={6} />
          <circle cx={0} cy={44} r={16} fill={P.ink} /><rect x={-7} y={48} width={14} height={36} fill={P.ink} />
        </g>
      ) : null}
      <Box x={940 - arrive * 230 + (knock ? -40 : 0)} y={1320 - (arrive < 1 ? Math.abs(Math.sin(step / 5)) * 60 : 0)} s={0.72} stamps={2} rot={knock ? -12 : 0} mood={step >= 111 ? "shock" : "tired"} />
      {knock ? <text x={770} y={1115} fontFamily={HAND} fontWeight={700} fontSize={84} fill={P.paper} transform="rotate(8 770 1115)">tak tak</text> : null}
      <Note top={360} lines={["Doosri baar:", "darwaza band."]} size={84} rot={-2} />
    </svg>
  );
};

const Caught: React.FC = () => {
  const step = useStep();
  const asked = step >= 6; // "ऑर्डर कन्फ़र्म करें?"
  const replied = step >= 45; // "मैंने ऑर्डर ही नहीं किया"
  const stopped = step >= 90; // "रोको"
  const walk = interpolate(step, [0, 45], [0, 1], clamp);
  return (
    <svg width={1080} height={1920}>
      <MapBack shift={640} />
      <Scrap x={90} y={1060} w={420} h={430} fill="#8b8f90" seed="ware" rough={8} lift={20} />
      {Array.from({ length: 4 }).map((_, i) => <rect key={i} x={132} y={1190 + i * 70} width={336} height={42} fill="#6f7476" />)}
      <Scrap x={130} y={1080} w={340} h={80} fill={P.paper} seed="waresign" rough={3} lift={6} />
      <text x={300} y={1136} textAnchor="middle" fontFamily={TYPE} fontSize={46} fill={P.ink}>WAREHOUSE</text>
      <Box x={420 + walk * 270} y={1350 - (replied ? 0 : Math.abs(Math.sin(step / 5)) * 36)} s={0.78} mood={replied ? "shock" : "tired"} rot={stopped ? -9 : asked ? 0 : 7} />
      <Note top={340} lines={["Teesri baar..."]} size={72} rot={-2} />
      {/* the confirm message, pinned on as two paper chat slips */}
      <g transform="translate(-60 0)">
        <Note top={520} lines={["Order confirm", "karein?"]} size={62} hand fill="#dcefd0" rot={-3} delay={6} width={620} />
      </g>
      {/* typing while the box waits */}
      {step >= 27 && !replied ? (
        <g transform="translate(740 870)">
          <Scrap x={-110} y={-50} w={220} h={100} fill="#fff" seed="typing" rough={4} lift={8} />
          {[-50, 0, 50].map((x, i) => <circle key={x} cx={x} cy={Math.floor(step / 6) % 3 === i ? -14 : 4} r={15} fill={P.ink} />)}
        </g>
      ) : null}
      <g transform="translate(60 0)">
        <Note top={780} lines={["Maine order hi", "nahi kiya."]} size={66} hand fill="#fff" rot={3} delay={45} width={660} />
      </g>
      <Stamp x={720} y={1110} text="RUKO" at={90} />
    </svg>
  );
};

const Home: React.FC = () => {
  const step = useStep();
  const slide = interpolate(step, [0, 18], [0, 1], clamp);
  return (
    <svg width={1080} height={1920}>
      <rect width={1080} height={1920} fill="#c9775a" />
      {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={i * 130 - 20} y={0} width={46} height={1280} fill="#d38a6c" />)}
      <Scrap x={-40} y={1270} w={1160} h={700} fill="#8a5a3c" seed="floor" rough={16} />
      <Scrap x={130} y={1240} w={820} h={170} fill={P.blue} seed="rug" rough={10} />
      <Scrap x={60} y={760} w={230} h={250} fill={P.paper} seed="frame" rough={5} />
      <circle cx={175} cy={860} r={50} fill={P.mustard} />
      <path d="M80 985l70 -90l50 60l30 -34l50 64z" fill={P.field} />
      <g transform={`translate(880 1080) rotate(${Math.sin(step / 9) * 5})`}>
        <path d="M0 0c-90 -60 -70 -170 0 -200c60 60 70 130 0 200zM0 0c60 -40 120 -40 130 -110c-70 -10 -120 30 -130 110z" fill={P.field} />
        <path d="M-60 0h120l-18 130h-84z" fill="#a5452f" />
      </g>
      <Box x={520} y={1080 + Math.sin(step / 7) * 12 - (1 - slide) * 160} s={1.08 + Math.sin(step / 7) * 0.015} mood="bliss" slippers />
      {/* sleeping */}
      {[0, 1, 2].map((i) => {
        const k = ((step + i * 16) % 48) / 48;
        return <text key={i} x={770 + k * 110} y={900 - k * 190} fontFamily={HAND} fontWeight={700} fontSize={44 + k * 44} fill={P.paper} opacity={1 - k * k}>z</text>;
      })}
      <Note top={350} lines={["Ghar pe hi", "theek tha."]} size={84} hand rot={-2} />
      <Note top={1385} lines={["Bhejne se pehle, pooch lo."]} size={44} rot={1} delay={75} width={760} />
      <Scrap x={180} y={662} w={720} h={66} fill={P.paper} seed="made" rough={3} lift={6} />
      <text x={540} y={707} textAnchor="middle" fontFamily={TYPE} fontSize={34} fill={P.ink}>Made-up parcel · Reflecto Studios</text>
    </svg>
  );
};

const ACTS = [[Hook, 0, 75], [WrongSize, 75, 186], [Locked, 186, 318], [Caught, 318, 438], [Home, 438, PARCEL_FRAMES]] as const;

export const Parcel: React.FC = () => (
  <AbsoluteFill>
    {ACTS.map(([Act, a, b]) => <Sequence key={a} from={a} durationInFrames={b - a}><Act /></Sequence>)}
    <Grain />
  </AbsoluteFill>
);
