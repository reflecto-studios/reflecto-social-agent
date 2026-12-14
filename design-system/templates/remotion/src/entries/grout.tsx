import React from "react";
import { Composition, registerRoot } from "remotion";
import { Grout, GROUT_FRAMES } from "../scenes/Grout";
import { FPS, H, W } from "../tokens";

const Root: React.FC = () => <Composition id="Grout" component={Grout} durationInFrames={GROUT_FRAMES} fps={FPS} width={W} height={H} />;

registerRoot(Root);
