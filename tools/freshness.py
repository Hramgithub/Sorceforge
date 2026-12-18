"""Freshness of the overview documents (Р-273): what a release forgot to update.

`tools/check.py` adds these as warnings on every run; alone: `python tools/freshness.py`.
Looks at:
  - README.md «Состояние»: the total of records against the base (`python tools/status.py --readme` rewrites it);
  - the last decision Р-NN named in README.md, the header of docs/project-goal.md and the «Сейчас» of the handoff;
  - the handoff: «## Сейчас (ГГГГ-ММ-ДД)» not older than the last commit of kb/, no old «Где остановились» sections
    (they go to docs/handoff/archive/);
  - app/index.html rebuilt but not committed;
  - the last project review (checks/<ГГГГММДД>-review/) not older than 30 days.
"""
from __future__ import annotations

import datetime as dt
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kblib import ROOT  # noqa: E402

HANDOFF = ROOT / "docs/handoff/20261021-kb-state.md"
REVIEW_DAYS = 30


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", cwd=ROOT).stdout.strip()


def last_decision() -> int:
    log = (ROOT / "docs/project-goal.md").read_text(encoding="utf-8")
    return max(int(n) for n in re.findall(r"(?m)^\| Р-(\d+) \|", log))


def named_decision(text: str, pattern: str) -> int | None:
    m = re.search(pattern, text)
    return int(m.group(1)) if m else None


def stale(kinds: Counter | None = None) -> list[str]:
    out: list[str] = []
    last = last_decision()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    goal = (ROOT / "docs/project-goal.md").read_text(encoding="utf-8")
    hand = HANDOFF.read_text(encoding="utf-8")

    if kinds is not None:
        total = sum(n for k, n in kinds.items() if k)
        m = re.search(r"\| \*\*Всего\*\* \| \*\*(\d+)\*\*", readme)
        if not m or int(m.group(1)) != total:
            out.append(f"README.md, «Состояние»: {m.group(1) if m else 'нет таблицы'} записей, в базе {total} — "
                       "`python tools/status.py --readme`")

    for where, text, pattern in (
            ("README.md, «Состояние»", readme, r"решения Р-\d+…Р-(\d+)"),
            ("docs/project-goal.md, шапка", goal, r"журнал решений — до Р-(\d+)"),
            ("передаточный документ, «Сейчас»", hand, r"решения до Р-(\d+)")):
        n = named_decision(text, pattern)
        if n != last:
            out.append(f"{where}: последнее решение {f'Р-{n}' if n else 'не названо'}, в журнале Р-{last}")

    m = re.search(r"(?m)^## Сейчас \((\d{4}-\d{2}-\d{2})\)", hand)
    kb_date = git("log", "-1", "--format=%cs", "--", "kb")
    if not m:
        out.append("передаточный документ: нет раздела «## Сейчас (ГГГГ-ММ-ДД)» вверху")
    elif kb_date and m.group(1) < kb_date:
        out.append(f"передаточный документ: «Сейчас» от {m.group(1)}, база менялась {kb_date} — переписать раздел")
    old = len(re.findall(r"(?m)^## Где остановились", hand))
    if old:
        out.append(f"передаточный документ: {old} старых разделов «Где остановились» — перенести в docs/handoff/archive/")

    if git("status", "--porcelain", "--", "app/index.html"):
        out.append("app/index.html пересобран и не закоммичен — закоммитить вместе с работой")

    reviews = sorted(p.name[:8] for p in (ROOT / "checks").glob("*-review") if p.is_dir() and p.name[:8].isdigit())
    if not reviews:
        out.append("ревью проекта не найдено (checks/<ГГГГММДД>-review/) — провести")
    else:
        age = (dt.date.today() - dt.datetime.strptime(reviews[-1], "%Y%m%d").date()).days
        if age > REVIEW_DAYS:
            out.append(f"последнее ревью проекта {age} дн. назад (checks/{reviews[-1]}-review) — пора следующее")
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    from kblib import records
    kinds = Counter(r.get("kind") for _, r in records() if isinstance(r, dict))
    found = stale(kinds)
    for line in found:
        print("  " + line)
    print(f"Устаревших мест: {len(found)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
