---
name: signal-scout
description: Find what is worth posting about in the studio's real work, instead of inventing topics. Turns signals (website changes the founders mention, new builds, shipped features, founder notes, screenshots in Assets/, client-safe milestones, lessons) into scored content opportunities with angles, a media recommendation and an honest "skip" when nothing is worth it. Use when the founders say "what should we post", "find post ideas from our work", "scan for signals", "anything worth posting this week", or at step 2 of the weekly run in CLAUDE.md.
---

# Signal scout (adapted from SignalFlow Studio's content-intelligence model, MIT, © 2026 SignalFlow)

The rule: consume the evidence created by work; do not ask the founders to manufacture content inputs. A signal is evidence, not copy.

## 1. Gather signals (read only)

Look at, in this order, and only what exists:
1. `Signals.md` in the agent folder: signals already logged and their status.
2. Founder notes in chat, `Inputs_This_Week.md`, new files in `Assets/` (see `Assets/README.md`).
3. Website or product changes only as the founders describe them (or the live public site if they point to a page). Never open, read or audit the code repos (`main-homepage`, `admin-leads-marketing`); the founders keep the website separate from this agent.

For each new signal, append a row to `Signals.md`: date seen, source, kind (feature, fix, milestone, lesson, launch, build, process, thought), one-line summary, privacy (public / client-safe after anonymising / private), status `new`. The same event seen twice is one signal.

## 2. Turn signals into opportunities

Group related signals. For each candidate, score 1 to 5 on: freshness, importance to our audiences (`Content_Strategy.md` section 2), novelty against `Narrative_Memory.md`, evidence strength (can we show a real screen, number or decision?), fit for an about-us post (since 2026-12-03 signal-scout feeds the 10% about-us share; reach posts come from `00_Research.md`), visual or demo potential, platform fit, repetition risk (penalty), production effort (penalty), privacy constraints (block if private).

Write the score breakdown in words, so a founder sees why it was recommended or skipped. A score is not permission to publish.

## 3. Output

For the top 3 to 5 opportunities:

```
Opportunity: <title>
Signals: <rows from Signals.md>
Why now: <one line>
Angles: A) ... B) ... C) ... D) Something else (founders' call)
Best for: LinkedIn / Instagram / both, and why
Media it needs: none / existing screenshot / edited screenshot / carousel (design-system) / demo recording / reel (templates/video)
Evidence ready: yes / needs <exact input>
Score: <total> (<breakdown in words>)
```

Then list signals deliberately skipped, with the reason. If nothing passes, say: "No worthwhile post recommended from this week's work." Do not pad with generic tips.

## Rules

- Nothing from `Facts_Bank.md` section F. Describe work by type and outcome.
- Client work stays anonymous; anything that could identify a client is `private` until a founder clears it.
- Mark each used signal `converted` (with the post id) or `ignored` in `Signals.md`; ignoring is a valid decision.
