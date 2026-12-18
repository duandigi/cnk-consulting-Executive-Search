#!/usr/bin/env python3
"""Check duplicated copies, website-link rule, module count, taxonomy duplicates.

Pairs pointing outside the repository (local custom-skill copy) are skipped
when absent, so CI on a clean checkout passes.
"""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
PAIRS = [
    (ROOT / "skills/cnk_consulting_executive_search/SKILL.md",
     HOME / "workspace/custom-skills/cnk_consulting_executive_search/SKILL.md"),
    (ROOT / "skills/cnk_consulting_executive_search/skill.yaml",
     HOME / "workspace/custom-skills/cnk_consulting_executive_search/skill.yaml"),
    (ROOT / "docs/learning-log.md",
     ROOT / "skills/cnk_consulting_executive_search/references/learning-log.md"),
    (ROOT / "docs/learning-log.md",
     HOME / "workspace/custom-skills/cnk_consulting_executive_search/references/learning-log.md"),
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"


def main():
    bad = 0
    for left, right in PAIRS:
        if not right.exists() and ROOT not in right.parents:
            print(f"SKIP external copy absent: {right}")
            continue
        ok = digest(left) == digest(right)
        print(("OK " if ok else "DRIFT ") + f"{left} <> {right}")
        bad += 0 if ok else 1
    # Website-link rule: exactly two domain occurrences, both in README.
    hits = []
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            count = text.count("cnk-consulting" + ".com.vn")
            if count:
                hits.append((path.relative_to(ROOT), count))
    total = sum(c for _, c in hits)
    ok = total == 2 and hits == [(Path("README.md"), 2)]
    print(("OK " if ok else "FAIL ") + f"website links total={total} locations={hits}")
    bad += 0 if ok else 1
    # Module count matches master skill expectation.
    modules = sorted((ROOT / "skills/modules").glob("*/SKILL.md"))
    ok = len(modules) == 13
    print(("OK " if ok else "FAIL ") + f"modules={len(modules)} expected=13")
    bad += 0 if ok else 1
    # Taxonomy first-column duplicates.
    for path in sorted((ROOT / "taxonomy").glob("*.csv")):
        rows = list(csv.reader(path.open(encoding="utf-8")))
        keys = [r[0].strip().lower() for r in rows[1:] if r]
        dupes = sorted({k for k in keys if keys.count(k) > 1})
        ok = not dupes
        print(("OK " if ok else "FAIL ") + f"taxonomy {path.name} rows={len(keys)} dupes={dupes}")
        bad += 0 if ok else 1
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
