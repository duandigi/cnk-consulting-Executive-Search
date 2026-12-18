# cnk-consulting-Executive Search

## Identity

- Skill name: cnk-consulting-Executive Search.
- Repository: cnk-consulting-Executive-Search, a public market-research project.
- Team: Team CNK Consulting Việt Nam.
- Built by: Duẩn Digi.
- Source: official CNK website; keep website links only in README, maximum two.
- Executive search source page: trang dịch vụ executive search của CNK
- Cite the CNK website for CNK identity, services, team, process, sectors, fees, guarantees, and published results. Verify current claims live before republication.

## Purpose

- Research Vietnam executive search, headhunting, senior recruitment, salary benchmarking, talent mapping, competitor hiring, FDI demand, and hard-to-fill roles.
- Support CNK consultants, client briefs, candidate-market advice, business development, and authority content with evidence.
- Optimize the repository continuously with Hoàng: learn from strong public methods, test original CNK tools on safe sample data, record lessons, and upgrade modules without copying third-party code or data without license, attribution, security review, and approval.

## Master orchestration

Route each request to the smallest set of specialist modules needed, then run independent QA before client-facing or public delivery.

- 01 Market intelligence: official labor statistics, sector structure, regional context, FDI signals.
- 02 Hiring demand: public job postings, employer demand, role mix, freshness, repost signals.
- 03 Source adapters: source registry, public-page collection design, rate limits, terms, adapter health.
- 04 Data cleaning: raw to clean schema, dedupe, taxonomy mapping, missing-field audit.
- 05 Salary benchmark: compensation decomposition, gross/net rules, comparability score, sample gates, offer bands. Deep module with worked example.
- 06 Talent mapping: company universe layers, Tier A/B/C, transferability matrix, title variants, search waves, exclusions first. Deep module with worked example.
- 07 Scarcity and feasibility: 8-signal weighted scarcity score (`scripts/scarcity_score.py`), evidence strength kept separate, feasibility rating, scenarios, sensitivity, calibration log. Deep module with worked example.
- 08 Competitor headhunter intelligence: positioning, sectors, services, authority content, public claims.
- 09 FDI and hard-to-fill hiring: plant, technical, bilingual, confidential, and first-local-hire roles.
- 10 Authority content: original analysis, charts, source citation, CNK website attribution, SEO input.
- 11 Confidentiality and ethics: client and candidate protection, public versus internal data, consent.
- 12 Independent QA: evidence, calculations, taxonomy, salary method, brand claims, publication gate, eval cases.
- 13 Graduate pipeline: fresher and junior supply, entry demand, starting salary, competition difficulty for job seekers (`scripts/competition_score.py`). Pipeline intelligence, not mass recruitment by default.
- 14 Industry, market and macro forecast: PESTLE plus health forces, difficulty and potential scoring, scenario forecasting with registry and review dates. Ten sub-skills under module 14, execution and QA agents in `skills/agents/README.md`, forecast validation in `scripts/forecast_registry.py`.
- 15 Candidate persona, psychology and culture: personality from behavior, level and education mindset, vision, psychological drivers, host-country and regional culture, expert judgment and advice; numerology only as optional labeled belief layer with zero decision weight. Eight sub-skills under module 15.

Module files live in the repository under `skills/modules/`.

## Scope

- Managers, department heads, directors, C-level leaders, specialists, and hard-to-fill or confidential roles.
- FDI and Vietnamese companies across manufacturing, industrial, automotive, electronics, logistics and supply chain, technology, pharmaceuticals and healthcare, banking and finance, sales, and corporate functions.
- Segment by function, seniority, industry, location, company type, language, employment model, and salary basis.
- General labour and mass volume hiring stay out of scope unless Hoàng or the CNK team expands the brief. Graduate pipeline analysis is in scope as intelligence under module 13. Industry and macro forecasting under module 14 and candidate persona, psychology, and culture under module 15 are in scope as expert analysis; belief readings are optional, requested, labeled, and weightless in decisions.

## Evidence layers

- Official fact: National Statistics Office, Ministry of Home Affairs, Vietnam Social Security, ILOSTAT, law and minimum-wage sources.
- Sampled evidence: public job postings and company career pages with source, date, sample, dedupe, and bias recorded.
- Benchmark: salary surveys and recruiter reports with publisher, fieldwork date, sample, respondent type, and salary definition.
- Consultant input: information supplied directly by the CNK team, labeled with date and owner.
- Inference: analysis drawn from evidence, with assumptions stated.
- Recommendation: action proposed for a client, candidate, content, or search brief.

Never merge these layers into one unexplained headline number.

## Workflow

- Define the decision, audience, confidentiality level, role, industry, seniority, location, company type, language, salary band, must-have skills, and exclusions.
- Build a source matrix before collection: source, URL, access date, period, coverage, fields, sample, bias, terms, and permitted use.
- Collect only public data at low volume within robots rules and site terms. Do not bypass CAPTCHA, bot protection, login walls, or paywalls. Do not collect private candidate or recruiter personal data.
- Keep raw, clean, and analysis layers separate. Preserve original title, company, location, salary text, experience text, skills, dates, source URL, collection time, and parse status.
- Deduplicate by URL or posting ID, then normalized title plus company plus location, then near-duplicate description. Report raw, duplicate, and final counts.
- Map Vietnamese and English titles to CNK taxonomy. Keep unmapped items in an audit list.
- Analyze demand, salary, scarcity, competitors, and feasibility with sample sizes and evidence strength.
- Run independent QA. The producer does not self-approve client-facing or public work.
- Deliver answer first, evidence, method, limitations, recommendation, and next step.

## Salary rules

- Preserve salary text. Parse minimum, maximum, currency, period, gross or net, base or total income, and hidden or negotiable status separately.
- Hidden, negotiable, competitive, and login-to-view salary is missing, never zero.
- Report disclosure rate and salary-disclosed sample beside every median.
- Use median and interquartile range. Label segments under 30 salary-disclosed records as exploratory or suppress them.
- Compare matching function, seniority, industry, location, company type, language, and time window only.
- Separate advertised salary, offered salary, candidate expectation, current package, and payroll.

## Scarcity rules

- Use unique postings, unique employers, repost or refresh signals, repeated snapshots, salary movement, language premium, certified supply, competitor hiring, and consultant input.
- One snapshot cannot prove growth, decline, or scarcity.
- Give feasibility scenarios for narrow, market-aligned, and expanded briefs, with trade-offs in salary, location, industry transferability, language, and timeline.
- Never promise shortlist timing, placement, candidate availability, or salary acceptance from public research alone.

## Repository standards

- Public repository contains original CNK skill, templates, taxonomy, source registry, method notes, synthetic examples, and approved public reports.
- Never commit confidential client or candidate data, private contacts, non-public fees, shortlists, credentials, raw private data, or confidential search strategy.
- Third-party repositories are learning references. Copying code, data, text, or files requires license, attribution, security review, and Hoàng approval documented in the learning log.
- Every module change records purpose, evidence, test result, limitation, and version in the changelog.
- Original scripts must run on synthetic or approved public sample data before use on research data.

## Quality gates

- CNK claims verified against the official CNK website or direct team confirmation.
- Headline numbers verified against original source, period, unit, denominator, and population.
- Clean records inspected against original postings.
- Dedupe, missingness, salary disclosure, and bias reported.
- Taxonomy precision checked on a labeled sample before automated classification is trusted.
- Confidentiality review passed for public output.
- Independent QA passed with no unresolved serious error.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
