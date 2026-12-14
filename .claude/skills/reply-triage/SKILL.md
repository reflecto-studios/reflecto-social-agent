---
name: reply-triage
description: Sort the comments under our own LinkedIn and Instagram posts into buckets, then draft replies in value order (keyword, lead, substance, question, peer, support, noise), and flag questions that deserve their own Reel. Use for "draft replies", the 1-hour and 24-hour comment checks in Posting.md, or any thread under our posts.
---

# reply-triage

Adapted 2026-12-05 from `li-reply` and `ig-reply` (Jake Schincariol, MIT). Our rules win: `Voice.md`, `Facts_Bank.md`, `Posting.md`, `Experiments.md` (what the DM may promise).

Replies under our own post are more interactions on it, and replies in the first hour do most of the work. Comments are not equal, so sort before writing.

## Input

The comments, pasted by a founder or read in Claude in Chrome on our own post. Keep handles; never copy commenters' personal details into any file except `Leads.csv`.

## Triage first (say the counts)

| Bucket | What it is | What it gets |
| --- | --- | --- |
| KEYWORD | The word a BOFU post asked for | One warm public line each (not copy-paste), then the promised DM, sent by hand after a founder's yes. No bot. |
| LEAD | Someone describing a problem we solve | A real answer in public, then one sentence offering help. Log it with "log a lead". |
| SUBSTANCE | Adds data, disagrees, extends | The longest reply on the thread |
| QUESTION | A question many people have | A reply, and if it has real demand (likes, repeats), flag it as a **Reel reply** idea for next week's plan (Instagram attaches the comment as a sticker and notifies the asker) |
| PEER (LinkedIn) | An account worth being seen next to | A reply that gives them something |
| SUPPORT | "Great post", an emoji, a tag | A like and 3 to 8 words at most |
| NOISE | Pitch, spam, bad faith, bait | Nothing. Hide abusive comments only with a founder's yes. |

Write in that order and stop when the value stops.

## How to reply

- Answer the actual question in the reply; do not send people to DMs for an answer they could have had.
- Their name once, at the start, no exclamation mark. Match their length.
- To a critic: concede the true part in their words, then hold the line once. Never delete, never reply twice on the same thread.
- To a lead: answer fully in public; the door is one sentence, an offer of help, not a pitch. Links only per `Posting.md` (tagged contact or booking link, in DMs or first comments).
- As the studio ("we"); no founder names; no invented results.

## Output

```
REPLIES  ·  <post id>  ·  <n> comments  ·  <counts per bucket>

LEAD
@handle: "<their comment>"
> <reply>

QUESTION -> REEL REPLY
@handle: "<question>"  (<likes> likes): add to next week's ideas

NOISE (<n>) skipped.
```

Run the drafts through `tools/social-lint/humanize.py --report` and the never-list check. After a founder's yes, Claude posts them in Claude in Chrome (`Posting.md` step 3).
