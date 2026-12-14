import React from "react";
import { AbsoluteFill, Easing, interpolate, random, Sequence, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, SANS, f } from "../tokens";
import T from "./pinku.timing.json";   // written from the voice line lengths (post work/skit.py)

// "Pinku bhaiya is the database": flat cut-out shop, thick ink outlines, its own palette per act.
// Storyboard pass for the owner's OK. Pinku is made up.

const INK = "#17120f";
const P = { wall: "#f4a62a", floor: "#b5542d", cream: "#fff3df", teal: "#1f8a83", pink: "#e8607a", blue: "#3e5c9a", ice: "#8fa0b3", iceDark: "#56667c", night: "#3a1f5d" };
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const line = { stroke: INK, strokeWidth: 8, strokeLinejoin: "round", strokeLinecap: "round" } as const;

/** Pinku, drawn in a 500 x 640 box, head centre at (250, 210) */
const Pinku: React.FC<{ mouth?: "smile" | "chew" | "open"; kurta?: string; sweet?: boolean }> = ({ mouth = "smile", kurta = P.teal, sweet }) => {
  const frame = useCurrentFrame();
  const blink = frame % 62 > 57;
  const bob = Math.sin(frame / 7) * 5;
  const chew = mouth === "chew" ? Math.abs(Math.sin(frame / 3.2)) : 0;
  return (
  <g transform={`translate(0 ${bob})`}>
    <path d="M70 640c0-170 70-290 180-290s180 120 180 290z" fill={kurta} {...line} />
    <path d="M250 352v180" fill="none" {...line} />
    {[400, 450, 500].map((y) => <circle key={y} cx={268} cy={y} r={9} fill={INK} />)}
    <ellipse cx={104} cy={228} rx={30} ry={44} fill="#c9805a" {...line} />
    <ellipse cx={396} cy={228} rx={30} ry={44} fill="#c9805a" {...line} />
    <rect x={112} y={70} width={276} height={300} rx={126} fill="#d8906a" {...line} />
    <path d="M112 190c-14-112 66-168 138-168s160 40 138 168c-30-58-66-76-138-76s-112 18-138 76z" fill={INK} />
    <rect x={146} y={176} width={84} height={64} rx={26} fill={P.cream} {...line} />
    <rect x={270} y={176} width={84} height={64} rx={26} fill={P.cream} {...line} />
    <path d="M230 200h40" {...line} />
    <ellipse cx={190} cy={210} rx={11} ry={blink ? 2 : 11} fill={INK} />
    <ellipse cx={310} cy={210} rx={11} ry={blink ? 2 : 11} fill={INK} />
    <path d="M250 232q-16 34 8 40" fill="none" {...line} />
    <path d="M250 292c-28-26-80-20-106 16 36 8 74 8 106-4 32 12 70 12 106 4-26-36-78-42-106-16z" fill={INK} />
    {mouth === "smile" ? <path d="M214 326q36 30 72 0" fill="none" {...line} /> : mouth === "chew" ? <ellipse cx={250} cy={332} rx={26} ry={8 + chew * 18} fill="#7a2e2a" {...line} /> : <ellipse cx={250} cy={336} rx={32} ry={30} fill="#7a2e2a" {...line} />}
    {sweet ? <circle cx={352} cy={340 - chew * 22} r={34} fill="#7a3414" {...line} /> : null}
  </g>
  );
};

/** a small shop person */
const Person: React.FC<{ x: number; y: number; body: string; arm?: boolean; s?: number; frozen?: boolean; t?: number }> = ({ x, y, body, arm, s = 1, frozen, t = 0 }) => (
  <g transform={`translate(${x + Math.sin(t / 5 + x) * 26} ${y - Math.abs(Math.sin(t / 4 + x)) * 22}) scale(${s})`}>
    <path d="M0 260c0-110 40-170 90-170s90 60 90 170z" fill={frozen ? P.iceDark : body} {...line} />
    {arm ? <path d="M150 150q60-30 56-100" fill="none" stroke={INK} strokeWidth={26} strokeLinecap="round" /> : null}
    <circle cx={90} cy={50} r={56} fill={frozen ? P.ice : "#d8906a"} {...line} />
    <path d="M36 40c4-52 104-52 108 0-30-20-78-20-108 0z" fill={INK} />
    <circle cx={70} cy={56} r={7} fill={INK} /><circle cx={112} cy={56} r={7} fill={INK} />
    <path d={frozen ? "M72 86h36" : "M72 82q18 16 36 0"} fill="none" {...line} strokeWidth={6} />
  </g>
);

const Bubble: React.FC<{ x: number; y: number; text: string; rot?: number; scale?: number; bg?: string }> = ({ x, y, text, rot = 0, scale = 1, bg = P.cream }) => {
  const w = text.length * 29 + 70;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${scale})`}>
      <rect x={-w / 2} y={-52} width={w} height={104} rx={52} fill={bg} {...line} />
      <text textAnchor="middle" y={18} fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>{text}</text>
    </g>
  );
};

/** hand-cut caption slab */
const Slab: React.FC<{ lines: string[]; top: number; bg?: string; color?: string; size?: number; rot?: number; instant?: boolean }> = ({ lines, top, bg = INK, color = P.cream, size = 82, rot = -2, instant }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <div style={{ position: "absolute", left: 90, right: 90, top, display: "flex", flexDirection: "column", alignItems: "center", gap: 10, rotate: `${rot}deg` }}>
      {lines.map((l, i) => {
        const s = instant ? 1 + 0.06 * Math.exp(-frame / 5) * Math.sin(frame / 1.6 + i) : spring({ frame: frame - i * 5 + 6, fps, config: { damping: 13, stiffness: 190 } });
        return <div key={l} style={{ background: bg, color, fontFamily: SANS, fontWeight: 800, fontSize: size, letterSpacing: "-0.035em", padding: "12px 34px 18px", scale: s, rotate: `${i % 2 ? 1.2 : -1.2}deg`, whiteSpace: "nowrap" }}>{l}</div>;
      })}
    </div>
  );
};

const ShopBack: React.FC<{ frozen?: boolean }> = ({ frozen }) => (
  <g>
    <rect width={1080} height={1920} fill={frozen ? "#7f8ea3" : P.wall} />
    <rect y={1420} width={1080} height={500} fill={frozen ? P.iceDark : P.floor} {...line} />
    {[520, 700].map((y, r) => (
      <g key={y}>
        <rect x={60} y={y + 120} width={960} height={26} fill={frozen ? P.iceDark : P.floor} {...line} />
        {Array.from({ length: 9 }).map((_, i) => (
          <rect key={i} x={84 + i * 104} y={y + 20 + random(`j${r}${i}`) * 30} width={82} height={100 - random(`j${r}${i}`) * 30} rx={14} fill={frozen ? P.ice : [P.teal, P.pink, P.cream, P.blue][(i + r) % 4]} {...line} />
        ))}
      </g>
    ))}
  </g>
);

/** act 1: questions fly into one head, one by one */
const Questions: React.FC = () => {
  const frame = useCurrentFrame();
  const q = [["Rate?", 250, 720], ["Stock?", 830, 700], ["Old bill?", 270, 1010], ["Who paid?", 780, 1020], ["Chaabi?", 280, 1330], ["Wi-Fi?", 820, 1320]] as const;
  const head = { x: 540, y: 905 };
  const hitAt = (i: number) => 14 + i * 12;
  const hits = q.filter((_, i) => frame >= hitAt(i)).length;
  const since = hits ? frame - hitAt(hits - 1) : 99;
  const squash = since < 8 ? Math.sin((since / 8) * Math.PI) : 0;
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        <ShopBack />
        {q.map(([, x, y], i) => frame < hitAt(i) ? <path key={i} d={`M${x} ${y} L${head.x} ${head.y}`} fill="none" stroke={INK} strokeWidth={10} strokeDasharray="22 22" strokeDashoffset={-frame * 7} /> : null)}
        <g transform={`translate(540 1340) scale(${1 + squash * 0.07} ${1 - squash * 0.08}) translate(-540 -1340)`}><g transform="translate(290 700)"><Pinku mouth={since < 7 ? "open" : "smile"} /></g></g>
        <rect x={120} y={1270} width={840} height={180} rx={16} fill={P.cream} {...line} />
        {hits > 0 ? (<><rect x={400} y={1310} width={280} height={96} rx={20} fill={INK} /><text x={540} y={1378} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={60} fill={C.accent}>{hits} asked</text></>) : null}
        {q.map(([t, x, y], i) => {
          const k = interpolate(frame, [hitAt(i) - 12, hitAt(i)], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
          if (frame >= hitAt(i)) return null;
          return <Bubble key={t} x={x + (head.x - x) * k} y={y + (head.y - y) * k + Math.sin((frame + i * 20) / 8) * 10} text={t} rot={i % 2 ? 6 : -6} scale={1 - k * 0.6} />;
        })}
      </svg>
      <Slab top={340} lines={["Pinku bhaiya", "is the database"]} instant />
    </AbsoluteFill>
  );
};

/** act 2: the lid of his head opens and drawers rise out of it */
const Drawers: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const items = [["Rates", 100, 650], ["Stock", 600, 650], ["Who owes", 100, 850], ["Passwords", 600, 850]] as const;
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        <rect width={1080} height={1920} fill={P.teal} />
        <g transform="translate(165 970) scale(1.5)">
          <Pinku kurta={P.pink} mouth="smile" />
        </g>
        {/* "no app, no system": both get crossed out on the words, then leave as the drawers arrive */}
        {frame < T.drawers[0] + 6 ? (["APP", "SYSTEM"] as const).map((t, i) => {
          const inn = spring({ frame: frame - 3 - i * 19, fps, config: { damping: 11, stiffness: 200 } });
          const cross = spring({ frame: frame - 12 - i * 19, fps, config: { damping: 14 } });
          const out = interpolate(frame, [T.drawers[0] - 6, T.drawers[0] + 6], [0, 1], clamp);
          return (
            <g key={t} transform={`translate(${310 + i * 460} ${780 - out * 900}) rotate(${(i ? 6 : -6) + out * 30}) scale(${inn})`}>
              <rect x={-190} y={-130} width={380} height={260} rx={40} fill={P.cream} {...line} />
              <text textAnchor="middle" y={26} fontFamily={SANS} fontWeight={800} fontSize={78} fill={INK}>{t}</text>
              <path d="M-150 -100L150 100M150 -100L-150 100" stroke="#e5484d" strokeWidth={34} strokeLinecap="round" transform={`scale(${cross})`} />
            </g>
          );
        }) : null}
        {items.map(([t, x, y], i) => {
          const at = T.drawers[i];   // each drawer arrives as the voice names it
          const sp = spring({ frame: frame - at, fps, config: { damping: 12, stiffness: 160 } });
          const live = frame >= at && (i === 3 || frame < T.drawers[i + 1]);
          const beat = Math.sin((frame - at) / 4) * 0.04;
          const cx = 540 + (x + 190 - 540) * sp, cy = 1120 + (y + 80 - 1120) * sp;
          const open = live ? Math.abs(Math.sin((frame - at) / 7)) : 0;
          return (
            <g key={t} transform={`translate(${cx} ${cy}) scale(${sp * (live ? 1.08 + beat : 1)})`}>
              <path d={`M0 0 L${(540 - cx) * 0.25} ${(1120 - cy) * 0.25}`} stroke={INK} strokeWidth={14} strokeDasharray="6 20" />
              <rect x={-190} y={-80} width={380} height={160} rx={22} fill={live ? C.accent : P.wall} {...line} />
              <g transform={`translate(0 ${open * 34})`}><rect x={-174} y={-64} width={348} height={128} rx={16} fill={P.cream} {...line} /><circle cy={-30} r={14} fill={INK} /><text y={40} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={54} fill={INK}>{t}</text></g>
            </g>
          );
        })}
      </svg>
      <Slab top={340} lines={["No app.", "Only Pinku."]} rot={2} />
    </AbsoluteFill>
  );
};

/** act 3: one day of leave */
const Leave: React.FC = () => {
  const frame = useCurrentFrame();
  const tear = interpolate(frame, [10, 40], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        <rect width={1080} height={1920} fill={P.pink} />
        <g transform="translate(240 620)">
          <rect width={600} height={620} rx={36} fill={P.cream} {...line} />
          <rect width={600} height={150} rx={36} fill={P.blue} {...line} />
          <text x={300} y={104} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={72} fill={P.cream}>TOMORROW</text>
          <text x={300} y={440} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={170} fill={INK}>LEAVE</text>
        </g>
        <g transform={`translate(${240 + tear * 520} ${620 + tear * 900}) rotate(${tear * 38} 300 310)`} opacity={1 - tear}>
          <rect width={600} height={620} rx={36} fill={P.cream} {...line} />
          <text x={300} y={380} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={170} fill={INK}>TODAY</text>
        </g>
      </svg>
      <Slab top={340} lines={["Then Pinku takes", "one day off."]} size={76} />
    </AbsoluteFill>
  );
};

/** act 4: everyone turns to his empty stool, then the shop stops mid-motion */
const STOP = T.stop;   // lands on "जम गई"
const Freeze: React.FC = () => {
  const frame = useCurrentFrame();
  const frozen = frame >= STOP;
  const t = Math.min(frame, STOP);
  const flash = interpolate(frame, [STOP, STOP + 1, STOP + 7], [0, 0.85, 0], clamp);
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        <ShopBack frozen={frozen} />
        {/* his empty stool */}
        <g>
          <rect x={440} y={1180} width={200} height={50} rx={18} fill={frozen ? P.iceDark : P.teal} {...line} />
          <path d="M468 1230l-26 190M612 1230l26 190" {...line} strokeWidth={20} />
          <rect x={330} y={1040} width={420} height={90} rx={18} fill={P.cream} {...line} />
          <text x={540} y={1105} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={INK}>Pinku: on leave</text>
        </g>
        <Person x={130} y={1120} body={P.pink} arm frozen={frozen} s={1.2} t={t} />
        <Person x={770} y={1110} body={P.blue} arm frozen={frozen} s={1.2} t={t + 17} />
        <Bubble x={300} y={960} text="Rate?" rot={-6} bg={frozen ? P.ice : P.cream} />
        <Bubble x={790} y={930} text="Chaabi?" rot={5} bg={frozen ? P.ice : P.cream} />
        <circle cx={540} cy={750} r={110} fill={P.cream} {...line} />
        {/* 10:00 */}
        <path d="M540 750v-78" {...line} strokeWidth={14} fill="none" />
        <path d="M540 750l-46 -27" {...line} strokeWidth={14} fill="none" />
      </svg>
      {frozen ? <Sequence from={STOP} layout="none"><Slab top={340} lines={["Shop.exe", "has stopped"]} bg={P.cream} color={INK} /></Sequence> : <Slab top={340} lines={["10:00 AM.", "Where is Pinku?"]} />}
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
    </AbsoluteFill>
  );
};

/** act 5: he is at a wedding and the phone will not stop */
const Wedding: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const buzz = Math.sin(frame * 2.4) * (frame % 30 < 16 ? 9 : 0);
  const calls = [["Bhaiya, rate?", 660, 800, 6], ["Chaabi kahan?", 700, 960, T.calls[0]], ["Wi-Fi password?", 670, 1110, T.calls[1]]] as const;
  const dad = spring({ frame: frame - T.dad, fps, config: { damping: 14 } });
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        <rect width={1080} height={1920} fill={P.night} />
        {Array.from({ length: 4 }).map((_, row) => (
          <g key={row}>
            <path d={`M-20 ${540 + row * 24} q560 ${150 + row * 18} 1120 0`} fill="none" stroke={P.cream} strokeWidth={4} />
            {Array.from({ length: 12 }).map((__, i) => <circle key={i} cx={20 + i * 95} cy={556 + row * 24 + Math.sin((i / 11) * Math.PI) * (72 + row * 9)} r={13} fill={[P.wall, P.pink, C.accent, P.cream][(i + row + Math.floor(frame / 5)) % 4]} />)}
          </g>
        ))}
        <rect y={1520} width={1080} height={400} fill={P.floor} {...line} />
        <g transform="translate(40 900)"><Pinku mouth="chew" kurta={P.wall} /></g>
        {/* his hand holding the buzzing phone */}
        <g transform={`translate(${392 + buzz} 1270) rotate(${-12 + buzz * 0.6})`}>
          <rect x={-58} y={-110} width={116} height={220} rx={24} fill={INK} />
          <rect x={-46} y={-94} width={92} height={180} rx={14} fill={C.accent} />
          <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={34} fill={INK}>SHOP</text>
          <ellipse cx={-20} cy={100} rx={70} ry={42} fill="#d8906a" {...line} />
        </g>
        {calls.map(([t, x, y, at], i) => {
          const sp = spring({ frame: frame - at, fps, config: { damping: 12, stiffness: 200 } });
          const bx = 400 + (x - 400) * sp, by = 1180 + (y - 1180) * sp;
          return sp > 0.02 ? <Bubble key={t} x={bx} y={by} text={t} rot={i % 2 ? 4 : -4} scale={sp * 0.9} bg={i === 0 ? C.accent : P.cream} /> : null;
        })}
        {/* the bride's father joins the queue */}
        <g transform={`translate(${(1 - dad) * 600} 0)`}>
          <Person x={760} y={1270} body={P.pink} s={1.3} />
          <path d="M800 1268q77-96 154 0z" fill={P.wall} {...line} />
          {frame >= T.dadSays ? <Bubble x={600} y={1470} text="Beta, gaadi ki chaabi?" scale={0.9} /> : null}
        </g>
      </svg>
      <Slab top={340} lines={["Meanwhile,", "at a wedding"]} bg={P.cream} color={INK} rot={2} />
    </AbsoluteFill>
  );
};

/** act 6: the question to the viewer */
const Tag: React.FC = () => (
  <AbsoluteFill style={{ background: P.wall }}>
    <svg width={1080} height={1920}><g transform="translate(290 760)"><Pinku mouth="smile" /></g></svg>
    <Slab top={380} lines={["Who is", "your Pinku?"]} size={120} />
    <div style={{ position: "absolute", left: 90, right: 90, top: 1440, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 46, color: INK }}>Reflecto Studios. · Pinku is made up.</div>
  </AbsoluteFill>
);

/** each act opens as a growing circle over the one before (no dark gap), then the camera keeps pushing */
const Cam: React.FC<{ children: React.ReactNode; len: number; first?: boolean; push?: number }> = ({ children, len, first, push = 0.03 }) => {
  const frame = useCurrentFrame();
  const open = first ? 1 : interpolate(frame, [0, 10], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return (
    <AbsoluteFill style={{ clipPath: open >= 1 ? undefined : `circle(${open * 1500}px at 540px 960px)` }}>
      <AbsoluteFill style={{ scale: 1 + push * (frame / len) }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};

const ACTS = [Questions, Drawers, Leave, Freeze, Wedding, Tag].map((Act, i) => [Act, T.acts[i], T.acts[i + 1]] as const);

export const Pinku17: React.FC = () => (
  <AbsoluteFill style={{ background: INK }}>
    {ACTS.map(([Act, a, b]) => <Sequence key={a} from={f(a)} durationInFrames={f(b - a) + 10}><Cam len={f(b - a) + 10} first={a === 0}><Act /></Cam></Sequence>)}
  </AbsoluteFill>
);
