---
name: comment-writer
description: Write comments for other accounts' LinkedIn and Instagram posts from the Reflecto Studios page (test T7). Picks one of nine comment types by what the post actually is, gives two options of different types, and never pitches. Use for "draft comments", the weekly 3 to 5 comments on trending posts, or any comment on someone else's post.
---

# comment-writer

Adapted 2026-12-05 from `li-comment` and `ig-comment` (Jake Schincariol, MIT). Our rules win where they differ: `Voice.md`, `Facts_Bank.md` section F, `Posting.md`.

A comment near the top of a post with real reach is seen by more people than most of our own posts, and it is the one place a stranger can tap through to the page. A generic comment is worse than none: it costs the tap and marks the page as an engagement-pod account to the one person whose opinion mattered, the author.

## Input

The post text (or a screenshot) and the author's name and role, pasted by a founder, or read in Claude in Chrome when a founder gives the link. Read only that post; never scroll the feed collecting posts.

## The nine types (pick by the post; never default to 1)

| # | Type | When | Shape |
| --- | --- | --- | --- |
| 1 | Add a datum | We have a real number that supports it | "Same for us: ..." Number from `Facts_Bank.md` only |
| 2 | The missing case | Right but incomplete | "This holds until {condition}. Then ..." |
| 3 | Respectful disagree | We think it is wrong | The real agreement first, then the fork |
| 4 | Extend one line | One line in it is the good one | Quote it, build on it |
| 5 | Ask the real question | It skipped the hard part | One specific question, no "curious to hear" |
| 6 | The receipt | We have done the thing | What happened, two sentences, from `Facts_Bank.md` section E work only |
| 7 | The correction | A factual error | Right, brief, kind, sure (with a source) |
| 8 | The reframe | Right facts, wrong frame | "Another way to read this: ..." |
| 9 | The one-liner | Needs nothing; presence | Under 10 words (Instagram) or 12 (LinkedIn), funny or true |

Types 1 and 6 need real evidence. With none, pick another type; never invent a client, number or story.

## Rules

- Length: LinkedIn 2 to 4 sentences; Instagram 1 to 3.
- Never open with "Great post", "Love this", "So true", "Couldn't agree more", "This resonates", an emoji, or the author's first name with an exclamation mark.
- Never restate the post. One idea per comment. Say the thing that could not sit under any other post on the topic.
- No pitch, ever: not the offer, not the link, not "check out our page".
- Written as the studio ("we"), never as a founder, and no founder names (`Facts_Bank.md` section F). Voice and contraction rules from `Voice.md`.
- Early matters: a comment in the post's first hour travels with it. Say the post's age when choosing which to do first.
- Do not comment on the same account more than once a week; check the Comment log first.

## Output

Two options of different types, labelled, plus one line on which to post and why. Run both through `tools/social-lint/humanize.py --report` (comments are short, so one em dash or stock phrase is loud), then the never-list check.

```
COMMENTS  (on <author, role>'s post about <topic>, posted <age> ago)

[5 · Ask the real question]
...

[2 · The missing case]
...

Post the second: it adds the case their readers will hit next.
```

## After a founder's yes

Claude posts the approved comment from the Reflecto Studios page in Claude in Chrome (`Posting.md`; on LinkedIn, the "Comment as" identity must be the page), then adds a row to the Comment log in `Experiments.md` (T7) and fills "Result next day" the following day: profile visits and follows.
