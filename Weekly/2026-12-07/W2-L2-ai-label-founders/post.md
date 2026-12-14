# W2-L2: The AI-label rule from 2 Dec, for your startup's page

Platform(s): LinkedIn · Bucket: MOFU · Lane: standard · Series: This week in AI, for founders · Ep 1 · Planned: Tue 8 Dec 11:00
Rides: Meta's AI-label rule (`00_Research.md` 8 #11), news 2 Dec · Stale after: 12 Dec · Audio: none (document) · Voiceover: none
Test tags (`Experiments.md`): T1:standard T2:carousel
Signals used: none · Sources for every claim: Sources (checked 4 Dec): PetaPixel 3 Dec 2026 https://petapixel.com/2026/12/03/ai-generated-photos-that-look-real-now-require-a-label-on-instagram/ ; Relevant Audience https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/ ; Instagram creators blog https://creators.instagram.com/blog/ai-generated-profile-label

## Narrative strategy (`narrative-strategy`)

Core idea: since 2 Dec, realistic AI images, video and audio without a label are not recommended to new people on Instagram and Facebook; one toggle fixes it. · Why now: the rule changed this week. · Follow reason: a weekly, plain-words AI news series for founders (Ep 2 on Thursday). · Bucket: MOFU · Primary audience: founders (A) · Reader takeaway: label realistic AI content; stylised work and small edits do not need it. · Opening approach: answer-first · Story arc: what changed, what counts, what does not, what happens, what to do, our own rule. · Proof points: Meta's announcement as reported by PetaPixel and others. · Safe claims: as in the sources; "labels do not lower reach on their own; unlabelled realistic content is what loses recommendations". · Avoid claims: exact reach drops; claims about detection accuracy. · Required evidence: none. · Media: engine `carousel` PDF, 6 pages, `signature`. · Platforms: LinkedIn; the owner version is W2-I3. · CTA intent: none (MOFU)

## Hooks considered (all go to `Hooks.md`)

1. Cover: "Meta changed the AI-label rule on 2 December. What it means for your startup's page." (answer-first with a date)
2. Cover: "That AI product shot on your page now reaches only your followers." (problem-first)
3. Cover: "One toggle your marketing person should know about this week." (list-promise)
Chosen: 1 for the cover, because it names the topic, the date and the reader in plain words (LinkedIn dwell test); 2 is slide 2.

## Document pages

1. Cover: Meta changed the AI-label rule on 2 December. What it means for your startup's page. Label: This week in AI, for founders · Ep 1
2. That AI product shot on your page is no longer recommended to people who do not follow you, unless it carries the AI label.
3. What counts: anything a person could mistake for a real photo, video or voice that was made or changed with AI. Product shots, team photos, generated voiceovers.
4. What does not: small edits (crop, brightness) and clearly stylised work like cartoons and illustrations.
5. What to do: add the AI label when you post. The label does not lower reach on its own. Unlabelled realistic content is what gets cut from recommendations, and repeat cases can take a whole page out of them.
6. Before Friday: open last month's posts and check every AI product shot and generated voiceover the same way.

## LinkedIn caption

A Meta rule on AI-made images changed on 2 December. If your startup's Instagram or Facebook page posts AI product shots or a generated voiceover, it applies to you.

Meta now keeps realistic AI images, video and audio out of recommendations unless they carry the AI label. Recommendations are where people who do not follow you yet see your posts, and pages that repeat it can lose recommendations altogether.

The fix is one toggle when you post. The label itself does not cut reach. Small edits and clearly stylised work, like illustrations, do not need it.

For early-stage teams this matters more than it sounds: with few followers, recommendations are how new people find your page. That is the part an unlabelled post loses.

This week in AI, for founders: Ep 2 on Thursday, on the AI models that retire on 11 December.

## Alt text

A six-page document. It explains that since 2 December, realistic AI images, video and audio without an AI label are not recommended to non-followers on Instagram and Facebook, what counts, what does not, and that adding the label fixes it.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` ... `slide-06.png` | `spec.json` (engine `carousel` 1080 x 1350, `signature`) | lint: 0 issues. Cover eyebrow: series label; page 6 adds the URL reflect-o.studio (brand rule); no copy change |
| `carousel.pdf` | same render | the LinkedIn document (6 pages) |
| `contact-sheet.png` | render check | not for posting |

## Checks

- authenticity-critic: FIX -> fixed. Issues: overstated_certainty | "now reaches only your followers" (page 2) | the sources say it leaves recommendations, not that only followers can reach it; unsupported_claim | "almost all your reach comes from recommendations" | no source; unsupported_claim | page 6 "Our own rule from this week..." | a policy the founders have not confirmed and not in Facts_Bank. Bounded fix: page 2 -> "is no longer recommended to people who do not follow you"; caption -> "recommendations are how new people find your page"; page 6 -> the plan's own fallback (check last month's posts). Checked against Relevant Audience: 2 Dec, realistic photo/video/audio, minor edits and stylised work exempt, labels neutral, repeat cases can make a whole Page ineligible.
- Critic.md (final round):

```
Bucket: MOFU (BOFU: no)  (CTA rule met: yes, series line only)  Trend: Meta AI-label rule, news 2 Dec, stale 12 Dec
Scores: Hook 8 | Credibility 8 | Clarity 8 | Specificity 8 | Share and follow pull 8 | Ending 8 | Average 8.0 -> PASS
Hard fails: none after the authenticity fix
Fix (round 1): caption line 1 "If your startup's Instagram or Facebook page posts AI-made product shots or a generated voiceover, a rule changed on 2 December." -> "A Meta rule on AI-made images changed on 2 December." (22 words; the first line must be under 12); "Followers still see them. New people do not" -> one line on what recommendations are (the sources do not cover followers)
Fix (round 2): page 6 fallback made concrete: "Before Friday: open last month's posts and check every AI product shot and generated voiceover the same way." (Specificity was 7)
One change that would add the most: if the founders confirm the label policy (question 2 in the week index), restore page 6 as our own rule; that is the one line no other page could post.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: page 2 softened (no "only your followers"); page 5 "out of them"; page 6 replaced with the fallback action (founder label policy unconfirmed); caption first line shortened; unsourced "almost all your reach" and "followers still see" lines rewritten.
- Founder decision:
