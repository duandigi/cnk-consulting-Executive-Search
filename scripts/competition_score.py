#!/usr/bin/env python3
"""Competition difficulty score for entry-level job seekers (module 13).

Seven signals scored 0-5, weighted to 0-100. Missing signals are
re-normalized, never scored as zero.
"""
import argparse, json, sys
WEIGHTS = {
    "entry_demand_change": 20,
    "experience_inflation": 20,
    "graduate_supply": 15,
    "salary_pressure_down": 10,
    "ai_substitution": 15,
    "language_certification": 10,
    "location_concentration": 10,
}
def band(score):
    if score < 25: return "Open"
    if score < 45: return "Moderate"
    if score < 65: return "Competitive"
    if score < 85: return "Difficult"
    return "Very difficult"
def competition_score(signals):
    unknown = set(signals) - set(WEIGHTS)
    if unknown: raise ValueError(f"unknown signals: {sorted(unknown)}")
    scored = weighted = 0.0
    for name, weight in WEIGHTS.items():
        value = signals.get(name)
        if value is None: continue
        if not 0 <= value <= 5: raise ValueError(f"{name} must be 0-5 or missing")
        scored += weight; weighted += weight * value
    if scored == 0: raise ValueError("at least one signal must be scored")
    score = weighted / scored * 20
    return {"score": round(score, 1), "band": band(score),
            "coverage_percent": int(scored),
            "evidence_coverage": "adequate" if scored >= 60 else "weak",
            "missing_signals": [n for n in WEIGHTS if signals.get(n) is None]}
def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in WEIGHTS:
        parser.add_argument(f"--{name.replace('_','-')}", default="missing")
    args = parser.parse_args(argv)
    signals = {n: (None if getattr(args, n) == "missing" else float(getattr(args, n))) for n in WEIGHTS}
    try: result = competition_score(signals)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    print(json.dumps(result, ensure_ascii=False, indent=2)); return 0
if __name__ == "__main__":
    raise SystemExit(main())
