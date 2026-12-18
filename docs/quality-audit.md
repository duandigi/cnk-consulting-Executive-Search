# Quality audit 2026-12-18

Owner verdict before v0.5.0: not good enough. Findings and disposition.

## Limitations found
- Nine of twelve modules were identical 38-line templates; method was generic.
- No entry-level or graduate method; the fresher-market test had to improvise competition difficulty.
- Seniority taxonomy lacked intern, fresher, junior; no title-alias file.
- Taxonomy thin across functions, industries, skills, locations.
- Source registry lacked graduate supply, official FDI, and salary surveys beyond Navigos.
- No evaluation cases to measure skill behavior; tests covered scripts only.
- QA had a checklist but no scorecard; averaging could hide a failed scope.
- No CI; consistency check would fail on clean checkout because it required a local custom-skill copy.
- README structure outdated: scarcity script, templates, and examples not listed; missing punctuation in status line.
- Architecture and roadmap still described 12 modules and pre-test scope.

## Fixed in v0.5.0
Deepened modules 01-04 and 08-12, added module 13, expanded taxonomy with title aliases, expanded source registry, added evals, QA scorecard, CI workflow, example 02, and a stronger consistency check.

## Still open
- No real posting dataset or adapter; demand and salary modules unproven on live collection.
- Taxonomy mapping precision unmeasured; needs 200 hand-labeled titles.
- Scarcity and competition scores uncalibrated against completed searches and placement outcomes.
- GitHub About topics and website not set; metadata prepared in docs/github-metadata.md.
- No consultant feedback loop yet; calibration log empty.
- CI workflow file prepared locally but GitHub integration lacks workflow permission to push it; owner must add `.github/workflows/tests.yml` or grant workflow access.

## Fixed in v0.6.0
Competition score script, taxonomy precision script with synthetic labeled sample, large synthetic salary dataset passing the reportable gate, calibration log and graduate brief templates, snapshot design, SECURITY.md, eval results record, skill version and triggers. Remaining open items are the live-data, hand-labeling, calibration, GitHub About, consultant feedback, and CI permission items above; none can be closed by writing more documents.
