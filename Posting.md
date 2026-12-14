# How posts go live (v1.2)

Updated 2026-11-29 (founders' instruction). **Claude schedules every post through Claude in Chrome, and only that way.** No connectors, APIs or schedulers: no Composio, Instagram or Meta Graph API, HubSpot Social, Postiz, Buffer, OpenClaw or bots. Claude uses the same screens a person would, in the founders' signed-in Chrome.

## Where Claude schedules (in Claude in Chrome)

| Platform | Screen | Notes |
| --- | --- | --- |
| LinkedIn company page | The page's post box (Start a post, media, clock icon to schedule) | Post as the page (Reflecto Studios), never a personal profile |
| Instagram (@reflecto.studios) | Meta Business Suite on desktop (Planner, Create post or Create reel, Schedule) | Business Suite has no carousel music (checked 2026-11-29); carousels go out without music (`Learned_Preferences.md` P12) |

The founders stay signed in to LinkedIn and Meta Business Suite in Chrome. Claude never signs in, never types a password or a one-time code, and never changes page or account settings. If a sign-in page shows, Claude stops and asks a founder to sign in.

## The route

1. Friday: the agent writes next week in `Weekly/<Monday>/` (`00_Week_Index.md` plus one folder per post: captions, carousels as PDF and PNG, videos, covers).
2. A founder fills the Decision column (approve / edit / drop) in `00_Week_Index.md` and says **"reviewed the week"**.
3. A founder says **"schedule the week"** (or "schedule <id>"). That one yes covers every post marked approve in the index. Claude opens each platform in Claude in Chrome and, for each approved post: uploads the media, pastes the caption, alt text and cover from post.md, sets the slot time from the week index, and schedules it. It never schedules a post that is not marked approve.
4. After each one, Claude takes a screenshot of the scheduled post, sets `status` to `scheduled` with the slot time in `Post_Log.csv`, and notes it in the week index. At the end it lists what was scheduled and anything it could not do (with the reason).
5. "Post <id> now" publishes one approved post immediately, the same way.

## Upload checklist (Claude checks each item while scheduling)

**LinkedIn page**
- [ ] Native upload (video file, PDF document or image), never a link to it.
- [ ] Document posts: give the PDF a title (it shows on the post).
- [ ] Video: add the description from post.md as alt text; captions are burned in.
- [ ] Links: only the tagged link from post.md (the contact link or the booking link, `utm_campaign=<post id>`), one link, BOFU only, posted as the first comment straight after the post goes live (`Reach_Playbook.md` section 3).

**Instagram (@reflecto.studios)**
- [ ] Reel: upload the 9:16 file, choose the cover (`*-cover.jpg`), and turn on **Trial** where Business Suite offers it (shown to non-followers first). If it does not, note it in the week index for a founder to turn on in the app.
- [ ] Reel or video with the generated voiceover: turn on the **AI label** ("AI info") where Business Suite offers it; if it does not, list it in the week index for a founder to turn on in the app before it goes live (`Content_Strategy.md` section 5).
- [ ] Time: the random minute between 11:00 and 11:59 IST written in the week index (`Content_Strategy.md` section 5).
- [ ] Carousel or image: 1080 x 1350 PNGs in order; alt text per image.
- [ ] Caption from post.md; hashtags at the end (`Platforms.md`).
- [ ] No clickable links in captions: BOFU says "DM us" or "link in bio".
- [ ] Pin launch and evergreen posts to the top of the grid (a founder confirms which).

**Both:** search the caption, alt text, first comment and file names for everything in `Facts_Bank.md` section F (founder names first) before clicking Schedule. Any hit: stop, fix the draft, do not schedule.

## After a post goes live (the loop that makes next week better)

1. Claude (or a founder) says **"Posted <id> <url>"**. The agent fills `date_posted`, `url` and `status` in `Post_Log.csv`, records the post in `Narrative_Memory.md`, and marks its signal `converted` in `Signals.md`.
2. **First comment:** if post.md has one (the LinkedIn link, for example), Claude posts it through Claude in Chrome straight after the post goes live. It is part of the approved post.
3. **Comments and DMs:** at 1 hour and 24 hours, say **"draft replies"** (Claude reads the comments in Chrome, or you paste them). Claude drafts replies in our voice; after a founder's yes in chat, Claude posts them in Chrome.
4. **Leads:** every DM, comment or form enquiry that could become work goes into `Leads.csv` (date, channel, post id, who, what they asked, status, next step) through "log a lead". Reply within one working day (`Facts_Bank.md` section A); point serious ones to the tagged contact link, or, when they want to talk, the tagged booking link (`Content_Strategy.md` section 3). Bookings land on the shared Reflecto Google Calendar; log them as leads too.
5. **Day 7:** **"Numbers for <id>"** (or a whole week): Claude reads the numbers from LinkedIn page analytics and Instagram insights in Chrome, or you paste them. Include skip rate and sends for Instagram, clicks for LinkedIn.
6. **End of week:** **"Review the numbers"** writes `Weekly/<Monday>/99_Review.md`; winning hooks go into `Hooks.md`.
7. **First week of the month:** **"Monthly review"** writes `Reviews/<yyyy-mm>.md`.

## Comments on other accounts and the website check (month 1)

- Founder accounts: not used for now (2026-11-26).
- Comments on bigger accounts (test T7): the agent drafts 3 to 5 a week in the week index; after a founder approves them, Claude posts each one from the studio page in Chrome, then logs the next-day result in `Experiments.md` (Comment log).
- Website-check requests (test T5): log each in `Leads.csv`, reply with a date, and send the five fixes in writing within two working days; at most 3 a week.

## Online services

Only text that is approved for posting may be sent to an online service (the edge-tts voice, any transcription or research tool). Never send unpublished client material, names, keys or private notes.

## Not used

- Connectors and APIs of any kind for posting, reading comments or DMs (founders' decision, 2026-11-29).
- Comment-to-DM bots, follow/unfollow tools and engagement pods. They risk the page and the brand.
