# python sheet_t.py <prefix> <out.png> <frame...> : dense contact sheet (10 per row) labelled in seconds
import sys
from PIL import Image, ImageDraw
prefix, out, frames = sys.argv[1], sys.argv[2], sys.argv[3:]
cols, w, h = 10, 216, 384
rows = -(-len(frames) // cols)
sh = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (255, 0, 255))
d = ImageDraw.Draw(sh)
for k, n in enumerate(frames):
    x, y = (k % cols) * (w + 4), (k // cols) * (h + 4)
    sh.paste(Image.open(f"{prefix}-{n}.png").convert("RGB").resize((w, h)), (x, y))
    d.text((x + 4, y + 4), f"{int(n)/30:.2f}", fill=(255, 0, 255))
sh.save(out)
