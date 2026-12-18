#!/usr/bin/env python3
"""Salary benchmark by full comparable segment.

Reports median of advertised minimum, median of advertised maximum, and a
clearly labeled midpoint estimate. Hidden salary remains missing. Segments
with fewer than 30 disclosed records are labeled exploratory.
"""

import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

SEGMENT_FIELDS = (
    "function", "seniority", "industry", "company_type", "location",
    "salary_currency", "salary_period",
)


def percentile(values, fraction):
    ordered = sorted(values)
    index = (len(ordered) - 1) * fraction
    lower = int(index)
    upper = min(lower + 1, len(ordered) - 1)
    weight = index - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def benchmark(path):
    groups = defaultdict(lambda: {"total": 0, "mins": [], "maxs": [], "mids": [], "bases": set()})
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = tuple((row.get(field) or "").strip() for field in SEGMENT_FIELDS)
            groups[key]["total"] += 1
            disclosed = (row.get("salary_disclosed") or "").strip().lower() in {"true", "1", "yes"}
            if not disclosed:
                continue
            try:
                low = float(row.get("salary_min") or "")
                high = float(row.get("salary_max") or "")
            except ValueError:
                continue
            if low > 0 and high >= low:
                groups[key]["mins"].append(low)
                groups[key]["maxs"].append(high)
                groups[key]["mids"].append((low + high) / 2)
                groups[key]["bases"].add((row.get("salary_basis") or "unknown").strip() or "unknown")
    return groups


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: salary_benchmark.py <jobs.csv>")
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        return 1
    for key, data in sorted(benchmark(path).items()):
        total, mids = data["total"], data["mids"]
        disclosure = len(mids) / total if total else 0
        label = "exploratory_n<30" if len(mids) < 30 else "reportable"
        basis_warning = " mixed_salary_basis" if len(data["bases"]) > 1 else ""
        if mids:
            print(
                f"{key} total={total} disclosed={len(mids)} disclosure={disclosure:.1%} "
                f"median_min={statistics.median(data['mins']):.2f} "
                f"median_max={statistics.median(data['maxs']):.2f} "
                f"midpoint_estimate_median={statistics.median(mids):.2f} "
                f"midpoint_q1={percentile(mids, 0.25):.2f} midpoint_q3={percentile(mids, 0.75):.2f} "
                f"label={label}{basis_warning} bases={sorted(data['bases'])}"
            )
        else:
            print(f"{key} total={total} disclosed=0 disclosure=0.0% median=missing label={label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
