# Carousel templates: what to add and how to test it (2026-12-05)

Founder note (5 Dec): every Reflecto carousel uses the same template; explore the many good carousel ideas online and experiment properly. Status (5 Dec, later): founders said "build wave 1". Seven layouts and the rail are in the engine (`03_Design_System.md` section 4), with samples in `engine/examples/wave1-signature/` and `wave1-wit/`. Panorama slicing (a drawing that crosses the seams) moved to wave 2: it needs a separate render path, and the rail already gives continuity across slides.

## 1. Why ours all look the same

Every slide we have shipped (W0 launch, W1 reads-by-default, W2-L2, W2-I2, W2-L6) is one composition: a headline block top-left, an optional sub line, the footer with mark and counter. The only variation is the theme (dark `signature` or lime `wit`). Three things never change:

- **No framing device.** The text sits on the background, never inside an object the reader recognises (a window, a receipt, a phone notification).
- **One type scale.** The display headline does all the work. There are no giant numerals, no dense mono, no small annotated detail that rewards a pause.
- **No continuity.** Each slide stands alone; nothing pulls the reader from slide 3 to slide 4 except the counter.

The research agrees on what moves carousels: swiping itself (Instagram re-serves skipped carousels from slide 2), 7 to 12 slides, a cover plus a second hook on slide 2, and content worth saving or sending (Buffer 2026, 45M posts; Mosseri on sends; Socialinsider 2026 for LinkedIn documents at 8 to 12 slides). **No public study compares template styles against each other**; every "template X wins" claim is a vendor's. So we treat each template as a hypothesis and test it on our own page.

## 2. The shortlist: 8 new layouts, wave 1

Chosen for fit with what we post (news explainers for founders, owner-life wit, proof of our work, how-tos), easy to render in HTML with our tokens, no stock photos, no AI images, no other brands' logos. Each changes at least two of the three axes above.

| # | Layout (engine name) | What it looks like | Framing / scale / continuity | Best for | Lane |
| --- | --- | --- | --- | --- | --- |
| 1 | `browser` | A plain browser bar with our URL or a generic one, a real screenshot from `Assets/` inside, numbered lime callouts with a key | window / small annotated detail / none | Proof posts, website teardowns, "what we built" | signature |
| 2 | `terminal` | Dark window with three dots, mono prompt and output, the lime cursor as the one accent | window / dense mono / output types on across slides | AI agent explainers, "how it reads by default", model news | signature |
| 3 | `notify` | A stack of phone notification banners ("New order", "Is this available?", "Payment received"), growing slide by slide | device UI / mixed / the stack grows | Owner wit, automation results, before/after of an inbox | wit or signature |
| 4 | `receipt` | Narrow mono paper strip, line items, dotted rules, a TOTAL line in lime | paper / dense mono / the bill runs on | What an MVP really costs, hours saved, "the real price of 'DM for price'" | both |
| 5 | `alert` | An OS-style dialog: title, one line, two buttons ("Ignore" / "Fix it") | dialog / medium / the next slide is the "Fix it" | Myths, common mistakes, rule changes (the AI-label post would have fit) | signature |
| 6 | `quiz` | A question with A/B/C options; the next slide stamps the answer | card / large / reveal on the next slide | Myth vs fact, "which of these needs an app?" | both |
| 7 | `masthead` (cover only) | Magazine-style cover: a huge masthead, issue number for the series, three cover lines | none / giant type / issue numbering across the series | Series covers: "This week in AI, for founders", "AI news for shop owners" | signature |
| 8 | `rail` (option on any layout) | A timeline track that runs across every slide's top edge and lights the current step; with `panorama` the drawing crosses the seams | none / any / continuous across slides | How-tos, build logs, "MVP in 14 days" | both |

Wave 2 if wave 1 earns it: `checklist` (boxes tick across slides, score at the end), `tierlist`, `playlist` (a generic music-player tracklist, no Spotify marks), `ticket` (before → after as a boarding pass), `sticky` (sticky-note wall).

Rules that stay: brand tokens only (`01_Brand_Style_Guide.md`), one lime thing per slide, one theme per carousel, safe areas, lint 0, the footer, real screenshots only, placeholder data on screen (never client data).

## 3. The experiments (each 3 pairs before any verdict)

Controls for every pair: the same kind of topic, the same cover hook text, 8 to 10 slides, a similar caption length and the same ask (none on TOFU and MOFU), similar slot (11:00 to 11:59), and alternate which version goes first. Normalise everything by reach. Tag in `Post_Log.csv` column `test` as `C<n>:<variant>` next to the month-1 tags, and log in `Experiments.md`.

| Test | A | B | Main metric | Second |
| --- | --- | --- | --- | --- |
| C1 Frame vs plain (proof) | `browser` teardown of our own work | current `statement` / `list` slides | saves per reach | profile visits |
| C2 Metaphor vs list (cost, myth) | `receipt` or `alert` | current `list` / `compare` | sends per reach | follows per reach |
| C3 Interactive vs declarative | `quiz` with the answer on the next slide | `compare` myth/fact | comments per reach | sends |
| C4 Continuity (how-to) | `rail` or panorama across slides | discrete slides with the counter | LinkedIn document page depth; Instagram average slides viewed where shown | re-serve reach |
| C5 Cover only | `masthead` cover, slides 2 to N unchanged | current `cover` | non-follower reach | profile visits per reach |

Capacity: we make 1 Instagram carousel and 2 LinkedIn documents a week (`Content_Strategy.md` section 5), so about 3 carousel posts a week. C1 to C3 fit W3 and W4; C4 and C5 run in January. Each pair compares two different posts of the same kind (we never post the same post twice), so read results as hints until at least 3 pairs agree.

## 4. What building wave 1 takes

- 8 new entries in the layout map in `engine/template.html` plus their CSS, with the copy limits added to `03_Design_System.md` section 4 and the lint rules kept.
- A `rail` and `panorama` option in `engine/render.py` (render one wide canvas, slice it).
- One sample spec per layout rendered to `approved-examples/` for the founders to look at before any goes into a post.
- Then the W3 plan uses at least two new layouts, assigned to C1 to C3.

Sources (from the research pass, 5 Dec 2026): Buffer format data (19 Mar 2026) and reach analysis; Buffer and Social Media Today on Mosseri's signals; Socialinsider Instagram carousel study and LinkedIn carousel guide (31 Aug 2026); AuthoredUp LinkedIn format multipliers; Ordinal on LinkedIn carousels vs text. Vendor claims (faces on covers, panorama dwell, last-slide CTA lifts) are marked weak and not used.
