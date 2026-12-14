import React from "react";
import { Composition, registerRoot } from "remotion";
import { R7 } from "../scenes/R7";

const Root: React.FC = () => <Composition id="R7" component={R7} durationInFrames={744} fps={30} width={1080} height={1920} />;
registerRoot(Root);
