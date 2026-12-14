# W3-L5: The Rules, Rule 2: risky steps wait for a person, step by step

Platform(s): LinkedIn · Bucket: MOFU · Lane: standard · Series: The Rules, Rule 2 of 5 · Planned: Fri 18 Dec 11:03
Rides: evergreen series (Content_Plan W3-W6) · Stale after: none · Audio: none (document) · Voiceover: none
Test tags (`Experiments.md`): T1:standard T2:carousel
Signals used: none · Sources for every claim: `Facts_Bank.md` D rules 1 to 3 (risky actions need a person to sign off; before it sends or changes anything the agent shows the exact draft or change and the person says yes, edits it or says no)

## Narrative strategy (`narrative-strategy`)

Core idea: an agent reads by default; before it sends or changes anything it stops, shows the exact draft or change, and a person decides. · Why now: series day. · Primary audience: founders building with AI (A) · Reader takeaway: what a real sign-off step looks like. · Opening approach: series masthead cover, then answer-first · Story arc: the rule, four steps, what the person sees, the written limit, why it matters, closing line. · Proof points: our own rule (Facts_Bank D). · Safe claims: as Facts_Bank D. · Avoid claims: that the agent is "safe", "never fails", any product or client, "100% accurate". · Required evidence: none. · Media: carousel 7 slides, `signature`, slide 6 `paper`, `masthead` cover, `limit` slide. · CTA intent: none (MOFU). The example screen is labelled placeholder data.

## Hooks considered (all go to `Hooks.md`)

1. "Risky steps wait for a person." (answer-first, 30.0; series cover)
2. "An agent that can send can send the wrong thing." (contrarian, 37.2; on slide 6 only, because W1-L2 used a close line)
3. "Before an AI sends anything, it has to stop and ask." (problem-first, 48.0)
Chosen: 1 as the cover, with the topic in plain words in caption line 1, because the series cover keeps the rule wording.

## LinkedIn caption

The Rules, Rule 2: risky actions need a person to sign off. Here is how the sign-off runs, for founders building with AI agents.

An agent reads by default. The risk starts when it wants to send or change something.

So it stops. It shows the exact draft or the exact change, in full. Then the person says yes, edits it, or says no. Nothing is sent before that.

The stop is one of the five limits we set before any code, and the carousel walks through it step by step.

We write the stop in before we write the send.

## Instagram caption

Not used (LinkedIn post; any Instagram twin is made by the Instagram drafter).

## First comment (optional, `pinned-comment`)

None (MOFU, no link).

## Alt text

Seven slides for The Rules, Rule 2 of 5: risky actions need a person to sign off. Four steps: the agent reads, stops, shows the exact draft or change, and a person says yes, edits it or says no. An example screen asks Send this to all customers? with Edit and Yes, send buttons (placeholder data).

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` to `slide-07.png`, `carousel.pdf`, `contact-sheet.png` | `spec.json` (engine, `signature`, slide 6 `paper`) | lint: 0 issues. Document title: "The Rules, Rule 2: risky steps wait for a person" |

## Checks

- authenticity-critic: drafter pre-check only (claims are Facts_Bank D rules 1 to 3). Independent critic ran 2026-12-11 and its findings were fixed in this pass; second critic round pending.
- Fixes applied: caption closes on "We write the stop in before we write the send."; slide 2 "Not the agent. Not the model. A person." replaced by "The agent proposes. A person decides."; "Reading changes nothing" line removed; no "not X, it is Y" phrasing left.
- Lint: humanize.py --report and caption.py --truncate 200 re-run; render lint 0 issues.
- Never list (`Facts_Bank.md` F): 0 hits
- Founder decision:
