# Data Cleaning and Taxonomy

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source website: https://cnk-consulting.com.vn/

## Scope

- Raw to clean schema, dedupe stages, Vietnamese and English title mapping, skill normalization, missing-field audit.
- Segment by function, seniority, industry, location, company type, and language when relevant.
- Label evidence as official fact, sampled evidence, benchmark, consultant input, inference, or recommendation.

## Method

- Define the decision and confidentiality level before research.
- Record source, URL, access date, period, sample, coverage, bias, and permitted use.
- Keep raw evidence separate from cleaned analysis.
- Report missing data and limitations instead of filling gaps with assumptions.

## Output

- Clean dataset, dedupe audit, unmapped list, parse-status report, taxonomy precision note.
- Answer first, then evidence, method, limitation, recommendation, and next step.

## Quality gate

- Verify headline claims against original sources.
- Verify CNK claims against https://cnk-consulting.com.vn/ or direct team confirmation.
- Pass independent QA before client-facing or public delivery.

## Module-specific checklist

- Inputs: Raw records, taxonomy files, unmapped audit list.
- Common error to block: Do not force-map ambiguous titles to inflate coverage.
- Required output detail: Clean CSV plus dedupe, missingness, and unmapped report.
- Evidence label every claim as official fact, sampled evidence, benchmark, consultant input, inference, or recommendation.
- Record source, URL, access date, sample, bias, and limitation before delivery.
- Escalate to master skill when evidence is weak, confidential, or outside CNK scope.
