// Reflecto tokens, read from the live site on 2026-12-11 (design-system/01_Brand_Style_Guide.md v1.1).
import { loadFont as loadInter } from "@remotion/google-fonts/InterTight";
import { loadFont as loadMono } from "@remotion/google-fonts/GeistMono";

export const { fontFamily: SANS } = loadInter("normal", { weights: ["400", "500", "600", "700", "800"], subsets: ["latin"] });
export const { fontFamily: MONO } = loadMono("normal", { weights: ["400", "500"], subsets: ["latin"] });

export const C = {
  bg: "#0b0b0b", surface: "#151515", surface2: "#1d1d1d", line: "#262624", line2: "#383733",
  ink: "#f4efe8", muted: "#a8a39b",
  paper: "#f4efe8", paperInk: "#0b0b0b", paperMuted: "#6b6a66", paperLine: "#dcd6cc",
  accent: "#d7ff3a", onAccent: "#0a0b0c",
  allow: "#34d399", hold: "#fbbf24", deny: "#f87171",
};

// Reels are 1080x1920 at 30 fps. Safe zone (Platforms.md): text between y 250 and 1536, nothing in the right 140 px below y 960.
export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const SAFE = { top: 250, bottom: 1536, left: 90, right: 990 };

/** seconds -> frames at 30 fps, for beat sheets */
export const f = (seconds: number) => Math.round(seconds * FPS);
