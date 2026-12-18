"""Old | new pairs of replace.json on sheets (pairs-N.png); `--write` overwrites the old files (WebP 80, ≤1400 px)."""
import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / ".cache/art-review"   # work folder: replace.json, crops/
R = json.loads((HERE / "replace.json").read_text(encoding="utf-8"))
FONT = ImageFont.truetype(str(Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "arial.ttf"), 13)
items = list(R.items())
if "--write" in sys.argv:
    for old, new in items:
        im = Image.open(HERE / new)
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
        im.thumbnail((1400, 1400))
        im.save(ROOT / old, "WEBP", quality=80, method=6)
    print(len(items), "replaced")
    sys.exit()
T, PER = 195, 9
for s in range(0, len(items), PER):
    part = items[s:s + PER]
    sheet = Image.new("RGB", (3 * 2 * (T + 5), ((len(part) + 2) // 3) * (T + 22)), "white")
    dr = ImageDraw.Draw(sheet)
    for j, (old, new) in enumerate(part):
        x, y = (j % 3) * 2 * (T + 5), (j // 3) * (T + 22)
        for k, f in enumerate((ROOT / old, HERE / new)):
            im = Image.open(f).convert("RGB")
            im.thumbnail((T, T))
            sheet.paste(im, (x + k * (T + 5), y))
        dr.text((x, y + T + 3), f"{s + j + 1}. {Path(old).stem[:40]}", fill="black", font=FONT)
    sheet.save(HERE / f"pairs-{s // PER + 1}.png")
print("sheets written")
