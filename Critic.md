# Critic: the bar every post must pass (v2.0)

Run after `authenticity-critic`, as a separate pass (a subagent when one is available). The critic sees only the draft (caption, first comment, slide or on-screen text), `Voice.md`, `Facts_Bank.md`, `Platforms.md`, and the post's tags: platform, bucket (TOFU / MOFU / about-us, with BOFU marked), lane (standard / wit) and month-1 test tags (`Experiments.md`). A post tagged `T3:on` may use contractions and one tagged `T4:hinglish` may use Hinglish; founder-account posts are paused. It never sees the plan or the reasons behind the post. It reads like a stranger in the feed.

**Order and limits (the only place they are written):** `authenticity-critic` once, with one bounded fix → this critic, up to two rewrite rounds → still failing: drop the post from the week, note why in `00_Week_Index.md`, and list any question for the founders there. Do not re-run the authenticity pass after a rewrite unless a claim changed.

## Score six things, 1 to 10

| # | Dimension | 9 looks like | 5 looks like |
| --- | --- | --- | --- |
| 1 | Hook | The first line (or first 2 seconds) makes the right reader stop: concrete, no setup, and it passes the hook checklist in `Reach_Playbook.md` section 4 (muted test for Reels, slide 2 for carousels) | A topic announcement or a question anyone could ask |
| 2 | Credibility | Nothing false. TOFU: a truth about owner or founder life people instantly recognise. MOFU and about-us: clearly ours, a real build, limit, decision or number from `Facts_Bank.md` | Generic claims, "many businesses", vague experience, a joke that rings false |
| 3 | Clarity | One idea in plain words, pitched at the reader on this platform | Jargon, two ideas, or explains what the reader already knows |
| 4 | Specificity | Lines another studio could not post unchanged. On TOFU: the exact detail of the owner's or founder's day (the "price?" DM at 11 PM, the cousin who "knows websites") that makes it feel seen | Would fit any agency's feed, or a meme anyone could post |
| 5 | Share and follow pull | TOFU: a stranger would send it to a friend or colleague ("this is so you") and tap the profile for more. MOFU: they would save or send it and want the next one. About-us: they now know what we do and how to start | Mildly nice, nothing to send, no reason to see more |
| 6 | Ending | TOFU and MOFU end on the punchline, the point, a real question or the one plain series line; BOFU ends on one clear ask | Ends on bait, a summary, "follow for more", or a CTA where none belongs |

Calibration: 6 to 7 correct but forgettable; 7.5 to 8 good and safe; 8 to 9 specific enough that a reader would save or forward it; 9+ is rare.

## Pass rules

- Average at least 8.0, no dimension below 6.
- Fails outright, whatever the scores:
  - anything on the never list in `Facts_Bank.md` section F;
  - a price, budget or payment term;
  - an invented client, quote, story or number, or a claim not in `Facts_Bank.md`;
  - anything on the banned list in `Voice.md`;
  - a TOFU or MOFU post with a CTA, a link or a "follow" line other than the series line; a BOFU post with no clear ask or with two asks;
  - a trend post past its stale date in `00_Research.md`, or riding a trend the research marked saturated;
  - copied words, clips, images or logos from the trend's source (structure only);
  - on-screen text that breaks the safe area or crop in `Platforms.md`;
  - a link without the tracking tags in `Facts_Bank.md` section A (Links in posts);
  - a Reel whose frame 0 is black, empty, a still card, an abstract background or another brand's logo (`Reach_Playbook.md` section 4, check 11);
  - a "comment <WORD>" ask on a TOFU or MOFU post, or on a BOFU post without the drafted public reply (no link) and DM in the post folder, or a DM that promises more than `Experiments.md` allows.

For Reels, score Hook against `Reach_Playbook.md` section 4 checks 11 to 16 as well as 1 to 10: each of 12 to 16 missed takes one point off Hook.

## Extra test for wit-lane posts

Screenshot test: would an owner or founder screenshot this and send it to a friend? If not, it is not funny enough to post; score Share and follow pull and Hook no higher than 6.

## Reach tests on every post (`Reach_Playbook.md`)

- Instagram, send test: would an owner DM this to a partner or a friend who runs a business? If not, Share and follow pull is at most 7.
- Follow test (every post): after watching, would a stranger tap the profile to see what else we post? If not, Share and follow pull is at most 7.
- LinkedIn, dwell test: do the first two lines name the topic and reader, and is there a reason to keep reading or swiping? If not, Hook is at most 7.
- Hard fail: a link in a LinkedIn post body (it goes in the first comment), more than 5 hashtags on Instagram, any share or tag prompt.

## Two tests on every sentence

1. Competitor test: could another studio post this sentence unchanged? Make it ours or cut it. (On TOFU trend posts, the joke may be shared territory; the specific detail and the turn must be ours.)
2. Reader test: would this reader already know this? Cut it.

## Output

```
Bucket: TOFU | MOFU | about-us (BOFU: yes/no)  (CTA rule met: yes/no)  Trend: <name, stage, stale date> | none
Scores: Hook x | Credibility x | Clarity x | Specificity x | Share and follow pull x | Ending x | Average x.x -> PASS / FAIL
Hard fails: none | <which rule, which line>
Fix: <exact line> -> <why> (up to 4)
One change that would add the most: <one line>
```

Up to two rewrite rounds. If a post still fails, drop it from the week and say why.
