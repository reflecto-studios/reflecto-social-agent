# W2-L7 (hot slot fallback): Your website's next reader may be an agent

Platform(s): LinkedIn · Bucket: MOFU · Lane: standard · Series: none · Planned: Sun 13 Dec 11:13 (hot slot; a Trend check on Fri 11 Dec may replace it)
Rides: Google agent memo (`00_Research.md` 8 #14), reported 30 Nov · Stale after: 14 Dec · Audio: none (image) · Voiceover: none
Test tags (`Experiments.md`): T1:standard T2:image
Signals used: none · Sources for every claim: Sources (checked 4 Dec): TechCrunch 16 Jul 2025 https://techcrunch.com/2025/07/16/google-rolls-out-ai-powered-business-calling-feature-brings-gemini-2-5-pro-to-ai-mode ; Google blog https://blog.google/products-and-platforms/products/shopping/how-to-agentic-calling-let-google-call/ ; memo reports: Android Authority https://androidauthority.com/google-search-personal-knowledge-agent-3741411 , AI Weekly https://aiweekly.co/alerts/google-memo-maps-searchs-2027-personal-knowledge-agent (Google declined to comment)

## Narrative strategy (`narrative-strategy`)

Core idea: if agents start booking and buying for people, your website is read by a machine first, so plain facts on clear pages matter more. · Why now: the reported Google Search roadmap. · Follow reason: practical AI news for founders. · Bucket: MOFU · Primary audience: founders (A) · Reader takeaway: three page fixes that help people and agents alike. · Opening approach: answer-first · Story arc: the report, what is live, what an agent needs, three fixes. · Proof points: the sources above. · Safe claims: as in W2-I6. · Avoid claims: dates; that it is shipping; SEO promises. · Required evidence: none. · Media: engine `square` 1200 x 1200, `statement` layout, `signature`. · Platforms: LinkedIn; the owner angle is W2-I6. · CTA intent: none (MOFU)

## Hooks considered (all go to `Hooks.md`)

1. Image: "Your website's next reader may be an agent, not a person."
2. Image: "If an AI books for your customer, it reads your site first."
3. Caption line 1: "Reports this week say Google wants Search to act for people: email, call businesses, buy things."
Chosen: 1 for the image, 3 for the caption.

## Image text

Your website's next reader may be an agent, not a person.
(small) Plain facts, on clear pages, read right by both.

## LinkedIn caption

Recent reports say Google wants Search to act for people.

The reported plan: send emails, call businesses, make purchases. Google has not confirmed it and has given no dates. Part of it is already live: Google Search can call local businesses to ask about prices and availability for a user, starting in the US.

If agents do more of the asking, your website is read by a machine before a person sees it. What helps the machine is what already helps people:

1. Prices, hours and what you offer written as plain text on the page, not only inside an image or a PDF.
2. One page per thing you sell, with a clear title.
3. Contact details that match everywhere: site, listing, social.

A safari booking site we built answers every pre-booking question, zones, ticket details and timings, on one site. That is the kind of page a person or an agent can read without guessing.

None of this needs a new tool. It needs someone to check the pages once a quarter.

## Alt text

A text card: Your website's next reader may be an agent, not a person. Plain facts, on clear pages, read right by both.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` | `spec.json` (engine `square` 1080 x 1080, `signature`, `statement`) | lint: 0 issues. Accent on "agent" |
| `contact-sheet.png` | render check | not for posting |

## Checks

- authenticity-critic: FIX -> fixed. Issues: unsupported_claim | "Reports this week say" | the reports are from 30 Nov and the post runs 13 Dec; overstated_certainty | "there are no dates" | the memo talks about 2027 and beyond; what is true is that Google has given none. Bounded fix: "Recent reports say"; "Google has not confirmed it and has given no dates". The actions (emails, calls, purchases) match the cited AI Weekly report of the memo.
- Critic.md (final round):

```
Bucket: MOFU (BOFU: no)  (CTA rule met: yes)  Trend: Google agent memo, reported 30 Nov, stale 14 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.0 -> PASS
Hard fails: none
Fix (round 1): caption line 1 (18 words) -> "Recent reports say Google wants Search to act for people." (the first line must be under 12)
Fix (round 2): added one Facts_Bank E line (the safari booking site answers every pre-booking question on one site) so a MOFU post carries something of ours (Specificity and Credibility were 7)
One change that would add the most: put the three fixes on the image as well, so the card is worth saving and not only a statement.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: "Reports this week" -> "Recent reports"; first line cut to 10 words; "there are no dates" -> "has given no dates"; added the Facts_Bank safari-site line before the closing.
- Founder decision:
