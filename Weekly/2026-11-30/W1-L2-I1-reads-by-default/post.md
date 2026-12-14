# W1-L2 and W1-I1: it reads by default

Platforms: LinkedIn (W1-L2, Fri 4 Dec 2026, 09:30 IST, document post) then Instagram (W1-I1, Sat 5 Dec 2026, 12:30 IST, carousel) · Funnel: MOFU (no ask, no link) · Lane: standard · Theme: `signature` · Pillar: 2 (AI with the limits written first)
Test tags (`Experiments.md`): T1:standard T2:carousel T9:am (both)
Signals used: the home page limits (`Signals.md`, converted for W0) · Sources for every claim: `Facts_Bank.md` D (rules 2 and 3, home page wording), E (the AI assistant that answers from a company's own knowledge: citations, never context the person is not cleared for)

## Narrative strategy (`narrative-strategy`)

Core idea: read-only by default is the simplest safety rule for an AI that touches business data: reading never reaches a customer, sending can, so sending waits for a yes. · Why now: the trailer and launch carousel stated the rule; this is the first post that explains it (`Narrative_Memory.md`: "each rule as its own post with a real example"). · Primary audience: founders (LinkedIn), owners (Instagram). · Reader takeaway: the read / write split, and three questions to ask any AI vendor. · Opening approach: problem-first. · Story arc: the risk, the split, what each side covers, what happens when it needs to write, a sample yes, one we built, three questions, the rule. · Proof points: the AI assistant we built (citations, never shows people what they are not cleared to see). · Safe claims: `Facts_Bank.md` D and E. · Avoid claims: that read access is risk-free (slide 2 says reading does not reach a customer, not that it is harmless); any client or user count. · Media: 8-slide carousel; the same PNGs for Instagram, `carousel.pdf` for LinkedIn. · CTA intent: none (MOFU, ends on the rule). · Send test: slide 7 (three questions to ask any AI vendor) is the part an owner forwards to a partner.

## Hooks considered (all go to `Hooks.md`)

1. An AI that can send can send the wrong thing. (chosen: problem-first, concrete, the payoff arrives on slide 2)
2. Our AI reads by default. Here is what that means for your data. (plain, but a topic announcement)
3. Three questions to ask before any AI touches your business data. (list-promise; used as slide 7 instead)

Slide 2 hook (re-serve case): "Reading does not reach a customer. Sending does." works on its own.
Hook checklist (`Reach_Playbook.md` section 4): concrete noun (AI, the wrong thing) · payoff by slide 2 · no hype, no name-drops · every claim in `Facts_Bank.md` · pass.

## LinkedIn caption (W1-L2, document post)

Document title: It reads by default: what read-only means for your data

An AI agent that can send can send the wrong thing. So ours start read-only with your business data: they look things up, inside the access the work needs, and anything that messages a customer, changes a record or moves money waits for your yes.

The reason is simple. Reading does not reach a customer. Sending does. So we split the two before we write any code: the agent can read orders, bookings and your FAQ, and it can draft a reply for you to check. To send or change something, it shows you the exact draft and asks for your yes, and risky steps such as refunds or bulk messages wait for a person to sign off.

One we built answers questions from a company's own documents. Every answer comes with a source, and it never shows anyone what they are not cleared to see.

If you are adding AI to your product or your operations next year, slide 7 has the three questions we would ask any vendor, us included.

#AIAgents

(165 words. No link, no CTA: MOFU.)

## Instagram caption (W1-I1)

An AI that can send can send the wrong thing. Ours reads by default: sending a message, changing a price or issuing a refund needs your yes. 🔒

If you are thinking about an AI agent for your small business, this is the first thing to check: what can it read, what can it send, and who says yes before it does.

Swipe to slide 7 for the three questions to ask any AI company, us included.

#aiautomation #smallbusinessindia #jaipurbusiness

(Search phrase: "AI agent for your small business". 67 words.)

## Alt text (per slide)

1. An AI that can send can send the wrong thing. So ours start read-only. Here is what that means for your data.
2. Reading does not reach a customer. Sending does. So we treat the two very differently.
3. Read what it needs, write with a yes. It can read, inside what the work needs: look up an order, read your FAQ and price list, find a booking in your sheet, draft a reply for you. Only with your yes: message a customer, change a price or record, issue a refund, delete anything.
4. When it needs to write, it asks first: it shows you the exact message or change; you decide yes, edit or no; limits still hold even with a yes; risky steps such as refunds and bulk messages wait for a person to sign off.
5. Sample chat, not a real customer. You: tell the guest their pickup moved to Friday. Agent: draft, your pickup is now on Friday, send it? You: yes, send. Agent: sent.
6. One we built answers from a company's own documents, with a source every time, and never shows anyone what they are not cleared to see.
7. Before any AI touches your data, ask these three: what can it read? What can it write or send? Who says yes before it does?
8. Rule 3 of the five we write first: it reads by default. Writing or sending needs your yes.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `slide-01.png` to `slide-08.png` | `spec.json` | Instagram carousel in order; add a quiet music track. Lint: 0 issues |
| `carousel.pdf` | same | LinkedIn document post (8 pages) |

## Checks

- authenticity-critic (2026-11-29): FIX, overstated_certainty ("look things up freely", "Read freely"; `Facts_Bank.md` C says we ask only for the access the work needs). Fixed in the caption and slide 3.
- Critic.md W1-L2: Hook 7 | Credibility 8 | Clarity 8 | Specificity 8 | Usefulness 9 | Next step 8 | Average 8.0 -> PASS. Applied: the cover line as line 1 (Hook to 8), "next year" (it posts in December).
- Critic.md W1-I1: Hook 8 | Credibility 8 | Clarity 8 | Specificity 8 | Usefulness 8 | Next step 8 | Average 8.0 -> PASS. Applied: the cover line opens the caption. Send test: pass (slide 7).
- Founders confirmed 2026-11-29: our agents show the draft before sending (yes, edit or no). Slides 4 and 5 stay; now in `Facts_Bank.md` D rule 3.
- Never list (`Facts_Bank.md` F): 0 hits.
- Founder decision (W1-L2):
- Founder decision (W1-I1):
