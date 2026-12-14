# W3-L6: SCOPE CREEP: it started with one small change (mock movie poster)

Platform(s): LinkedIn · Bucket: TOFU · Lane: wit · Series: Poster of the week · Planned: Sat 19 Dec 11:04
Rides: evergreen (Ideas_Wit #10), weekend light post · Stale after: none · Audio: none (image) · Voiceover: none
Test tags (`Experiments.md`): T1:wit T2:image
Signals used: none · Sources for every claim: `Facts_Bank.md` C (scope, timeline, revisions and handover agreed in writing before work starts)

## Narrative strategy (`narrative-strategy`)

Core idea: scope creep is a string of small changes nobody decided to make; a written scope turns each into a conversation. · Why now: Saturday wit slot. · Primary audience: founders who have hired builders (A) · Reader takeaway: write the scope first. · Opening approach: trailer (mock movie poster) · Story arc: poster, then the plain truth in the caption. · Proof points: none. · Safe claims: our working rule (Facts_Bank C). · Avoid claims: any real project, client or delay. · Media: poster 1080x1350 from `trailer-poster.src.html`, copy changed, no founder or build names. · CTA intent: none.

## Hooks considered (all go to `Hooks.md`)

1. "It started with one small change." (trailer, 30.0)
2. "Scope Creep: coming to every project without a written scope." (trailer, 54.6)
3. "One small change. Said every project, every time." (pov, 39.2)
Chosen: 1 as the poster tagline (the brief), 2 as the small line above it; caption line 1 states the topic in plain words.

## LinkedIn caption

A poster for every founder who has ever said, just one small change.

Scope creep arrives quietly. A bigger logo. Google login. One more dashboard. Make it like Instagram. Each one is small, and together they move the deadline without anyone deciding to move it.

A written scope fixes it. Before work starts, the timeline, the revisions and the handover are agreed in writing. Then every new idea starts as a conversation about the scope.

Coming to a project near you, unless the scope is written first.

## Instagram caption

Not used (LinkedIn post; any Instagram twin is made by the Instagram drafter).

## First comment (optional, `pinned-comment`)

None (TOFU, no link).

## Alt text

A mock movie poster in black and lime. Tagline: It started with one small change. Title: Scope Creep. Badge: now showing in your inbox. Rated R: for revisions. The billing block lists a bigger logo, Google login, one more dashboard and make it like Instagram.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `poster.png` | `poster.src.html` via `build_poster.py` (trailer template) | looked at: text inside the safe area, one lime group per line |

## Checks

- authenticity-critic: drafter pre-check only (claim is Facts_Bank C). Independent critic ran 2026-12-11 and its findings were fixed in this pass; second critic round pending.
- Fixes applied: visible reflect-o.studio URL removed from the poster (source edited, rebuilt, looked at); the "fix is not X, it is Y" sentence rewritten as a direct statement; alt text matches the poster wording "Rated R: for revisions."
- Lint: humanize.py --report and caption.py --truncate 200 re-run.
- Never list (`Facts_Bank.md` F): 0 hits
- Founder decision:
