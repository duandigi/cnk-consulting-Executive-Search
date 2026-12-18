# Learning log: what was learned and what CNK will build differently

Project: cnk-consulting-Executive Search

Team: Team CNK Consulting Việt Nam

Built by: Duẩn Digi

Source website: https://cnk-consulting.com.vn/

Date: 2026-12-18

This log records method lessons from public repository descriptions, static file listings, license checks, and the Vietnam labor-market research skill created earlier the same day. No third-party code, dataset, or files were copied into this repository. External repositories were not run or tested.

## 1. goodjobs: breadth through adapters

Reference: https://github.com/vnk8071/goodjobs

Static check: MIT license found. Latest commit seen in clone metadata: 2026-12-01.

Lessons learned:

- One adapter per job board isolates breakage when a board changes markup or blocks access.
- Search should separate fast listing collection from slower detail enrichment.
- Keyword plus location is the natural cache and sampling unit for Vietnam job demand.
- Free-form requests need an intent layer before collection, so a CV, skill list, or vague brief becomes role, seniority, location, and exclusion rules.
- Embeddings and vector search can help match roles and skills after clean data exists. They do not replace taxonomy or evidence checks.

CNK adaptation:

- Build adapters only for sources relevant to management, specialist, FDI, and hard-to-fill roles.
- Add company type, function, seniority, language, and confidentiality fields that a general job aggregator does not need.
- Cache research snapshots by brief definition so repeated runs measure change instead of mixing samples.

## 2. Vietnam-IT-Job-Market-Intelligence: clean data before conclusions

Reference: https://github.com/tuannancy/vietnam-it-job-market-intelligence

Static check: no license file found. Latest commit seen in clone metadata: 2026-07-24.

Lessons learned:

- Raw records, cleaned records, and trend reports must be separate layers.
- A shared clean schema makes multi-source comparison possible.
- Parser tests and record inspection are part of research quality, not optional engineering polish.
- Hidden or negotiable salary must stay missing. It must never become zero or an invented midpoint.
- Structured JobPosting data is preferable when a public page exposes it, with visible page fields as a cross-check.
- Skills should come from structured tags, title, requirements, and description, not whole-page noise.
- Responsible collection means low rate, public pages, no login, no CAPTCHA or bot-protection bypass, and no recruiter-contact scraping.

CNK adaptation:

- Expand the schema beyond IT: function, seniority, industry, company type, language premium, total compensation, search difficulty, and evidence strength.
- Add independent QA for source, salary, dedupe, taxonomy, and confidentiality before any client-facing or public output.
- Require repeated snapshots before claiming hiring growth or decline.

## 3. VietJobs: Vietnamese language and benchmark data

Reference: https://github.com/VinNLP/VietJobs

Static check: MIT license found. Latest commit seen in clone metadata: 2026-03-02. Clone contained sample data, not the full dataset.

Lessons learned:

- Vietnamese job titles, skills, salary text, and employment conditions need local taxonomy and synonyms. English-only skill lists miss local wording.
- A labeled Vietnamese sample is valuable for testing parsers, occupation classification, and skill extraction.
- Single-source historical data is a benchmark, not current market demand.
- Occupation domains must be explicit so reports do not mix unlike roles.

CNK adaptation:

- Build CNK function, seniority, industry, location, and language taxonomies in Vietnamese and English.
- Maintain a hand-labeled CNK validation sample from public postings, with client and candidate identifiers removed.
- Measure classification precision before using automated skill extraction in reports.

## 4. Official statistics and salary surveys

Lessons learned:

- Official labor statistics describe supply, employment, income, informality, and sector structure.
- Job postings describe advertised demand from digitally recruiting employers.
- Salary surveys describe respondent benchmarks under specific definitions.
- These three layers answer different questions and must not be merged into one headline number.

CNK adaptation:

- Every report labels evidence as official fact, sampled posting evidence, salary benchmark, consultant input, inference, or recommendation.
- Salary results always show sample size, disclosure rate, median, interquartile range, gross or net basis, and date.

## 5. SEO, brand authority, and QA systems already built for Hoàng

Lessons learned:

- Research before writing, with competitor and source evidence.
- Independent QA must not approve its own production work.
- Information gain means original analysis, not rewritten competitor content.
- Brand claims need a canonical source. For CNK, that source is https://cnk-consulting.com.vn/ plus direct team confirmation.
- A master skill should orchestrate specialist modules and enforce quality gates.

CNK adaptation:

- One master skill named cnk-consulting-Executive Search coordinates specialist modules.
- Public authority content uses original CNK analysis, cited sources, and website attribution.
- QA gates cover evidence, salary method, taxonomy, confidentiality, brand claims, and publication readiness.

## Build decision

CNK will not clone another job aggregator. The comprehensive repository will combine:

- Multi-source adapter design for relevant public hiring sources.
- Raw, clean, and analysis data layers with a CNK executive-search schema.
- Vietnamese and English taxonomy for function, seniority, industry, location, skills, and language.
- Salary benchmark and talent-scarcity methods with explicit evidence strength.
- Talent mapping, competitor headhunter, FDI hiring, and hard-to-fill playbooks.
- Independent QA, confidentiality, source registry, and reproducible report templates.
- Original scripts for schema validation and salary statistics, tested on clearly labeled synthetic example data.
