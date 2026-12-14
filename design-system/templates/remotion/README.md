# Reflecto Remotion reel kit (installed 2026-12-11, founders' yes)

Reels for Instagram (9:16, 1080 x 1920, 30 fps) and the 4:5 LinkedIn recut. Built on the live site's tokens (`src/tokens.ts`, `../../01_Brand_Style_Guide.md` v1.1) and the reel grammar in `../../02_Reference_Library/analyses/2026-12-11_reel-references.md` (recipes A to H, patterns R1 to R8). Replaces the HTML template for any reel that needs depth, stacks, or beat-synced motion; the HTML template stays for flat type-led pieces.

**Licence:** Remotion is free for individuals and companies of up to 3 people (https://www.remotion.dev/docs/license/pricing.md, read 2026-12-11). Reflecto qualifies today; recheck if the team grows past 3.
**Installed:** `remotion`, `@remotion/cli`, `@remotion/google-fonts` and `@remotion/transitions` 4.0.549, React 19, TypeScript. Fonts (Inter Tight, Geist Mono) load from Google Fonts at render time, so rendering needs a network connection; the first render downloads Remotion's own headless browser.

## Components (`src/components/`)

| Component | Recipe | What it does |
| --- | --- | --- |
| `Scene` (`paper` prop) | all | Dark scene with the 90 px grid, or the cream `paper` scene (one per reel, at the act break) |
| `Eyebrow`, `Marker`, `useBlurIn`, `Flash` | all | `[ BRACKET ]` label, the lime marker, the blur-in reveal, one white flash at the act break |
| `Phone3D` | A | A phone at a 3D tilt with a floor shadow; the children are the screen (540 x 1100) |
| `NotificationStack` | B | Chat or notification cards piling up in depth |
| `WordByWord`, `PillLabels`, `CountUp` | C, D | One word per beat with an optional lime marker word; pills that pop in with a tick, the last filled lime; a lime count-up |
| `ProofStack` | H | Panels stacking in depth like proof slabs |
| `EndCard` | all | 1.5 s end card; `url` only on BOFU or about-us posts |

`src/scenes/Smoke.tsx` is a working example of all of them (not a post).

## Make a reel

1. Script and beat sheet first (the post's `post.md`: time | picture | words | motion | sound). Beat times in seconds go through `f(seconds)` from `tokens.ts`.
2. Copy `src/scenes/Smoke.tsx` to `src/scenes/<id>.tsx`, replace the scenes with the shot list, register it in `src/Root.tsx` with its duration.
3. Check frames before rendering video: `npx remotion still src/index.ts <CompositionId> out/<id>-<frame>.png --frame=<n>`; look at frame 0 (it is the hook and the thumbnail), 0.5 s versus 3 s, and the end card. Safe zone: x 90 to 990, y 250 to 1536, nothing in the right 140 px below y 960 (`tokens.ts` `SAFE`).
4. Studio preview: `npm run dev` (opens `http://localhost:3000`).
5. Render only on the founders' or planner's explicit ask: `npx remotion render src/index.ts <CompositionId> out/<id>.mp4`. Then audio: lay the licensed bed under it with ffmpeg at about -14 LUFS (Instagram), true peak under -1.5 dBTP, one fixed gain, last 2 s faded; trending audio is added by a founder in the app. LinkedIn recut: crop `1080:1350:0:285`. Check with `ffprobe` and a contact sheet; mark every reel "needs a listen".
6. Run `python tools/social-lint/beats.py` on the script (hook under 3 s, no beat over 4 s) and the scorecard in `task-orchestrator:video-craft` (bar 9.0, nothing under 7) with a separate reviewer.

## Rules that do not change

One lime thing per frame; at most 6 words per scene; made-up businesses labelled fictional on screen; no build names, founder names or prices; no other brands' logos; no stock footage. `npm run lint` (eslint and tsc) must pass before a render.

## Sound effects

The owner asked for the SFX Kit (https://github.com/wyzowl/sfx-kit, CC0) on 2026-12-14: use it for reel sound instead of synthesised bleeps. Clone it to a temporary folder, never into the project; `audio/sfx_r7.py` shows how to place sounds by their `sync.at` and copies only the files used into `audio/sfx/`.

