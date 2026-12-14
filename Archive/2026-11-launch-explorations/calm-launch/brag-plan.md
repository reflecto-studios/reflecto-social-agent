# Launch video and launch image: plan (2026-11-25)

## Answers from the codebase (main-homepage)

- What it is: an independent studio in Jaipur that builds MVPs, AI agents and business websites.
- Who for: startup founders who need an MVP or an AI feature; operations-heavy businesses (travel, D2C, food, local) that want a website or an automation.
- What sets it apart: the limits are written first. Site line (`components/home/LimitsStatement.tsx`): "Before we build any AI, we write down what it must never do."
- Most concrete claim: the WhatsApp trip automation (`content/automations.ts`): "Drivers confirm each trip on WhatsApp and the trip sheet updates itself." Won't line: "Never closes a trip record until the driver confirms the details it read."
- Visual hook: the signature sentence firming up word by word (the site's own ScrollReveal effect), "never" in Instrument Serif italic.
- Real flow to show: driver gets the trip on WhatsApp, replies, the sheet row waits (hold), the driver taps Confirm, the row closes (allow). Records are placeholders (trip 0412, a sample plate), not client data.
- Tone: `polished` with a little warmth. Calm, sure, the opposite of AI hype.
- Share line: We are open for projects. MVPs, AI agents and websites, with the limits written first.

Social rules applied: no founder names, no build names or screenshots (the home hero wall of builds is not used), no prices.

## Identity (from `app/globals.css`, dark theme, and `app/layout.tsx`)

bg `#07080a`, surface `#0d0f12`, surface-2 `#14171b`, ink `#f4f4f5`, muted `#a1a1aa`, line `#1c1f24`, line-strong `#2b2f36`, accent `#d7ff3a`, allow `#34d399`, deny `#f87171`, hold `#fbbf24`. Bricolage Grotesque (display), Geist (body), Geist Mono (data), Instrument Serif italic (one word). R mark from `components/brand/logo-paths.ts` (dark values: lime, echoes at 0.4 and 0.7).

## Video: vertical 1080 x 1920, 30 fps, 22.0 s, 120 BPM (beat 0.5 s, bar 2 s), cuts on beats

| # | Time | Scene | On screen |
| --- | --- | --- | --- |
| 1 | 0.0 to 4.0 | Hook | "Before we build any AI, we write down what it must never do." Words firm up from 12% opacity, one per beat-eighth; settled by 2.4 s, held to 4.0 s. "never" in lime serif italic |
| 2 | 4.0 to 11.0 | The thing in use | Top caption: "Drivers confirm each trip on WhatsApp. The trip sheet updates itself." A chat card: trip message in, driver reply types in, a sheet row appears as Waiting (hold), Confirm button pressed, row flips to Confirmed (allow). Bottom line from 8.5 s: "It never closes a trip until the driver confirms." |
| 3 | 11.0 to 15.0 | What we build | "We build" then three lines on beats: MVPs for startups / AI agents and automation / Websites that bring enquiries |
| 4 | 15.0 to 18.5 | How we work | "Scope in writing before work starts." then "Two projects at a time." |
| 5 | 18.5 to 22.0 | Outro | R mark (echoes slide in), Reflecto Studios, "Now taking projects", reflect-o.studio, Jaipur, India |

Transitions: old content fades and lifts out over 0.25 s, then the new scene comes in (no crossfade). Safe area: readable text between y 250 and 1536, and out of the right 140 px below y 960.

Sound: synthesized in code at 120 BPM in A minor. Soft kick on beats, closed hats on eighths from bar 2, bass on roots, a warm pad (Am, F, C, G, one chord per bar), a sine pluck on scene 3's three lines and a soft riser into the outro. Cut accents are low filtered noise swells, under the music.

## Image: 1080 x 1350 (4:5), for LinkedIn and Instagram

Mark and name top left. Headline "Now taking projects." Supporting line "MVPs, AI agents and websites, with the limits written first." A card with the signature sentence and three rules from the site. Footer in Geist Mono: Jaipur, India / reflect-o.studio. One accent: lime on "never" and the mark.
