#!/usr/bin/env python3
"""Validate and score forecast registry CSV rows.

Required columns: id, issued, object, horizon_months, base_scenario,
probability_percent, assumptions, indicators, review_date.
Optional outcome columns: outcome_direction (hit/miss), outcome_magnitude
(hit/miss), outcome_timing (hit/miss). Scoring reports hit rates separately.
"""
import argparse, csv, json, sys
from datetime import date
from pathlib import Path
REQUIRED = ["id","issued","object","horizon_months","base_scenario",
            "probability_percent","assumptions","indicators","review_date"]
def validate(rows):
    errors = []
    seen = set()
    for i, row in enumerate(rows, start=2):
        for field in REQUIRED:
            if not (row.get(field) or "").strip():
                errors.append(f"row {i}: missing {field}")
        if row.get("id") in seen:
            errors.append(f"row {i}: duplicate id {row.get('id')}")
        seen.add(row.get("id"))
        try:
            p = float(row.get("probability_percent") or "")
            if not 0 <= p <= 100: errors.append(f"row {i}: probability out of range")
        except ValueError:
            errors.append(f"row {i}: probability not numeric")
        for field in ("issued", "review_date"):
            try: date.fromisoformat((row.get(field) or "").strip())
            except ValueError: errors.append(f"row {i}: {field} not ISO date")
        try:
            if int(row.get("horizon_months") or "") not in (3, 6, 12, 36):
                errors.append(f"row {i}: horizon must be 3, 6, 12, or 36")
        except ValueError:
            errors.append(f"row {i}: horizon not integer")
    return errors
def score(rows):
    result = {}
    for dim in ("direction", "magnitude", "timing"):
        vals = [(r.get(f"outcome_{dim}") or "").strip().lower() for r in rows]
        vals = [v for v in vals if v in ("hit", "miss")]
        result[dim] = {"n": len(vals), "hits": vals.count("hit"),
                       "hit_rate_percent": round(vals.count("hit")/len(vals)*100, 1) if vals else None}
    return result
def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args(argv)
    path = Path(args.csv_path)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr); return 1
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    errors = validate(rows)
    print(json.dumps({"rows": len(rows), "errors": errors, "scores": score(rows)},
                     ensure_ascii=False, indent=2))
    return 1 if errors else 0
if __name__ == "__main__":
    raise SystemExit(main())
