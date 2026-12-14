# Reflecto Social Agent

Researches what is getting reach each week, makes mostly funny, trend-riding reels and posts that bring views and follows, and learns from how they do, for the Reflecto Studios LinkedIn page and Instagram (@reflecto.studios). It drafts; a founder approves and posts.

## Use it (open Claude Code in this folder)

| Say | Get |
| --- | --- |
| "Plan the week" (Fridays) | Research first (`00_Research.md` by the `trend-researcher` agent), then next week's `Weekly/<Monday>/00_Week_Index.md` and one folder per post, drafted, designed and critic-checked |
| "Research the week" · "Trend check" | Just the research, or a quick mid-week check that fills the hot slots with what broke since |
| "Turn this into a carousel / presentation / story / poster / reel" | On-brand output from `design-system/`, no design questions |
| "Draft a post about <topic>" · "Something funny" | One post for both platforms |
| "Draft comments" | Month-1 test: comments from the studio page on bigger accounts |
| "Reviewed the week" | Your Decision column turned into learned preferences |
| "Posted <id> <url>" · "Draft replies" · "Log a lead" | The post log, narrative memory, replies, `Leads.csv` |
| "Numbers for <id>" · "Review the numbers" · "Monthly review" | Metrics in, `99_Review.md`, `Reviews/<yyyy-mm>.md` |

Drop real material in `Assets/` (see its README), notes and answers in `Inputs_This_Week.md`, and designs you love in `design-system/02_Reference_Library/inbox/`.

## The loop

Research (`00_Research.md`: trends, audios, hot topics, our numbers) + signals (`Signals.md`, `Inputs_This_Week.md`, `Assets/`) → week plan (`00_Week_Index.md`) → strategy, hooks, copy (`post.md`) → critics (`Critic.md`) → design (`design-system/`) → founder decision → posting (`Posting.md`) → numbers and leads (`Post_Log.csv`, `Leads.csv`) → learning (`Narrative_Memory.md`, `Learned_Preferences.md`, `Hooks.md`, `99_Review.md`).

## Where things live

| Path | Holds |
| --- | --- |
| `CLAUDE.md` | The agent's brief: what to read, commands, weekly run, core routing, hard limits |
| `about-me.md`, `Voice.md` | Who "we" are and how we sound (emoji rule lives in `Voice.md`) |
| `Facts_Bank.md` | Every claim we may make; section F is the never list; tagged-link rule |
| `Content_Strategy.md` | v2.0 follow-first: goal, audiences, the 50/40/10 mix and CTA rule, follow drivers, reels-first formats, research rule, metrics, decisions log (section 12) |
| `.claude/agents/trend-researcher.md` | The weekly research subagent; writes `Weekly/<Monday>/00_Research.md` |
| `Critic.md` | The critic order and the quality bar |
| `Platforms.md` | Sizes, safe areas, hashtags |
| `Posting.md` | Posting, upload checklists, the after-posting loop, online-services rule |
| `Ideas_Wit_and_Emotion.md` | Funny and emotional post ideas |
| `Experiments.md` | Month-1 tests (2026-11-30 to 2026-12-27): what is being tried, how it is tagged, how the winner is picked |
| `Signals.md`, `Narrative_Memory.md`, `Learned_Preferences.md`, `Hooks.md` | What happened, what we said, what the founders prefer, which openings work |
| `Post_Log.csv`, `Leads.csv`, `Inputs_This_Week.md` | Posts and numbers, enquiries traced to posts, this week's asks |
| `Weekly/` | `<Monday>/` per week (`00_Week_Index.md`, post folders, `99_Review.md`); `_templates/` |
| `design-system/` | Brand style guide, reference library, format rules, render engine, poster and video templates, approved examples |
| `linkedin/`, `instagram/` | Page copy and cover; live Instagram profile |
| `Assets/`, `Drafts/`, `Reviews/`, `Archive/` | Real material, non-post work, monthly reviews, superseded work |
| `Tools_and_Skills.md`, `.claude/skills/` | 69 skills: full routing, sources, setup, which Python runs what |

This agent never opens or changes the website repos; website facts come from `Facts_Bank.md` and the founders.
