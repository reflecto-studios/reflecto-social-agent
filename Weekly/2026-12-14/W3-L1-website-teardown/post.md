# W3-L1: Website teardown: 5 things that stop a visitor ordering (fictional Raag Tea Co.)

Platform(s): LinkedIn · Bucket: TOFU · Lane: wit · Series: none · Planned: Mon 14 Dec 11:20
Rides: evergreen format, D2C audience shift (`00_Research.md` header; W3 plan row L1) · Stale after: none · Audio: none (document) · Voiceover: none
Test tags (`Experiments.md`): T1:wit T2:carousel
Signals used: none · Sources for every claim: none needed about us; the store is fictional and labelled so on slides 1 and 2. Raag Tea Co. five-mistake set is used only here and in W3-L4

## Narrative strategy (`narrative-strategy`)

Core idea: five small, fixable mistakes on one made-up tea store each ask the buyer to do extra work. · Why now: year-end sale season, D2C owners on the audience list. · Follow reason: a teardown the reader can apply to their own page. · Primary audience: D2C founders (A, B1) · Reader takeaway: open your own product page on a phone and count how many of the five are there. · Opening approach: number-first teardown · Story arc: cover, slide-2 hook, five mistakes (one per slide, five different layouts), the reader's own check on a paper slide. · Proof points: none claimed; the example is fictional. · Safe claims: general observations, no stats. · Avoid claims: percentages, "most stores", any conversion number. · Required evidence: none. · Media: carousel 8 slides, `signature`, last slide `paper`. · Platforms: LinkedIn (the Instagram twin is a Reel by the Instagram drafter). · CTA intent: none (TOFU). Memory notes: mistakes avoid W1-L1 (contact form, footer year, phone, book button, load time) and W2-I5 (Diwali banner).

## Hooks considered (all go to `Hooks.md`)

1. "5 things on a website that stop a visitor ordering" (number-first, hookscore 59.6)
2. "Good tea. Five mistakes between the visitor and the order." (contrarian, 62.6; used as slide 2)
3. "Your visitor was ready to buy. The page said DM for price." (moment-first, 35.4)
Chosen: 1 as the cover and caption topic line, 2 as the slide-2 hook, because the cover names topic and reader in plain words and slide 2 pays it off.

## LinkedIn caption

Website teardown for D2C founders: five things that stop a visitor ordering, on a made-up store.

Raag Tea Co. is fictional, and it sells good tea. Its website hides that behind five small mistakes. A banner says sale ends tonight, and has said so since October, which makes it the longest night in retail. The price says DM for price. A sold-out tin still has an Add to cart button, so the buyer learns the truth after typing the whole address. A seven-second hero video plays before anything can be clicked. And there is no shipping or cash-on-delivery info above the fold.

None of them needs a redesign. Each one asks a buyer to do extra work, and some buyers will not.

Open your own product page on a phone and count how many of the five you can find.

## Instagram caption

Not used (LinkedIn post; any Instagram twin is made by the Instagram drafter).

## First comment (optional, `pinned-comment`)

None (TOFU, no link).

## Alt text

Eight slides on a tea store called Raag Tea Co., labelled fictional. Slide 1: five things that stop a visitor ordering. Slides 3 to 7 show five mistakes: a sale ends tonight banner that has been up since October, DM for price in place of a price, a sold-out tin with a working Add to cart button, a made-up seven-second hero video, and no shipping or cash-on-delivery info above the fold. Slide 8 asks the reader to open their own product page on a phone and count the five.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` to `slide-08.png`, `carousel.pdf`, `contact-sheet.png` | `spec.json` (engine, carousel 1080x1350, `signature`, slide 8 `paper`) | lint: 0 issues. Document title: "5 things that stop a visitor ordering (fictional teardown)" |

## Checks

- authenticity-critic: drafter pre-check only (no invented numbers, quotes or clients; every made-up item labelled fictional or "made up" on slides). Independent critic ran 2026-12-11 and its findings were fixed in this pass; second critic round pending.
- Fixes applied: fifth mistake replaced (contact form echoed W1-L1; now sold-out tin with a working Add to cart); stale-banner angle changed from Diwali to a "sale ends tonight" banner (no echo of W2-I5); one dry joke added (caption "the longest night in retail", slide 3 "Sale ends tonight. (It has said that since October.)"); the 7 s slide now reads "Raag Tea Co.'s hero video ... (made up)". L1's five differ from W3-L4's (L4 mirrors the Instagram I1 script, in I1's order); the Raag Tea Co. frame is used only in L1 and L4.
- Lint: humanize.py --report and caption.py --truncate 200 re-run on the new caption (see final report); render lint 0 issues. Chosen hooks unchanged.
- Never list (`Facts_Bank.md` F): 0 hits (captions, slides, alt text, file names)
- Founder decision:
