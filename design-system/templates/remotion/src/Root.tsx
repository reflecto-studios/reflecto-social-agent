import React from "react";
import { Composition, Still } from "remotion";
import { FPS, H, W, f } from "./tokens";
import { Smoke } from "./scenes/Smoke";
import { W3I1, W3I1Cover } from "./scenes/W3I1";
import { Pinku17 } from "./scenes/Pinku";
import pinkuT from "./scenes/pinku.timing.json";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Smoke" component={Smoke} durationInFrames={f(10)} fps={FPS} width={W} height={H} />
    <Composition id="W3I1" component={W3I1} durationInFrames={f(26)} fps={FPS} width={W} height={H} />
    <Still id="W3I1Cover" component={W3I1Cover} width={W} height={H} />
    <Composition id="Pinku" component={Pinku17} durationInFrames={f(pinkuT.total)} fps={FPS} width={W} height={H} />
  </>
);
