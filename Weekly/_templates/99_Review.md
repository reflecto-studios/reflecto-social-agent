# Week <W#> review (<Monday yyyy-mm-dd>), written <date>

Numbers come from `Post_Log.csv` (pasted 7 days after each post, `metrics_on` filled). Leads from `Leads.csv`.

| Id | Platform | Format | Bucket | Trend ridden | Hook formula | Followers gained | Follows per 1k reach | Profile visits | Reach (non-follower %) | Outlier (views / our median) | Sends per 1k reach | Hold at 3 s / skip rate / watch time | Saves | Comments | DMs | Enquiries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Account this week: Instagram followers <start> → <end> · LinkedIn followers <start> → <end> · profile visits → follows <rate>

How to read it (from `ig-audit` / `li-audit`, adopted 2026-12-05):
- Rank by **outlier multiple** (views over our own median for that platform and format) and **sends per reach**, not raw views.
- **Views but no follows** (high non-follower reach, low follows per reach) is a profile problem: send it to `profile-conversion-audit`, do not rewrite hooks. **No views** is a hook problem: compare hold at 3 s.
- Look for the pattern in this order: hold at 3 s, hook formula (`tools/social-lint/hooks-*.json`), format, length, theme, whether we replied in the first hour. Day and time last.
- Say how sure the finding is. With fewer than 6 posts of a kind, call it a hint, not a pattern.

## Best 3 and worst 3 posts by follows and non-follower reach (one line each on why; `trend-researcher` reads this first)

## What worked, what did not (formats, trends, audios, series, humour vs serious; about-us posts by DMs and enquiries)

## Hooks that won (copy the winners into `Hooks.md` with the result)

## Changes for next week (format, trend types, series, time, lane, mix)

## Learned preferences added or changed (`Learned_Preferences.md`)
