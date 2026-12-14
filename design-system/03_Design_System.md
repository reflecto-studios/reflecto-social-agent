# 03. Reusable Design System: how the style is applied (v1.0)

Written 2026-11-25. The founders give Claude a text and say "turn this into a carousel" (or a presentation, a poster, a framework slide, a data slide, a CTA, a landing page, a reel). Claude does not ask about design. It reads this file, picks the format and theme, writes a spec, renders it with `engine/`, checks it, and hands it over. `01_Brand_Style_Guide.md` decides the look; `02_Reference_Library/patterns.md` adds the taste.

## 1. The routine for any "turn this into X"

1. **Read** the text. Find the one idea, the 3 to 7 supporting points, any numbers (only real, sourced ones), and the ask.
2. **Pick the format** from section 2 (the request names it; if not, carousel for Instagram and LinkedIn, deck for "presentation").
3. **Pick the theme:** `signature` by default, `trailer` for launches and announcements, `wit` for funny posts. One theme per piece.
4. **Outline** the slide sequence from the format's recipe (section 3), choosing a layout per slide from section 4. One idea per slide.
5. **Write** the copy to the limits in section 4 (cut, never shrink the font). Check claims against `../Facts_Bank.md` and the voice against `../Voice.md`.
6. **Write the spec** (`spec.json`, section 5) in the output folder and **render**: `python design-system/engine/render.py <spec.json>` (from the agent folder).
7. **Check** the contact sheet and the render's lint report: no overflow, no clipped text, safe areas, one accent per slide, the checklist in `01_Brand_Style_Guide.md` section 10. Fix and re-render.
8. **Hand over:** PNGs (and the PDF for carousels and decks), the spec, and a caption if it is a post.

Output folder: `Weekly/<Monday>/<id>-<slug>/` for posts (with `post.md` from `Weekly/_templates/`), `Drafts/<yyyy-mm-dd>-<slug>/` for everything else.

## 2. Formats

| Format | Canvas | Output | Use for | Default theme |
| --- | --- | --- | --- | --- |
| `carousel` | 1080 x 1350 (4:5) | `slide-01.png`... + `carousel.pdf` (LinkedIn document post) | Instagram and LinkedIn carousels, frameworks, how-tos, lists | signature |
| `square` | 1080 x 1080 | PNGs | A single quote, stat or announcement card | signature |
| `story` | 1080 x 1920 | PNGs | Instagram stories, highlight covers, reel covers | signature or wit |
| `deck` | 1920 x 1080 (16:9) | `slide-01.png`... + `deck.pdf` | Presentations, pitch and proposal decks, workshop slides | signature |
| `poster` | 1080 x 1350 | One PNG | Hero announcements. Bespoke HTML from `templates/posters/` | trailer or wit |
| `reel` | 1080 x 1920, 30 fps | MP4 + 4:5 cut + cover | Launch trailers, explainers, demos. Start from `templates/video/` | trailer |
| `landing` | Web page | HTML section plan | Campaign or offer landing pages. Rules in section 6; built in the website repo by the founders | signature |

## 3. Recipes (slide sequences)

**Carousel (6 to 10 slides).** `cover` (the hook as a promise or a tension) → 4 to 8 body slides (one point each: `statement`, `list`, `steps`, `data`, `bars`, `compare`, `chat`, `notes`, `image`, `browser`, `terminal`, `notify`, `receipt`, `alert`, `quiz`) → `cta` (BOFU) or a closing `statement` (TOFU, MOFU). The cover says what the reader gets; the last slide says what to do or what to remember. Series covers may use `masthead`. Vary the look: no two carousels in a row with the same set of layouts, and each carousel in a template test (C1 to C5) uses the layouts its test assigns.

**Presentation deck (8 to 20 slides).** `cover` → agenda as `list` → per section: a `statement` divider, then 1 to 3 content slides → `data` / `bars` for proof → `steps` for the plan → `cta` for the next step. One message per slide; the title is the message, not a topic ("Drivers confirm on WhatsApp", not "Automation").

**Framework.** A `steps` slide (3 to 5 steps) or a carousel: `cover` → one `statement` per step with a counter → a summary `steps` slide → `cta`.

**Data slide.** One number: `data`. A comparison of 2 to 5 values: `bars`. Always a `source` line; no source, no number.

**CTA.** `cta` layout: the ask in display type, one action pill, the URL in mono. One ask only (Instagram: "DM us"; LinkedIn and decks: reflect-o.studio/contact, or sometimes "Book a call" with calendly.com/reflecto-studios/intro-call, per `../Content_Strategy.md` section 3).

**Story.** One `statement`, `data`, `notes` or `cta` per frame. Highlight covers: the R mark or one word on the theme background.

## 4. Layout catalogue (engine layouts)

Every layout works in every format and theme. Inline marks in any text: `*word*` = lime accent, `_word_` = lime marker highlight (was serif italic until 2026-12-11), `\n` = line break. Limits are per slide; if the copy is longer, split the slide.

| Layout | Fields | Copy limits | Use |
| --- | --- | --- | --- |
| `cover` | `eyebrow`, `title`, `sub`, `swipe` (bool) | title 4 to 9 words, sub up to 16 | First slide, title card |
| `statement` | `eyebrow`, `text`, `sub` | text up to 14 words | One big idea, a section divider, a closing line |
| `list` | `eyebrow`, `title`, `items` (3 to 6), `numbered` | title up to 8 words, items up to 9 words each | Rules, checklists, agendas |
| `steps` | `eyebrow`, `title`, `steps` [{`title`, `text`}] (3 to 5) | step title up to 4 words, text up to 14 | Frameworks, process, timelines |
| `data` | `eyebrow`, `value`, `label`, `note`, `source` | value up to 6 characters, label up to 10 words | One big number |
| `bars` | `eyebrow`, `title`, `bars` [{`label`, `value`, `display`}] (2 to 5), `source` | labels up to 4 words | Comparisons |
| `compare` | `eyebrow`, `title`, `left` / `right` {`label`, `items`}, `tone` (`flags` for red/green) | 2 to 4 items a side, up to 8 words each | Before and after, red flag and green flag, us and the usual way |
| `quote` | `text`, `by` | up to 30 words | Real quotes only, with a real name or role and consent |
| `chat` | `eyebrow`, `title`, `messages` [{`from`: ai, you, them, us; `name`; `text`}] (2 to 6) | up to 14 words a message | Demos, pov, skits (placeholder data only) |
| `notes` | `title`, `sub`, `items` (3 to 6) | items up to 7 words | Notes-app checklists (`wit` look, works in all themes) |
| `image` | `eyebrow`, `title`, `src`, `caption` | title up to 8 words | Real screenshots from `Assets/`; `src` is relative to the spec (from a post folder: `../../../Assets/<file>`) |
| `cta` | `eyebrow`, `title`, `action`, `url`, `sub` | title up to 8 words, action up to 4 | The ask |
| `browser` | `eyebrow`, `title`, `url`, `src`, `callouts` [{`x`, `y` (% of the window), `text`, `hi`}] (1 to 4) | title up to 8 words, callout text up to 9 words | Teardowns and proof: a real screenshot in a plain browser frame, numbered callouts with a key. `hi` makes one callout lime |
| `terminal` | `eyebrow`, `title`, `window`, `lines` (up to 9), `cursor`, `sub` | lines up to 32 characters | AI agent and tooling explainers. Line prefixes: `$ ` command, `+ ` ok (green), `! ` error (red), `> ` the lime line; plain = output. Use `"cursor": false` when a `> ` line is the accent |
| `notify` | `eyebrow`, `title`, `items` [{`app`, `icon` (1 to 2 letters), `time`, `title`, `text`}] (1 to 5), `highlight` | text up to 9 words | A phone notification stack, newest first (lime edge). Generic app names only, no other brands' logos. Grow the stack across slides for continuity |
| `receipt` | `eyebrow`, `title`, `shop`, `meta`, `items` [{`label`, `value`}] (2 to 6), `total` {`label`, `value`}, `footnote`, `barcode` | labels up to 5 words | Costs, time lost, what something really takes. The lime total is the accent. Example numbers must say so in `meta` or `footnote` |
| `alert` | `eyebrow`, `icon` (`warn`, `error`, `info`), `title`, `text`, `buttons` (2), `sub` | title up to 8 words, text up to 18 | Myths, mistakes, rule changes. The last button is the lime one; keep the title unmarked |
| `quiz` | `eyebrow`, `question`, `options` (2 to 4), `answer` (0-based, set it on the reveal slide), `explain`, `hint` | question up to 10 words, options up to 6 | A question slide, then the same slide with `answer` set as the reveal. The right option is the accent |
| `door` | `name`, `build`, `worry`, `answer`, optional `eyebrow` | one audience per slide, each row up to 22 words | The site's three doors (founders and startups, D2C brands, businesses); best on a `paper` slide |
| `limit` | `kind`, `name`, `never`, optional `year`, `sub`, `eyebrow` | `never` up to 14 words; `name` a type of work, never a build name | The site's "Will never:" card; shows a limit we wrote first |
| `masthead` | `issue`, `date`, `masthead`, `title`, `lines` (up to 3), `size` | masthead up to 14 characters, title 4 to 9 words, lines up to 7 words | Magazine cover for a series (`issue` = series and episode). The masthead is sized to fill the width |

