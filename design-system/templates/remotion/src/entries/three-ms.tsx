import React from "react";
import { Composition, registerRoot } from "remotion";
import { ThreeMs } from "../scenes/ThreeMs";
import { FPS, H, W } from "../tokens";

const Root: React.FC = () => <Composition id="ThreeMs" component={ThreeMs} durationInFrames={570} fps={FPS} width={W} height={H} />;

registerRoot(Root);
