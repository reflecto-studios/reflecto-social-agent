# W3-N6: The invite

Platform(s): Instagram · Bucket: TOFU (BOFU no) · Lane: wit · Series: none · Planned: Mon 21 Dec 2026, between 11:00 and 11:59 IST
Rides: evergreen (`Weekly/Final_Plan_2026-12-15.md`) · Stale after: none · Audio: none chosen (sound idea below)
Test tags (`Experiments.md`): T1:wit T2:reel
Signals used: none · Sources for every claim: No claims about a real form or client.
Status: storyboard for the owner's OK. No video rendered, nothing posted.

## Narrative strategy

Core idea: Real people type long names, landmark addresses and paste whole invites; a form has to survive it.
Primary audience: Founders, developers and business owners with a website form · Reader takeaway: Test a form with messy real input.
Media: 15.5 s reel, 1080 x 1920, 30 fps · CTA intent: none · Everything on screen is made up.

## Hooks considered

1. They pasted the whole invite.
2. Submit has left the phone.
3. Your form has never met a real address.

Chosen: 1 because six words over a shove already in progress; the question of what happens to the button holds the viewer.

## Instagram caption

Someone pasted a whole wedding invite into the delivery form. Submit has not been seen since.

Website form testing tip: before launch, type a very long name, an address full of landmarks and one messy paste, on a small phone. Real customers do all three on a normal Monday.

The form, names, address and invite are made up.

#websitedesign #smallbusinessindia #webdevelopment #uxdesign

## Shot list

| Time (s) | Picture | Words on screen | Motion | Sound |
| --- | --- | --- | --- | --- |
| 0.0-2.2 | Invite already shoving Submit off the phone | They pasted the whole invite. | camera drifts in | card scrape |
| 2.2-3.2 | Everything runs backwards | 10 seconds earlier. | rewind, camera swings | tape rewind |
| 3.2-5.4 | Name field grows past the phone edge | First, a very long name. | type-on, camera widens | keyboard ticks |
| 5.4-7.8 | Address fills with landmarks | Then an address, with landmarks. | type-on | keyboard ticks, faster |
| 7.8-10.0 | Invite flies in and pushes the button | Then came the invite. | one push, button slides off | whoosh, scrape |
| 10.0-12.4 | Button drops to the studio floor | Submit has left the phone. | camera tips down after it | boing, thud |
| 12.4-15.5 | Button rings on the floor | It is calling the developer. / Test your form with a real address. | rings pulse, button hops | phone ringtone |

## Sound idea

Dry studio foley, almost no music; ringtone is the punchline.

## Alt text

A white studio with a phone showing a delivery form. A wedding invite shoves the blue Submit button off the screen. The reel rewinds, a very long name and an address with landmarks fill the form, the invite arrives, and the button jumps to the floor and calls the developer. Everything is made up.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `storyboard.png` | six stills from `design-system/templates/remotion/src/scenes/Invite.tsx` (entry `src/entries/invite.tsx`, composition `Invite`) | video render only after OK |

## Checks

- Weak points: The phone fills about half the frame, so form text is small on a phone; the depth is CSS 3D, shadows are soft gradients; the invite is a drawn card, not a real paste.
- social-lint: humanize 0 flags; caption.py: all pass, "no ask" warning ignored (TOFU); the search phrase sits just after "more"
- hookscore.py: 30.0 for the chosen hook, under the 40 floor in tools/social-lint/README.md; hook 3 scores 48.6 and is the fallback
- authenticity-critic and Critic.md: not run yet
- Never list (`Facts_Bank.md` F): 0 hits
- Founder decision: pending
