import React from "react";
import { Composition, registerRoot } from "remotion";
import { Charger, CHARGER_FRAMES } from "../scenes/Charger";
import { FPS, H, W } from "../tokens";

const Root: React.FC = () => <Composition id="Charger" component={Charger} durationInFrames={CHARGER_FRAMES} fps={FPS} width={W} height={H} />;

registerRoot(Root);
