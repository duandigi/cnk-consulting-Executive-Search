# Changelog

## 0.10.0 - 2026-12-18

- Self-test audit at owner order: found stale roadmap module count, incomplete README script list, eval cases missing forecast and persona guardrails, stub sub-skills, thin modules 08-12, master scope missing modules 14-15. All fixed; see docs/quality-audit.md.
- Eval cases increased from 8 to 12. Automated tests 14.

## 0.9.0 - 2026-12-18

- Added module 15 Candidate persona, psychology and culture with 8 sub-skills: personality from behavior, level and education mindset, vision and ambition, psychological drivers, host-country culture, Vietnam regional culture, numerology belief layer, expert judgment and advice.
- Expert mandate: judge, interpret, estimate, and advise with basis, range, confidence, and alternative reading; estimates labeled, never disguised as facts.
- Numerology and belief readings only on explicit request, consent for birth date, clearly separated, zero weight in selection, ranking, or pricing; culture treated as environment hypothesis, never individual stereotype.
- Worked example 04: FDI plant manager persona with move probability estimate and offer advice. Master skill routes to 15 modules.

## 0.8.0 - 2026-12-18

- Owner rejected talking without doing; module 14 rebuilt as executable system: 10 sub-skills (seven forces, industry structure, scenario forecast, forecast QA calibration), execution and independent QA agent roles, `scripts/forecast_registry.py` validator and scorer with tests.
- First real forecast test published as example 03: Vietnam FDI manufacturing leadership hiring, 12 months, base scenario 65% moderate growth, registered as F-2026-001 with review date 2027-12-18, using FDI and PMI indicators to November 2026.
- Automated tests increased from 12 to 14.

## 0.7.0 - 2026-12-18

- Added module 14 Industry, market and macro forecast: PESTLE plus health force framework with transmission channels to occupations, difficulty and potential scoring kept separate, scenario forecasting with baseline, leading indicators, probability language, sensitivity, forecast registry, and review scoring.
- Added indicator registry, industry outlook and forecast registry templates, and industry sensitivity matrix as starting hypothesis.
- Master skill now routes to 14 modules; consistency check expects 14.

## 0.6.0 - 2026-12-18

- Completed remaining buildable gaps: `scripts/competition_score.py` for module 13, `scripts/taxonomy_precision.py` with synthetic labeled-title sample, large synthetic salary dataset passing the reportable gate, calibration log and graduate brief templates, snapshot design, SECURITY.md, eval results record, skill version and triggers.
- Automated tests increased from 8 to 12.
- Still open by nature, not by omission: live posting dataset and adapters, 200 hand-labeled real titles, score calibration on completed searches, GitHub About topics, consultant feedback, CI workflow permission.

## 0.5.0 - 2026-12-18

- Owner review found the repository still weak; audit recorded in `docs/quality-audit.md`.
- Deepened the remaining nine template modules (01-04, 08-12) with specific method, metrics, scoring, and blocking errors.
- Added module 13 Graduate pipeline after the fresher-market test exposed missing entry-level method, competition difficulty score, and graduate supply sources.
- Taxonomy expanded: seniority now includes intern, fresher, junior; new title-aliases file; more functions, industries, skills, locations, company types, languages.
- Source registry added education, FDI, JobOKO, Reeracoen, and international salary-survey publishers with bias notes.
- Added eval cases, QA scorecard template, GitHub Actions test workflow, and the fresher-market test as example 02.
- Consistency check now also verifies the two-website-link rule, 13-module count, and taxonomy duplicates, and skips absent local copies so CI passes on clean checkout.

## 0.4.0 - 2026-12-18

- Deepened the three core modules after owner review: 05 Salary benchmark (compensation decomposition, Vietnam gross/net conversion rules, segment comparability score, sample gates, triangulation, offer bands), 06 Talent mapping (company universe layers, Tier A/B/C, transferability matrix, title variants with scope signals, organization inference confidence, search waves), 07 Scarcity and feasibility (8-signal weighted scarcity score, evidence strength separated from score, feasibility rating, three scenarios, sensitivity, calibration log). Each deep module carries a synthetic worked example and blocking errors.
- Added original `scripts/scarcity_score.py` with missing-signal re-normalization; worked example scores 67.0, band Scarce.
- Upgraded salary and talent-map templates; added scarcity-feasibility template.
- Automated tests increased from 5 to 8, all passing.
- Website links remain exactly two, in README only, per owner instruction.

## 0.3.0 - 2026-12-18

- Fixed P1/P2 audit findings: added LICENSE, initially all-rights-reserved and then changed to MIT at the owner's decision on 2026-12-18, revised sample report with primary NSO and Navigos release sources, moved sample report into examples, strengthened validator and salary benchmark, added automated tests, expanded taxonomy and source registry, deepened 12 modules, added consistency check, and documented run commands in README.
- Salary benchmark now groups by full comparable segment, labels midpoint as estimate, and labels samples under 30 disclosed records as exploratory.
- Validator now rejects duplicate keys/URLs, invalid dates, invalid boolean/enum values, hidden salary with numeric values, and invalid salary ranges.

## 0.2.0 - 2026-12-18

- Renamed the dedicated skill to cnk-consulting-Executive Search, matching Hoàng's project name.
- Added learning log from goodjobs, Vietnam-IT-Job-Market-Intelligence, VietJobs, official-statistics method, and existing SEO, brand, and QA systems.
- Expanded repository into master skill, 12 specialist modules, architecture, source registry, taxonomy, templates, playbooks, synthetic example, and original validation and salary scripts.
- No third-party code, dataset, or files were copied into the repository.

## 0.1.0 - 2026-12-18

- Initial README, research scope, data dictionary, report template, and dedicated CNK skill scaffold.
- Source website recorded as the official CNK website.
