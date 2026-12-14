# python sheet.py <prefix> <out.png> <frame...> : contact sheet of stills
import sys
from PIL import Image, ImageDraw
prefix, out, frames = sys.argv[1], sys.argv[2], sys.argv[3:]
cols = 6; w, h = 360, 640
rows = -(-len(frames) // cols)
sh = Image.new("RGB", (cols * (w + 10) + 10, rows * (h + 34) + 10), (60, 60, 60))
d = ImageDraw.Draw(sh)
for k, n in enumerate(frames):
    x, y = 10 + (k % cols) * (w + 10), 10 + (k // cols) * (h + 34)
    sh.paste(Image.open(f"{prefix}-{n}.png").convert("RGB").resize((w, h)), (x, y))
    d.text((x + 4, y + h + 6), f"frame {n} = {int(n)/30:.1f}s", fill=(255, 255, 255))
sh.save(out)
