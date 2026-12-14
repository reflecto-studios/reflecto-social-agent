# W3-N4: The parcel talks

Platform(s): Instagram · Bucket: MOFU (BOFU no) · Lane: wit · Series: none · Planned: Sat 19 Dec 2026, between 11:00 and 11:59 IST
Rides: evergreen (`Weekly/Final_Plan_2026-12-15.md`) · Stale after: none · Audio: none chosen (sound idea below)
Test tags (`Experiments.md`): T1:wit T2:reel T4:hinglish
Signals used: none · Sources for every claim: Facts_Bank H (D2C pain: returns on cash-on-delivery orders). No numbers claimed.
Status: storyboard for the owner's OK. No video rendered, nothing posted.

## Narrative strategy

Core idea: A cash-on-delivery box narrates its failed trips; a confirm message stops the third one at the warehouse door.
Primary audience: D2C brand owners · Reader takeaway: Confirm a cash-on-delivery order before it ships.
Media: 14.5 s reel, 1080 x 1920, 30 fps · CTA intent: none · Everything on screen is made up.

## Hooks considered

1. Main teesri baar Nagpur ja raha hoon.
2. Maine order hi nahi kiya, said the customer. The box was already packed.
3. Galat size, darwaza band, ab kya?

Chosen: 1 because a tired box speaking in first person is a picture and a voice at once; muted viewers get it from the two Nagpur stamps.

## Instagram caption

This parcel is going to Nagpur for the third time, and it has had enough. 📦

Cash on delivery returns can start before a box even leaves: a wrong size, a locked door, an order nobody remembers placing. A short confirm message before dispatch can catch that last one while the parcel is still in the warehouse, where it would rather be anyway.

The parcel and its trips are made up.

#d2cindia #cashondelivery #ecommerceindia #smallbusinessindia

## Shot list

| Time (s) | Picture | Words on screen | Motion | Sound |
| --- | --- | --- | --- | --- |
| 0.0-2.5 | Box hops over a torn-paper map, two NAGPUR stamps | Main teesri baar Nagpur ja raha hoon. | on threes: hop, route dashes crawl | paper rustle, tired sigh |
| 2.5-4.9 | Too-long kurta beside the box, return stamp | Pehli baar: galat size. / M manga tha? / WAPAS | map slides, stamp slams | stamp thud |
| 4.9-7.3 | Locked door, box knocking | Doosri baar: darwaza band. / tak tak | box rocks into door | two knocks |
| 7.3-10.8 | Warehouse shutter, two chat slips drop | Teesri baar... / Order confirm karein? / Maine order hi nahi kiya. / RUKO | slips drop, box eyes go wide | message pop, brake screech |
| 10.8-14.5 | Home: box in blue slippers on a rug | Ghar pe hi theek tha. / Bhejne se pehle, pooch lo. | slow breathing | soft slipper shuffle, sitar-like pluck |

## Sound idea

Lo-fi tabla and paper foley, one stamp thud per trip; music drops out on RUKO. Optional voice for the box: en-US-AndrewNeural (needs a listen; Hinglish pronunciation is unproven).

## Alt text

Torn-paper map collage. A tired cardboard parcel with drawn eyes and two Nagpur stamps says in Hinglish that it is going to Nagpur for the third time. Wrong size, a locked door, then a confirm message gets the reply that no order was placed, a red stop stamp, and the parcel rests at home in slippers. The parcel is made up.

## Media

| File | Spec / source | Notes |
| --- | --- | --- |
| `storyboard.png` | six stills from `design-system/templates/remotion/src/scenes/Parcel.tsx` (entry `src/entries/parcel.tsx`, composition `Parcel`) | video render only after OK |

## Checks

- Weak points: Hinglish lines are a test (T4); the wrong-size garment reads as a shirt more than a kurta.
- social-lint: humanize 0 flags; caption.py: all pass, "no ask" warning ignored (MOFU)
- hookscore.py: 39.2 for the chosen hook, under the 40 floor in tools/social-lint/README.md; the scorer under-rates wit and Hinglish, owner to judge
- authenticity-critic and Critic.md: not run yet
- Never list (`Facts_Bank.md` F): 0 hits
- Founder decision: pending
