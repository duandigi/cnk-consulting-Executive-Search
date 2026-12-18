#!/usr/bin/env python3
"""Reproducible scarcity scoring for cnk-consulting-Executive Search.

Scores eight signals 0-5, applies fixed weights, re-normalizes over scored
signals when some are missing, and reports score, band, and weight coverage.
Missing signals must be passed as 'missing', never as zero.
"""
import argparse
import json
import sys

WEIGHTS = {
    "employer_demand": 15,
    "repost_persistence": 15,
    "salary_pressure": 15,
    "language_certification": 15,
    "supply_depth": 15,
    "location_constraint": 10,
    "scope_specificity": 10,
    "competitor_intensity": 5,
}


def band(score):
    if score < 25:
        return "Deep pool"
    if score < 45:
        return "Moderate"
    if score < 65:
        return "Tight"
    if score < 85:
        return "Scarce"
    return "Very scarce"


def scarcity_score(signals):
    """signals: dict name -> 0..5 or None for missing. Returns result dict."""
    unknown = set(signals) - set(WEIGHTS)
    if unknown:
        raise ValueError(f"unknown signals: {sorted(unknown)}")
    scored_weight = 0
    weighted = 0.0
    for name, weight in WEIGHTS.items():
        value = signals.get(name)
        if value is None:
            continue
        if not 0 <= value <= 5:
            raise ValueError(f"{name} must be 0-5 or missing, got {value}")
        scored_weight += weight
        weighted += weight * value
    if scored_weight == 0:
        raise ValueError("at least one signal must be scored")
    score = weighted / scored_weight * 20  # 0-5 scale to 0-100
    coverage = scored_weight  # weights sum to 100
    return {
        "score": round(score, 1),
        "band": band(score),
        "coverage_percent": coverage,
        "evidence_coverage": "adequate" if coverage >= 60 else "weak",
        "scored_signals": [n for n in WEIGHTS if signals.get(n) is not None],
        "missing_signals": [n for n in WEIGHTS if signals.get(n) is None],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in WEIGHTS:
        parser.add_argument(f"--{name.replace('_', '-')}", default="missing",
                            help="0-5 or 'missing'")
    args = parser.parse_args(argv)
    signals = {}
    for name in WEIGHTS:
        raw = getattr(args, name)
        signals[name] = None if raw == "missing" else float(raw)
    try:
        result = scarcity_score(signals)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
