# Site alignment plan: content and UI (2026-12-11)

Source: the live site (reflect-o.studio home, services, D2C Tech, automations, process, about, guides), read in Claude in Chrome on 2026-12-11, computed styles read from the page. The code repo was not opened (`../CLAUDE.md` hard limits). Facts are in `../Facts_Bank.md` section H; the calendar is `Content_Plan_W3-W6.md` (revision v2).

## 1. What changed on the site

**Positioning.** Was: a two-founder studio doing MVPs, AI agents and launch sites. Now: **"Custom websites, apps and AI, built by the founders you talk to"**, with three doors (Founders and startups · D2C brands · Businesses), five services (Apps, MVPs and Custom Software · **D2C Tech** · Premium Websites · AI Agents and Automation · Retainer), a free scoping call and a written proposal with cost, and public timelines (MVP 4 to 8 weeks, website 2 to 4, AI 3 to 6). The "limits come first" proof (a table of what each build will never do) is now a main section, and nine guides sit under `/guides`, four refreshed today.

**The big content shift for social: D2C brands are now a front-door audience** (a custom-built store, a mobile app, inventory and order software, automations; pains: a slow or generic store, low conversion, cash-on-delivery returns, too many vendors). It matches the email agent's D2C targeting.

**UI.** Dark `#0b0b0b` home with alternating cream "paper" sections; oversized display words that blur in as you scroll ("Who we build for.", "Studio."), each ending in a lime full stop; mono bracket eyebrows (`[ PICK YOUR DOOR ]`); a lime highlighter marker behind the key phrase on cream; a 3D lime swirl with grain behind the hero; pill buttons (cream, with a lime arrow chip); bordered cards with product screenshots and a "Will never:" line; a lime blob mascot with a face in the chat bubble; a wordmark in lime with a pink offset. Fonts: **Inter Tight** (display 600 and body) and **Geist Mono** (labels). No Bricolage Grotesque and no Instrument Serif anywhere.

## 2. Content plan changes (applied in `Content_Plan_W3-W6.md` v2)

| Change | Why |
| --- | --- |
| Audiences A, B1 (D2C, new), B2. Instagram leans D2C owners (about 4 of 7 a week), LinkedIn leans founders and startups (about 3 of 7) | The site's three doors, and where each audience lives |
| Series renamed **30-second store fix** (Ep. 1 and 2 D2C stores, Ep. 3 and 4 business sites) | Matches D2C Tech and Premium Websites |
| Research trends placed on their days: Google AI Mode checkout for Indian merchants (W3-L2, Tue 15), IPL auction day (W3-I3, Wed 16), "India Googled AI tools" (W3-I5, Fri 18), "How it feels… price in DM" (W3-I7, Sun 20), Home Alone audio (W4-I4, Christmas Eve) | `2026-12-14/00_Research.md`; every one dated, with a stale date |
| Guides become posts: mobile vs web app first (W5-L7), custom vs template store (W5-I7), WhatsApp app vs API (W6-L6) | Facts already written and sourced on the site |
| Names: Premium Websites replaces Launch Site; Discovery Sprint stops appearing | The site retired them |
| Effort meter back on Sun 27 Dec (its original month-1 slot) | Keeps the test pair with the Wednesday poll |

**Still to do each Friday** (the weekly run): fill the remaining HOT slots from that week's research, write the week index, and write each post's `post.md`.

## 3. Open items only the founders can decide (they affect posts, so nothing was changed)

1. **Names on social.** The site now shows both founders' names, "two founders" and the named builds. The social never-list (`Facts_Bank.md` F) still bans all of them (your rule from 29 Nov). Keep it as is, or allow build names and "two founders" now that the site shows them?
2. **"Free scoping call"** (site) vs "30-minute intro call" (social; "free consultation" is banned).
3. **MVP 4 to 8 weeks**: now public on the site; allow on social?
4. **Mascot.** The lime blob with a face is on the site. Use it as a sticker on `wit` posts and Stories? Needs the asset file from you (the agent cannot read the site code).

## 4. UI plan: make the social look like the live site

### 4.1 Token changes (`design-system/01_Brand_Style_Guide.md` v1.1 and `engine/template.html`, lines 9 to 28)

