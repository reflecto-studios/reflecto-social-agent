import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/google-fonts/PermanentMarker";

// "Grout bhar denge": stop-motion tiled wall and cement grout. Lit SVG relief for the grout,
// a hand with a trowel, everything moves on twos with a little hand-placed jitter.
// The shop and the customer are made up.

const { fontFamily: PAINT } = loadFont("normal", { weights: ["400"], subsets: ["latin"] });

export const GROUT_FRAMES = 657;
const INK = "#2a1c16";
const RED = "#c8321f";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
type Pt = [number, number];

/** on twos: every pose is held for two frames */
const useTwos = () => Math.floor(useCurrentFrame() / 2) * 2;
const jit = (key: string, frame: number, amp = 3) => (random(`${key}-${Math.floor(frame / 4)}`) - 0.5) * amp * 2;

const CHECKOUT: Pt[] = [[60, 800], [190, 850], [262, 826], [350, 914], [455, 886], [520, 962], [640, 932], [705, 1004], [830, 978], [920, 1040], [1090, 1022]];
const PAYMENTS: Pt[] = [[705, 1004], [668, 1088], [720, 1130], [600, 1164], [520, 1140], [430, 1208], [318, 1184], [238, 1240], [70, 1222]];
const INVENTORY: Pt[] = [[318, 1184], [352, 1286], [300, 1330], [430, 1392], [545, 1362], [640, 1430], [770, 1398], [850, 1448], [1090, 1426]];

const d = (p: Pt[]) => p.map(([x, y], i) => `${i ? "L" : "M"}${x} ${y}`).join("");
/** point at progress k along a polyline */
const along = (p: Pt[], k: number): Pt => {
  const len = p.slice(1).map((q, i) => Math.hypot(q[0] - p[i][0], q[1] - p[i][1]));
  let left = Math.max(0, Math.min(1, k)) * len.reduce((a, b) => a + b, 0);
  for (let i = 0; i < len.length; i++) {
    if (left <= len[i]) {
      const t = left / len[i];
      return [p[i][0] + (p[i + 1][0] - p[i][0]) * t, p[i][1] + (p[i + 1][1] - p[i][1]) * t];
    }
    left -= len[i];
  }
  return p[p.length - 1];
};

const Defs: React.FC = () => (
  <defs>
    <filter id="putty" filterUnits="userSpaceOnUse" x={-100} y={-100} width={1280} height={2120} colorInterpolationFilters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves={3} seed={5} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={14} xChannelSelector="R" yChannelSelector="G" result="shape" />
      <feTurbulence type="fractalNoise" baseFrequency="0.42" numOctaves={3} seed={8} result="grain" />
      <feGaussianBlur in="shape" stdDeviation={3} result="soft" />
      <feComposite in="soft" in2="grain" operator="arithmetic" k1={0.55} k2={0.7} result="height" />
      <feDiffuseLighting in="height" surfaceScale={4} diffuseConstant={1.02} lightingColor="#b9b7ae" result="lit">
        <feDistantLight azimuth={225} elevation={55} />
      </feDiffuseLighting>
      <feComposite in="lit" in2="shape" operator="in" result="body" />
      <feDropShadow in="body" dx={2} dy={3} stdDeviation={2} floodColor="#3a2a1c" floodOpacity={0.45} />
    </filter>
    <linearGradient id="glaze" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#fbf2df" />
      <stop offset="0.55" stopColor="#ead9bb" />
      <stop offset="1" stopColor="#dcc7a2" />
    </linearGradient>
    <linearGradient id="steel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#f2f5f7" />
      <stop offset="0.45" stopColor="#97a3ac" />
      <stop offset="0.6" stopColor="#c9d1d7" />
      <stop offset="1" stopColor="#56626c" />
    </linearGradient>
    <linearGradient id="grip" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#d9803f" />
      <stop offset="1" stopColor="#7a3a14" />
    </linearGradient>
    <radialGradient id="skin" cx="0.35" cy="0.3" r="0.8">
      <stop offset="0" stopColor="#edb088" />
      <stop offset="0.55" stopColor="#c67a52" />
      <stop offset="1" stopColor="#874a2c" />
    </radialGradient>
    <radialGradient id="vignette" cx="0.45" cy="0.42" r="0.75">
      <stop offset="0.55" stopColor="#3b2414" stopOpacity="0" />
      <stop offset="1" stopColor="#3b2414" stopOpacity="0.6" />
    </radialGradient>
  </defs>
);

/** a crack: dark gap with a lit lip, drawn on from its first point */
const Crack: React.FC<{ p: Pt[]; k: number; w?: number }> = ({ p, k, w = 24 }) => {
  if (k <= 0) return null;
  const dash = { pathLength: 1, strokeDasharray: "1 1", strokeDashoffset: 1 - Math.min(1, k), fill: "none", strokeLinejoin: "miter" as const };
  return (
    <g>
      <path d={d(p)} {...dash} stroke="#fff8ea" strokeWidth={w} transform="translate(5 8)" />
      <path d={d(p)} {...dash} stroke="#2c1a10" strokeWidth={w} />
      <path d={d(p)} {...dash} stroke="#0d0705" strokeWidth={w * 0.4} transform="translate(-2 -3)" />
      {p.slice(1, -1).map(([x, y], i) => {
        if (i % 2 || k < (i + 1) / (p.length - 1)) return null;
        const up = i % 4 ? 1 : -1;
        return <path key={i} d={`M${x} ${y}l${24 * up} ${44 * up}l${-8} ${30 * up}l${20 * up} ${28 * up}`} fill="none" stroke="#3a2416" strokeWidth={w * 0.27} />;
      })}
    </g>
  );
};

/** grout laid along a crack up to progress k: a thin haze smear and a flush cement bead with the trowel's streak */
const Patch: React.FC<{ p: Pt[]; k: number; w?: number }> = ({ p, k, w = 62 }) => {
  if (k <= 0) return null;
  const [x, y] = along(p, k);
  const dash = { pathLength: 1, strokeDasharray: "1 1", strokeDashoffset: 1 - Math.min(1, k), fill: "none", strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  return (
    <g>
      <path d={d(p)} {...dash} stroke="#8f8c82" strokeWidth={w * 1.9} opacity={0.24} />
      <g filter="url(#putty)">
        <path d={d(p)} {...dash} stroke="#fff" strokeWidth={w} />
        <ellipse cx={x} cy={y} rx={w * 0.85} ry={w * 0.62} fill="#fff" />
      </g>
      <path d={d(p)} {...dash} stroke="#6f6d66" strokeWidth={w * 0.08} opacity={0.45} transform={`translate(0 ${w * 0.16})`} />
    </g>
  );
};

/** glazed wall tiles with real grout joints, so the filler reads as grout */
const TILE = 270;
const Tile: React.FC<{ x: number; y: number; fresh?: boolean }> = ({ x, y, fresh }) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={7} y={7} width={TILE - 14} height={TILE - 14} rx={8} fill={fresh ? "#fffaf0" : "url(#glaze)"} />
    <path d={`M18 ${TILE - 24}V18H${TILE - 24}`} fill="none" stroke="#fffdf6" strokeWidth={7} opacity={0.8} />
    <path d={`M${TILE - 12} 16V${TILE - 12}H16`} fill="none" stroke="#a88f68" strokeWidth={6} opacity={0.55} />
    <path d={`M40 90L96 34`} stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.55} />
  </g>
);
const Wall: React.FC = () => (
  <g>
    <rect width={1080} height={1920} fill="#a9a498" />
    {Array.from({ length: 8 }).map((_, r) => [0, 1, 2, 3].map((c) => <Tile key={`${r}-${c}`} x={c * TILE} y={r * TILE - 60} />))}
  </g>
);

/** masking tape with a marker label */
const Tape: React.FC<{ x: number; y: number; text: string; rot: number; done?: boolean; frame: number }> = ({ x, y, text, rot, done, frame }) => {
  const w = text.length * 40 + 90;
  return (
    <g transform={`translate(${x + jit(text, frame, 2)} ${y}) rotate(${rot + jit(`r${text}`, frame, 0.8)})`}>
      <path d={`M${-w / 2} -48l14 16l-12 18l16 20l-14 22l10 20H${w / 2}l-14-22l12-18l-16-20l14-20l-10-16z`} fill="#000" opacity={0.25} transform="translate(8 10)" />
      <path d={`M${-w / 2} -48l14 16l-12 18l16 20l-14 22l10 20H${w / 2}l-14-22l12-18l-16-20l14-20l-10-16z`} fill="#f2d675" />
      <text y={23} textAnchor="middle" fontFamily={PAINT} fontSize={66} fill={INK}>{text}</text>
      {done ? (
        <g transform={`translate(${w / 2 + 6} -34)`}>
          <circle r={34} fill="#2f7d4a" />
          <path d="M-16 0l11 13l22-25" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" />
        </g>
      ) : null}
    </g>
  );
};

/** hand and trowel; (x, y) is where the blade meets the wall */
const Trowel: React.FC<{ x: number; y: number; rot?: number; flip?: boolean; s?: number }> = ({ x, y, rot = 0, flip, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s}) rotate(${rot})`}>
    <g opacity={0.28} transform="translate(34 44)" fill="#2a1508">
      <path d="M-150 -30L70 -92L120 48L-118 96z" />
      <path d="M60 40L360 380L700 1500L420 1560L150 420z" />
    </g>
    {/* blade, loaded with putty */}
    <path d="M-150 -30L70 -92L120 48L-118 96z" fill="url(#steel)" stroke="#414b54" strokeWidth={5} strokeLinejoin="round" />
    <g filter="url(#putty)"><path d="M-146 -24C-80 -70 0 -66 52 -84C24 -14 -46 4 -112 80z" fill="#fff" /></g>
    <path d="M0 0L60 40L92 112" fill="none" stroke="#6b757d" strokeWidth={30} strokeLinecap="round" strokeLinejoin="round" />
    <path d="M92 112L190 270" stroke="url(#grip)" strokeWidth={74} strokeLinecap="round" />
    {/* sleeve and fist */}
    <path d="M230 320C330 420 480 800 640 1600" fill="none" stroke="#1f4f57" strokeWidth={210} strokeLinecap="round" />
    <path d="M222 312C322 412 470 790 628 1590" fill="none" stroke="#2f6f78" strokeWidth={140} strokeLinecap="round" />
    <path d="M214 290l66 76" stroke="#a8603c" strokeWidth={150} strokeLinecap="round" />
    <ellipse cx={190} cy={252} rx={96} ry={112} transform="rotate(-34 190 252)" fill="url(#skin)" />
    {[0, 1, 2, 3].map((i) => <ellipse key={i} cx={108 + i * 30} cy={178 + i * 46} rx={46} ry={28} transform={`rotate(-30 ${108 + i * 30} ${178 + i * 46})`} fill="url(#skin)" />)}
    <path d="M208 172C160 150 120 140 100 150" fill="none" stroke="url(#skin)" strokeWidth={52} strokeLinecap="round" />
  </g>
);

/** painted headline straight on the wall */
const Paint: React.FC<{ lines: string[]; from: number; to: number; size?: number; color?: string; top?: number }> = ({ lines, from, to, size = 112, color = INK, top = 360 }) => {
  const frame = useTwos();
  if (frame < from || frame >= to) return null;
  const hit = from === 0 ? 1 : interpolate(frame - from, [0, 2, 6], [1.35, 0.96, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 90, right: 90, top, textAlign: "center", fontFamily: PAINT, fontSize: size, lineHeight: 1.12, color, scale: hit, rotate: `${-2 + jit(lines[0], frame, 0.6)}deg`, textShadow: "3px 4px 0 rgba(255,250,240,.75)" }}>
      {lines.map((l) => <div key={l} style={{ whiteSpace: "nowrap" }}>{l}</div>)}
    </div>
  );
};

/** the customer's ping: a cardboard phone alert that nothing can cover */
const Ping: React.FC<{ x: number; y: number; rot: number; at: number; sub?: string }> = ({ x, y, rot, at, sub = "money gone. no order." }) => {
  const frame = useTwos();
  if (frame < at) return null;
  const s = interpolate(frame - at, [0, 4, 8], [1.5, 0.94, 1], clamp);
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      <rect x={-376} y={-126} width={752} height={252} rx={46} fill="#1a0d06" opacity={0.35} transform="translate(16 22)" />
      <rect x={-376} y={-126} width={752} height={252} rx={46} fill="#fffdf8" stroke={RED} strokeWidth={10} />
      <circle cx={-290} cy={-4} r={52} fill={RED} />
      <path d="M-312 -26l44 44M-268 -26l-44 44" stroke="#fff" strokeWidth={14} strokeLinecap="round" />
      <g fontFamily={PAINT}>
        <text x={-208} y={-54} fontSize={34} fill="#7a6a60">customer · now</text>
        <text x={-208} y={18} fontSize={62} fill={RED}>Payment failed</text>
        <text x={-208} y={84} fontSize={38} fill={INK}>{sub}</text>
      </g>
    </g>
  );
};

/** splats that landed on the lens */
const Splats: React.FC = () => {
  const frame = useTwos();
  const drip = Math.min(frame, 80) * 0.9;
  const op = interpolate(frame, [56, 86], [1, 0], clamp);
  if (op <= 0) return null;
  return (
    <g filter="url(#putty)" opacity={op}>
      {([[40, 690, 92], [1035, 640, 120], [150, 1610, 150]] as const).map(([x, y, r], i) => (
        <g key={i} transform={`translate(${x} ${y})`} fill="#fff">
          <circle r={r} />
          {[0, 1, 2, 3, 4, 5].map((j) => <circle key={j} cx={Math.cos(j * 1.1 + i) * r * 1.25} cy={Math.sin(j * 1.1 + i) * r * 1.25} r={r * (0.14 + random(`sp${i}${j}`) * 0.2)} />)}
          <rect x={-18} y={0} width={36} height={r + drip} rx={18} />
        </g>
      ))}
    </g>
  );
};

// timed to work/vo.json (frames at 30 fps)
const WORD = { fixed: 109, payments: 156, inventory: 208, faster: 268, done: 299, allFine: 340, oh: 378, ping: 407, where: 454, notGrout: 494, end: 546, rebuild: 596 };

export const Grout: React.FC = () => {
  const frame = useTwos();
  // 1: checkout gets grouted (already half done at frame 0)
  const k1 = interpolate(frame, [0, 100], [0.3, 1], clamp);
  // 2: the crack runs on to payments
  const c2 = interpolate(frame, [132, WORD.payments], [0, 1], clamp);
  const k2 = interpolate(frame, [180, 210], [0, 1], clamp);
  // 3: then inventory, with two trowels
  const c3 = interpolate(frame, [198, WORD.inventory + 6], [0, 1], clamp);
  const k3 = interpolate(frame, [232, 334], [0, 1], clamp);
  // 4: hairlines come back through the fresh grout
  const back = interpolate(frame, [WORD.oh - 6, WORD.oh + 22], [0, 1], clamp);
  const end = frame >= WORD.end;
  // 5: the trowel tries to bury the customer's ping
  const smear = interpolate(frame, [420, 450], [0, 1], clamp);
  const scrub = (rate: number) => Math.sin(frame / rate) * 46;

  const tool = (p: Pt[], k: number, rate: number) => {
    const [x, y] = along(p, k);
    return { x: x + scrub(rate * 1.7) * 0.4 + jit("tx", frame, 5), y: y + scrub(rate), rot: scrub(rate) * 0.22 };
  };
  const SMEAR: Pt[] = [[160, 780], [890, 750], [170, 850], [900, 830], [190, 910]];
  const enter = (at: number) => interpolate(frame, [at, at + 10], [800, 0], clamp);
  const jolt = [132, 198, WORD.oh, WORD.ping].some((at) => frame >= at && frame < at + 10);
  const shake = jolt ? jit(`q${frame}`, frame, 16) : 0;
  const done = (from: number, to: number) => frame >= from && frame < to;

  return (
    <AbsoluteFill style={{ background: "#a9a498" }}>
      <svg width={1080} height={1920}>
        <Defs />
        <Wall />
        <g transform={`translate(${shake} ${-shake * 0.6})`}>
          <Crack p={CHECKOUT} k={1} w={34} />
          <Crack p={PAYMENTS} k={c2} w={28} />
          <Crack p={INVENTORY} k={c3} w={28} />
          <Patch p={CHECKOUT} k={k1} w={68} />
          <Patch p={PAYMENTS} k={k2} />
          <Patch p={INVENTORY} k={k3 * 0.55} />
          <Patch p={[...INVENTORY].reverse()} k={k3 * 0.55} />
          <Crack p={CHECKOUT.map(([x, y]) => [x + 8, y + 16] as Pt)} k={back} w={17} />
          <Crack p={PAYMENTS.map(([x, y]) => [x - 10, y - 12] as Pt)} k={back} w={15} />
          <Crack p={INVENTORY.map(([x, y]) => [x + 6, y - 14] as Pt)} k={back} w={15} />

          <Tape x={360} y={716} text="checkout" rot={-5} done={done(WORD.fixed, WORD.oh)} frame={frame} />
          {frame >= WORD.payments ? <Tape x={668} y={1262} text="payments" rot={4} done={done(212, WORD.oh + 6)} frame={frame} /> : null}
          {frame >= WORD.inventory ? <Tape x={540} y={1486} text="inventory" rot={-3} done={done(WORD.allFine, WORD.oh + 12)} frame={frame} /> : null}

          {frame < 120 ? <g transform={`translate(0 ${interpolate(frame, [108, 120], [0, 900], clamp)})`}><Trowel {...tool(CHECKOUT, k1, 3.4)} /></g> : null}
          {frame >= 172 && frame < 214 ? <g transform={`translate(0 ${enter(172)})`}><Trowel {...tool(PAYMENTS, k2, 2.6)} /></g> : null}
          {frame >= 220 && frame < 356 ? (
            <g transform={`translate(0 ${enter(220) + interpolate(frame, [342, 356], [0, 900], clamp)})`}>
              <Trowel {...tool(INVENTORY, 1 - k3 * 0.36, frame < WORD.faster ? 3 : 1.6)} />
              {frame >= WORD.faster - 4 ? <g transform={`translate(0 ${enter(WORD.faster - 4)})`}><Trowel {...tool(INVENTORY, k3 * 0.36, 1.6)} flip s={0.9} /></g> : null}
            </g>
          ) : null}
        </g>

        <rect width={1080} height={1920} fill="url(#vignette)" />

        {!end ? (
          <g>
            <Ping x={522} y={838} rot={-3} at={WORD.ping} />
            <Patch p={SMEAR} k={smear} w={96} />
            {frame >= 420 && frame < 458 ? <Trowel {...tool(SMEAR, smear, 2)} /> : null}
            <Ping x={508} y={862} rot={3} at={WORD.where} />
            <Ping x={526} y={1160} rot={-4} at={WORD.notGrout} sub="are you there??" />
          </g>
        ) : null}

        <Splats />

        {end ? (
          <g>
            <Wall />
            <Crack p={CHECKOUT.map(([x, y]) => [x, y + 100] as Pt)} k={interpolate(frame, [WORD.end, WORD.rebuild - 6], [0.4, 1], clamp)} w={36} />
            {/* the rebuild: the broken row comes out and fresh tiles drop in, one by one */}
            {[0, 1, 2, 3].map((c) => {
              const at = WORD.rebuild + c * 10;
              if (frame < at) return null;
              const drop = interpolate(frame - at, [0, 8, 12], [-90, 8, 0], clamp);
              const sc = interpolate(frame - at, [0, 8, 12], [1.12, 0.98, 1], clamp);
              return (
                <g key={c} transform={`translate(0 ${drop})`}>
                  <g transform={`translate(${c * TILE + 135} 885) scale(${sc}) translate(${-c * TILE - 135} -885)`}>
                    <rect x={c * TILE} y={750} width={TILE} height={TILE} fill="#a9a498" />
                    <Tile x={c * TILE} y={750} fresh />
                    <rect x={c * TILE} y={1020} width={TILE} height={TILE} fill="#a9a498" />
                    <Tile x={c * TILE} y={1020} fresh />
                  </g>
                </g>
              );
            })}
            <rect width={1080} height={1920} fill="url(#vignette)" />
            <Tape x={520} y={1350} text="made up shop" rot={-3} frame={frame} />
            <text x={540} y={1480} textAnchor="middle" fontFamily={PAINT} fontSize={46} fill={INK}>Reflecto Studios</text>
          </g>
        ) : null}
      </svg>

      <Paint from={0} to={WORD.fixed} lines={["Grout bhar", "denge."]} size={132} />
      <Paint from={WORD.fixed} to={132} lines={["Fixed!"]} size={160} />
      <Paint from={132} to={198} lines={["Now it is", "payments."]} />
      <Paint from={198} to={234} lines={["Now", "inventory."]} />
      <Paint from={234} to={WORD.done} lines={["Grout faster!"]} size={104} />
      <Paint from={WORD.done} to={WORD.allFine} lines={["Done."]} size={160} />
      <Paint from={WORD.allFine} to={WORD.oh} lines={["All fixed."]} size={140} />
      <Paint from={WORD.oh} to={WORD.ping} lines={["All fixed?"]} size={140} color={RED} />
      <Paint from={WORD.ping} to={WORD.notGrout} lines={["Money gone.", "No order."]} size={104} />
      <Paint from={WORD.notGrout} to={WORD.end} lines={["Grout cannot", "fix this."]} color={RED} />
      <Paint from={WORD.end} to={GROUT_FRAMES} top={420} lines={["Some cracks", "need a rebuild."]} size={104} />
    </AbsoluteFill>
  );
};
