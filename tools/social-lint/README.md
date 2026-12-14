# social-lint: local checks for captions, hooks and reel scripts

Seven dependency-free Python tools taken on 2026-12-05 from Jake Schincariol's
`instagram-agent-skill` and `linkedin-agent-skill` (MIT, `LICENSE` here). They run on
this machine, on our text; nothing is uploaded. Their skills' "the user posts it"
rule does not apply to us: approved work still goes out through Claude in Chrome
(`../../Posting.md`).

On Windows, always run them as `python -I -X utf8 <tool> ...` (emoji crash the
default console encoding otherwise). Paths below are from the agent folder.

| Tool | Command | Use in the weekly run |
| --- | --- | --- |
| `caption.py` | `python -I -X utf8 tools/social-lint/caption.py caption.txt --keywords "small business india"` | Step 8 and 11, every Instagram caption: prints exactly what the feed shows before "... more" (125 characters) and checks hashtags (cap 5), links and emoji. For LinkedIn add `--truncate 200`. |
| `humanize.py` | `python -I -X utf8 tools/social-lint/humanize.py draft.txt --report` | Step 9, before `authenticity-critic`: strips invisible characters, em dashes and curly quotes, and swaps stock words (`slop.json`). Read the report; never accept a swap that changes meaning. |
| `detect.py` | `python -I -X utf8 tools/social-lint/detect.py draft.txt` (or `before.txt after.txt`) | Step 9: five-check score. Advisory, not a gate. |
| `hookscore.py` | `python -I -X utf8 tools/social-lint/hookscore.py hooks.txt` (one hook per line) | Step 7: a floor, not a picker. Drop any hook with a dealbreaker or under 40. Do not pick the winner by score. |
| `beats.py` | `python -I -X utf8 tools/social-lint/beats.py script.txt --target 15 --wpm 165` | Step 10, every reel and LinkedIn video script: hook past 3 s, beats over 4 s, no loop. For on-screen text with no voice, use `--wpm 200` (our 0.3 s a word floor, `patterns.md` F2). |
| `swipe.py` | `python -I -X utf8 tools/social-lint/swipe.py captured.tsv --out swipe.md` | `trend-researcher`: rank reels it read by hand by views over each account's own median, not raw views. Never scrape to fill it. |
| `hooks-instagram.json`, `hooks-linkedin.json` | reference | 26 and 21 hook formulas (template, example, how it gets ruined). Read with `hook-generator`; our `Critic.md` and `Reach_Playbook.md` section 4 still decide. |

## Where our rules win

- **No CTA is right for TOFU and MOFU.** `caption.py` warns "no call to action" on every post without an ask. Ignore it unless the post is BOFU (`Content_Strategy.md` section 4).
- **No contractions is our voice.** `detect.py` scores VOICE lower without contractions. Outside posts tagged `T3:on`, that low VOICE score is expected (`Voice.md`). Judge burstiness and specificity; ignore VOICE.
- **Specificity counts digits and names only.** A wit post with no number can be fine. A signature post that scores under 30 on SPECIFICITY usually needs a real date, number or named thing from `Facts_Bank.md`. Never invent one to raise the score.
- **The hook scorer's own test**: it catches bad hooks (AUC 0.83) but picks winners no better than a coin (AUC 0.56), and it under-scores wit hooks. Our own `Post_Log.csv` numbers decide what wins.
- **Hashtags**: `Platforms.md` wins (Instagram up to 5; LinkedIn 0 to 2).
- `slop.json` is ours to edit. Add terms the founders strike out (`style-memory`), with the date.

Changes made on import: `swipe.py` reads `hooks-instagram.json` from this folder.