| Token | Social now | Live site | Action |
| --- | --- | --- | --- |
| bg | `#07080a` | `#0b0b0b` | Change |
| surface · surface-2 | `#0d0f12` · `#14171b` | `#151515` · `#1d1d1d` | Change |
| line · line-strong | `#1c1f24` · `#2b2f36` | `#262624` · `#383733` | Change |
| ink | `#f4f4f5` | `#f4efe8` (warm) | Change |
| muted | `#a1a1aa` | `#a8a39b` | Change |
| **paper** (new) · paper-ink · paper-muted · paper-line | none | `#f4efe8` · `#0b0b0b` · `#6b6a66` · `#dcd6cc` | **Add** the cream scheme |
| accent · on-accent | `#d7ff3a` · `#0a0b0c` | same | Keep |
| allow · hold · deny | same | same | Keep |
| logo pink | none | `#ff4fa3` (wordmark offset only) | Add, wordmark only |
| Display font | Bricolage Grotesque 600 to 800 | **Inter Tight** 600, tracking about -0.03em | Change |
| Body font | Geist | Inter Tight | Change |
| Label font | Geist Mono | Geist Mono, uppercase, **in brackets** | Keep, add brackets |
| Accent serif | Instrument Serif italic | not used | **Retire** (the italic accent word becomes a lime marker highlight) |

### 4.2 New motifs to add to the system (all seen on the site)

1. `[ BRACKET EYEBROW ]` on every slide and reel opener.
2. A lime full stop after the display word ("Studio.").
3. **Paper scene**: cream background, ink text, lime marker behind the key phrase. This is the ink-white "flip" scene proposed in the reel analysis, now confirmed by the site, so it is approved by the brand itself and added as theme `paper` (one per reel at the act break; carousels may alternate dark and paper slides).
4. Pill buttons: cream pill with a lime arrow chip for CTAs.
5. Bordered work card with a screenshot and a "Will never:" line (only for described-by-type work, no build names, until open item 1).
6. 3D lime swirl with grain as the `trailer` backdrop (a CSS or shader scene, no stock footage).
7. Blur-in reveal for display words in Reels (blur 12 px to 0 with a 2% rise, 0.5 s).

### 4.3 Engine and template work (DONE 2026-12-11, founders said yes: from W3)

1. `engine/template.html`: update the colour variables; swap the fonts; add `.t-paper`; add a `door` layout (three columns: what we build, the worry, our answer) and a `limit-card` layout ("Will never:").
2. `engine/render.py` line 45: preload Inter Tight 600 and 700; the woff2 files for 700 and 800 are already in `.claude/kit/fonts/`, 400 and 600 need adding (OFL, free).
3. Re-render the three approved examples (`approved-examples/`) and the W2 carousel to check nothing breaks.
4. `templates/video/` and `templates/posters/`: same variables; trailer headline Inter Tight 800 uppercase instead of Bricolage.
5. Update `01_Brand_Style_Guide.md` (v1.1), `patterns.md` (a rule: "match the live site"), `Platforms.md` unchanged.
6. **Timing choice:** switch from W3 (14 Dec) so every new post matches the site, or finish W3 in the old look and switch on 21 Dec. A mid-week switch makes the grid look uneven for about a week; the new look is the site's own, so the recommendation is W3.

### 4.4 Reel UI on the new look

The seven reference reels' grammar (recipes A to H, patterns R1 to R8) now runs on the site's palette: dark `#0b0b0b` scenes, one paper scene per reel, lime as the only accent, Inter Tight headlines that bleed off the frame, Geist Mono bracket labels, real UI shown as the live site's own cards (screens of our website are allowed as the "proof slab": it is our own public page).

## 5. Next steps

| # | Step | Needs |
| --- | --- | --- |
| 1 | Founders decide open items 1 to 4 | A reply |
| 2 | ~~Retheme the engine and templates (section 4.3)~~ done 2026-12-11; examples re-rendered, 0 lint issues; the video template builds with the new fonts (stills checked, not a full render) | none |
| 3 | Friday run for W3: write `00_Week_Index.md` and the 14 post folders, hooks (3 each), copy, critics | Nothing |
| 4 | Remotion reel template (recipes A, B, F, H) | A go-ahead to install |
