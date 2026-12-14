# W2-I3: Instagram changed the rules on AI photos

Platform(s): Instagram · Bucket: MOFU · Lane: standard · Series: AI news for shop owners · Ep 1 · Planned: Wed 9 Dec 11:13
Rides: Meta's AI-label rule (`00_Research.md` 8 #5), news 2 Dec · Stale after: 11 Dec · Audio: none in the app: voiceover plus our own quiet score are baked in · Voiceover: yes, AI label on
Test tags (`Experiments.md`): T1:standard T2:reel
Signals used: none · Sources for every claim: Sources (checked 4 Dec): PetaPixel 3 Dec 2026 https://petapixel.com/2026/12/03/ai-generated-photos-that-look-real-now-require-a-label-on-instagram/ ; Relevant Audience https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/

## Narrative strategy (`narrative-strategy`)

Core idea: if your shop posts AI product photos that look real, turn on the AI label or new customers stop seeing them. · Why now: the rule changed on 2 Dec. · Follow reason: a numbered, 30-second AI news series for shop owners (Ep 2 on Saturday). · Bucket: MOFU · Primary audience: SME owners (B) · Reader takeaway: realistic AI photo, video or voice: label it; small edits and cartoons: no need. · Opening approach: answer-first · Story arc: the post, the change, what counts, what does not, the toggle, the series line. · Proof points: Meta's rule as reported. · Safe claims: as in the sources. · Avoid claims: exact reach numbers; the exact menu path (check in the app before rendering). · Required evidence: the label option's name in the current app (check when rendering). · Media: reel 9:16, 25 s, text on screen over a phone mock of a shop post (our own placeholder product, no Instagram logo), `signature` theme, no voiceover (so no label needed on this reel). · Platforms: Instagram; the founder version is W2-L2. · CTA intent: none (MOFU; series line only)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "Instagram changed the rules on AI photos" over a too-perfect product photo getting an "AI info" tag.
2. On screen: "Your AI product photo now skips new customers."
3. On screen: "One toggle before you post your next product photo."
Chosen: 1 (answer-first, the owner's own post in frame 0); 2 is the line at 1.2 s.

## Reel plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | Phone mock: a shop's post of a glossy product photo, an "AI info" tag slides on | Instagram changed the rules on AI photos |
| 1.2 s | The post slides out of a "Suggested for you" row, word by word | Since 2 Dec: no AI label, no recommendations |
| 4.0 s | Three cards: a realistic product shot, a realistic video, a generated voice | Needs the label: real-looking photo, video, voice |
| 9.0 s | Two cards with ticks: a cropped photo, a cartoon | No label needed: small edits, cartoons |
| 13.0 s | The post screen, the label option switching on | Turn on the AI label when you post |
| 17.0 s | Followers row still shows the post | Your followers see it either way. New people need the label. |
| 21.5 s | Series end card | AI news for shop owners · Ep 1. Ep 2 on Saturday. |

## Instagram caption

If your shop posts AI product photos, Instagram changed a rule on 2 December. Realistic AI photos, videos and voices now stay out of recommendations unless they carry the AI label.

Your followers still see the post. People who do not follow you yet are not shown it. Turn on the AI label when you post. Small edits like a crop, and clearly cartoon or illustrated posts, do not need it.

AI news for shop owners, Ep 1. Ep 2 on Saturday.

#instagramtips #smallbusinessindia #aiforbusiness #productphotography

## Cover

AI photos: the new rule (Ep 1)

## Alt text

A short text video. Since 2 December, Instagram does not recommend realistic AI photos, videos or voices without the AI label to new people. Small edits and cartoons do not need it. Turn on the AI label when you post.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `ai-photo-label-9x16.mp4` | Instagram Reel, 1080 x 1920, 30 fps, 27.7 s, 18.1 MB, -16.1 LUFS | `signature`; voiceover `en-US-AndrewNeural` (AI label on when posting), our own quiet score ducked under the voice; text on screen inside the Reel safe area; the AI label toggle is drawn as "AI label" (name not checked in the live app) |
| `ai-photo-label-cover.jpg` | Reel cover, 1080 x 1920 | "AI photos: the new rule", Ep 1, title inside the centre 1080 x 1350 |
| `work/` | Sources | `trailer.src.html`, `vo_script.json` + `vo/`, `timing.json`, `score.py`, `render.py`, `encode.sh` |

## Checks

- authenticity-critic: FIX -> fixed. Issues: overstated_certainty | "Since 2 Dec: no label, no new customers" (1.2 s) | the sources say unlabelled realistic content loses recommendations, not every new customer; overstated_certainty | "New customers do not." (caption) | same. Bounded fix: 1.2 s -> "Since 2 Dec: no AI label, no recommendations"; caption -> "People who do not follow you yet are not shown it." Checked against Relevant Audience (2 Dec rollout, realistic photo/video/audio, minor edits and cartoons exempt).
- Critic.md (final round):

```
Bucket: MOFU (BOFU: no)  (CTA rule met: yes, series line only)  Trend: Meta AI-label rule, news 2 Dec, stale 11 Dec
Scores: Hook 8 | Credibility 9 | Clarity 8 | Specificity 7 | Share and follow pull 8 | Ending 8 | Average 8.0 -> PASS
Hard fails (round 1): Voice.md banned, rhetorical question as the first line ("Using AI product photos for your shop?") -> fixed in round 1; none after
Fix: "Using AI product photos for your shop?" -> "If your shop posts AI product photos, Instagram changed a rule on 2 December." (banned opening)
One change that would add the most: show a specific placeholder product in frame 0 (a too-glossy kurta or brass lamp) so it reads as a shop owner's own post, not a generic photo.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: caption opening rewritten (was a rhetorical question); 1.2 s line "no new customers" -> "no recommendations"; "New customers do not" -> "People who do not follow you yet are not shown it".
- Founder decision:
