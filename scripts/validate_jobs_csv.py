#!/usr/bin/env python3
"""Validate a CNK clean job-posting CSV. Exit 1 on any validation error."""

import csv
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = [
    "source", "source_url", "collected_at", "title_raw", "function",
    "seniority", "industry", "company_type", "location", "salary_raw",
    "salary_disclosed", "dedupe_key", "parse_status",
]
PARSE_STATUS = {"verified", "partial", "failed"}
EVIDENCE = {"strong", "moderate", "weak"}
SALARY_BASIS = {"gross", "net", "unknown", ""}


def parse_bool(value):
    lowered = value.strip().lower()
    if lowered in {"true", "1", "yes"}:
        return True
    if lowered in {"false", "0", "no"}:
        return False
    return None


def validate(path):
    errors = []
    if not path.exists():
        return [f"File not found: {path}"]
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        for field in REQUIRED:
            if field not in fields:
                errors.append(f"Missing column: {field}")
        if errors:
            return errors
        rows = list(reader)
    if not rows:
        errors.append("CSV has no data rows")
    seen_keys, seen_urls = set(), set()
    for index, row in enumerate(rows, start=2):
        for field in REQUIRED:
            if not (row.get(field) or "").strip():
                errors.append(f"Row {index}: empty required field {field}")
        url = (row.get("source_url") or "").strip()
        parsed = urlparse(url)
        if url and parsed.scheme not in {"http", "https"}:
            errors.append(f"Row {index}: source_url is not http/https")
        if url in seen_urls and url:
            errors.append(f"Row {index}: duplicate source_url")
        seen_urls.add(url)
        key = (row.get("dedupe_key") or "").strip()
        if key in seen_keys and key:
            errors.append(f"Row {index}: duplicate dedupe_key {key}")
        seen_keys.add(key)
        for field in ("collected_at", "posted_at", "deadline"):
            value = (row.get(field) or "").strip()
            if value:
                try:
                    date.fromisoformat(value[:10])
                except ValueError:
                    errors.append(f"Row {index}: invalid {field} date {value}")
        disclosed = parse_bool(row.get("salary_disclosed") or "")
        if disclosed is None:
            errors.append(f"Row {index}: salary_disclosed must be true/false")
        status = (row.get("parse_status") or "").strip()
        if status and status not in PARSE_STATUS:
            errors.append(f"Row {index}: invalid parse_status {status}")
        evidence = (row.get("evidence_strength") or "").strip()
        if evidence and evidence not in EVIDENCE:
            errors.append(f"Row {index}: invalid evidence_strength {evidence}")
        basis = (row.get("salary_basis") or "").strip()
        if basis not in SALARY_BASIS:
            errors.append(f"Row {index}: invalid salary_basis {basis}")
        salary_min = (row.get("salary_min") or "").strip()
        salary_max = (row.get("salary_max") or "").strip()
        if disclosed is True and (not salary_min or not salary_max):
            errors.append(f"Row {index}: disclosed salary needs salary_min and salary_max")
        if disclosed is False and (salary_min or salary_max):
            errors.append(f"Row {index}: hidden salary must not have salary_min/max")
        if salary_min or salary_max:
            try:
                low, high = float(salary_min), float(salary_max)
                if low <= 0 or high < low:
                    errors.append(f"Row {index}: salary range must be positive and min <= max")
            except ValueError:
                errors.append(f"Row {index}: salary_min/max must be numeric")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_jobs_csv.py <jobs.csv>")
        return 2
    errors = validate(Path(sys.argv[1]))
    if errors:
        print(f"INVALID: {len(errors)} error(s)")
        for error in errors:
            print("-", error)
        return 1
    print("VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
