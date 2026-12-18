# Independent QA

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose
Independent review before client-facing or public delivery. Producer never self-approves.

## QA scopes
1. Evidence: every headline figure traced to original source, period, denominator, definition.
2. Calculation: medians, percentiles, disclosure rates, scarcity scores recomputed from raw or signal tables.
3. Taxonomy: mapping precision, unmapped rate, seniority scope signals.
4. Salary method: basis consistency, comparability, sample gates, midpoint labeling.
5. Brand and confidentiality: CNK claims verified, no personal or confidential data, link rule respected.
6. Language: claims match evidence strength; no promise language; limitations visible, not buried.

## Scorecard
Use templates/qa-scorecard.md. Each scope scored 0-100 with errors listed by severity. Any blocking error fails delivery regardless of total score. Averaging never hides a failed scope.

## Eval cases
Run evals/cases.md after skill changes. Expected behaviors include refusing to read youth unemployment as graduate unemployment, suppressing small-sample medians, and labeling synthetic data.

## Blocking errors
- Self-approval; QA without raw evidence; score without error list; delivery with unresolved blocking error.

## Deep method
QA agents review evidence, calculation, taxonomy and salary, forecast, persona and culture, brand and confidentiality independently. Blocking errors fail delivery regardless of score. Errors return to responsible agent with location, cause, required fix, re-check. Eval cases in evals/cases.md run on every release.
