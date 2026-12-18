# Hiring Demand

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose
Measure visible employer demand from public postings without mistaking postings for the whole labor market.

## Method
- Define segment before collection: function, seniority, industry, location, company type, language, experience band.
- Record per posting: source, URL, posted date, collected date, title raw, company, location, salary text, experience text, skills, dedupe key, parse status.
- Dedupe in order: URL or posting ID; normalized title plus company plus location; near-duplicate description. Report raw, duplicate, final counts.
- Agency and reposted roles flagged separately; one employer with many reposts is persistence signal, not many employers.
- Demand change needs repeated snapshots with identical query design. One snapshot describes level, never growth.

## Metrics
Unique postings, unique employers, postings per employer, freshness distribution, repost rate, salary disclosure rate, experience-band mix, language requirement share, location mix.

## Bias register
Platform segment bias, urban white-collar bias, agency duplication, confidential roles invisible, mass hiring underrepresented on professional boards. State bias beside every demand claim.

## Output
Demand table by segment with n, unique employers, period, sources, dedupe counts, bias note, and comparison only across identical snapshot designs.

## Blocking errors
- Postings presented as total market demand; reposts counted as new demand; growth claimed from one snapshot; confidential executive demand inferred from public boards alone.
