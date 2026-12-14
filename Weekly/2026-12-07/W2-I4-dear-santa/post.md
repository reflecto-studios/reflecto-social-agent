# W2-I4 (hot slot fallback): Dear Santa, I am a size

Platform(s): Instagram · Bucket: TOFU · Lane: wit · Series: none · Planned: Thu 10 Dec 11:11 (hot slot; a Trend check on Tue 8 Dec may replace it)
Rides: Dear Santa, I'm a size (`00_Research.md` 8 #2), rising · Stale after: 20 Dec · Audio: "Christmas Vibes" by AndrisMusic · Voiceover: none (skit)
Test tags (`Experiments.md`): T1:wit T2:reel T3:on
Signals used: none · Sources for every claim: none needed

## Narrative strategy (`narrative-strategy`)

Core idea: what owners actually want for Christmas is to stop answering the same questions. · Why now: the Dear Santa format is rising and Christmas is two weeks out. · Follow reason: seasonal owner jokes that land. · Bucket: TOFU · Primary audience: SME owners (B) · Reader takeaway: a laugh; the five questions you answer most can live on one page. · Opening approach: the trend's letter shape · Story arc: the letter, the "size", the list of five questions, the true line. · Proof points: none. · Safe claims: none beyond the joke. · Avoid claims: Santa or brand artwork that is not ours. · Required evidence: none. · Media: reel 9:16, 8 s, kinetic type on a handwritten-letter look in our `wit` theme. · Platforms: Instagram. · CTA intent: none (TOFU)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "Dear Santa, I'm a size: 'a website that answers the same 5 questions'."
2. On screen: "Dear Santa, I'm a size 'stop asking me the timings'."
3. On screen: "All I want for Christmas is fewer 'what are your timings?'"
Chosen: 1 (the trend line, and it carries the useful turn).

## Reel plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | A shop phone on the counter buzzes with "timings?" while a letter writes itself over it, pen already moving | Dear Santa, I'm a size: |
| 1.2 s | The "size" lands word by word, big | "a website that answers the same 5 questions" |
| 3.0 s | Five questions tick down a list: What are your timings? Where exactly is the shop? Price? Is it available? Do you deliver? | (the list) |
| 6.0 s | Letter signed | Love, every shop owner in December |

## Instagram caption

All every shop owner wants for Christmas: to never type the timings again 🎄

Timings, location, price, "available?", delivery. If you run a small business, you probably answer the same five questions every day. Put the answers on one page of your website and send the link instead.

Which question would you gift-wrap and send back?

#smallbusinessindia #smallbusinessowner #websitedesign #christmas2026

## Alt text

A short video of a handwritten letter: Dear Santa, I'm a size "a website that answers the same 5 questions". The questions are timings, location, price, available and delivery. Signed: every shop owner in December.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `dear-santa-9x16.mp4` | 1080 x 1920, 30 fps, 9.5 s, H.264 + AAC, 6.4 MB | Instagram Reel. No voiceover; on-screen text only; our own generated score (`work/score_vo.py`), mix -15.9 LUFS integrated. Frame 0: the shop phone buzzing "timings?" under the letter, pencil already writing. Copyrighted trend audio ("Christmas Vibes") is not baked in; add it in the app if wanted |
| `dear-santa-cover.jpg` | 1080 x 1920, still at 2.7 s | Reel cover: the full "size" line over the buzzing phone |
| `work/` | `trailer.src.html` (copied from `design-system/templates/video/`), `score_vo.py`, `score_vo.wav`, `render.py`, `encode.sh` | Rebuild: `python build.py`, `python render.py 30 9.5 0`, `bash encode.sh 9.5 dear-santa score_vo.wav <cover.png> 9x16` |

## Checks

- authenticity-critic: FIX -> fixed. Issues: unsupported_claim | "Most small businesses get the same five questions every day." | a share with no source; identity_mismatch | "All we want for Christmas is to never type our timings again" | the studio speaks as "we" and has no shop timings. Bounded fix: "If you run a small business, you probably answer the same five questions every day."; first line -> "All every shop owner wants for Christmas: to never type the timings again".
- Critic.md (final round):

```
Bucket: TOFU (BOFU: no)  (CTA rule met: yes)  Trend: Dear Santa, I'm a size, rising, stale 20 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.0 -> PASS
Hard fails: none
Fix (round 1): frame 0 "A letter writes itself" -> the shop phone buzzing with "timings?" under the letter (check 11: frame 0 must be the owner's world; Hook was 7); the list "timings? location? price? available? delivery?" -> the questions as customers actually type them (Specificity was 7)
One change that would add the most: the screenshot test is borderline; a sharper "size" line (the size is the joke) would lift it, for example "a size: 'timings are in the bio'".
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: frame 0 now the owner's phone under the letter; the five questions written as customers type them; caption first line no longer speaks as "we"; "Most small businesses" claim softened.
- Founder decision:
