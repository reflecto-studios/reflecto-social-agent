import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { C, MONO, SANS, SAFE, f } from "../tokens";
import { Eyebrow, Flash, Scene, useBlurIn } from "../components/Basics";
import { Phone3D } from "../components/Phone3D";
import { CountUp, NotificationStack, PillLabels, WordByWord } from "../components/Motion";
import { EndCard } from "../components/EndCard";

// Smoke test of the component library (not a post): five scenes, 9 s.
const Screen: React.FC = () => (
  <div style={{ position: "absolute", inset: 0, background: C.paper, color: C.paperInk, fontFamily: SANS, padding: "110px 36px 36px" }}>
    <div style={{ fontFamily: MONO, fontSize: 20, color: C.paperMuted, letterSpacing: "0.1em" }}>RAAG TEA CO. (FICTIONAL)</div>
    <div style={{ fontWeight: 700, fontSize: 56, letterSpacing: "-0.035em", lineHeight: 1, marginTop: 14 }}>Assam Gold, 100 g</div>
    <div style={{ marginTop: 22, height: 360, borderRadius: 28, background: "#dcd6cc" }} />
    <div style={{ marginTop: 24, fontWeight: 700, fontSize: 48 }}>000</div>
    <div style={{ marginTop: 14, height: 76, borderRadius: 38, background: C.paperInk, color: C.accent, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 700, fontSize: 30 }}>Add to cart</div>
  </div>
);

const Hero: React.FC = () => {
  const style = useBlurIn(0, 10);
  return (
    <Scene>
      <div style={{ position: "absolute", left: 40, top: 300, ...style, fontFamily: SANS, fontWeight: 800, fontSize: 330, letterSpacing: "-0.06em", lineHeight: 0.84, color: C.ink, opacity: 0.95 }}>5<br />fixes</div>
      <Phone3D><Screen /></Phone3D>
      <div style={{ position: "absolute", left: SAFE.left, top: SAFE.top - 30 }}><Eyebrow text="store fix · ep. 1" /></div>
    </Scene>
  );
};

export const Smoke: React.FC = () => {
  return (
    <AbsoluteFill>
      <Sequence durationInFrames={f(2.5)} premountFor={30}><Hero /></Sequence>
      <Sequence from={f(2.5)} durationInFrames={f(2.2)} premountFor={30}>
        <Scene>
          <div style={{ position: "absolute", left: SAFE.left, top: SAFE.top }}><Eyebrow text="2 am" /></div>
          <div style={{ position: "absolute", left: 90, top: 330 }}>
            <NotificationStack start={4} every={6} items={[
              { app: "Messages", title: "price?" }, { app: "Messages", title: "price?", text: "again" }, { app: "Messages", title: "size?" },
              { app: "Messages", title: "price??" }, { app: "Messages", title: "ship to Pune?", hot: true }]} />
          </div>
        </Scene>
      </Sequence>
      <Sequence from={f(4.7)} durationInFrames={f(2)} premountFor={30}>
        <Scene paper>
          <div style={{ position: "absolute", left: 90, top: 520, width: 900 }}>
            <WordByWord every={7} size={170} paper words={[{ text: "Answer" }, { text: "it" }, { text: "once", accent: true }, { text: "on the page." }]} />
          </div>
        </Scene>
      </Sequence>
      <Sequence from={f(6.7)} durationInFrames={f(1.8)} premountFor={30}>
        <Scene>
          <div style={{ position: "absolute", left: 90, top: 380 }}><CountUp to={5} dur={12} size={380} /></div>
          <div style={{ position: "absolute", left: 90, top: 760 }}><PillLabels every={7} items={["Price on the page", "Size and weight", "Delivery and COD", "Returns line", "Reply in one tap"]} /></div>
        </Scene>
      </Sequence>
      <Sequence from={f(8.5)} durationInFrames={f(1.5)} premountFor={30}><EndCard /></Sequence>
      <Flash at={f(4.7) - 1} />
    </AbsoluteFill>
  );
};