Every slide gets the footer (mark, "Reflecto Studios", counter) unless `"footer": false` on the spec. Covers of carousels show a swipe cue.

**Rail (any layout, 2026-12-05).** Add `"rail": ["Step", "Step", ...]` (2 to 5 labels, up to 10 characters) to the spec and `"at": <0-based step>` to each slide that should show it. The track runs edge to edge across the top, so it reads as continuous across the swipe; slides without `at` have no rail. It uses ink, not lime.

**Lime lint.** On `signature` and `trailer` the lint counts the lime parts of the wave-1 layouts (a `hi` callout, the newest notification, the receipt total, the primary button, the right quiz answer, a `> ` line, the cursor) together with `*accents*`: one per slide. It also flags fitted or one-line text that runs past its box.

Samples of every layout, in both themes: `engine/examples/wave1-signature/` and `engine/examples/wave1-wit/` (placeholder shop and example numbers). Why they exist and how they are tested: `02_Reference_Library/analyses/2026-12-05_carousel-templates.md`.

## 5. Spec format

```json
{
  "format": "carousel",
  "theme": "signature",
  "name": "mvp-questions",
  "slides": [
    {"layout": "cover", "eyebrow": "Before you hire a studio", "title": "6 questions to ask before an *MVP*", "sub": "Save this for your next call."},
    {"layout": "list", "eyebrow": "The questions", "title": "Ask these _first_", "items": ["Is the scope written down?", "Who builds it?"]},
    {"layout": "cta", "title": "Have an MVP in mind?", "action": "Start a project", "url": "reflect-o.studio/contact"}
  ]
}
```

`render.py` writes next to the spec: `slide-01.png`..., `carousel.pdf` or `deck.pdf`, `contact-sheet.png`, and prints a lint report (overflow, text under 24 px, more than one accent).

## 6. Landing pages (rules, not engine)

The founders build pages in the website repo, which has its own design and positioning docs; Claude never opens that repo. When asked for a landing page, Claude writes only a section plan from `../Facts_Bank.md` and this template (the offer page template: eyebrow, H1 with benefit and keyword, the problem in the buyer's words, who it is for and not a fit, what you get, how it runs, related work, what happens next, FAQ). Hero: one headline (up to 10 words), one supporting line (up to 25 words), one primary CTA ("Start a project"), proof directly under the hero. One accent per section. Social rules (no founder names, no builds) do not apply to the website, which credits both.

## 7. Posters and videos (bespoke, from templates)

- `templates/posters/trailer-poster.src.html`: the movie poster (rays, mark, title, billing block). Change the copy, keep the structure.
- `templates/posters/notes-poster.src.html`: the wit notes-app poster on lime.
- `templates/video/`: the voiceover trailer (`trailer.src.html` timed by constants, `score_vo.py` music with ducking, `vo_script.json` + `vo.py` for the natural voice, `encode.sh`). Steps in `templates/README.md`: voice lines with `python vo.py`, timings, frames, mix, `bash encode.sh` for the 9:16 and the 4:5 cut. See `Weekly/2026-11-23/W0-launch/post.md` for a worked example.
- Inject the mark where a template says `<!--MARK_BIG-->` (see the `build.py` pattern in the launch folders).

## 8. Changing the system

When the founders correct a design ("too busy", "bigger title", "less lime"), fix the piece, then write the lesson down: a rule in `02_Reference_Library/patterns.md` (taste), or a change here or in `01` (system). Date every change.
