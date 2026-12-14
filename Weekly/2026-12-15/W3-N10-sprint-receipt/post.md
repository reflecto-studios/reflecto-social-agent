# W3-N10: Sprint receipt, "Features shipped:" (poster)

Platform(s): LinkedIn · Bucket: TOFU (BOFU no) · Lane: wit · Series: none · Planned: Sun 20 Dec 2026, 11:00 to 11:59 IST
Rides: evergreen · Stale after: none · Audio: none
Test tags (`Experiments.md`): none set (week index not edited)
Signals used: none · Sources for every claim: no statistics, client, result or price is claimed; the advice is general practice. Every person, business, file and date on screen is made up.
Single image post.

## Narrative strategy (`narrative-strategy`)

Core idea: a full week can ship almost nothing. · Why now: approved plan, 20 Dec · Primary audience: founders and product builders · Reader takeaway: name what a user will be able to do before the week starts · Opening approach: a printed receipt of a week · Story arc: one poster: 40 hours itemised, then the one thing shipped · Proof points: none needed · Safe claims: a made-up week; the joke is on builders, us included, never on clients · Avoid claims: any claim about our own delivery speed · Required evidence: none · Media: own SVG thermal receipt on a terrazzo counter · Platforms: LinkedIn · CTA intent: a question about the reader's last sprint (closes the caption)

## Hooks considered (all go to `Hooks.md`)

1. 40 hours, one "Coming soon" badge. 2. This sprint shipped one "Coming soon" badge. 3. We printed the receipt for a very busy week. · Chosen: 1, number first (hookscore 50.6; 2 and 3 scored under 40). The shipped item is not in `Narrative_Memory.md`

Not added to `Hooks.md` (shared file, not edited).

## LinkedIn caption

40 hours, one "Coming soon" badge.

The week is made up. The receipt has five standups, four quick calls, a meeting to plan the meeting, an estimate of the estimate and a heroic refactor that nobody asked for. Every one of those hours is accounted for.

We build software, so we are allowed to laugh at how a busy week can produce a badge that announces the work instead of the work.

Our rule of thumb for the real thing: before the week starts, write one sentence that says what a user will be able to do by the end of it that they cannot do today. If the sentence is hard to write, the week is at risk of becoming this receipt. Meetings and tidying still happen, but they sit under that sentence instead of replacing it.

What was on your last sprint receipt?

## Instagram caption

Not planned for Instagram.

## First comment (optional, `pinned-comment`)

None (no link).

## Alt text

A thermal-printer receipt from The Sprint Counter, one made-up week, Monday to Friday: 5 standups, 4 quick calls, a meeting to plan a meeting, an estimate of an estimate, 9 tickets renamed, 31 cards moved on a board, works on my laptop, an unrequested refactor. Total 40 hours. Features shipped: 1 "Coming soon" badge. No exchange. No refund.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `poster.png` | 1080 x 1350, `python build.py` | own HTML/SVG art, smallest text 28 px or larger; script lint 0 issues; pages looked at by eye |

## Checks

- humanize.py --report: clean (0 artefacts, 0 tells)
- caption.py (200 character window): first line lands whole; one warning, "no call to action", expected for a non-BOFU post
- hookscore.py: chosen hook 50.6, no dealbreaker
- Caption length: 145 words, no link, no hashtags
- authenticity-critic: not run · Critic.md: not run (the drafter does not run its own critic pass)
- Never list (`Facts_Bank.md` F): 0 hits
- Founder decision: <approve / edit / drop + note, date>
