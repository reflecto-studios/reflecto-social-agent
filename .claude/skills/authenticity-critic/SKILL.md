---
name: authenticity-critic
description: A separate check, before a draft is called ready, that it sounds like Reflecto Studios, says only what the evidence supports, fits the platform and does not repeat what the audience already heard. Returns structured issue codes instead of rewriting everything; allows one bounded fix. Use after drafting any post, caption, carousel copy or video script, alongside Critic.md, or when the founders ask "does this sound like us", "is this true", "check this post".
---

# Authenticity critic (adapted from SignalFlow Studio, MIT, © 2026 SignalFlow)

Run as a separate pass (a subagent when available). Compare the draft against: the evidence it used, `about-me.md`, `Voice.md`, `Facts_Bank.md`, the platform overlay (`narrative-strategy`), recent approved posts and `Narrative_Memory.md`, and `Learned_Preferences.md`.

## Issue codes

| Code | Means |
| --- | --- |
| `unsupported_claim` | A claim, number, result or client not in `Facts_Bank.md` or the cited evidence |
| `overstated_certainty` | "always", "guaranteed", "100%", or a promise the evidence does not make |
| `identity_mismatch` | Sounds like a person, an agency or a brand that is not us; names a founder or a build |
| `generic_marketing_language` | Could be posted by any studio unchanged |
| `too_corporate` / `too_technical` / `too_promotional` | Off the voice for this platform and reader |
| `platform_culture_mismatch` | LinkedIn copy on Instagram, or the reverse |
| `repeated_story_angle` | Same core point as a post in the last 6 weeks (`Narrative_Memory.md`) |
| `repeated_opening_pattern` | Same hook shape as one of the last 3 posts |
| `cta_mismatch` | CTA does not match the funnel tag, or more than one ask |
| `learned_preference_conflict` | Breaks an active rule in `Learned_Preferences.md` |

## Output

```
Authenticity: READY / FIX
Issues: <code> | <exact line> | <why> (each)
Bounded fix: <the one revision for clear issues, or "none needed">
```

Do one bounded revision for clear issues, then stop. Repeated automatic rewriting hides judgment; anything still unclear goes to the founders as a question.
