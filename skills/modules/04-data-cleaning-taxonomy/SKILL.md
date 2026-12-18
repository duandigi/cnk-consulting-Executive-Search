# Data Cleaning and Taxonomy

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose
Turn raw postings into comparable clean records with measured mapping quality.

## Pipeline
Raw preserved unchanged. Clean layer applies: salary parsing, title normalization, taxonomy mapping for function, seniority, industry, location, company type, language, skills; dedupe; missing-field audit; parse status per record.

## Taxonomy rules
- Map Vietnamese and English titles using taxonomy/title-aliases.csv; keep title_raw always.
- Seniority from scope signals, not title alone. Intern, fresher under 1 year, junior 1-3 years are distinct levels.
- Unmapped items go to an audit list with frequency; taxonomy grows from audit list, not guesses.
- Location uses location_vi canonical names; industrial zones mapped to province with zone noted.

## Quality measurement
Hand-label at least 200 titles before trusting automated mapping. Report precision per field; function and seniority precision under 90% blocks publishable segment claims. Salary parse accuracy checked against original text on a sample.

## Output
Clean dataset summary: raw, duplicate, final counts; field completeness; unmapped rate; mapping precision; salary disclosure rate.

## Blocking errors
- Overwriting raw text; silent taxonomy guesses; title-only seniority; publishing segments built on unmeasured mapping.
