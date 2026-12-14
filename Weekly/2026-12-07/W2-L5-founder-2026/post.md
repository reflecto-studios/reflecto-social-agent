# W2-L5 (hot slot fallback): A founder's 2026, one clip a month

Platform(s): LinkedIn · Bucket: TOFU · Lane: wit · Series: none · Planned: Fri 11 Dec 11:06 (hot slot; a Trend check on Wed 9 Dec may replace it)
Rides: "I feel like I haven't done much this year" recap (`00_Research.md` 8 #12), peak · Stale after: 15 Dec · Audio: our own score baked in · Voiceover: none
Test tags (`Experiments.md`): T1:wit T2:video T3:on
Signals used: none · Sources for every claim: none needed (a made-up founder's year, labelled pov)

## Narrative strategy (`narrative-strategy`)

Core idea: a founder's year feels like nothing happened, until you count the one thing that shipped. · Why now: the month-by-month recap is at peak this week. · Follow reason: founder humour with a kind landing. · Bucket: TOFU · Primary audience: founders (A) · Reader takeaway: shipping one thing customers use is a good year. · Opening approach: pov · Story arc: twelve one-line months, the trend line, the turn. · Proof points: none. · Safe claims: none. · Avoid claims: anything that reads as our own story (it is a pov, not us). · Required evidence: none. · Media: reel template, 15 s, 12 cards at about 1 s each, 4:5 cut, `wit`. · Platforms: LinkedIn (the owner version is W2-I7). · CTA intent: none (TOFU)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "pov: a founder's 2026, one clip a month."
2. On screen: "January: this is our year."
3. Caption line 1: "Every founder's 2026, in twelve lines."
Chosen: 1 for the video, 3 for the caption.

## Video plan (one card a month, each card moves in)

Frame 0: a laptop calendar view, the January tile already flipping in, on-screen hook "pov: a founder's 2026, one clip a month." · Jan: This is our year. · Feb: Building the MVP. · Mar: Still building the MVP. · Apr: Adding one small feature. · May: Rebuilding the small feature. · Jun: Pitch deck v14 (final). · Jul: Pitch deck v15 (final final). · Aug: Our first users! · Sep: Pivot. · Oct: Pivot back. · Nov: Shipped the thing. · Dec: "I feel like I haven't done much this year." · End card: You shipped the thing. That's a good year.

## LinkedIn caption

Every founder's 2026, in twelve lines.

The MVP, the small feature that wasn't small, two final pitch decks, a pivot and a pivot back.

And still, in December, the same thought: I feel like I haven't done much this year.

If one thing you built is in customers' hands, that's a good year. Plenty of ideas never get that far. Write down what shipped before you plan 2027, because the list is usually longer than it feels.

Which month was yours?

## Alt text

A short video of twelve cards, one per month of a founder's year: building the MVP, a small feature rebuilt, pitch deck versions, first users, a pivot and a pivot back, shipping. December says "I feel like I haven't done much this year". It ends: you shipped the thing, that's a good year.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `founder-2026-4x5-linkedin.mp4` | 1080 x 1350, 30 fps, 17.5 s, 12.0 MB; crop `1080:1350:0:285` of the 9:16; `work/` from `templates/video/` (`wit`) | LinkedIn video. No voiceover; our own generated score baked in (`work/score_vo.py`, a whoosh and bell on every calendar flip), -16.4 LUFS. Frame 0: laptop calendar, January tile flipping in, hook landing. Each month's line holds at reading pace and stays in its tile; DEC holds the trend line 2.8 s; end card lifts the November tile with a check. |
| `founder-2026-9x16.mp4` | 1080 x 1920, 30 fps, 17.5 s, 11.9 MB | Same cut, spare 9:16 (all text inside y 300 to 1530) |
| `founder-2026-cover.jpg` | 1080 x 1920 | Spare cover (August, with the hook) |

## Checks

- authenticity-critic: FIX -> fixed. Issues: unsupported_claim | "Most ideas never get that far." | a share with no source. Bounded fix: "Plenty of ideas never get that far."
- Critic.md (final round):

```
Bucket: TOFU (BOFU: no)  (CTA rule met: yes)  Trend: "I feel like I haven't done much this year" recap, peak, stale 15 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 7 | Share and follow pull 8 | Ending 9 | Average 8.0 -> PASS
Hard fails: none
Fix (round 1): frame 0 was a text card moving in (check 11: no still card or abstract background) -> a laptop calendar with the January tile flipping in; caption line 1 (23 words) -> "Every founder's 2026, in twelve lines." (the first line must be under 12); "Pitch deck v14 / v15 (final)" -> "v14 (final) / v15 (final final)" so the caption's "two final pitch decks" matches the screen
One change that would add the most: one more line only a builder would write (for example "Oct: Pivot back. Same login screen.") to lift Specificity past shared meme territory.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: frame 0 set on a laptop calendar; caption first line split to 6 words; pitch-deck cards made to match "two final pitch decks"; "Most ideas" -> "Plenty of ideas".
- Founder decision:
