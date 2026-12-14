# W3-L4: 30-second store fix, Ep. 1 (4:5 recut of Instagram reel W3-I1)

STATUS: ready-for-review (2026-12-14): the 4:5 video is rendered at `../W3-I1-store-fix-ep1/store-fix-ep1-4x5-linkedin.mp4`; needs a listen.

Platform(s): LinkedIn · Bucket: MOFU · Lane: standard · Series: 30-second store fix, Ep. 1 · Planned: Thu 17 Dec 11:41
Rides: series (Content_Plan W3-W6), D2C audience shift · Stale after: none · Audio: the reel's own track (set by the Instagram drafter) · Voiceover: none planned (on-screen captions only)
Test tags (`Experiments.md`): T1:standard T2:video
Signals used: none · Sources for every claim: none about us; Raag Tea Co. is fictional

## Narrative strategy (`narrative-strategy`)

Core idea: one made-up product page, five small fixes, then before and after. · Why now: sale season; the teardown (W3-L1) set up the problems. · Primary audience: D2C founders (A, B1) · Reader takeaway: five fixes a product page needs before the sale. · Opening approach: artifact-first (the product page on a phone, moving in frame 0) · Story arc: before, five fixes (banner, price, form, video, shipping, as in I1) land one per beat, before/after wipe, series line. · Proof points: none claimed. · Safe claims: general fixes on a fictional page. · Avoid claims: conversion lifts, load-time numbers, "7 seconds" as a stat about real stores (it is this fictional page). · Required evidence: the rendered W3-I1 reel and its final script; the fixes on screen must match the reel. · Media: 4:5 recut, crop `1080:1350:0:285` (centre of the 1080x1920 frame). · CTA intent: none (MOFU); the series line only.

## Hooks considered (all go to `Hooks.md`)

1. "30-second store fix: Ep. 1" (list-promise, series label, 50.6)
2. "Fix a tea store's product page in 30 seconds." (answer-first, 40.4)
3. "This product page hides the price. Watch it get fixed." (problem-first, 39.2)
4. "Fix 1 of 5: the tea store's festive banner is still up." (step-first, the specific first fix; hookscore 62.6; caption line 1)
Chosen: 1 stays as the video title and first on-screen caption (with the fictional tag); 4 is the caption's first line, because a series label is not a hook and the caption must open on something concrete.

## LinkedIn caption

Fix 1 of 5: the tea store's festive banner is still up.

That is the first of five fixes on a made-up D2C product page, in 30 seconds. Raag Tea Co. is a fictional tea brand. In order: retire the old festive banner, show the price and size in place of DM for price, send the contact form to a person, put the product before the hero video, and show shipping and cash on delivery at the top.

Watch the fixes land one per beat, then the before and after.

30-second store fix, Ep. 1. Ep. 2 is on Instagram on Tuesday 22 Dec.

## Instagram caption

Not used (LinkedIn post; any Instagram twin is made by the Instagram drafter).

## First comment (optional, `pinned-comment`)

None (MOFU, no link).

## Alt text

A 30 second video titled 30-second store fix, Ep. 1. A made-up tea store product page, Raag Tea Co. (fictional), on a phone. Five fixes land one at a time: the old festive banner is replaced, the price and size replace DM for price, the contact form reaches a person, the product shows before the hero video, and shipping and cash on delivery appear at the top. The video ends on a before and after.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `store-fix-ep1-4x5-linkedin.mp4` (to come) | `encode.sh` crop `1080:1350:0:285` from the Instagram W3-I1 9:16 render | NOT YET MADE: needs W3-I1 rendered |

On-screen captions plan (burned in, muted-first). Mirrors the Instagram I1 shot list and its fix order (banner, price, form, video, shipping), on-screen words as written there. Keep all text inside y 320 to 1600 of the 9:16 frame so the crop `1080:1350:0:285` keeps it.

| Time (s) | Caption | Beat |
| --- | --- | --- |
| 0.0 to 1.2 | none (picture; small tag "fictional store") | tilted phone, product page scrolling |
| 1.2 to 3.0 | 5 fixes. 30 seconds. · Ep. 1 (video title: 30-second store fix, Ep. 1) | spinner zooms, claim lands |
| 3.0 to 6.0 | 1/5 Retire the Diwali banner | banner swaps for a current one |
| 6.0 to 9.0 | 2/5 Show price and size | DM for price becomes a price slot (placeholder digits) |
| 9.0 to 12.0 | 3/5 Form reaches a person | arrow re-routes to a person |
| 12.0 to 15.0 | 4/5 Product first, video later | 0:07 timer spins down, button unlocks |
| 15.0 to 18.0 | 5/5 Shipping and COD up top | strip slides in |
| 18.0 to 22.0 | none | flash, before/after wipe, pills tick |
| 22.0 to 24.5 | Same store. Five fixes. | payoff hold |
| 24.5 to 26.0 | Ep. 2 is on Instagram, Tue 22 Dec. | end card (I1 says "Ep. 2 next week."; LinkedIn line is the dated one) |

If the I1 script changes, the planner re-syncs this table and the caption. `beats.py` on the script: not run here; the script is the Instagram agent's.

## Checks

- authenticity-critic: drafter pre-check only (fictional store labelled, no numbers claimed about real stores). Independent critic ran 2026-12-11 and its findings were fixed in this pass; second critic round pending.
- Fixes applied: caption opens on the concrete first fix; "Ep. 1" label kept as video title; "Ep. 2 next Tuesday" replaced by "Ep. 2 is on Instagram on Tuesday 22 Dec."; five fixes now in the I1 order.
- Lint: humanize.py --report, caption.py --truncate 200, hookscore.py re-run on the caption and the new hook.
- Never list (`Facts_Bank.md` F): 0 hits
- STATUS: ready-for-review (2026-12-14): the 4:5 video is rendered at `../W3-I1-store-fix-ep1/store-fix-ep1-4x5-linkedin.mp4`; needs a listen.
- Founder decision:
