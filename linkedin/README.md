# LinkedIn page work

LinkedIn page files for Reflecto Studios, inside the Reflecto Social Agent (moved here 2026-11-25). Kept outside the website repos on purpose: main-homepage and admin-leads-marketing are only for the website.

- `page-copy.md`: every field on the live LinkedIn page.
- `reflecto-linkedin-banner.png` and `banner.html`: the cover image and its source.

## Cover

`reflecto-linkedin-banner.png` is the first of four cover images (a Premium slideshow, see page-copy.md) on the Reflecto Studios LinkedIn company page (2256 x 382, LinkedIn's 1128 x 191 at 2x). `banner.html` is its source.

- Colours and type follow `../design-system/01_Brand_Style_Guide.md`: dark tokens, signal lime `#D7FF3A`, Bricolage Grotesque, Instrument Serif italic on the brand phrase, Geist Mono for data.
- The left 290px stay empty because LinkedIn draws the page logo over the lower-left corner.
- The three Won't lines restate the studio's AI limits (`../../main-homepage/web/src/content/guardrails.ts`, `studio.ts`).
- Social media rule: never name the founders, say "two founders", or list named builds on this banner or anywhere on social media.

Render after editing (Windows, Git Bash, from this folder; needs network for Google Fonts):

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=1128,191 --virtual-time-budget=8000 \
  --screenshot="$(cygpath -w "$PWD")\\reflecto-linkedin-banner.png" "file:///$(cygpath -m "$PWD")/banner.html"
```
