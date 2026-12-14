import React from "react";
import { Composition, registerRoot } from "remotion";
import { Invite17 } from "../scenes/Invite";
import { FPS, H, W } from "../tokens";

const Root: React.FC = () => <Composition id="Invite" component={Invite17} durationInFrames={576} fps={FPS} width={W} height={H} />;

registerRoot(Root);
