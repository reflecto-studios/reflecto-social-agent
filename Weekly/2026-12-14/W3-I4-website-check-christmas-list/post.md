# W3-I4: The website check, "Your website's Christmas list" (carousel)

Platform(s): Instagram (carousel only; no story, no link sticker) · Bucket: about-us (BOFU yes) · Lane: standard · Series: none · Planned: Thu 17 Dec 11:35 IST
Rides: `00_Research.md` 2 and 8 #10 (Christmas list format, rising, Later, added 4 Dec) · Stale after: 24 Dec · Audio: a quiet licensed track added in the app; candidate "Deck the Halls (Jazz)" (seasonal peak, CreatorDB week of 9 Dec), the founder checks it is licensed · Voiceover: none
Test tags (`Experiments.md`): T5:website-check T2:carousel
Signals used: none · Sources for every claim: `Facts_Bank.md` B (website check: five fixes in writing within two working days, free, no call needed, at most 3 a week)

Status: **blocked** on founder inputs (go-ahead on the website check, who writes the fixes, approval of the CHECK reply and DM). One ask only: Comment CHECK.. Carousel is rendered with 0 lint issues.

## Narrative strategy (`narrative-strategy`)

Core idea: the website check offered as a Christmas wish list whose items are five things a real check looks at (the Raag Tea Co. mistakes live only in W3-I1 and W3-L1). · Why now: year-end sale season; the T5 test date for Instagram is 17 Dec. · Primary audience: D2C owners (B1), then other business owners · Reader takeaway: what the check is, what they get, how to ask. · Opening approach: personified (the website writes its list); slide 2 is the second hook ("Dear owner,"). · Story arc: hook, the list, why you cannot see it yourself, the three steps, what you get, the small print, the one ask. · Proof points: the offer itself (`Facts_Bank.md` B). · Safe claims: send your site, five fixes in writing within two working days, free, no call needed, at most three a week; later requests get a date. · Avoid claims: any result; who writes the fixes (open input; wording says "we"); a price; "free consultation"; any link in the caption. · Media: carousel 1080 x 1350, 7 slides, `signature` with one `paper` slide, music added in the app. · Platforms: Instagram; LinkedIn has its own poster (W3-L3). · CTA intent: one ask only, "Comment CHECK" (the T5 exception in `Critic.md`, with the public reply and DM drafted below).

## Hooks considered (all go to `Hooks.md`)

Slide 1 (cover) options:
1. **personified.** "Your website has five things on its Christmas list" (cover title: "Your website's Christmas list", sub "Five fixes it has been patient about.") (hookscore 54.8 OK)
2. **number-first.** "Five fixes your website has been waiting for" (55.4 OK)
3. **answer-first.** "Send us your site. Five fixes, in writing, within two working days." (53.4 OK)

Chosen: 1, the rising Christmas-list format with the offer inside; the number and the offer arrive on slides 2 and 5. No dealbreakers.
Slide 2 hook (works alone when re-served): the notes card "Dear owner, this year I would like: a menu with no dead links; a phone number I can tap; a returns line in plain words; a page that loads fast on a phone; a price I can see."

## Carousel spec

Source: `spec.json` (this folder). Render: `python design-system/engine/render.py Weekly/2026-12-14/W3-I4-website-check-christmas-list/spec.json` gave 7 slides, 0 lint issues (re-rendered 2026-12-11 after the wishes changed; contact sheet looked at, slide 2 fits the notes card).

| # | Layout / theme | Words |
| --- | --- | --- |
| 1 | cover, signature | "Your website's Christmas list" / "Five fixes it has been patient about." |
| 2 | notes, signature | Dear owner, this year I would like: five wishes (no dead menu links, tappable phone number, plain returns line, fast mobile page, visible price) |
| 3 | statement, signature | "You know your site too well to see what is on its list." / "A new visitor does not know where things should be." |
| 4 | steps, paper (the act break) | Three steps, no call: Comment CHECK, Send your site, Get five fixes |
| 5 | data, signature | 5 / fixes, in writing, within two working days / No call needed. |
| 6 | list, signature | Free, and no call needed; At most three checks a week; Later requests get a date, not silence |
| 7 | cta, signature | "Comment CHECK and we will DM you" / pill "Comment CHECK" / "How to send your site, by DM." |

## Instagram caption

Your website's Christmas list: five fixes it has been waiting for. Comment CHECK and we will DM you how to send your site.

The website check is simple. Send us your site and we reply with five fixes in writing within two working days. It is free and needs no call. We do three checks a week at most, so comment early.

Not sure what is on your list? A menu with no dead links, a phone number you can tap, a returns line in plain words, a page that loads fast on a phone and a price you can see are a good start for any D2C store.

#websitedesign #d2cindia #smallbusinessindia #websitereview

Search phrase: "website check" / "D2C store". Lint: feed window 122 characters holds the hook and the ask; 4 hashtags; no links; 0 emoji; caption.py "READY" (one call to action). Note: the plan text said "we'll"; written "we will" to keep the no-contractions rule.

## Comment keyword rule, public reply (no link) and DM (APPROVED as drafted by the founders in chat, 2026-12-11; sent by hand in Claude in Chrome; the [date] for a full week is filled in by hand at send time)

Keyword: CHECK. No bot, monitor or auto-DM. Capacity: at most 3 checks a week; keep a count in `Leads.csv`.

Public reply when a slot is open (no link): "Thank you. We have sent you a DM with how to send your site. If it is in your message requests, accept it there."

Public reply when this week's three slots are full: "Thank you. This week's three website checks are taken, so we have put your name down for the week of [date]. We will DM you then."

DM, slot open: "Hi [their first name], thank you for asking. The website check is simple: reply here with the link to your site, and tell us the one thing that worries you most about it. Within two working days we send back five fixes, in writing. It is free and needs no call. We do three a week at most."

DM, slot full: "Hi [their first name], thank you for asking. This week's three website checks are taken. Your spot is the week of [date]: reply here with your site link whenever you are ready and we will send five fixes in writing within two working days of that date."

One next step in the DM: reply with the site link. No form link, no Calendly, no second link anywhere in this post (caption, reply, DM). If someone asks for a call, a founder answers by hand; nothing is drafted here.

The DM promises only what `Experiments.md` allows (five fixes in writing, two working days, at most 3 a week). It names no one at the studio. [their first name] is the commenter's name, filled by hand.

## Story plan

None. The earlier story with a link sticker and a poll was removed after the critic pass because BOFU gets one ask (Comment CHECK) and no second link.

## Cover frame plan

Slide 1 is the cover and the grid tile: lime marker on "Christmas list", centre-safe in the 3:4 grid crop.

## Alt text

Slide 1: "Your website's Christmas list. Five fixes it has been patient about." Slide 2: a notes card, Dear owner, this year I would like a menu with no dead links, a phone number I can tap, a returns line in plain words, a page that loads fast on a phone, a price I can see. Slide 3: you know your site too well to see what is on its list. Slide 4: three steps, comment CHECK, send your site, get five fixes. Slide 5: five fixes, in writing, within two working days, no call needed. Slide 6: free, at most three checks a week, later requests get a date. Slide 7: comment CHECK and we will DM you how to send your site.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` to `slide-07.png`, `carousel.pdf`, `contact-sheet.png` | `spec.json`, 1080 x 1350 | rendered, lint: 0 issues. Add music in the app |

## Checks

- authenticity-critic: not run by the drafter; pending.
- Critic.md: independent critic ran 2026-12-11 and its findings were fixed (new five wishes, one ask only, story link sticker and form link and Calendly removed from the DM, public reply link-free); second critic round pending. Drafter pre-check only: BOFU yes, CTA rule met (one ask, "Comment CHECK", with the link-free reply and a link-free DM drafted here). No hard fail: no price, no link in the caption, DM within `Experiments.md`.
- Never list (`Facts_Bank.md` F): 0 hits in slides, caption, replies, DM, alt text and file names.
- Inputs needed from the founders (go-ahead on the offer given 2026-12-11; the writer is a founder per T5; replies and DM texts APPROVED 2026-12-11; still open: the audio licence in the app, and the date is filled in by hand if a week fills up). Original list: (1) go-ahead on the website check for 17 Dec, (2) who writes the five fixes and the reply capacity for the week, (3) approval of the public replies and the DM, (4) the next-week date to use when slots are full, (5) licence check of the carousel music.
- Founder decision:
