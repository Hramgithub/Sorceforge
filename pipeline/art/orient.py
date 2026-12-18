"""Orientation of the record pictures against the page of the book they come from (read-only for kb).

For every `images[]` item whose `source` names a book page: render the page (50 dpi, grey), search the picture in it in
all 8 orientations (mirror, 90° turns) at many scales by normalized cross-correlation (FFT), and compare the scores.
Writes result.json: {file, id, book, page, scores{orient: ncc}, best, verdict} — verdict ok | turned | not_found | no_page.
Usage: python -X utf8 -B pipeline/art/orient.py [--books a,b] [--test <picture> <book> <physical page>]
Work folder .cache/art-orient (page renders, result.json); a stopped run goes on from where it stopped.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / ".cache/art-orient"   # work folder (not in git)
HERE.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "pipeline/source"))
import pages  # noqa: E402

BOOKS = json.loads((ROOT / "pipeline/source/books.json").read_text(encoding="utf-8"))
TITLES = sorted(((b["title"], i) for i, b in BOOKS.items() if b.get("title") and b.get("pdf")), key=lambda x: -len(x[0]))
OR = {"orig": None, "mirror": Image.Transpose.FLIP_LEFT_RIGHT, "rot90": Image.Transpose.ROTATE_90,
      "rot180": Image.Transpose.ROTATE_180, "rot270": Image.Transpose.ROTATE_270, "flipv": Image.Transpose.FLIP_TOP_BOTTOM,
      "transpose": Image.Transpose.TRANSPOSE, "transverse": Image.Transpose.TRANSVERSE}
PG = HERE / "pages"
only = set(sys.argv[sys.argv.index("--books") + 1].split(",")) if "--books" in sys.argv else None


def book_page(src, rec):
    bid = next((i for t, i in TITLES if t in src), None)
    if not bid:
        m = re.match(r"^([a-z0-9-]+),", src)
        bid = m.group(1) if m and m.group(1) in BOOKS else None
    if not bid:   # title written differently («#8» against «#08 - …»): the record's book with the longest common prefix
        def pre(t):
            return next((k for k, (x, y) in enumerate(zip(t, src)) if x != y), min(len(t), len(src)))
        bs = {s.get("book_id") for s in rec.get("sources") or [] if s.get("book_id") in BOOKS}
        cand = sorted(((pre(BOOKS[b].get("title", "")), b) for b in bs), reverse=True)
        bid = cand[0][1] if cand and (cand[0][0] >= 12 or len(bs) == 1) else None
    if not bid or not BOOKS[bid].get("pdf"):
        return None, None
    m = re.search(r"физ\.\s*(\d+)", src)
    if m:
        return bid, int(m.group(1))
    m = re.search(r"с\.\s*(\d+)", src)
    return (bid, pages.physical_of(BOOKS[bid], int(m.group(1)))[0]) if m else (bid, None)


def page_img(bid, p):
    f = PG / bid / f"p{p:03d}.png"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([pages.tool("pdftoppm"), "-gray", "-r", "50", "-f", str(p), "-l", str(p), "-png", "-singlefile",
                        BOOKS[bid]["pdf"], str(f.with_suffix(""))], capture_output=True, timeout=120)
    return np.asarray(Image.open(f).convert("L"), dtype=np.float64) if f.exists() else None


class Page:
    def __init__(self, a):
        self.a, (self.H, self.W) = a, a.shape
        self.F = np.fft.rfft2(a)
        z = np.zeros((self.H + 1, self.W + 1))
        self.S1, self.S2 = z.copy(), z.copy()
        self.S1[1:, 1:] = a.cumsum(0).cumsum(1)
        self.S2[1:, 1:] = (a * a).cumsum(0).cumsum(1)

    def ncc(self, t):
        h, w = t.shape
        if h > self.H or w > self.W or h < 12 or w < 12:
            return -1.0
        t0 = t - t.mean()
        nt = np.sqrt((t0 * t0).sum())
        if nt < 1e-6:
            return -1.0
        c = np.fft.irfft2(self.F * np.conj(np.fft.rfft2(t0, s=self.a.shape)), s=self.a.shape)[:self.H - h + 1, :self.W - w + 1]
        n = h * w

        def box(S):
            return S[h:, w:] - S[:-h, w:] - S[h:, :-w] + S[:-h, :-w]
        s1, s2 = box(self.S1), box(self.S2)
        var = np.maximum(s2 - s1 * s1 / n, 1e-6)
        return float((c / (nt * np.sqrt(var))).max())


def scores(pg, art):
    out = {}
    for name, tr in OR.items():
        im = art if tr is None else art.transpose(tr)
        best = -1.0
        for k in range(22):
            fw = 0.10 * 1.12 ** k
            w = int(pg.W * fw)
            if w > pg.W:
                break
            h = max(1, round(w * im.height / im.width))
            if h > pg.H:
                break
            best = max(best, pg.ncc(np.asarray(im.resize((w, h), Image.LANCZOS), dtype=np.float64)))
        out[name] = round(best, 3)
    return out


if "--test" in sys.argv:   # --test <picture> <book> <physical page>
    f, b, n = sys.argv[sys.argv.index("--test") + 1:][:3]
    art = Image.open(f).convert("L")
    print(scores(Page(page_img(b, int(n))), art))
    sys.exit()

items = []
for p in sorted((ROOT / "kb").rglob("*.json")):
    if p.parent.name == "terms":
        continue
    r = json.loads(p.read_text(encoding="utf-8"))
    for im in r.get("images") or []:
        bid, pg = book_page(im.get("source") or "", r)
        if only and bid not in only:
            continue
        items.append({"file": im["file"], "id": r["id"], "kind": im.get("kind"), "book": bid, "page": pg})
print(len(items), "pictures", flush=True)

res, cache = [], {}
done = set()
outf = HERE / "result.json"
if outf.exists() and not only:
    res = [x for x in json.loads(outf.read_text(encoding="utf-8")) if x["verdict"] != "timeout"]   # timeouts are tried again
    done = {(x["file"], x["id"]) for x in res}
for n, it in enumerate(items, 1):
    if (it["file"], it["id"]) in done:
        continue
    f = ROOT / "app" / it["file"]
    if not it["book"] or not it["page"] or not f.exists():
        it["verdict"] = "no_page"
        res.append(it)
        continue
    key = (it["book"], it["page"])
    if key not in cache:
        cache.clear()
        try:
            a = page_img(*key)
        except subprocess.TimeoutExpired:
            print('timeout', key, flush=True)
            it["verdict"] = "timeout"
            res.append(it)
            continue
        cache[key] = Page(a) if a is not None else None
    pg = cache[key]
    if pg is None:
        it["verdict"] = "no_page"
    else:
        with Image.open(f) as im:
            art = im.convert("RGBA")
            bg = Image.new("RGBA", art.size, "white")
            art = Image.alpha_composite(bg, art).convert("L")
        s = scores(pg, art)
        best = max(s, key=s.get)
        it["scores"], it["best"] = s, best
        it["verdict"] = ("not_found" if s[best] < 0.45 else
                         "turned" if best != "orig" and s[best] - s["orig"] >= 0.08 else "ok")
    res.append(it)
    if n % 25 == 0:
        outf.write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
        print(n, flush=True)
outf.write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
from collections import Counter  # noqa: E402
print(Counter(x["verdict"] for x in res))
