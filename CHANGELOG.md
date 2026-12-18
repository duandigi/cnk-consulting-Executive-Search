# Changelog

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
