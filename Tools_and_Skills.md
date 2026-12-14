# Tools and skills (v1.4, 2026-12-05): 71 skills and 7 local lint tools

Source repos are cloned (shallow) in `D:\Reflecto studios\_vendor\`. Do not edit the clones. To update: `git -C "D:\Reflecto studios\_vendor\<repo>" pull`, then copy the skill folders over `.claude\skills\` again. `CLAUDE.md`, `Facts_Bank.md`, `Voice.md` and `Content_Strategy.md` always win over a skill.

## Skills from the first setup (36 of the 69)

| From | Skills | Use |
| --- | --- | --- |
| coreyhaines31/marketingskills (MIT) | social, content-strategy, copywriting, copy-editing, marketing-ideas, marketing-psychology, image, video, launch, product-marketing, ad-creative, customer-research, competitor-profiling, lead-magnets | Writing, planning, hooks, carousels, offers. `product-marketing` reads `.agents/product-marketing.md`. From `ad-creative` use only `references/hook-system.md` |
| BrianRWagner/ai-marketing-skills (MIT; the old name ai-marketing-claude-code-skills redirects) | linkedin-authority-builder, content-idea-generator, case-study-builder, brand-voice-extractor, testimonial-collector | Pillars and rhythm, ideas from positioning, proof posts, voice profile, a real client quote later |
| kkoppenhaver/cc-skills (no licence file: private use only, do not republish) | featured-image, video-subtitler, fact-check | HTML to PNG cards and covers, local Whisper subtitles, claim checking |
| sergebulaev/youtube-skills (MIT) | yt-hook-scripter | The 3-second Reel opening |
| latent-spaces/brag | brag, brag-slim | Launch video from a site or folder. `brag-slim` is also installed in Claude Desktop |
| artemnovitckii/claude-animation-skills (MIT) | graph, minimalistic-graphics, dan-koe, map-route, kurzgesagt, breakdown, stick-figure, zach-d-films, zach-3d-films, low-poly, minecraft, plus `.claude/kit` | Footage-free 1080 x 1920 reels. For the studio: `graph` (an animated number), `minimalistic-graphics` and `dan-koe` (calm line art for a principle), `map-route` (Jaipur). The rest are novelty styles; use rarely |

Not copied on purpose: SEO, ads, email, pricing, CRO and paid-ad skills; cc-skills `linkedin` and `tweet` (written for another person's voice and a Typefully account); `nano-banana` (needs a Gemini API key); `social-card-gen` (no Instagram); the other youtube-skills (YouTube specific); `yt-repurposer` (publishes through Publora).

## Full skill routing (the core is in `CLAUDE.md`; overrides for third-party defaults are there too)

| Job | Skill |
| --- | --- |
| Finding what to post from real work | `signal-scout` (logs to `Signals.md`) |
| Planning slots and sequencing | `editorial-planner` |
| How to tell a chosen idea, per platform | `narrative-strategy` |
| Has the audience heard this already | `narrative-memory` (`Narrative_Memory.md`) |
| Learning from founder edits | `style-memory` (`Learned_Preferences.md`) |
| Does it sound like us, is it supported | `authenticity-critic`, then `Critic.md` |
| LinkedIn post drafting | `post-writer` (voice), `post-formatter` (frameworks) |
| Hooks | `hook-generator`, `ad-creative` (`references/hook-system.md` only), `yt-hook-scripter` (reel openings) |
| Reel plan: 3 hooks with frame-by-frame 0 to 3 s, script with a visual on every line; also "why did this Reel flop" | `virality` (its checklist is folded into `Reach_Playbook.md` section 4) |
| Breaking down a competitor's Reel or carousel before modelling its structure | `reel-analyzer`, `viral-carousel` (pasted links or `agent-reach` only) |
| A named recurring series | `series-planner` |
| Story arcs (polls, question box, tap-through to a Reel or the link) | `story-sequencer` |
| Instagram caption, hashtags, Reel cover | `caption-and-hashtags`, `hashtag-keyword-research`, `cover-thumbnail-brief` (our caps in `Platforms.md` win) |
| Auditing the Instagram profile, bio, pinned posts, highlights | `profile-conversion-audit`, then `bio-profile-optimizer` (writes into `instagram/profile.md`) |
| Comment-keyword lead posts (the website check, D2) | `comment-responder` for the rule, `dm-script-writer` for the DM flow: drafts only, founders send |
| Which proof we may use, and where | `social-proof-mining` (with `Facts_Bank.md`) |
| Taking AI tells out of a caption or script | `tools/social-lint/humanize.py --report`, then `humanizer`, before `authenticity-critic` |
| Checking what the feed shows before "more" | `tools/social-lint/caption.py` (Instagram 125, LinkedIn `--truncate 200`) |
| Timing a reel or video script | `tools/social-lint/beats.py` |
| Comments on other accounts' posts (T7) | `comment-writer` |
| Replies under our own posts | `reply-triage` |

**The same skills on LinkedIn (added 2026-11-30):**

| Job on LinkedIn | Skill | How |
| --- | --- | --- |
| Auditing the company page | `profile-conversion-audit`, then `profile-optimizer` | Same visitor test (who it helps, proof, one next step); proposals go into `linkedin/page-copy.md` |
| Taking AI tells out of a post | `humanizer` | Before `authenticity-critic`, as on Instagram |
| Which proof we may use | `social-proof-mining` | With `Facts_Bank.md` |
| A named weekly series | `series-planner` | One series can run on both pages, cut per platform |
| PDF carousels modelled on what works | `viral-carousel` | Its structure method only; read examples from pasted links or in Claude in Chrome; render with the engine as a PDF |
| LinkedIn video (the 4:5 cut) | `virality` | The first-3-seconds checks (`Reach_Playbook.md` section 4, 11 to 16) apply; no "comment a keyword" ending, the ask goes in the first comment |
| Breaking down a LinkedIn video | `reel-analyzer` | Works on any short video |
| Replying when someone messages the page | `dm-script-writer` | Replies only; a company page does not cold-message people |

Instagram-only: `story-sequencer`, `comment-responder`, `caption-and-hashtags`, `hashtag-keyword-research` (LinkedIn uses 0 to 2 hashtags, `Platforms.md`), `cover-thumbnail-brief`, `bio-profile-optimizer`.
| A month of ideas from the pillars | `content-matrix` |
| This week's news in our niche | `niche-research` (dated sources only) |
| Scoring a draft against our own history | `post-scorer` (editorial fallback until we have history; its Apify route needs a key the founders have not given) |
| Reel scripts | `reels-scripting` (supplied-material route only) |
| First or pinned comment | `pinned-comment` (text only) |
| Quote cards | `quote-post` for the line, engine `statement` layout for the card |
| One-off post graphics | `graphic-designer`, inside the design system's tokens |
| The LinkedIn page or Instagram profile | `profile-optimizer` |
| LinkedIn Analytics export review | `analytics-dashboard` |
| Rebuilding the voice profile | `voice-builder` (only when asked) |
| Post structure, carousel frameworks, repurposing | `social` |
| Which topics this month | `content-strategy`, `linkedin-authority-builder`, `content-idea-generator`, `marketing-ideas` |
| Headlines, slide copy, tightening | `copywriting`, `copy-editing` |
| Why a post works or not | `marketing-psychology` |
| Turning a build into a proof post | `case-study-builder` (with `Facts_Bank.md` section E: no names) |
| Offer and launch posts (BOFU) | `launch`, `product-marketing` |
| Words owners use, for hooks | `customer-research` (read-only public sources) |
| What similar studios post (monthly review) | `competitor-profiling` |
| A lead magnet, if decision D2 is yes | `lead-magnets` |
| Checking a claim | `fact-check` |
| Carousels, decks, stories, data and CTA slides | the design-system engine |
| Posters and reels | `design-system/templates/` |
| Social cards and covers | the engine first; `featured-image`, `image` for anything it cannot do |
| Launch video from a site or folder | `brag-slim` (default), `brag` (full Hyperframes route) |
| Animated stat, line art, route map, explainer | `graph`, `minimalistic-graphics`, `dan-koe`, `map-route`, `kurzgesagt`, `stick-figure` (Windows setup below) |
| Novelty animation styles (use rarely, never for proof) | `breakdown`, `low-poly`, `minecraft`, `zach-d-films`, `zach-3d-films` |
| Video scripts and captions | `video`, `video-subtitler` (needs local Whisper) |
| Collecting a real client quote later | `testimonial-collector` |
| Defining voice from the founders' own writing | `brand-voice-extractor` |

Plugins installed in Claude Desktop also help: `video-shotcraft` (cinematic product video), `kinetic-typography` (animated headlines).

## Which Python runs what (this PC has two)

| Command | Has | Runs |
| --- | --- | --- |
| `py` (Python 3.13 free-threaded) | edge-tts | `design-system/templates/video/vo.py` (voice lines) only |
| `python` (Python 3.13) | numpy, scipy, Pillow, Playwright | everything else: the engine, `build.py`, `stills.py`, `render.py`, `score_vo.py`, `f0.py`, poster builds |

`vo.py` calls `py` itself for the voice step, so you can run every script with `python`.

## Animation skills on Windows: setup still needed

The repo says macOS or Linux and was not tested on Windows. Two things before the first animation:
1. The skills call `python3`. On this PC use `python` (see "Which Python runs what").
2. The shared kit needs a one-time setup that installs three.js, Playwright and GSAP into `.claude\kit\node_modules` (from npm): run `bash .claude/kit/setup.sh` from Git Bash in this folder. Claude does not run this without asking. Voice models for `stick-figure` and `zach-d-films` (about 1 GB) are not needed; the studio's videos use on-screen captions.

If the kit does not work on Windows, use `brag-slim`, `video-shotcraft` or `kinetic-typography` (already in Claude Desktop), or HTML plus Chrome headless plus FFmpeg directly.

## Already on this PC

FFmpeg 9.0.2, Node, Python 3.13.7, Google Chrome (headless render, as used for the LinkedIn cover), Playwright for Python, `agent-reach` (read-only research: web, YouTube, GitHub). Not installed: Docker, Whisper, yt-dlp, gh.

## Remotion (installed 2026-12-11)

`design-system/templates/remotion/` (Node 24, npm): Remotion 4.0.549 with `@remotion/google-fonts` and `@remotion/transitions`. Skills: `task-orchestrator:remotion-best-practices` (router), `remotion-create`, `remotion-markup`, `remotion-render`. Free licence for individuals and companies of up to 3 people; recheck if the team grows. Fonts load from Google Fonts at render time.

## Reference only (not installed)

| Repo | What it is | Verdict |
| --- | --- | --- |
| bestofmarketing/awesome-marketing (cloned) | A list of about 250 marketing SaaS links. No skills | Reference when choosing a tool |
| gitroomhq/postiz-app | Scheduler. Posts to LinkedIn company pages and Instagram (Business or Standalone). Self-hosting needs Docker (Postgres, Redis, Temporal). Postiz Cloud is paid, has a public API and a hosted MCP server | Not used: posting goes through Claude in Chrome only, no schedulers or connectors (founders, 2026-11-29) |
| artbyjazi/autoclip | Clips highlights from long videos. Python 3.11 or 3.12 (not 3.13), FFmpeg with libass, Node 20+. Runs on Windows, offline with Ollama or with an API key | Best clipping tool for this PC if the founders start recording long talks |
| rajmaurya0904/clipper | Long video to clips with captions, Whisper. Built around gaming clips | Second choice |
| Anil-matcha/AI-Youtube-Shorts-Generator | Shorts from long video. Needs an OpenAI, Gemini or paid MuAPI key | Second choice |
| mutonby/openshorts | Vertical shorts, needs Docker and several API keys | Skip on this PC |
| gyoridavid/short-video-maker | Text to short video with stock footage. Windows not supported (WSL2 only), last update June 2025 | Skip |
| NaufalRizqullah/opensource-clipping | Clipping built for Colab or Kaggle GPUs | Skip |

## Worth adding next (not downloaded; ask before cloning)

Found during the review, same author as youtube-skills, both MIT: `sergebulaev/linkedin-skills` (post writer, content planner, humanizer, hook extractor) and `sergebulaev/instagram-skills` (carousel planner, caption writer, content planner, hashtag strategist). They fit this agent closely but were not in the founders' list, so they wait for a yes.

## Added 2026-11-29 from Ootto-AI (14 of the 69)

Both repos are MIT and cloned in `_vendor\` (read only). The skills are copied unchanged; the overrides in `CLAUDE.md` decide how they run here. Ignore the "Built by Ootto, book a demo" footers.

| Repo | Skills | Use |
| --- | --- | --- |
| Ootto-AI/claude-virality-skill (MIT, 542ed54, 2026-10-14) | virality | Reel hooks and scripts, built from one AI-tools account's 262 posts. Use its method; translate its "two known logos on frame 0" to the owner's world (their WhatsApp, Maps listing, website, invoice), never Claude or Instagram logos |
| Ootto-AI/claude-content-skills (MIT, 691875a, 2026-11-07) | profile-conversion-audit, bio-profile-optimizer, story-sequencer, series-planner, comment-responder, dm-script-writer, viral-carousel, reel-analyzer, social-proof-mining, humanizer, caption-and-hashtags, hashtag-keyword-research, cover-thumbnail-brief | See the routing table above |

Not copied on purpose: `content-factory`, `reel-builder`, `carousel-builder` (our design system renders), `agent-reach` (already on this PC), creator, influencer and collab outreach, `ugc-creator-brief`, `paid-social-brief`, `x-thread-strategy`, `linkedin-thought-leadership` (we have LinkedIn skills), and the rest of the 60.

Ootto-AI/claude-instagram-autopilot: reference only, not cloned. Its GitHub Action runs Claude with permissions skipped and can auto-post; its Remotion starter is weaker than `design-system/templates/video/`. What we kept from it: the public reply carries no link and the link goes in the DM, and every number on screen must be real. Its Composio Instagram connector is not used: the founders want no connectors or APIs (2026-11-29). Claude reads comments and numbers in Claude in Chrome instead (`Posting.md`).

## Added from the founders' links (19 of the 69)

### charlie947/social-media-skills (MIT, cloned at 10ca79c, 2026-10-18): 13 skills

| Skill | Use |
| --- | --- |
| voice-builder | Rebuild `about-me.md` and `Voice.md` (read as `voice.md`) from an interview and samples, only when the founders ask |
| post-writer | LinkedIn drafts in our voice (reads `about-me.md` and `Voice.md`) |
| post-formatter | A post in a strict framework: PAS, AIDA, BAB, STAR or SLAY |
| hook-generator | 6 hook angles from supplied facts |
| content-matrix | 24 to 40 ideas from our pillars x 8 formats |
| niche-research | Up to 20 dated stories from the last 7 days in our niche |
| post-scorer | Score a draft; editorial-only until we have post history (its Apify route needs a key the founders have not given) |
| reels-scripting | Reel scripts from supplied material (its Apify + Gemini route needs keys; not set up) |
| pinned-comment | Deadpan first comments (text; its image prompts need an image generator) |
| quote-post | Original quote lines; render them with the design-system `quote` layout instead of Gemini |
| graphic-designer | One-off post graphics; the design system wins on tokens and layouts |
| profile-optimizer | LinkedIn page or founder profile rebuilds |
| analytics-dashboard | LinkedIn Analytics export to a dashboard and 5 recommendations |

Not installed: gemini-carousel and gemini-infographic (our design-system engine renders brand-exact slides without an image model), youtube-thumbnail (no YouTube channel), newsletter-voice (no newsletter).

### Ankit6149/SignalFlow-Studio (MIT, cloned at e9c4d7c, 2026-11-17): 6 skills adapted from its docs

SignalFlow is a full application (web app, browser extension, MCP server, Postgres, model-provider keys), not a skill pack, and it has no `SKILL.md` files. Running it would mean a database, API keys and a hosted server; not done. What we took is its content-intelligence method, rewritten as skills for this agent (each credits the source):

| Skill | From SignalFlow's | Use |
| --- | --- | --- |
| signal-scout | ContentSignal, ContentOpportunity, OpportunityScore | Find posts in real work, score them, skip honestly (`Signals.md`) |
| narrative-strategy | NarrativeStrategy, platform voice overlays | Decide how to tell an idea before writing copy |
| authenticity-critic | Authenticity critic issue codes | Supported, on-voice, not repeated; one bounded fix |
| narrative-memory | NarrativeMemory, repetition layers | What the audience already heard (`Narrative_Memory.md`) |
| style-memory | StyleMemory hypotheses, revision deltas | Learn from founder edits, explainably (`Learned_Preferences.md`) |
| editorial-planner | CadencePolicy, empty-slot rule, sequencing | Calendar without filler |

Both repos are cloned in `D:\Reflecto studios\_vendor\` (read only).

## Added 2026-12-05 from Jake Schincariol's repos (2 skills, 7 tools)

| Source (MIT) | Taken | Why |
| --- | --- | --- |
| `Jakeschincariol/linkedin-agent-skill` (add2c23) and `Jakeschincariol/instagram-agent-skill` (d03c56b) | `comment-writer` (from li-comment + ig-comment), `reply-triage` (from li-reply + ig-reply), `tools/social-lint/` (caption.py, humanize.py, detect.py, slop.json, hookscore.py, beats.py, swipe.py, hooks-instagram.json, hooks-linkedin.json), and the audit metrics in `Weekly/_templates/99_Review.md` (from ig-audit / li-audit) | We had no comment framework and no runnable checks: the tools catch what prompt skills miss (the 125-character cut, invisible characters, hooks over 3 s) |

Not taken, because ours already cover them: li-post and ig-reel (`post-writer`, `virality`, `reels-scripting`, `hook-generator`), li-plan and ig-plan (`trend-researcher`, `editorial-planner`), li-carousel and ig-carousel (the design-system engine), ig-story (`story-sequencer`), li-profile and ig-profile (`profile-conversion-audit`, `bio-profile-optimizer`), li-dm and ig-dm (`dm-script-writer`), li-inbox (founders read DMs), li-repurpose and ig-repurpose (`content-matrix`), ig-viral (its outlier idea lives on in `swipe.py` for `trend-researcher`). Their "never use a browser to post" rule does not apply: we post approved work through Claude in Chrome (`Posting.md`). Overrides for the tools are in `tools/social-lint/README.md`.
