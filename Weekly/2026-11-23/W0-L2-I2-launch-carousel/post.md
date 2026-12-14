# W0-L2 (LinkedIn, Mon 30 Nov 09:30 IST) and W0-I2 (Instagram, Tue 1 Dec 12:30 IST): launch carousel

Rebased 2026-11-29: the trailer moved to Sun 29 Nov, so these follow it on 30 Nov and 1 Dec. Updated to `Reach_Playbook.md`: the Instagram hook no longer names a day, the caption carries a search phrase, the LinkedIn link moved to the first comment.

Platform(s): LinkedIn then Instagram (alternating schedule) · Funnel: BOFU (launch exception, `Content_Strategy.md` section 4) · Lane: standard · Theme: `trailer` · Pillar: 4 (how we work) and 2 (limits)
Test tags: launch (not part of the month-1 comparisons)
Sources for every claim: `Facts_Bank.md` sections A to E.

## Narrative strategy

Core idea: the day after the trailer, tell new visitors in seven slides who we are and how we work. · Why now: the trailer goes out on 29 Nov on both pages; people who liked it land on the profile next. · Primary audience: both (founders on LinkedIn, owners on Instagram). · Reader takeaway: what we build, the rules we write first, and how to start. · Opening approach: the movie poster as slide 1 (continuity with the trailer). · Story arc: poster, who we are, what we build, the rules, how we work, one real build, the ask. · Proof points: the invoice follow-up automation (Facts_Bank E, placeholder invoice number; the trip-desk build was already in the trailer). · Safe claims: Facts_Bank A to E. · Avoid claims: "the only studio" (the poster line stays a trailer line). · Media: carousel (engine `trailer` theme) with the W0 poster as slide 1. · CTA intent: Instagram "DM us to start", LinkedIn "Start a project" + tagged link.

## Hooks considered (in `Hooks.md`)

1. The trailer was the teaser. Here is who we are. (chosen for Instagram on 2026-11-29; replaces "Yesterday was the trailer", which no longer fits the date) 2. We write what our AI must never do before any code. (chosen for LinkedIn, after the critic) 3. Now showing in Jaipur.

## Instagram caption (W0-I2)

The trailer was the teaser. Here is who we are. 🎬

An independent software studio in Jaipur building MVPs, AI agents and websites that bring enquiries, for startups and growing businesses. The rules come before any code: our AI reads by default, and sending anything needs your yes.

Two projects at a time. DM us to start.

#jaipurbusiness #aiautomation #websitedesign #mvpdevelopment #smallbusinessindia

## LinkedIn caption (W0-L2, document post)

Document title: Reflecto Studios, in seven slides

We write what our AI must never do before any code. Reflecto Studios builds MVPs, AI agents and websites for startups and growing businesses, from Jaipur.

Slide 4 has the rules: it reads by default, sending needs your yes, risky steps wait for a person. Slide 6 shows one we built: due invoices become follow-up tasks every morning, never twice.

We are open for projects. The link to start one is in the first comment.

#AIAutomation #MVPDevelopment

## LinkedIn first comment (W0-L2, post it right after publishing)

Start a project: https://reflect-o.studio/contact?utm_source=linkedin&utm_medium=social&utm_campaign=W0-L2

## Alt text (per slide)

1. Movie poster: In a world where AI says yes to everything, one studio wrote the rules first. Reflecto Studios. Now taking projects. Coming to your business.
2. Who we are: an independent studio in Jaipur. You talk to the people who build your product.
3. What we build: MVPs for early-stage startups; AI agents and automations for busy teams; websites that turn visitors into enquiries; discovery sprints and retainers.
4. The rules, written before any code: it reads by default; writing or sending needs your yes; risky steps wait for a person; no answer without a source.
5. How we work: problem first; scope in writing; two projects at a time; a reply in one working day.
6. One we built: every morning, due invoices become follow-up tasks, never twice. Sample messages (labelled sample on the slide): invoice 1043 is due today, follow-up task created; next morning, invoice 1043 already has a task, no second one.
7. Instagram: Now taking projects. Coming to your business. DM us to start. reflect-o.studio.
   LinkedIn: Now taking projects. Coming to your business. Start a project at reflect-o.studio/contact.

## Media

| File | Use |
| --- | --- |
| `ig/slide-01.png` to `ig/slide-07.png` | Instagram carousel, in order (1080 x 1350); add a quiet music track when posting |
| `li/carousel.pdf` | LinkedIn document post (7 pages) |
| `ig/spec.json`, `li/spec.json` | Engine sources (slide 1 is the W0 poster, `../W0-launch/launch-poster.png`) |

## Checks

- Engine lint: 0 issues on both versions (slide 1 swapped for the poster after rendering).
- Never list (`Facts_Bank.md` F): 0 hits.
- Critic round 1 (2026-11-26): authenticity-critic FIX; Critic.md W0-I2 7.7, W0-L2 7.0 (pass is 8.0). Fixed: slide 6 now shows the invoice build (the trip desk was already in the trailer), LinkedIn first line under 12 words and concrete, one ask per platform in the alt text.
- Critic round 2: W0-I2 8.0 PASS, W0-L2 8.0 PASS (slide 6 labels now say sample after it).
- Kept on purpose: the LinkedIn caption stays short (founders asked for small launch captions), so it sits under the 80-word text-post range.
- Question for the founders: slide 1 is the trailer poster, and its line "one studio wrote the rules first" reads as a uniqueness claim. It matches the trailer going live on 26 Nov, so it stays unless you say "we wrote the rules first".
- Critic re-check 2026-11-29 (after the date and reach edits): W0-I2, W0-L2 and the first comment, no hard fails; one clarity fix applied to the Instagram caption.
- 2026-11-29: slide 1 (the W0 poster) showed reflectostudios.tech; re-rendered from `design-system/templates/posters/trailer-poster.src.html` (reflect-o.studio) into `../W0-launch/launch-poster.png`, `ig/slide-01.png`, `li/slide-01.png` and both PDFs. Old poster kept as `../W0-launch/launch-poster-old-tech-domain.png`.
- Scheduled 2026-11-29 on the founder's request: W0-L2 LinkedIn 30 Nov 9:30, W0-I2 Instagram 1 Dec 12:30.
- Founder decision: 
