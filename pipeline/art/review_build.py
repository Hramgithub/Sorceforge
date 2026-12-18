"""Decisions of the art review → mapping for pipeline/art/add_images.py and the atmosphere list.

decisions.json: {"<code>": "atm: <what>" | "<target id> | <kind> | <caption>" | "ask: <why>" | "skip"} (codes of manifest.json).
Pages whose every picture was skipped as a blank/frame, and pages decided only atm/skip, go to the atmosphere list
(Р-241: looked at). Writes <out>/review.json, review-atmosphere.json, review-ask.json.
Usage: python -X utf8 -B pipeline/art/review_build.py --out checks/<ГГГГММДД>-art
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / ".cache/art-review"   # work folder of review_extract.py
sys.path.insert(0, str(ROOT / "pipeline/source"))
import pages  # noqa: E402

BOOKS = json.loads((ROOT / "pipeline/source/books.json").read_text(encoding="utf-8"))
man = {m["code"]: m for m in json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))}
dec = {}
for f in sorted(HERE.glob("decisions-*.json")):
    dec.update(json.loads(f.read_text(encoding="utf-8")))
over = json.loads((HERE / "decisions-lead.json").read_text(encoding="utf-8")) if (HERE / "decisions-lead.json").exists() else {}
dec.update(over)   # the lead's corrections win
if "--out" not in sys.argv:
    sys.exit("--out checks/<ГГГГММДД>-art is required")
OUT = ROOT / sys.argv[sys.argv.index("--out") + 1]
OUT.mkdir(parents=True, exist_ok=True)


def where(bid, p):
    b = BOOKS[bid]
    off = pages.offset_at(b, p)
    page = f"с. {p + off} (физ. {p})" if off not in (None, 0) else f"с. {p}"
    return f"{b.get('title', bid)}, {page}"


mapping, atm, ask = [], defaultdict(list), []
added_pages = set()
for code, d in dec.items():
    m = man[code]
    key = (m["book"], m["page"])
    if d.startswith("atm:"):
        atm[key].append(d[4:].strip())
    elif d.startswith("ask:"):
        ask.append({"code": code, "book": m["book"], "page": m["page"], "file": m["file"], "why": d[4:].strip(), "who": m["who"]})
    elif d == "skip":
        atm[key].append("")
    else:
        target, kind, caption, crop = [s.strip() for s in (d.split("|") + ["", "", ""])[:4]]
        slug = target.split("/")[-1].split(":")[-1]
        mapping.append({"target": target, "src": (crop or m["file"]).replace("\\", "/"), "kind": kind, "caption": caption or None,
                        "source": where(*key), "name": f"{m['book'].removesuffix('-en').removesuffix('-ru')}-{slug}"})
        added_pages.add(key)
# a record gets one picture per name: second picture of the same record from one book — a numbered name
seen = defaultdict(int)
for it in mapping:
    seen[it["name"]] += 1
    if seen[it["name"]] > 1:
        it["name"] += f"-{seen[it['name']]}"
for f in json.loads((HERE / "skipped.json").read_text(encoding="utf-8")):
    bid, p = Path(f).parent.name, int(Path(f).stem.split("-")[0][1:])
    if not any(m["book"] == bid and m["page"] == p for m in man.values()):
        atm[(bid, p)].append("оформление: рамки и фон, иллюстрации нет")
asked = {(a["book"], a["page"]) for a in ask}
atmo = [{"book_id": b, "physical_page": p, "what": "; ".join(x for x in dict.fromkeys(w) if x) or "просмотрено: картинка не для записи"}
        for (b, p), w in sorted(atm.items()) if (b, p) not in added_pages and (b, p) not in asked]
for name, data in (("review.json", mapping), ("review-atmosphere.json", atmo), ("review-ask.json", ask)):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(f"картинок в записи: {len(mapping)}, страниц атмосферы: {len(atmo)}, вопросов: {len(ask)}, решено {len(dec)} из {len(man)}")
