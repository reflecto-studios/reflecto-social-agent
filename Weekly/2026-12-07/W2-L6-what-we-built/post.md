# W2-L6: Before 2026 ends: what we have built, by what each thing does

Platform(s): LinkedIn · Bucket: about-us (BOFU: no) · Lane: standard · Series: none · Planned: Sat 12 Dec 11:53
Rides: year-end recap season (`00_Research.md` 8 #17) · Stale after: 20 Dec · Audio: none (document) · Voiceover: none
Test tags (`Experiments.md`): T1:standard T2:carousel
Signals used: none · Sources for every claim: `Facts_Bank.md` A (what we do, capacity) and E (every build line, worded as allowed)

## Narrative strategy (`narrative-strategy`)

Core idea: the people who have watched our jokes now see what we actually build. · Why now: year-end recaps are everywhere this week; this is the week's one about-us post. · Follow reason: proof that the funny page is run by builders. · Bucket: about-us · Primary audience: founders (A) · Reader takeaway: what we build, in outcomes. · Opening approach: list-promise · Story arc: cover, five builds by what they do, who we are. · Proof points: Facts_Bank E only. · Safe claims: exactly the E wording. · Avoid claims: build names, client names, URLs, "a Reflecto client", user counts beyond E. · Required evidence: none. · Media: engine `carousel` PDF, 7 pages, `signature`. · Platforms: LinkedIn. · CTA intent: none (about-us, no ask: the T5 asks start 16 Dec)

## Hooks considered (all go to `Hooks.md`)

1. Cover: "Before 2026 ends: five things we have built, by what each one does."
2. Cover: "No build names. Just what each one does."
3. Caption line 1: "Five things we have built, described by what they do for the people using them."
Chosen: 1 for the cover, 3 for the caption; 2 is page 2.

## Document pages

1. Before 2026 ends: five things we have built. One replaced WhatsApp screenshots and spreadsheets.
2. A booking site, an AI assistant that cites its sources, an events platform and two automations, each told by what it does.
3. A safari booking site: every pre-booking question (zones, ticket details, timings) answered on one site that ends in a booking form or WhatsApp.
4. An AI assistant that answers from a company's own knowledge: every answer comes with a citation, and it never gives anyone context they are not cleared for.
5. A community events platform: one registration, UPI payment check and check-in flow instead of WhatsApp screenshots and spreadsheets. 3+ events, 500+ community members, 12+ partner organisations.
6. Two quiet automations: due invoices become follow-up tasks every morning, never twice; drivers confirm trips on WhatsApp and the trip sheet updates itself.
7. We build MVPs, AI agents and business websites for early-stage startups and growing businesses. An independent studio in Jaipur, two projects at a time.

## LinkedIn caption

Five things we have built, by what each one does.

If you are a founder deciding who should build your MVP, AI agent or website, this is the work behind this page.

A safari booking site that answers zones, ticket details and timings before a guest books. An AI assistant whose every answer cites its source. A community events platform that replaced WhatsApp screenshots and spreadsheets with one registration, payment check and check-in flow. And two automations nobody notices: invoice follow-ups that never repeat, and trip sheets that update when a driver confirms on WhatsApp.

We are an independent studio in Jaipur building MVPs, AI agents and business websites, two projects at a time.

## Alt text

A seven-page document listing what the studio has built by outcome: a safari booking site, an AI assistant with citations, a community events platform, an invoice follow-up automation and a WhatsApp trip-confirmation automation. The last page says the studio builds MVPs, AI agents and business websites in Jaipur, two projects at a time.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` ... `slide-07.png` | `spec.json` (engine `carousel` 1080 x 1350, `signature`) | lint: 0 issues. Page 7 adds the URL reflect-o.studio (brand rule); no copy change |
| `carousel.pdf` | same render | the LinkedIn document (7 pages) |
| `contact-sheet.png` | render check | not for posting |

## Checks

- authenticity-critic: READY. Issues: none (every build line uses Facts_Bank E wording or a shorter form of it; no names, URLs or "client"; studio line from A). Bounded fix: none needed.
- Critic.md (final round):

```
Bucket: about-us (BOFU: no)  (CTA rule met: yes, no ask)  Trend: year-end recap season, stale 20 Dec
Scores: Hook 7 | Credibility 9 | Clarity 8 | Specificity 9 | Share and follow pull 7 | Ending 8 | Average 8.0 -> PASS
Hard fails: none
Fix (round 1): cover "Before 2026 ends: five things we have built, by what each one does." -> adds "One replaced WhatsApp screenshots and spreadsheets." (a topic announcement; needs a concrete noun); page 2 "No build names. Just what each one does..." -> a list of the five that works as a hook on its own (it read as an internal rule); caption adds a second line naming the reader (founders) and the topic (MVP, AI agent, website) for the dwell test
One change that would add the most: a real screen (the safari site's booking step or the check-in flow, placeholder data) on page 3 or 5; one seam shown beats five described.
```

- Never list (`Facts_Bank.md` F): 0 hits
- Changed: cover gets a concrete second line; page 2 rewritten as a standalone hook; caption first line trimmed and a reader line added.
- Founder decision:
