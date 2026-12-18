"""Pictures of the pages in art.record_without (tools/completeness.py): extract the illustrations, contact sheets per book.

First step of the art review (skill kb-art, «Просмотр картинок через Codex»). Writes .cache/art-review/img/<book>/pNNN-KKK.png, sheets/<book>-<n>.png and manifest.json
(code → book, page, file, size, candidate records). Read-only for kb.
Usage: python -X utf8 -B pipeline/art/review_extract.py --findings <findings.json of tools/completeness.py> [book ...]
"""
import json
import os
import subprocess
import sys
import textwrap
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / ".cache/art-review"   # work folder (not in git)
HERE.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "pipeline/source"))
import pages  # noqa: E402

IMG, SHEETS = HERE / "img", HERE / "sheets"
BOOKS = json.loads((ROOT / "pipeline/source/books.json").read_text(encoding="utf-8"))
args = sys.argv[1:]
if "--findings" not in args:
    sys.exit("--findings <findings.json> is required")
FINDINGS = Path(args.pop(args.index("--findings") + 1)); args.remove("--findings")
doc = json.loads(FINDINGS.read_text(encoding="utf-8"))
F = [x for x in (doc if isinstance(doc, list) else doc["findings"]) if x["check"] == "art.record_without"]
only = set(args)
FONT = ImageFont.truetype(str(Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "arial.ttf"), 13)


def kept_rows(bid):
    """{page: [index within page of kept pictures]} by the same filter as tools/completeness.py."""
    rows = []
    lst = ROOT / ".cache/sources" / bid / "images.list"
    for line in lst.read_text(encoding="utf-8").splitlines()[2:]:
        f = line.split()
        if len(f) >= 12 and f[0].isdigit():
            rows.append((int(f[0]), f[2], int(f[3]), int(f[4]), f[10] + ":" + f[11]))
    on_pages, size_pages = defaultdict(set), defaultdict(set)
    for p, t, w, h, obj in rows:
        if t == "image":
            on_pages[obj].add(p)
            size_pages[(w, h)].add(p)
    npages = len({r[0] for r in rows}) or 1
    scans = {s for s, ps in size_pages.items() if len(ps) >= max(5, npages // 2)}
    out, k = defaultdict(list), defaultdict(int)
    for p, t, w, h, obj in rows:
        i = k[p]
        k[p] += 1
        if t != "image" or len(on_pages[obj]) >= 3 or (w, h) in scans or w < 250 or h < 250 or w * h < 120000:
            continue
        out[p].append((i, w, h))
    return out


manifest, n, skipped = [], 0, []
by_book = defaultdict(list)
for x in F:
    if not only or x["book"] in only:
        by_book[x["book"]].append(x)
for bid, xs in sorted(by_book.items()):
    b = BOOKS[bid]
    keep = kept_rows(bid)
    d = IMG / bid
    d.mkdir(parents=True, exist_ok=True)
    for x in sorted(xs, key=lambda x: x["page"]):
        p = x["page"]
        pre = d / f"p{p:03d}"
        if not list(d.glob(f"p{p:03d}-*.png")):
            subprocess.run([pages.tool("pdfimages"), "-f", str(p), "-l", str(p), "-png", b["pdf"], str(pre)],
                           capture_output=True, timeout=600)
            ks = {i for i, *_ in keep.get(p, [])}
            for f in d.glob(f"p{p:03d}-*.png"):
                if int(f.stem.split("-")[-1]) not in ks:
                    f.unlink()
        who = x["summary"].split("без картинки: ", 1)[-1]
        for f in sorted(d.glob(f"p{p:03d}-*.png")):
            with Image.open(f) as im:
                w, h = im.size
                g = im.convert("L").resize((64, 64))
            px = list(g.getdata())
            white = sum(v > 225 for v in px) / len(px)
            mean = sum(px) / len(px)
            sd = (sum((v - mean) ** 2 for v in px) / len(px)) ** 0.5
            if white > 0.8 or sd < 10:          # frames, shadows of boxes, flat backgrounds
                skipped.append(str(f.relative_to(ROOT)))
                continue
            n += 1
            manifest.append({"code": f"{n}", "book": bid, "page": p, "file": str(f.relative_to(ROOT)), "size": f"{w}x{h}",
                             "ids": x["ids"], "who": who, "conf": x["confidence"]})
    print(bid, len(xs), "pages", flush=True)

(HERE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / "skipped.json").write_text(json.dumps(skipped, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(skipped), "blank/frame pictures skipped")

# contact sheets: 4 × 3 tiles per sheet, one book per sheet series
SHEETS.mkdir(exist_ok=True)
for f in SHEETS.glob("*.png"):
    f.unlink()
T, LAB, COLS, ROWS = 300, 64, 4, 3
groups = defaultdict(list)
for m in manifest:
    groups[m["book"]].append(m)
for bid, ms in groups.items():
    for s in range(0, len(ms), COLS * ROWS):
        part = ms[s:s + COLS * ROWS]
        sheet = Image.new("RGB", (COLS * T, ROWS * (T + LAB)), "white")
        dr = ImageDraw.Draw(sheet)
        for j, m in enumerate(part):
            x0, y0 = (j % COLS) * T, (j // COLS) * (T + LAB)
            with Image.open(ROOT / m["file"]) as im:
                im = im.convert("RGB")
                im.thumbnail((T - 6, T - 6))
                sheet.paste(im, (x0 + (T - im.width) // 2, y0 + (T - im.height) // 2))
            lines = [f"#{m['code']}  с.{m['page']}  {m['size']}"] + textwrap.wrap(m["who"], 44)[:3]
            dr.text((x0 + 4, y0 + T), "\n".join(lines), fill="black" if m["conf"] == "high" else "gray", font=FONT)
            dr.rectangle([x0, y0, x0 + T - 1, y0 + T + LAB - 1], outline="#bbb")
        sheet.save(SHEETS / f"{bid}-{s // (COLS * ROWS) + 1:02d}.png")
print(len(manifest), "pictures,", len(list(SHEETS.glob("*.png"))), "sheets")
