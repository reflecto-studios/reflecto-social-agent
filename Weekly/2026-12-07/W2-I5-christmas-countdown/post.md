# W2-I5: Christmas is 14 days away. Your website still says Diwali offer

Platform(s): Instagram · Bucket: TOFU · Lane: wit · Series: none · Planned: Fri 11 Dec 11:33
Rides: Christmas countdown (`00_Research.md` 8 #4), rising · Stale after: 11 Dec for this exact day count (the idea works until 20 Dec with the count changed) · Audio: "Last Christmas" by Wham! (backup: "Christmas Vibes" by AndrisMusic) · Voiceover: none (skit)
Test tags (`Experiments.md`): T1:wit T2:reel T3:on
Signals used: none · Sources for every claim: none needed

## Narrative strategy (`narrative-strategy`)

Core idea: an old offer on the home page tells visitors nobody is checking. · Why now: the countdown format is rising on small-business hashtags, and Diwali banners are still up on many sites. · Follow reason: quick website fixes told as jokes. · Bucket: TOFU · Primary audience: SME owners (B) · Reader takeaway: three things to check on your site tonight. · Opening approach: moment-first · Story arc: the countdown, the old banner, the three-item to-do, the true line. · Proof points: none. · Safe claims: none beyond the advice. · Avoid claims: any real brand or website on screen (the site is a made-up shop); "half of all websites" or any share. · Required evidence: none. · Media: reel 9:16, 12 s, a laptop showing a made-up shop's site with a blinking "Diwali offer" banner, `wit` theme. · Platforms: Instagram. · CTA intent: none (TOFU)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "Christmas is 14 days away." then "Your website still says Diwali offer."
2. On screen: "Your website is still celebrating Diwali."
3. On screen: "Your home page, 40 days after Diwali."
Chosen: 1 (the trend's countdown shape; the turn lands at 1.2 s).

## Reel plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | Laptop screen, a made-up shop's home page, a "DIWALI OFFER" banner blinking, a countdown "14" ticking in | Christmas is 14 days away. |
| 1.2 s | Zoom onto the banner, "ends 10 Nov" visible | Your website still says Diwali offer. |
| 3.5 s | To-do card 1 ticks | Take down the old offer |
| 5.5 s | To-do card 2 | Check the phone number still rings |
| 7.5 s | To-do card 3 | Add your Christmas and New Year hours |
| 9.5 s | End card | An old offer tells visitors nobody's checking. |

## Instagram caption

Christmas is 14 days away. Somewhere, a small business website is still celebrating Diwali 🪔

Tonight's 10-minute website check: take down the old offer, call the number on your site and check it rings, and add your Christmas and New Year hours. An old offer tells a visitor nobody is looking after the place.

Has yours been updated since Diwali?

#smallbusinessindia #websitedesign #smallbusinessowner #jaipurbusiness #christmas2026

## Alt text

A short video of a made-up shop's website still showing a Diwali offer that ended on 10 November, with Christmas 14 days away. A to-do list: take down the old offer, check the phone number rings, add Christmas and New Year hours.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `christmas-countdown-9x16.mp4` | 1080 x 1920, 30 fps, 12.5 s, H.264 + AAC, 8.8 MB | Instagram Reel. No voiceover; on-screen text only; our own generated score (`work/score_vo.py`), mix -15.9 LUFS integrated. A made-up shop site ("gulmohar home store", placeholder phone +91 00000 00000) with a blinking DIWALI OFFER banner, "ends 10 Nov"; countdown rolls to 14; each ticked card changes the site (banner struck and removed, number rings, holidays strip added). "Last Christmas" is not baked in; add trend audio in the app if wanted |
| `christmas-countdown-cover.jpg` | 1080 x 1920, still at 2.6 s | Reel cover: both hook lines over the zoomed banner |
| `work/` | `trailer.src.html` (copied from `design-system/templates/video/`), `score_vo.py`, `score_vo.wav`, `render.py`, `encode.sh` | Rebuild: `python build.py`, `python render.py 30 12.5 0`, `bash encode.sh 12.5 christmas-countdown score_vo.wav <cover.png> 9x16` |

## Checks

- authenticity-critic: FIX -> fixed. Issues: unsupported_claim | "a lot of small business websites are still celebrating Diwali" | a share the plan says to avoid; unsupported_claim | banner "ends 3 Nov" | Diwali 2026 falls on 8 Nov, so an offer ending 3 Nov reads wrong. Bounded fix: "Somewhere, a small business website is still celebrating Diwali"; banner and alt text -> "ends 10 Nov".
- Critic.md (final round):

```
Bucket: TOFU (BOFU: no)  (CTA rule met: yes)  Trend: Christmas countdown, rising, stale 11 Dec for "14 days"
Scores: Hook 8 | Credibility 8 | Clarity 9 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.2 -> PASS
Hard fails: none
Fix: none further (Hook loses 1 for no spoken first word, check 13)
One change that would add the most: post on 11 Dec only; if it slips, change the count on screen and in the caption the same day.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: caption first line no longer claims "a lot of" sites; banner date 3 Nov -> 10 Nov (after Diwali) in the reel plan and alt text.
- Founder decision:
