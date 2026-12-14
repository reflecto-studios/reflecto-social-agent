# W3-N1: The return trip (a parcel's round trip as a board game)

Platform(s): LinkedIn (document carousel, 7 pages) · Bucket: MOFU (BOFU no) · Lane: standard · Series: none · Planned: Tue 15 Dec 2026, 11:00 to 11:59 IST
Rides: evergreen · Stale after: none · Audio: none
Test tags (`Experiments.md`): none set (week index not edited)
Signals used: none · Sources for every claim: Facts_Bank H (D2C pains: returns on cash-on-delivery orders). The causes and checks are general practice, with no statistics and no claim about any client, courier or platform. The store (Gulmohar Goods) is made up and labelled.
Document title on LinkedIn: The Return Trip: a cash-on-delivery board game

## Narrative strategy

Core idea: every way a COD parcel comes back has a check that can catch it earlier. · Why now: approved plan, 15 Dec · Primary audience: D2C brand owners · Reader takeaway: nine checks to hold against your own order flow · Opening approach: the whole board, one glance · Story arc: board, checkout, the wait, the door, rule card, blank square, pass it on · Proof points: none needed · Safe claims: a check "can" catch a cause · Avoid claims: return rates, savings, guarantees · Required evidence: none · Media: own SVG board art (not the engine look, on purpose) · Platforms: LinkedIn · CTA intent: comment your cause; tag a D2C friend (last page)

## Hooks considered

1. A COD parcel can lose its way on nine squares.
2. Your D2C parcel has nine ways back. We drew them.
3. Nine ways a COD parcel comes back, as a board game.

Chosen: 1, because it names the parcel and the board in one short line (hookscore 56.0; 2 and 3 are under 50). Cover (slide 1): "The Return Trip / Why does a parcel come back?" Slide 2 hook: "At checkout".

Not added to `Hooks.md` (shared file).

## LinkedIn caption

A COD parcel can lose its way on nine squares.
If you run a D2C brand that ships cash on delivery, you have probably met most of them: a wrong phone number, a half-written address, an order nobody confirmed, a door that stays shut.

Each square comes with the check that can catch it, from a one-time code at checkout to a message on delivery morning. None of them is clever on its own. The work is making sure each one happens for every order, without somebody having to remember it.

Page 5 puts all nine checks on one card, so you can hold it against your own order flow and see which ones run today and which ones live in somebody's head. The store on the board is made up.

We left square 10 blank on purpose. What sends your parcels back that we have not drawn, and what would catch it?

## Instagram caption

Not planned for Instagram.

## First comment (optional)

None (no link).

## Alt text

A seven-page board game on a wooden table called The Return Trip. Page 1 shows a winding board from a made-up store: wrong phone number, incomplete address, wrong size, never confirmed, changed mind, took too long, nobody home, no cash ready, crushed box, a blank square marked your cause here, and back at the start with no sale. A drawn parcel is the game piece. Pages 2 to 4 give the check for each square: a one-time code, compulsory address fields, a size chart, a confirmation message, one-reply cancel, a delivery date, a delivery-morning message, the exact amount with a pay-online link, and a drop test for packaging. Page 5 lists all nine checks on one card. Page 6 is the blank square. Page 7 asks readers to tag a D2C friend.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `page-01.png` to `page-07.png`, `carousel.pdf`, `contact-sheet.png` | 1080 x 1350, `python build.py` | own HTML/SVG art; lint 0 issues; smallest text 28 px; lime only in the R mark |

## Checks

- humanize.py --report: clean (0 artefacts, 0 tells)
- caption.py (200 character window): first line lands whole; two warnings, "no number in window" (the hook says nine in words) and "no ask" (the ask closes the caption)
- hookscore.py: chosen hook 56.0, no dealbreaker
- Caption length: about 150 words, no link, no hashtags
- authenticity-critic: not run · Critic.md: not run · post-score built score (bar 9.0): not run, needs a separate scorer. The idea scored 8.12 (bar 8.5) before the "your cause here" fix, not re-scored
- Never list (`Facts_Bank.md` F): 0 hits
- Page 7 now reads "Send this to the D2C friend who should play it." (`Voice.md` bans "Tag someone who" endings); the URL was removed (not a BOFU post).
- Founder decision: <approve / edit / drop + note, date>
