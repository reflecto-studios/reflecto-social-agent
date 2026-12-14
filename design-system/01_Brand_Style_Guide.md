# 01. Brand Style Guide: what Reflecto Studios looks like (v1.0)

Written 2026-11-25. This is the foundation every visual follows: posts, carousels, decks, posters, covers, videos and landing pages. `03_Design_System.md` turns these rules into layouts; `engine/` turns the layouts into files. Source of truth for the tokens: the live site, read in the browser (the agent never opens the code repo). **v1.1, 2026-12-11:** retheme to the repositioned site: Inter Tight, warm ink `#f4efe8`, `#0b0b0b` base, the cream `paper` theme, bracket eyebrows, lime marker highlight. If the site changes again, re-read it live and update this file first.

## 1. The feeling

Precise, calm, sure of itself, with one flash of energy. A builder's studio, not an agency deck. The look says "we write the rules first": clean structure, honest content, one sharp accent.

Five words: **precise · confident · warm · direct · alive**.

Never: corporate stock, gradients for decoration, robots and glowing brains for "AI", clip-art icons, busy collages, glassmorphism, more than one accent colour.

## 2. Three looks (themes), one brand

| Theme | When | Background | Feel | Approved example |
| --- | --- | --- | --- | --- |
| `signature` (default) | Explainers, carousels, decks, offers, proof | Near-black `#0b0b0b` with a faint 90 px grid | Calm, precise, editorial | `design-system/approved-examples/signature-launch-card.png` |
| `trailer` | Launches, big announcements, hero moments | Black with lime light rays, film grain, letterbox | Cinematic, bold, condensed caps | `design-system/approved-examples/trailer-poster.png`, the voiceover trailer (founders' favourite, 2026-11-25) |
| `paper` (new 2026-12-11) | An act break inside a `signature` carousel or reel; short statements, audience doors, one proof | Cream `#f4efe8` (the site's paper sections), ink text, lime only as a marker behind one phrase | Editorial, calm, the site's own contrast | `engine/examples/site-doors/` |
| `wit` | Funny posts from `Ideas_Wit_and_Emotion.md`, memes, notes-app, pov | Lime `#d7ff3a` with a dot pattern, dark cards, white stickers | Playful, internet-native, lowercase | `design-system/approved-examples/wit-notes-poster.png` |

Pick one theme per piece. The only mix allowed is `signature` and `paper` slides in one carousel or reel (set `"theme": "paper"` on a slide), as the site alternates dark and cream sections. Never mix `wit` or `trailer` with another theme.

## 3. Colour

| Token | Hex | Role |
| --- | --- | --- |
| `bg` | `#0b0b0b` | Page background (signature, trailer) |
| `surface` | `#151515` | Cards, panels |
| `surface-2` | `#1d1d1d` | Raised cards, chat bubbles |
| `line` | `#262624` | Hairlines, grid |
| `line-strong` | `#383733` | Card borders, dividers |
| `ink` | `#f4efe8` | Main text on dark |
| `muted` | `#a8a39b` | Secondary text, labels |
| `accent` (signal lime) | `#d7ff3a` | The one accent: the key word, the number, the check, the CTA |
| `on-accent` | `#0a0b0c` | Text on lime (never white on lime) |
| `allow` | `#34d399` | Only for a real "allowed / confirmed" state |
| `hold` | `#fbbf24` | Only for a real "waiting" state |
| `deny` | `#f87171` | Only for a real "blocked / wrong" state (and parody bad-AI) |

Ratio on dark themes: about 70% background, 25% ink and muted, at most 5% lime. Lime marks one thing per frame: a word, a number, a button, a check. If two things are lime, one of them is wrong.

On `wit`, lime becomes the background, ink `#0a0b0c` is the text, and dark cards (`#1c1c1e`) carry the content.

## 4. Typography

| Role | Font | Weight and settings | Use |
| --- | --- | --- | --- |
| Display | **Inter Tight** (the live site's font) | 600 to 800, tracking -0.03em to -0.035em, line height 0.92 to 1.02 | Headlines, big numbers, slide titles. `trailer`: 800, uppercase |
| Body | Inter Tight | 400 to 600, line height 1.25 to 1.4 | Paragraphs, list items, UI text |
| Mono | Geist Mono | 400 to 500, tracking 0.08em to 0.14em, uppercase, **in brackets as eyebrows: `[ PICK YOUR DOOR ]`** | Eyebrows, labels, counters, URLs, data, sources |
| Accent word | Lime marker highlight (retired: Instrument Serif italic, 2026-12-11) | the same weight as the line | One word or phrase per frame at most, `_word_` in the engine: a lime block behind ink text, as on the site's intro |

Type scale (px on a 1080 px wide or 1080 px tall canvas, same numbers for carousels and decks):

| Step | Size | Use |
| --- | --- | --- |
| Hero | 140 to 190 | One word or a very short title (cover, trailer slam) |
| Display | 96 to 120 | Slide titles, statements |
| H2 | 64 to 76 | Section titles, card titles |
| Lead | 40 to 48 | Sub-titles, list items on carousels |
| Body | 32 to 36 | Body text, chat, steps |
| Small | 26 to 28 | Captions, notes, footers |
| Label | 24 to 26 mono | Eyebrows, counters, sources |

Minimum text size on any social visual: 24 px. Anything smaller is unreadable on a phone.

Lowercase is for `wit` only. `signature` uses sentence case. `trailer` uses uppercase for display lines only.

## 5. Spacing, grid and safe areas

- Base unit 8 px. Spacing steps: 8, 16, 24, 32, 48, 64, 88, 120.
- Margins: 88 px on carousels and squares, 120 px on decks (1920 x 1080), 90 px on stories and reels.
- Carousel grid: 6 columns inside the 88 px margins, 24 px gutters. Deck grid: 12 columns inside 120 px margins.
- Reels, stories and the 4:5 cut of a video: the safe-area numbers live in `../Platforms.md` (Reel and story row).
- Instagram's profile grid shows 4:5 posts as 3:4 tiles, trimming about 34 px from each side: the 88 px margins already keep text clear of it.
- Leave at least 35% of every frame empty. Space is part of the brand.

## 6. Composition

1. **One idea per frame.** If a slide needs two headlines, it is two slides.
2. **Three levels of hierarchy, no more:** label (mono, muted), the line (display), support (body or muted). The eye should land on the line first.
3. **Left-aligned by default.** Centre only covers, statements, title cards and CTAs.
4. **Anchor to the grid.** Everything starts at the margin; nothing floats in the middle by accident.
5. **Asymmetry over symmetry.** A big headline and empty space beats a balanced block of text.
6. **Real things over illustrations.** Screens, chat bubbles, sheets, numbers, the R mark. No stock photos, no 3D blobs.
7. **Every frame should be postable on its own.** A screenshot of slide 4 should still make sense.

## 7. Brand elements

- **R mark:** path data in `engine/mark.svg` (from the website's `logo-paths.ts`, dark values: lime with echoes at 0.4 and 0.7). Small in the footer of every slide (28 to 40 px), large on title cards and end cards. Never stretched, recoloured or drawn over a photo.
- **Wordmark:** "Reflecto Studios" set in Inter Tight 600. Lowercase "reflecto studios" only in the `wit` theme.
- **Footer:** mark + name on the left, page counter (mono, `02/07`) on the right. The URL `reflect-o.studio` (mono) appears on the cover or the last slide, not on every slide.
- **Pills:** fully rounded, mono or Inter Tight, lime with dark text for the one key label, dark with a border for the rest.
- **Stickers (`wit` only):** white or lime, 3 px dark border, a hard 10 px drop shadow, rotated -7 to +7 degrees.
- **Cards:** `surface` with a 1 to 2 px `line-strong` border, radius 28 to 36 px.
- **Status pills:** `allow` / `hold` / `deny` colours at 14% background, only for real states.

## 8. Imagery

- Real screenshots of real work, blurred or replaced where any client or personal data shows (placeholder records only, like "Trip 0412").
- No named builds or client logos on social media (`Facts_Bank.md` section F).
- Emoji on visuals: only in the `wit` theme, as stickers that do a job in the joke. Emoji in captions: `../Voice.md`.

## 9. Motion (videos and animated posts)

- `signature`: calm rises and fades, 0.4 to 0.6 s, ease-out (cubic or expo).
- `trailer`: zoom punches, whip pans, RGB split, shockwaves and a letterbox iris, every cut on the beat (120 BPM). Founders' notes: the trailer is the preferred launch style; the first cut was too fast and too loud, so hold every line long enough to read and keep the mix near -16 LUFS.
- `wit`: springy pops (back-out ease), soft swipes, stickers that wobble.
- Text a viewer must read stays still and fully visible for at least 0.3 s per word.
- Voiceover: a natural male voice (`en-US-AndrewNeural`) is the default (founders, 2026-11-25). Music ducks under the voice.

## 10. Quick checklist (every visual)

- [ ] One theme, one idea per frame, one lime accent per frame.
- [ ] Brand fonts loaded (Inter Tight, Geist Mono); nothing under 24 px.
- [ ] Margins and safe areas respected; nothing clipped.
- [ ] Mark and footer present; URL on the cover or the last slide.
- [ ] Nothing from `../Facts_Bank.md` section F; no invented numbers.
- [ ] At least 35% empty space.
