# W2-L3: 5 stages of a founder's first demo day

Platform(s): LinkedIn · Bucket: TOFU · Lane: wit · Series: none · Planned: Wed 9 Dec 11:05
Rides: 5 Stages of Being (`00_Research.md` 8 #10), rising · Stale after: 13 Dec · Audio: our own score baked in · Voiceover: none
Test tags (`Experiments.md`): T1:wit T2:video T3:on
Signals used: none · Sources for every claim: none needed (founder-life truth; no claim about us)

## Narrative strategy (`narrative-strategy`)

Core idea: on demo day, the one finished screen carries the whole demo. · Why now: 5 Stages of Being is rising. · Follow reason: founder-life humour with one practical line each time. · Bucket: TOFU · Primary audience: founders (A) · Reader takeaway: build the screen people will click first, fully, before the rest. · Opening approach: pov joke (numbered stages) · Story arc: confidence, optimism, the bug, improvising, acceptance, the true line. · Proof points: none. · Safe claims: none beyond the joke and the advice. · Avoid claims: investor or user numbers. · Required evidence: none. · Media: reel template, 15 s, 9:16 plus the 4:5 cut for LinkedIn; a placeholder app screen on a laptop mock; `wit` theme. · Platforms: LinkedIn (founders); the owner version is W2-I1. · CTA intent: none (TOFU)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "5 stages of a founder's first demo day" over a laptop opening on a login screen.
2. On screen: "It worked on my laptop. 10 minutes ago."
3. Caption line 1: "Every founder has demoed the one screen that was finished."
Chosen: 1 for the video, 3 for the caption (topic and reader in the first line).

## Video plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | Laptop lid opens on a placeholder app's login screen, cursor already moving | 5 stages of a founder's first demo day |
| 0.5 s | Stage counter "1"; the login works | Stage 1: Confidence |
| 2.5 s | Cursor heads for "Dashboard" | Stage 2: "Let's just show the dashboard." |
| 5.0 s | Spinner. Spinner. Spinner. | Stage 3: The spinner |
| 8.0 s | Cursor slides back to the one finished screen | Stage 4: "Let me walk you through what this button WILL do." |
| 11.0 s | The finished screen gets a nod (a thumbs-up emoji pops in a chat corner) | Stage 5: The one finished screen carried it |
| 13.5 s | End card | Build the screen they'll click first. All the way. |

## LinkedIn caption

Every founder has demoed the one screen that was finished.

The login works, the dashboard spins forever, and the demo quietly becomes a tour of the single page you polished at 2 AM. Funny thing is, that page usually gets the best reaction in the room.

So build in that order on purpose. Find the screen people will click first, the one that shows the product's whole point, and finish it properly before you start the next one. A demo with one finished screen beats a demo with six half-finished ones.

Which screen carried your first demo?

## Alt text

A short video of a laptop demo in five stages: confidence, showing the dashboard, an endless loading spinner, walking through what a button will do, and the one finished screen saving the demo. It ends on: build the screen they'll click first, all the way.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `demo-day-4x5-linkedin.mp4` | 1080 x 1350, 30 fps, 16.5 s, H.264 + AAC, 11.9 MB | LinkedIn video (crop `1080:1350:0:285` of the 9:16; all content sits in y 300 to 1530). No voiceover; on-screen text only; our own generated score (`work/score_vo.py`), mix -16.0 LUFS integrated. Placeholder app "yourapp" on a laptop, stage counter (1/5 sticker + progress bar), the spinner grows to fill the middle and holds about 2.5 s while the music drops out |
| `demo-day-9x16.mp4` | 1080 x 1920, 30 fps, 16.5 s, H.264 + AAC, 11.4 MB | Spare vertical cut, same mix |
| `demo-day-cover.jpg` | 1080 x 1920, still at 1.4 s | Optional thumbnail: title over the login screen |
| `work/` | `trailer.src.html` (copied from `design-system/templates/video/`), `score_vo.py`, `score_vo.wav`, `render.py`, `encode.sh` | Rebuild: `python build.py`, `python render.py 30 16.5 0`, `bash encode.sh 16.5 demo-day score_vo.wav <cover.png> 9x16,4x5` |

## Checks

- authenticity-critic: READY. Issues: none (founder-life truth, no claim about us, no numbers). Bounded fix: none needed.
- Critic.md (final round):

```
Bucket: TOFU (BOFU: no)  (CTA rule met: yes)  Trend: 5 Stages of Being, rising, stale 13 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 9 | Share and follow pull 8 | Ending 8 | Average 8.2 -> PASS
Hard fails: none
Fix: none (Hook loses 1 for no spoken first word, check 13)
One change that would add the most: make stage 3's spinner fill the frame and hold one beat too long; that is the moment founders will screenshot.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: nothing.
- Founder decision:
