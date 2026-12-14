# Templates for bespoke pieces

Carousels, decks, squares and stories come from `../engine/` (spec in, PNGs out). Posters and videos are bespoke: copy a proven template into the post folder, change the copy and timing, keep the structure. Run everything with `python` from the agent folder or the post folder (which Python does what: `../../Tools_and_Skills.md`).

Fonts load from Google Fonts at render time (Inter Tight, Geist Mono; retheme 2026-12-11), so rendering needs a network connection.

**Remotion kit (2026-12-11):** `remotion/` is a React reel project with the brand components (3D phone, notification pile, word-by-word, pills, proof stack, end card); see `remotion/README.md`. Use it for reels that need depth or beat-synced motion; the HTML template below handles flat type-led pieces.

## Poster

1. `cp design-system/templates/posters/trailer-poster.src.html Weekly/<Monday>/<id>-<slug>/poster.src.html` (or `notes-poster.src.html` for the wit look).
2. Edit the copy in the copy.
3. `python design-system/templates/posters/build_poster.py Weekly/<Monday>/<id>-<slug>/poster.src.html Weekly/<Monday>/<id>-<slug>/poster.png`
4. Open the PNG and check it against `../01_Brand_Style_Guide.md` section 10.

## Reel or trailer with voiceover (worked example: `Weekly/2026-11-23/W0-launch/`)

From a new folder, for example `Weekly/<Monday>/<id>-<slug>/work/`:

1. Copy everything: `cp design-system/templates/video/* <work folder>/` and `cd` into it.
2. **Voice:** edit `vo_script.json` (the lines, natural voice `en-US-AndrewNeural`), then `python vo.py`. It writes `vo/<id>.wav` and each line's length.
3. **Picture:** set the scene times at the top of the script in `trailer.src.html` around those lengths (each line must fit its slot; hold text long enough to read). `python build.py`, then `python stills.py <times...>` and look at the stills.
4. **Sound:** set `DUR`, `VO_AT` and the arrangement in `score_vo.py`; `python score_vo.py`. Check loudness: `ffmpeg -i score_vo.wav -af ebur128 -f null -` should end near -16 LUFS (adjust the final peak line if not).
5. **Frames:** `python render.py 30 <seconds> <poster time>` (frame 0 becomes the poster frame).
6. **Encode:** `bash encode.sh <seconds> <name>` gives `<name>-9x16.mp4`, `<name>-4x5-linkedin.mp4` (crop `1080:1350:0:285`) and `<name>-cover.jpg`, each under 30 MB.
7. Delete `frames/` once the files are checked; keep the sources.

| Template | From | What to change |
| --- | --- | --- |
| `posters/trailer-poster.src.html` | the W0 movie poster | Tagline, title, badge, billing block |
| `posters/notes-poster.src.html` | the wit notes-app poster (archived Gen Z set) | pov line, note title and items, stickers |
| `video/` | the W0 voiceover trailer | `vo_script.json`, the scene times in `trailer.src.html`, `DUR`, `VO_AT` and the arrangement in `score_vo.py` |
