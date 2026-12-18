#!/usr/bin/env python3
"""Measure taxonomy mapping precision on a hand-labeled title sample.

Input CSV columns: title_raw, expected_function, predicted_function,
expected_seniority, predicted_seniority. Reports accuracy per field and
lists mismatches. Publishable segment claims need function and seniority
accuracy at or above 90% on at least 200 labeled titles (module 04).
"""
import argparse, csv, json, sys
from pathlib import Path
def precision(rows):
    result = {}
    for field in ("function", "seniority"):
        pairs = [(r[f"expected_{field}"].strip(), r[f"predicted_{field}"].strip()) for r in rows]
        correct = sum(1 for e, p in pairs if e == p)
        result[field] = {"n": len(pairs), "correct": correct,
                         "accuracy_percent": round(correct / len(pairs) * 100, 1) if pairs else 0}
    result["mismatches"] = [
        {"title_raw": r["title_raw"],
         "expected_function": r["expected_function"], "predicted_function": r["predicted_function"],
         "expected_seniority": r["expected_seniority"], "predicted_seniority": r["predicted_seniority"]}
        for r in rows
        if r["expected_function"].strip() != r["predicted_function"].strip()
        or r["expected_seniority"].strip() != r["predicted_seniority"].strip()]
    result["publishable"] = (len(rows) >= 200
        and result["function"]["accuracy_percent"] >= 90
        and result["seniority"]["accuracy_percent"] >= 90)
    return result
def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args(argv)
    path = Path(args.csv_path)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr); return 1
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    print(json.dumps(precision(rows), ensure_ascii=False, indent=2)); return 0
if __name__ == "__main__":
    raise SystemExit(main())
