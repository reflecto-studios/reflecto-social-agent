# Facts bank: what a post may claim (v1.1)

Written 2026-11-25 from `main-homepage/docs/POSITIONING.md`, `CONTENT.md`, `web/src/content/guardrails.ts` and `linkedin/page-copy.md` (in this agent folder). If a claim is not here, it does not go in a post. If the website changes, update this file first, with the date.

## A. The studio

| Fact | Wording allowed on social |
| --- | --- |
| What we do | We build MVPs, AI agents and business websites for early-stage startups and growing businesses. |
| Where | An independent studio in Jaipur, India. Rajasthan and India first, international projects welcome. |
| Who builds | You talk to the people who build your product. (Never "two founders", never names.) |
| Capacity | Two projects at a time. |
| Reply time | We reply to every enquiry within one working day. |
| Website | https://reflect-o.studio (contact: https://reflect-o.studio/contact) |
| Links in posts | Always tagged so enquiries can be traced to a post: `https://reflect-o.studio/contact?utm_source=<linkedin or instagram>&utm_medium=social&utm_campaign=<post id>` (Instagram bio: `utm_campaign=bio`). The visible text can stay the short `reflect-o.studio/contact` |
| Booking link (since 2026-11-30) | `https://calendly.com/reflecto-studios/intro-call`: a 30-minute Google Meet intro call, any day 12:00 to 21:00 IST. Tag it like the contact link: `?utm_source=<linkedin or instagram>&utm_medium=social&utm_campaign=<post id>` (Calendly keeps the tags on the booking). Visible text can be the short `calendly.com/reflecto-studios/intro-call`. How often to use it: `Content_Strategy.md` section 3 |
| Email | reflecto.studios@gmail.com |
| LinkedIn | linkedin.com/company/reflecto-studios |
| Instagram | instagram.com/reflecto.studios (@reflecto.studios), live since 2026-11-25 |
| Founded | 2026 |

## B. Offers (no prices, budgets or payment terms, ever)

| Offer | One line | Timeline we may state |
| --- | --- | --- |
| Discovery Sprint | Know what to build before you spend on building it. | Do not state one |
| MVP Build | A first version real users can try, from a clear written scope. | Do not state one on social (the site page title says 4 to 8 weeks; use only if the founders confirm) |
| AI Agents and Automation | Agents and workflows that take work off your team, with the limits written first. | Usually 3 to 6 weeks, confirmed in the written scope |
| Launch Site | A business website that turns visitors into enquiries. | Usually 2 to 4 weeks, confirmed in the written scope |
| Retainer | Your site or product, kept up to date after launch. | Do not state one |
| Intro call (since 2026-11-30) | Book a 30-minute intro call: tell us what you need, and we talk through ideas and timelines. On Google Meet, any day 12:00 to 21:00 IST. Never call it "free consultation" (section F); never mention pricing | 30 minutes |
| Website check (month-1 test, `Experiments.md` T5) | Send us your website and we reply with five fixes in writing within two working days. Free, no call needed. At most 3 a week | Two working days |

## C. How we work

- Problem before product: we agree the users, the scope and what success looks like before we build.
- Limits before code: we write down what the AI must never do, then build those limits in.
- Terms in writing: scope, timeline, revisions and handover are agreed before work starts.
- Cost: after a call about the problem, you get a written proposal with the scope, timeline and cost before any work starts.
- Data: we ask only for the access the work needs; access and handover are written into the scope.
- Code ownership: agreed in writing for each project. Never say "you own the code".

## D. What our AI will never do (the signature)

1. We write down what the AI must never do before we build it.
2. Risky actions need a person to sign off.
3. Agents read by default. Writing or sending needs explicit permission and limits. Before it sends or changes anything, the agent shows the exact draft or change, and the person says yes, edits it or says no (confirmed by the founders, 2026-11-29).
4. When the model fails, a fixed, rule-based fallback takes over.
5. No answer without a source. It says when it does not know.

The home page's shorter wording (`components/home/LimitsStatement.tsx`) may also be used: "Before we build any AI, we write down what it must never do." / "It reads by default. Writing or sending needs your yes." / "Risky steps wait for a person to sign off." / "Every answer has a source, or it says it does not know." / "If the model fails, a fixed fallback takes over."

## E. Work we can show (described by type, never by name)

All of these were built by the people behind the studio, most of them before the studio existed. Say "we built", never "a Reflecto Studios client" and never "our client's results". Never name the build, its client, or its URL on social media.

| Describe it as | Outcome we may state | Never say |
| --- | --- | --- |
| A safari booking site for a national park tour business | Every pre-booking question (zones, ticket details, timings) answered on one site that ends in a booking form or WhatsApp | That it is the official park website; a zone count |
| An AI assistant that answers questions from a company's own knowledge | Answers come with citations, and an agent never gets context the person asking is not cleared for | Client name, user counts, "5 / 4 / 3" feature counts |
| A tool that packs only the files an AI coding task needs | It never uploads your code. 18.4x fewer tokens than a keyword grep (median over 100 real commits), 89% of changed files in the pack | Download counts, ratings, "open source" |
| A dataset review tool | Every finding is computed by fixed rules; the AI only explains, and it runs with AI off | Test counts, stars, downloads |
| A community events platform | Replaces WhatsApp screenshots and spreadsheets with one registration, UPI payment check and check-in flow. 3+ events hosted, 500+ community members, 12+ partner organisations | Any case-study quote (the one on file is fictional) |
| A free product-management course | 90 lessons, learners finish with a public portfolio, 400+ users, rebuilt after learner feedback | "Not a certificate" |
| A milestone and collaboration portal for researchers | Early access | Pilot claims, an 8-week plan |
| WhatsApp trip-confirmation automation (internal) | Drivers confirm each trip on WhatsApp and the trip sheet updates itself. It never closes a trip record until the driver confirms the details it read (`automations.ts` won't line). Placeholder trip data may be shown on screen | A client name, real trip or driver data |
| Invoice follow-up automation (internal) | Every morning, due invoices become follow-up tasks, never twice. It never opens a second task for the same invoice | A client name |

## F. Never on social media

- Names of the founders: Aditya Gangwani, Vansh Arora (or first names), "two founders", "two-founder studio", "the founders". Never anywhere on Instagram or LinkedIn (founders' instruction, 2026-11-29): posts, captions, slides, video, voiceover, alt text, file names, first comments, replies, comments on other accounts, DMs and profile fields. Sign as Reflecto Studios or "we".
- Build names: TokenCap, Buddhi AI, HobbyFi, Prodily, RallyVerse, FeatureSmith, Rajaji, Waymark, Dorefin. Also their URLs.
- Prices, budgets, payment terms, discounts.
- Words: AI-native, transform, future-ready, world-class, seamless, 100% accurate, hallucination-free, enterprise-grade, free consultation.
- Any client quote or testimonial. There is no verified client quote yet.
- The domain reflectostudios.tech (the mass-mail sending domain). The site on social is always reflect-o.studio (found on the W0 poster and fixed 2026-11-29).

Nothing is posted from the founders' own accounts for now (2026-11-26).

## G. Site changes log

- 2026-11-25: file created.
- 2026-11-25: Instagram handle added (account live, bio link set); tagged-link rule added; website check offer added for the month-1 test.
- 2026-11-29: section D rule 3, the agent shows the draft before sending (yes, edit or no), confirmed by the founders for W1-L2 and W1-I1.
- 2026-11-30: Calendly booking link and the intro call offer added (sections A and B).
- 2026-11-25: added the automations' won't lines (section E) and the home page's limit wording (section D), both from main-homepage.

## H. Site positioning, live on reflect-o.studio (reviewed 2026-12-11)

The homepage, services, process, about and guides pages were repositioned. Read live in Claude in Chrome; the code repo was not opened. Sections A to F stay as the social rules until the founders decide the open items below; this section records what the site now says so posts can match it.

| Item | What the site says now | Use on social |
| --- | --- | --- |
| Headline | "Custom websites, apps and AI, built by the founders you talk to." Eyebrow: "Custom website, app and AI agent studio in Jaipur" | Positioning line for bios and the About-us posts. Say "built by the people you talk to", not "the founders" (F) |
| Three doors | **Founders and startups** (apps, MVPs, custom software). **D2C brands** (a custom-built store, a mobile app, inventory, order and operations software, automations; "one team for all of it, a store built for the brand, not rented from a template"). **Businesses** (premium custom websites, AI agents and automation) | The three audiences of `Content_Strategy.md` section 2 become A (founders and startups), B1 (D2C brands, new, first on Instagram), B2 (businesses). D2C pains to use: slow or generic store, low conversion, returns on cash-on-delivery orders, too many vendors |
| Services (5) | Apps, MVPs and Custom Software · **D2C Tech** (new) · **Premium Websites** (was Launch Site) · AI Agents and Automation · Retainer. Discovery Sprint is no longer a service (it is a guide) | Use these names. "Launch Site" and "Discovery Sprint" retire from new posts |
| Timelines on the site | MVP usually 4 to 8 weeks · website usually 2 to 4 weeks · AI agents usually 3 to 6 weeks · D2C Tech and retainer: set in the written scope. Always "confirmed in the written scope" | Website and AI timelines are allowed (already in B). The MVP 4 to 8 weeks is now public on the site: allowed with "confirmed in the written scope" (founders to confirm, see open items) |
| How a project starts | A "free scoping call", then a written proposal with scope, timeline, cost and revision limit; nothing starts until agreed in writing; milestones, shared board, weekly updates | Social keeps "30-minute intro call" (B). The site's "free scoping call" wording is open item 2 |
| Method (5) | The founders build it · scope in writing first · custom, never templated · two projects at a time · AI with written limits | Unchanged from C; "custom, never templated" is now a headline claim and a D2C hook |
| Proof | 7 to 8 builds on the page by name with screenshots and "Will never:" limit lines; client automations described as "client details withheld" | Social still describes by type, never by name (F), until item 1 is decided |
| Guides (9, 4 updated 11 Dec) | Custom store or ready-made platform (D2C); Mobile app or web app first (Indian founders: iPhone PWA limits, app-store review times); How long a custom website takes; WhatsApp Business app vs API; AI agent vs chatbot; MVP vs prototype vs POC; MVP timing; discovery sprint; making an AI agent safe | Each guide is a ready MOFU carousel or reel topic. Facts come from the guide; link only on BOFU posts |
| FAQ new lines | Not a fit: template stores set up quickly, the cheapest option, starting without a written scope. "We do not take on ML research, template sites, or AI that acts with no person signing off." | Usable as "who we are not for" posts |
| Contact promise | Reply within one working day | Unchanged |

### Open items the founders must decide (nothing changed on social until they do)

1. **Names.** The site now shows both founders' names, "two founders" and the named builds (TokenCap, Buddhi AI, Waymark, RallyVerse, Prodily, FeatureSmith, the Rajaji safari site). Section F still bans all of them on social (founders' own rule, 2026-11-29). Keep the ban, or relax it for build names and "two founders" now that the site shows them?
2. **"Free scoping call".** The site says it; F bans "free consultation". Social uses "30-minute intro call". Switch to the site's wording?
3. **MVP timeline.** 4 to 8 weeks is public on the site. Allow it on social?
4. **Website check (month-1 test).** Not on the site. It stays a social-only offer unless the founders add it to the site.

## I. Site changes log (positioning)

- 2026-12-11: section H added from the live site review.

