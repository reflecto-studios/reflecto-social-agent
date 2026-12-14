import React from "react";
import { Composition, registerRoot } from "remotion";
import { Parcel, PARCEL_FRAMES } from "../scenes/Parcel";
import { FPS, H, W } from "../tokens";

const Root: React.FC = () => <Composition id="Parcel" component={Parcel} durationInFrames={PARCEL_FRAMES} fps={FPS} width={W} height={H} />;

registerRoot(Root);
