# Scarcity and Feasibility

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose

Judge how scarce a candidate profile is and whether a brief is feasible as written, with a score a consultant can explain and a client can act on. Scarcity is a property of a combination: function plus seniority plus industry plus language plus location plus compensation. A role is rarely scarce in general; a specific combination is.

## Separate three judgments

- Scarcity score: how thin the qualified pool is, 0–100.
- Evidence strength: how much trustworthy data supports the score, reported beside it, never merged into it.
- Feasibility rating: whether this brief, at this band and timeline, can plausibly be filled.

A high scarcity score on weak evidence is a hypothesis. Say so.

## Scarcity score: signals and weights

Score each signal 0–5, where 5 means strongest scarcity evidence. Weighted total converts to 0–100.

| Signal | Weight | What 5 looks like | What 0 looks like |
| --- | ---: | --- | --- |
| Unique employer demand | 15 | Many distinct employers hiring the same profile now | Almost no current demand |
| Repost and refresh persistence | 15 | Same roles reposted across snapshots, long time-to-fill signals | Roles fill and disappear quickly |
| Salary pressure | 15 | Bands rising across snapshots or surveys, premium required | Flat bands, offers accepted at market |
| Language or certification constraint | 15 | Rare language pair or mandatory certification filters most of the pool | No language or certification filter |
| Supply depth | 15 | Few companies produce this profile; thin adjacent pools | Many companies and deep adjacent pools |
| Location constraint | 10 | Remote zone, relocation required, small local pool | Major city, deep local pool |
| Scope specificity | 10 | Narrow process, customer, or regulatory experience required | Broad transferable scope |
| Competitor hiring intensity | 5 | Direct competitors actively hiring the same people | Little competitor movement |

Missing signal: score it as missing, not zero. Re-normalize weights over scored signals and report coverage. Coverage under 60% of total weight means evidence strength is weak regardless of score.

Use `scripts/scarcity_score.py` for the arithmetic so scores are reproducible.

## Score bands

| Score | Reading | Default advice |
| ---: | --- | --- |
| 0–24 | Deep pool | Standard search, market band |
| 25–44 | Moderate | Standard search, watch language and location filters |
| 45–64 | Tight | Premium band or expanded pool; plan Wave 2 from the start |
| 65–84 | Scarce | Renegotiate at least one constraint before committing timeline |
| 85–100 | Very scarce | Brief redesign, premium package, or long-horizon search |

Bands are internal decision aids, not market facts. Calibrate them against completed searches.

## Evidence strength

Rate evidence separately:

- Strong: repeated snapshots, disclosed salary sample at publishable gate, survey triangulation, consultant input from recent comparable searches.
- Moderate: one solid snapshot plus survey or consultant input.
- Weak: single snapshot, small sample, or judgment only.

One snapshot cannot prove growth, decline, or scarcity. It can only describe current visible demand.

## Feasibility rating

Combine scarcity, band position from the salary module, and constraint flexibility:

| Rating | Condition | Client conversation |
| --- | --- | --- |
| Feasible | Scarcity under 45 and band at or above market-aligned | Commit to normal process |
| Feasible with trade-offs | Scarcity 45–64, or band below market | Choose: raise band, expand pool, relax language or location, or extend timeline |
| Difficult | Scarcity 65–84 and rigid constraints | Renegotiate at least one constraint; premium band |
| Not feasible as written | Scarcity 85+, or band below competitive floor with rigid constraints | Redesign brief before search |

Never promise shortlist timing, placement, candidate availability, or salary acceptance from public research alone. Timeline statements are scenarios with conditions, not commitments.

## Scenario design

Always deliver three scenarios:

- Narrow brief: exact industry, language, location, scope. State pool direction, band needed, timeline scenario, main risk.
- Market-aligned brief: one constraint relaxed, named explicitly. State what improves and what the client gives up.
- Expanded brief: adjacent industry or location, trainable gaps accepted. State screening validation needed.

Each scenario names the single constraint whose relaxation buys the most pool. That is usually language, location, or industry exactness, in that order of impact, but evidence decides.

## Sensitivity

Show how the score moves when one constraint changes: dropping a language requirement, adding an adjacent industry, widening location, or raising the band to premium. Re-score only the affected signals and show the delta. Sensitivity turns an argument about difficulty into a decision about trade-offs.

## Calibration log

After each completed search, record in aggregate, without candidate or client confidential detail:

- Predicted scarcity score, evidence strength, feasibility rating.
- Actual time to shortlist, wave reached, offer band versus benchmark, acceptance or rejection reason category.
- Which signal misled, and the weight or band adjustment proposed.

Review calibration quarterly. A score that is never checked against outcomes will drift into decoration.

## Worked example (synthetic)

Brief: Plant Manager, electronics FDI, Bắc Ninh, English required, Japanese preferred. Synthetic signal scores: employer demand 4, repost persistence 4, salary pressure 3, language constraint 4, supply depth 3, location 2, scope specificity 3, competitor intensity 3. Weighted score: 67.0, band Scarce. Evidence strength moderate: one snapshot plus survey. Feasibility: difficult if Japanese becomes mandatory and band stays market-aligned; feasible with trade-offs if Japanese stays preferred and Tier B adjacent pools open in Wave 2. Sensitivity: removing Japanese preference drops language signal to 3 and score to 64.0, band Tight. All figures synthetic.

## Output schema

| Field | Required |
| --- | --- |
| Brief combination | function, seniority, industry, language, location, band |
| Signal table | score, weight, evidence, source, date per signal |
| Scarcity score | 0–100, band, coverage of scored weight |
| Evidence strength | strong, moderate, weak, with reason |
| Feasibility rating | rating plus condition that drives it |
| Scenarios | narrow, market-aligned, expanded, each with trade-off |
| Sensitivity | delta per relaxed constraint |
| Recommendation | constraint to relax first, band action, wave plan |

## Blocking errors

- Scarcity claimed from one snapshot without evidence-strength label.
- Missing signal scored as zero to lower the total.
- Timeline or placement promised from public research.
- Score reported without signal table, coverage, or date.
- Salary pressure claimed without snapshot comparison or survey source.
- Calibration skipped after completed searches.

## Quality gate

Independent QA recomputes the score from the signal table, checks missing-signal handling, evidence labels, scenario trade-offs, and that no promise language appears in client-facing output.
