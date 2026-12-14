---
name: style-memory
description: Learn the founders' preferences from how they review drafts, without guessing from one example. Logs feedback (approvals, edits, rejections, "too fast", "I would never say this"), compares the draft with the approved version to find what changed, and turns repeated evidence into explainable preferences in Learned_Preferences.md that the founders can confirm, edit or remove. Use after every founder review or correction, or when asked "what have you learned about our style", "remember this", "stop doing that".
---

# Style memory (adapted from SignalFlow Studio, MIT, © 2026 SignalFlow)

The founders should not have to configure every nuance. Their normal reviews teach the agent, in the open.

## 1. Log every review as a feedback event (in `Learned_Preferences.md`, section "Feedback log")

Sources: the Decision column of each `Weekly/<Monday>/00_Week_Index.md` (after "reviewed the week"), corrections in chat, and the 7-day numbers in `Post_Log.csv`.

- Positive: approved unchanged, approved with a small edit, the same kind of opening chosen again.
- Negative: rejected, regenerated, "too corporate / generic / technical / promotional / fast / loud", "I would never say this".
- Explicit: "do this more", "never use this phrase", "for Instagram be more fun".

## 2. Revision delta

When a founder edits before approving, compare the draft with the approved text (or the old and new video or design) and write what was removed and what was added, then one candidate preference. Example: removed announcement framing and generic excitement; added a problem-first opening. Candidate: "Prefer problem-first openings over announcements."

## 3. Hypotheses with evidence

Each preference has: the rule, scope (global / LinkedIn / Instagram / design / video / voiceover), evidence count, supporting and contradicting events, status:
- `candidate` after 1 signal (do not apply as a rule yet),
- `active` after 2 or more consistent signals, or 1 explicit instruction,
- `confirmed` when a founder confirms it,
- `rejected` or `superseded` when contradicted or replaced.

Never turn one example into a permanent rule. Explicit founder instructions become `active` at once.

## 4. Apply and explain

Before drafting or designing, read the active and confirmed preferences. Every preference must be explainable: show the rule, its scope, its evidence and the examples behind it, so a founder can confirm, edit, weaken or remove it. Design and motion preferences are also mirrored in `design-system/02_Reference_Library/patterns.md`; voice rules that become permanent move into `Voice.md`.
