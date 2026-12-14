# W2-L4: Your AI feature runs on a model with a retirement date

Platform(s): LinkedIn · Bucket: MOFU · Lane: standard · Series: This week in AI, for founders · Ep 2 · Planned: Thu 10 Dec 11:49
Rides: OpenAI's API retirements on 11 Dec (`00_Research.md` 8 #15) · Stale after: 11 Dec · Audio: our own quiet score under the voiceover, baked in · Voiceover: yes (LinkedIn has no AI-label toggle; the caption needs none)
Test tags (`Experiments.md`): T1:standard T2:video
Signals used: none · Sources for every claim: Sources (checked 4 Dec): OpenAI deprecations page https://developers.openai.com/api/docs/deprecations ; aiengineerguide https://aiengineerguide.com/tools/model-retirements/gpt-5/ (one forum notice says 10 Dec; the official page says 11 Dec) ; our rule: `Facts_Bank.md` D4 (a fixed, rule-based fallback takes over when the model fails)

## Narrative strategy (`narrative-strategy`)

Core idea: every AI feature depends on a model that will be retired; plan for that date before it arrives. · Why now: OpenAI shuts down several GPT-5 and o3 API snapshots on 11 Dec. · Follow reason: the weekly AI-for-founders series. · Bucket: MOFU · Primary audience: founders (A) · Reader takeaway: a four-line checklist (know the model, read the changelog, test on the replacement early, keep a fallback). · Opening approach: answer-first · Story arc: the date stamp, what it means, the checklist, our fallback rule. · Proof points: the official deprecations page; Facts_Bank D4. · Safe claims: "several GPT-5 and o3 API snapshots shut down on 11 December" (official page). · Avoid claims: any price change; any claim about Gemini; naming a company in a joke. · Required evidence: none. · Media: reel template, 20 s, text on screen, 4:5 cut for LinkedIn, `signature`. · Platforms: LinkedIn only (founders build AI features). · CTA intent: none (MOFU)

## Hooks considered (all go to `Hooks.md`)

1. On screen: "Your AI feature runs on a model with a retirement date." A product chat box, then a date stamp "11 Dec" slams onto it.
2. On screen: "Tomorrow, some AI features stop answering."
3. Caption line 1: "Several GPT-5 and o3 API models shut down tomorrow, 11 December."
Chosen: 1 for the video, 3 for the caption (the plain topic and date first).

## Video plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | A placeholder product's chat box, typing, then a red "11 Dec" stamp slams on | Your AI feature has a retirement date |
| 2.0 s | The stamp's text resolves | Several GPT-5 and o3 API snapshots shut down on 11 Dec |
| 5.0 s | Checklist item 1 ticks | 1. Know which model each feature calls |
| 8.0 s | Item 2 | 2. Read the provider's changelog every month |
| 11.0 s | Item 3 | 3. Test on the replacement weeks before the date |
| 14.0 s | Item 4, the chat box answers with a plain fixed reply | 4. Keep a fixed fallback for when the model fails |
| 17.5 s | End card | This week in AI, for founders · Ep 2 |

## LinkedIn caption

Several GPT-5 and o3 API snapshots shut down tomorrow, 11 December. If an AI feature in your product calls one of them, it stops working unless someone has moved it to a newer model.

This will happen again. Every model has a retirement date, and the provider lists it on a deprecations page ahead of time. The products that break are the ones where nobody was reading the notice.

Four habits for any founder with an AI feature:
1. Know which model each feature calls, written down in one place.
2. Read the provider's changelog every month.
3. Test on the replacement model weeks before the date, since answers can change.
4. Keep a fixed, rule-based fallback for when the model fails. We build it into every agent before it ships.

This week in AI, for founders, Ep 2.

## Alt text

A short text video. Several GPT-5 and o3 API snapshots shut down on 11 December. Four habits: know which model each feature calls, read the changelog monthly, test on the replacement early, keep a fixed fallback for when the model fails.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `model-retirement-4x5-linkedin.mp4` | LinkedIn video, 1080 x 1350, 30 fps, 26.1 s, 12.0 MB, -16.0 LUFS | The post's video. `signature`; voiceover `en-US-AndrewNeural`, our own quiet score ducked under the voice; placeholder product chat, no OpenAI logo |
| `model-retirement-9x16.mp4` | 1080 x 1920, 26.1 s, 16.2 MB, -16.0 LUFS | Spare vertical cut |
| `model-retirement-cover.jpg` | 1080 x 1920 | Optional thumbnail (hook frame with the "11 Dec" stamp) |
| `work/` | Sources | `trailer.src.html`, `vo_script.json` + `vo/`, `timing.json`, `score.py`, `render.py`, `encode.sh` |

## Checks

- authenticity-critic: FIX -> fixed. Issues: overstated_certainty | "Several GPT-5 and o3 API models shut down" | the safe claim (official deprecations page) says snapshots, and "models" reads as all of GPT-5; unsupported_claim | "the provider announces it months before" | no source for the notice period. Bounded fix: "models" -> "snapshots" (caption, 2.0 s, alt text); "lists it on a deprecations page ahead of time". Our line "We build it into every agent before it ships" traces to Facts_Bank D4.
- Critic.md (final round):

```
Bucket: MOFU (BOFU: no)  (CTA rule met: yes, series line only)  Trend: OpenAI API retirements, 11 Dec, stale 11 Dec
Scores: Hook 8 | Credibility 9 | Clarity 8 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.2 -> PASS
Hard fails: none
Fix (round 1): "Your AI feature runs on a model with a retirement date" -> "Your AI feature has a retirement date" (10 words on screen at 0.0 s; the hook must be 7 or fewer)
One change that would add the most: recheck the deprecations page on the morning of 10 Dec; one forum notice says 10 Dec, and "tomorrow" must still be true when it posts.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: on-screen hook cut to 7 words; "models" -> "snapshots" in caption, 2.0 s card and alt text; "switched it" -> "moved it to a newer model"; unsourced "months before" -> "lists it on a deprecations page ahead of time".
- Founder decision:
