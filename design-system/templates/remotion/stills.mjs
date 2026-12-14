// node stills.mjs <CompositionId> <outPrefix> <frame> [frame...]  : bundle once, render several stills
import path from "path";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
const [id, prefix, ...frames] = process.argv.slice(2);
const serveUrl = await bundle({ entryPoint: path.resolve(process.env.ENTRY || "src/index.ts") });
const composition = await selectComposition({ serveUrl, id });
for (const fr of frames) {
  await renderStill({ serveUrl, composition, frame: Number(fr), output: path.resolve(`${prefix}-${fr}.png`) });
}
console.log("done", frames.length);
