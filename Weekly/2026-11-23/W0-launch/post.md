# W0 launch, trailer with voiceover (2026-11-25): the first posts on LinkedIn and Instagram

The founders preferred the action-trailer version over the calm and Gen Z ones, then asked for a voiceover, first deep and then a normal male voice (the final cut uses the natural voice). This set replaces the earlier launch sets (now in `Archive/2026-11-launch-explorations/`). Funnel: BOFU (launch, one ask; launch exception, `Content_Strategy.md` section 4). Lane: wit (the trailer parody voice). Theme: `trailer`. Week plan: `../00_Week_Index.md`. Every claim: `Facts_Bank.md` sections A to E. The reckless "AI assistant" in the chaos scene is an obvious parody, not any real product.

## Files (v3, the version to post, 2026-11-29)

v3 is v2 re-rendered on 2026-11-29 with the new domain, reflect-o.studio, on the end card (same frames, voice and mix). v2 was scheduled for 26 Nov but never published; its files are kept for reference.

| File | Use |
| --- | --- |
| `launch-trailer-v3-9x16.mp4` | Instagram Reel (1080 x 1920, 35 s, natural voiceover + score, -16 LUFS) |
| `launch-trailer-v3-4x5-linkedin.mp4` | LinkedIn feed video (1080 x 1350 centre cut of the same frames) |
| `launch-trailer-v3-cover.jpg` | Reel cover and LinkedIn thumbnail (the end card) |
| `launch-poster.png` | Movie poster, 1080 x 1350, both platforms (day 3) |
| `work-v2/` | Sources for v2: `trailer.src.html`, `vo_script.json` + `vo/`, `score_vo.py`, `encode.sh` |
| `work/` | Sources of v1 (39.5 s, kept for reference; its videos are in `../../../Archive/2026-11-launch-explorations/W0-rejected-takes/trailer-v1-natural-voice/`) |

## Why v2 (rethought before the 26 Nov 11:00 IST go-live)

- **Hook in frame 1:** v1 opened on a black screen with typing; v2 opens on the reckless AI already making promises, with the opening line spoken and captioned over it. Most viewers decide in the first second.
- **Paced to the natural voice:** v1 was timed for the longer, pitched-down voice, so Andrew's lines left dead air. v2 is retimed line by line: 35 s instead of 39.5 s, each rule still held 2 s.
- **Brand from the start:** a "Reflecto Studios presents" credit in the first seconds, not only the end card.
- **A clear next step:** the end card adds "DM us to start" (Instagram links are not clickable; works on both).
- Same story, rules, proof, voice and mix level as the version the founders approved.

## The voice

- Voice (founders, 2026-11-25: "choose a normal male voice"): Microsoft `en-US-AndrewNeural` through edge-tts, a natural warm male voice at about 115 to 118 Hz, at its normal pitch. Light processing only: a gentle EQ, light compression and a small room reverb. No pitch shifting.
- Delivery still follows the story: slower on the cold open, a quiet "Nobody... asked a human", slightly louder on "Wrote the rules... first" and "Reflecto Studios" (`work/vo_script.json`).
- The music ducks about 7 dB under the voice. Whole mix: -16.0 LUFS integrated.
- The earlier deep, pitched-down trailer voice is kept for reference in `Archive/2026-11-launch-explorations/W0-rejected-takes/`.
- Only the public lines in `vo_script.json` were sent to Microsoft's online voice service.
- Final choice (2026-11-25): the founders asked for "anything smooth, clear and best" and left it to the agent. Andrew is kept: of the voices auditioned it has the steadiest, clearest delivery at a natural male pitch (about 115 to 118 Hz), every line fits its slot without rushing, and it needs no pitch processing, so it stays smooth. Claude cannot hear audio; a quick listen on a phone speaker before posting is still sensible.

## Voiceover script (v2 timings)

| Time | On screen | Line |
| --- | --- | --- |
| 0.25 | Reckless-AI chat bubbles, "Reflecto Studios presents", the line typed as a caption | In a world... where AI says yes... to everything. |
| 3.8 | NOBODY ASKED A HUMAN. | Nobody... asked a human. |
| 6.0 / 7.0 | ONE STUDIO / WROTE THE RULES FIRST. | One studio. / Wrote the rules... first. |
| 9.05 / 11.0 / 13.1 / 15.1 | The four rules, 2 s each | It reads by default. / Writing or sending... needs your yes. / Risky steps... wait for a person. / No answer... without a source. |
| 17.25 | WhatsApp trip desk, sheet confirms at 19.75 | Drivers confirm on WhatsApp. And the sheet... updates itself. |
| 21.55 / 22.55 / 23.55 | MVPs. / AI AGENTS. / WEBSITES. | MVPs. / AI agents. / Websites. |
| 24.55 / 25.55 | SCOPE IN WRITING. / TWO PROJECTS AT A TIME. | Scope in writing. / Two projects... at a time. |
| 28.5 | R mark, REFLECTO STUDIOS | Reflecto Studios. |
| 30.0 | NOW TAKING PROJECTS | Now taking projects. |
| 31.5 | Coming to your business. · reflect-o.studio · DM us to start | Coming... to your business. |

## Posting order

1. Day 1, Thu 26 Nov, 11:00 IST: the trailer on both. Instagram as a Reel (`launch-trailer-v3-9x16.mp4`, cover `launch-trailer-v3-cover.jpg`, tick "Also share to feed"). LinkedIn as a native video upload (`launch-trailer-v3-4x5-linkedin.mp4`), with the cover as its thumbnail.
2. The poster: Instagram Fri 27 Nov 11:00, LinkedIn Sat 28 Nov 11:00 (alternating schedule). On Instagram, pin both to the top of the grid.

## Final short captions (founders' request, 2026-11-25: small captions with hashtags)

These replace the longer day-1 captions below for the launch video. Re-scheduled for Sun 29 Nov, 11:00 IST (founders' approval in chat, 2026-11-29; LinkedIn link without UTM tags at their request).

**LinkedIn (upload `launch-trailer-v3-4x5-linkedin.mp4`, thumbnail `launch-trailer-v3-cover.jpg`)**

In a world where AI says yes to everything, we wrote the rules first.

Reflecto Studios is now open for projects: MVPs, AI agents and websites, built in Jaipur.

Start a project: https://reflect-o.studio/contact

#AIAutomation #MVPDevelopment #Jaipur

**Instagram Reel (upload `launch-trailer-v3-9x16.mp4`, crop Original or 9:16, cover = first frame or `launch-trailer-v3-cover.jpg`, tick Also share to feed)**

In a world where AI says yes to everything... we wrote the rules first. 🎬

Now taking projects: MVPs, AI agents and websites. DM us to start.

#jaipurbusiness #aiautomation #websitedesign #mvpdevelopment #smallbusinessindia

Note: `upload/` holds 9 MB copies (v3: `reflecto-launch-v3-9x16.mp4`, `reflecto-launch-v3-4x5-linkedin.mp4`) made for the browser upload tool (10 MB limit); when uploading by hand, use the full-quality files above.

## LinkedIn caption (trailer, day 1, longer version, not used)

In a world where AI says yes to everything...

One studio wrote the rules first.

Reflecto Studios is now open for projects. We build MVPs for early-stage startups, AI agents and automations for teams with too much manual work, and websites that turn visitors into enquiries. Built in Jaipur, by the people you talk to.

Our AI reads by default, and writing or sending needs your yes. Risky steps wait for a person to sign off. No answer goes out without a source.

One we built: drivers confirm each trip on WhatsApp and the trip sheet updates itself. It never closes a trip until the driver confirms.

Every project starts with a written scope, and we take two at a time. Start a project at reflect-o.studio/contact. We reply within one working day.

Link to paste (tagged): https://reflect-o.studio/contact?utm_source=linkedin&utm_medium=social&utm_campaign=W0-L1

## Instagram caption (Reel, day 1, longer version, not used)

In a world where AI says yes to everything... 🎬

One studio wrote the rules first. Our AI reads by default, sending anything needs your yes, and risky steps wait for a person.

Reflecto Studios is now open for projects: a first version of your product, AI that takes work off your team, and websites that bring enquiries. One we built: drivers confirm each trip on WhatsApp, and the trip sheet updates itself.

Made in Jaipur. Two projects at a time.

Have a project in mind? DM us. We reply within one working day.

(Instagram DMs go into `Leads.csv` with post id W0-I1; the bio link is tagged `utm_campaign=bio`.)

#jaipurbusiness #aiautomation #websitedesign #mvpdevelopment #smallbusinessindia

## Poster captions (day 3)

LinkedIn: Now showing in Jaipur, and coming to your business. Reflecto Studios builds MVPs, AI agents and websites, with the rules written before the code. Scope in writing, two projects at a time, and a reply within one working day. Start a project at reflect-o.studio/contact. (Tagged link: https://reflect-o.studio/contact?utm_source=linkedin&utm_medium=social&utm_campaign=W0-L2)

Instagram: Now showing in Jaipur. 🎬 A first version of your product, AI that takes work off your team, and websites that bring enquiries, with the rules written before the code. Scope in writing, two projects at a time. Have a project in mind? DM us, and we reply within one working day. #jaipurbusiness #aiautomation #websitedesign

Poster alt text: A movie poster on black with lime light rays. Top line: In a world where AI says yes to everything, one studio wrote the rules first. In the centre, the glowing Reflecto Studios R mark. Title: Reflecto Studios. A lime badge: Now taking projects. Below: Coming to your business. A billing block reads: Reflecto Studios presents an MVP, AI agent and website production starring rules written before the code, with scope in writing, two projects at a time, a reply within one working day, shot on location in Jaipur, India. Footer: reflect-o.studio.


Video description (LinkedIn alt text): A 35 second trailer with a narrator. It opens on an AI assistant making reckless promises; nobody asked a human. One studio wrote the rules first: it reads by default, writing or sending needs your yes, risky steps wait for a person, no answer without a source. A WhatsApp trip confirmation runs end to end. MVPs, AI agents, websites. Scope in writing, two projects at a time. Reflecto Studios, now taking projects, coming to your business, reflect-o.studio, DM us to start.

## Critic

Captions are the trailer captions that passed review on 2026-11-25 (LinkedIn 8.1, Instagram 8.1, both poster captions pass), with the reviewer's fixes applied. The voiceover only speaks on-screen lines, all from `Facts_Bank.md` sections A to E. "One studio wrote the rules first" stays a trailer line; keep it out of plain copy.
