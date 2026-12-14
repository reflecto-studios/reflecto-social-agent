# W2-I6: Google can already call your shop for a customer

Platform(s): Instagram · Bucket: MOFU · Lane: standard · Series: AI news for shop owners · Ep 2 · Planned: Sat 12 Dec 11:35
Rides: Google calling and the reported agent memo (`00_Research.md` 8 #6), reported 30 Nov · Stale after: 14 Dec · Audio: none in the app: voiceover plus our own quiet score are baked in · Voiceover: yes, AI label on
Test tags (`Experiments.md`): T1:standard T2:reel
Signals used: none · Sources for every claim: Sources (checked 4 Dec): TechCrunch 16 Jul 2025 https://techcrunch.com/2025/07/16/google-rolls-out-ai-powered-business-calling-feature-brings-gemini-2-5-pro-to-ai-mode ; Google blog https://blog.google/products-and-platforms/products/shopping/how-to-agentic-calling-let-google-call/ ; memo reports: Android Authority https://androidauthority.com/google-search-personal-knowledge-agent-3741411 , AI Weekly https://aiweekly.co/alerts/google-memo-maps-searchs-2027-personal-knowledge-agent (Google declined to comment)

## Narrative strategy (`narrative-strategy`)

Core idea: whoever calls your shop next, a person or an AI, they check your listing first; keep it right. · Why now: reports this week say Google plans to make Search an agent that acts for people; Google Search already calls local businesses to ask about prices and availability. · Follow reason: the AI news for shop owners series. · Bucket: MOFU · Primary audience: SME owners (B) · Reader takeaway: hours, phone, what you sell and prices on your listing, correct today. · Opening approach: moment-first (a phone ringing) · Story arc: the call, what already exists, what is reported, what it reads first, the checklist. · Proof points: the sources above. · Safe claims: "Google Search can already call local businesses to ask about prices and availability for a user. It started in the US. Every call says it is an automated call from Google. Owners can manage these calls in their Business Profile settings." / "Reports this week say Google plans more of this. Google has not confirmed it." · Avoid claims: that it works in India today; dates for the agent. · Required evidence: none. · Media: reel 9:16, 25 s, text on screen, a phone mock and a placeholder Maps-style listing (no Google logo), `signature`. · Platforms: Instagram; the founder angle is W2-L7. · CTA intent: none (MOFU; series line only)

## Hooks considered (all go to `Hooks.md`)

1. On screen: an incoming call "Automated call for a customer", text "Google can already call your shop."
2. On screen: "Soon an AI may ring your shop for the customer."
3. On screen: "Your next caller might read your listing first."
Chosen: 1, because it is true today (the memo is the follow-up line, clearly marked as reported).

## Reel plan

| Time | Frame | On screen |
| --- | --- | --- |
| 0.0 s | A shop phone rings, caller "Automated call for a customer" | Google can already call your shop |
| 1.5 s | The words land one by one | to ask prices and availability for a customer |
| 4.5 s | Small print card | It started in the US. Each call says it is automated. |
| 8.0 s | News card, marked "Reported" | Reports say Google wants Search to do more of this. Not confirmed. |
| 12.0 s | A placeholder listing; fields highlight one by one | Before anyone calls, check your listing |
| 15.0 s | Checklist ticks | Sunday hours · a number that rings · what you stock · prices |
| 19.5 s | Series end card | AI news for shop owners · Ep 2. Ep 3 next week. |

## Instagram caption

Google Search can already call local businesses to ask about prices and availability for a customer. It started in the US, and every call says it is an automated call from Google. Recent reports say Google wants Search to do more of this. Google has not confirmed it.

Either way, people and AI tools look you up before they call. Check your Google listing today: Sunday hours, a phone number that rings, what you stock and your prices page.

AI news for shop owners, Ep 2.

#googlebusinessprofile #smallbusinessindia #aiforbusiness #localbusiness

## Alt text

A short text video. A shop phone rings with an automated call. Google Search can already call local businesses to ask about prices and availability for a customer; it started in the US. Reports say Google plans more of this, not confirmed. Check your listing: Sunday hours, a phone number that rings, what you stock, prices.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `google-calls-9x16.mp4` | Instagram Reel, 1080 x 1920, 30 fps, 27.7 s, 18.6 MB, -16.0 LUFS | `signature`; voiceover `en-US-AndrewNeural` (AI label on when posting), our own quiet score ducked under the voice; memo card marked "Reported" and stamped "Not confirmed"; placeholder listing "Your Shop", no Google logo |
| `google-calls-cover.jpg` | Reel cover, 1080 x 1920 | The hook frame: "Google can already call your shop" over the ringing shop phone |
| `work/` | Sources | `trailer.src.html`, `vo_script.json` + `vo/`, `timing.json`, `score.py`, `render.py`, `encode.sh` |

## Checks

- authenticity-critic: FIX -> fixed. Issues: unsupported_claim | "This week, reports say..." (caption and 8.0 s card) | the reports are from 30 Nov and the post runs 12 Dec; overstated_certainty | "much more of this" | stronger than the safe claim ("more of this"); unsupported_claim | "Before it calls, it reads your listing" / "a person or an AI reads your Google listing before they call" | how Google's caller works is not in the sources. Bounded fix: "Recent reports say Google wants Search to do more of this"; 12.0 s -> "Before anyone calls, check your listing"; caption -> "people and AI tools look you up before they call".
- Critic.md (final round):

```
Bucket: MOFU (BOFU: no)  (CTA rule met: yes, series line only)  Trend: Google calling and the reported agent memo, reported 30 Nov, stale 14 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.0 -> PASS
Hard fails: none
Fix (round 1): "Hours · phone · what you sell · prices page" -> "Sunday hours · a number that rings · what you stock · prices" (Specificity was 7: any agency could post the generic checklist)
One change that would add the most: in frame 0, show the call coming in on a busy shop counter phone (a real owner moment) rather than a clean phone mock.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: "This week" -> "Recent reports" (reel card and caption); "much more" -> "more"; the unsupported "it reads your listing" lines rewritten as advice; checklist made concrete (Sunday hours, a number that rings) in reel, caption and alt text.
- Founder decision:
