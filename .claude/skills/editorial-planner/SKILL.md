---
name: editorial-planner
description: Plan the posting calendar for the LinkedIn page and Instagram as a target, not an order to make filler. Applies the cadence policy, leaves a slot empty when nothing is worth posting, ages old opportunities, sequences multi-post stories across both platforms with a role per post, and keeps launches from clashing. Use for "plan the week", "plan the month", "what goes out when", "schedule these posts", or steps 2 and 10 of the weekly run.
---

# Editorial planner (adapted from SignalFlow Studio, MIT, © 2026 SignalFlow)

## Cadence policy (from `Content_Strategy.md` section 5; update both together)

| Platform | Target | Minimum gap | Preferred | Empty slot |
| --- | --- | --- | --- | --- |
| Both pages | One page post a day on each platform (founders, 2026-12-02) | one post a day per platform | Mix (section 3): per platform 3 or 4 TOFU, 3 MOFU, at most 1 about-us; two thirds ride a trend from `00_Research.md`, two thirds funny | Skip the day rather than post filler |
| Instagram formats | 6 Reels, 1 carousel a week (founders 2026-12-11) | no two carousels in a row | trending audio and formats from the research | a hot slot waits for "Trend check" |
| LinkedIn formats | 3 document carousels, 3 posters (single image, meme or data poster), 1 short video or a poll (founders 2026-12-11) | | office and founder life, AI news for founders | |
| Instagram Stories | at least 5 a week, daily when possible | none | polls, quizzes, this-or-that, behind the scenes, reel reshares | optional |
| Hot slots | 2 a week per platform, left open until 24 to 48 hours before | | filled by "Trend check" | becomes an evergreen funny post |

Timezone: Asia/Kolkata. **Input first:** `Weekly/<Monday>/00_Research.md` must exist and be from this week; if it does not, stop and ask for the research run (`CLAUDE.md` step 1). Pick from its section 8 angles first. A trend idea can go out on both platforms the same day; others are adapted a day or two later. Weekends get the lightest, funniest posts. Every week runs at least one numbered series per platform (`Content_Strategy.md` section 4).

## Month 1 (until 2026-12-27)

Follow the week-by-week plan in `Experiments.md`: give every slot its test tags, alternate posting times (T9), add the week's founder post (`W#-F1`, T6) and 3 to 5 comments (T7) to the index, and keep compared pairs different in one thing only.

## Rules

1. **An empty slot is valid.** If no opportunity from `signal-scout` passes, write "No worthwhile post recommended for this slot." Never fill a slot with generic tips to hit cadence.
2. **Opportunities age.** A trend has the stale date the research gave it; past it, the post is dropped, not posted late. A work signal older than 3 weeks drops in freshness; older than 6 weeks it needs a new reason to post.
3. **Sequence stories with a role per post.** Example: Day 1 LinkedIn, why the problem matters → Day 3 Instagram, a short visual demo (reel) → Day 6 LinkedIn, the trade-off or limit we chose. Each post stands alone.
4. **No clashes.** About-us posts at most 10% over the month (at most 1 per platform per week); two BOFU posts not in the same 3 days; two launches not in the same week; no repeat of an angle within 6 weeks (`narrative-memory`).
5. **Approval is per exact post.** A plan is not an approval. The founders approve each final post (`Posting.md`); a changed post needs approval again.

## Output

Write the plan into `Weekly/<Monday>/00_Week_Index.md` from `Weekly/_templates/00_Week_Index.md` (the launch exception is in `Content_Strategy.md` section 3): day, platform, post id, post, format, bucket, the trend it rides and its stale date, series episode, audio, status (proposed / in production / ready for review / approved / posted), and the empty slots with the reason.
