# Reflecto design system

Built so the founders never have to explain their design preferences again. Give Claude a text and say "turn this into a carousel" (or a presentation, a poster, a story, a framework slide, a data slide, a CTA, a reel), and that is it.

| Part | File | Tells Claude |
| --- | --- | --- |
| 01. Brand Style Guide | `01_Brand_Style_Guide.md` | What the brand looks like: colours, type, spacing, composition, the three themes, the feeling |
| 02. Reference Library | `02_Reference_Library/` | What good design looks like to the founders: references they love, analysed into rules (`patterns.md`) |
| 03. Reusable Design System | `03_Design_System.md` | How the style is applied per format: recipes, 12 layouts, the spec, landing-page rules |
| Engine | `engine/` | Spec in, on-brand PNGs and PDF out, with a lint check (`python design-system/engine/render.py spec.json`) |
| Templates | `templates/` | Proven sources for bespoke posters and the voiceover trailer |

Worked examples (spec plus output): `engine/examples/carousel-mvp-questions/` (signature carousel), `engine/examples/deck-how-we-work/` (16:9 deck), `engine/examples/wit-rules/` (wit carousel).

Add a reference: drop it in `02_Reference_Library/inbox/` and say "analyse the new references".
